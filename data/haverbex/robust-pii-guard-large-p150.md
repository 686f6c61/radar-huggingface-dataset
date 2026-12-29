# Haverbex/Robust-PII-Guard-Large-P150

## Resumen

Robust-PII-Guard-Large-P150 es un port a Tenstorrent Blackhole P150 del modelo de deteccion de informacion personal identificable (PII) `kalyan-ks/Robust-PII-Guard-Large`, desarrollado por el usuario Haverbex. El modelo original, de 377,6 millones de parametros, realiza token classification con 79 etiquetas en formato BIO que cubren 39 categorias de PII, y ha sido adaptado para ejecutar el encoder completo y la cabeza de clasificacion sobre el dispositivo Tensix mediante TT-NN (`ttnn 0.85.0`).

La relevancia de este port radica en que demuestra la viabilidad de ejecutar un modelo de clasificacion de PII de 380M en hardware de aceleracion especifico de Tenstorrent, con un consumo de DRAM de solo 1,316 GB sobre 34,22 GB disponibles (3,84%) y precision FP32 completa. Sin embargo, la verificacion se ha realizado unicamente sobre el simulador oficial `tenstorrent/ttsim` configurado como P150, sin uso de silicio fisico.

El modelo base es `dmis-lab/UltraBERT-380M` (Apache-2.0), una arquitectura de 24 capas con hidden 1024 y atencion con ventana deslizante, y el conjunto de datos de evaluacion proviene de `kalyan-ks/Robust-PII-Dataset` (MIT). La licencia del port es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltrabertForTokenClassification (transformer encoder con atencion deslizante) |
| Parametros totales | 377.618.511 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de ±128 tokens con atencion completa cada 3 capas; buckets de ventana de 128 a 2048 tokens |
| Tipos de cuantizacion | no disponible (verificado en FP32 eager; el modelo card no documenta cuantizaciones alternativas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, `model.safetensors` sin modificar) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `UltrabertForTokenClassification`: 24 capas, dimension oculta 1024, 8 cabezas de atencion (head_dim 128), intermedio SiLU GLU de 3072, patron de atencion sliding(±128) 2 : full 1, RoPE con theta 10.000 y 2.560.000, y RMSNorm con epsilon 1e-6. El port ejecuta el encoder completo y la cabeza de clasificacion en el dispositivo Tensix, mientras que el host se encarga unicamente de la tokenizacion, el embedding row gather, la construccion de tablas RoPE/mask/index y el post-procesado de spans.

No se dispone de informacion sobre el entrenamiento del modelo base UltraBERT-380M ni sobre el proceso de ajuste fino que produjo Robust-PII-Guard-Large (numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras tecnicas). La verificacion del port se realizo en precision `fp32_eager` con pesos y activaciones FP32, matmul/softmax eager en FP32 sin downcast a BF16, y normas en FP32 (LayerNorm puro TT-NN en ModernBERT, RMSNorm FP32 en UltraBERT).

## Capacidades

- Deteccion de PII mediante token classification con 79 etiquetas BIO que cubren 39 categorias de informacion personal.
- Extraccion de spans exactos `(label, start, end)` con agregacion simple a umbral 0,5.
- Integracion en pipelines de anonimizacion y censura de datos sensibles.
- Ejecucion sobre hardware Tenstorrent Blackhole P150 (12x10 Tensix, 8 bancos GDDR6) via TT-NN.
- Determinismo exacto: logits y spans identicos bit a bit en ejecuciones repetidas dentro de un mismo proceso.
- Soporte de ventanas de contexto multiples (128, 256, 512, 1024, 2048 tokens) y concatenacion multi-ventana.
- Idioma ingles unicamente.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Anonimizacion de documentos antes de enviarlos a modelos de terceros: el modelo identifica hasta 39 categorias de PII en texto en ingles y permite sustituir o enmascarar spans concretos antes de la transferencia a servicios externos, reduciendo el riesgo de fuga de datos.
- Cumplimiento normativo en pipelines de ingestion: integrado en un ETL que procesa registros de clientes, el modelo detecta nombres, direcciones, identificadores y datos financieros para marcarlos como sensibles antes de almacenarlos en bases de datos analiticas.
- Redaccion de logs y trazas de aplicacion: clasificacion en tiempo de escritura para eliminar PII de logs generados por servicios en produccion, evitando exposicion en sistemas de monitorizacion.
- Revision de conjuntos de datos para entrenamiento: filtrado automatico de corpus en ingles antes de usarlos para entrenar modelos, detectando PII residual que deberia eliminarse por cumplimiento.
- Despliegue en entornos edge con Tenstorrent Blackhole: el consumo de 1,316 GB de DRAM (3,84% del total) permite co-residir el modelo con otras cargas en una P150 fisica, aunque la verificacion actual es solo simulator.
- Auditoria de correos y comunicaciones internas: analisis de mensajes en ingles para localizar datos personales en flujos de soporte o RRHH y aplicar politicas de retencion o censura.
- Evaluacion de sesgos y calidad de datos: uso de las 39 categorias como esquema de etiquetado para medir la prevalencia de PII en un corpus y priorizar acciones de saneamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento disponibles son los de verificacion del port sobre el simulador `ttsim` configurado como P150, no comparables con benchmarks estandar de LLM:

| Metrica | Resultado |
|---|---|
| Min logits PCC (11 documentos, 13 ventanas) | 0,999995 |
| Min argmax agreement | 100,00% |
| Micro span F1 OOD real | 1,0000 (tp=25, fp=0, fn=0) |
| Micro span F1 global (incluye synthetic_long_concat) | 1,0000 (tp=85, fp=0, fn=0) |
| Determinismo | PASS (bit-identical) |
| Wall time por documento en ttsim (slow-dispatch) | 410,8 a 29.947,5 s (tiempo de emulacion, no latencia de P150) |

Referencia del modelo upstream (de la model card original, no de ttsim): Char-F2 98,84%, Strict F1 93,57%, PII-Detect 97,40.

## Requisitos de hardware

- VRAM/DRAM estimada: 1,316 GB de pesos en FP32 sobre una P150 con 34,22 GB (31,9 GiB) asignables (3,84% del total). Las embeddings residen en el host.
- GPU/hardware recomendado: Tenstorrent Blackhole P150 (p150a, p150b, p150c) con `ttnn 0.85.0`. No se documenta soporte para GPU NVIDIA, AMD u otros aceleradores en este port.
- Cabe en consumer GPU: no disponible. El port esta orientado a Tensix; la version upstream en transformadores FP32 puede ejecutarse en CPUs o GPUs convencionales, pero no se aportan requisitos de VRAM para esos entornos.
- Opciones de despliegue: TT-NN sobre el firmware `tt-metal` en Blackhole P150; el modelo upstream `kalyan-ks/Robust-PII-Guard-Large` puede cargarse con la libreria `transformers`.
- Latencia y throughput: no disponibles. Los tiempos registrados (410,8 s a 29.947,5 s por documento) corresponden al simulador `tenstorrent/ttsim` en modo slow-dispatch y no representan el rendimiento de un P150 fisico.
- Verificacion en silicio real: no (`real_silicon_verified=false`). Todo se ha validado en el simulador oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Robust-PII-Guard-Large-P150 (este) | 377,6M | Ventanas 128-2048 con sliding ±128 | MIT | Hugging Face (repo 1,5 GB) | Port a Blackhole P150, verificado solo en simulador |
| kalyan-ks/Robust-PII-Guard-Large | ~380M | Ventanas Equivalentes | MIT | Hugging Face | Modelo upstream, FP32, 79 etiquetas BIO / 39 categorias PII |
| dmis-lab/UltraBERT-380M | ~380M | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste de PII |
| no disponible | - | - | - | - | No se aportan otros comparables en la informacion disponible |

## Limitaciones y advertencias

- No verificado en silicio real: todos los resultados provienen del simulador `tenstorrent/ttsim`; el rendimiento en una P150 fisica y la compatibilidad con fast dispatch reservando cores no estan confirmados.
- Los tiempos de pared (410,8 a 29.947,5 s por documento) son emulacion y no deben citarse como latencia o FPS de P150.
- Solo soporta ingles: cualquier texto en otro idioma no esta cubierto por el entrenamiento.
- El esquema de 79 etiquetas BIO cubre 39 categorias de PII; categorias fuera de ese conjunto no se detectaran.
- Alucinacion y falsos positivos: aunque en OOD se obtuvo F1 1,0000 sobre 25 spans, la evaluacion es reducida (11 documentos); en distribuciones reales muy distintas pueden aparecer falsos positivos o negativos.
- Riesgo de sesgo no documentado en la model card: no se aportan analisis de sesgos por genero, etnia o origen del dato.
- Agregacion a umbral fijo 0,5: los spans pueden variar si se cambia el umbral; la model card solo valida con 0,5 y agregacion simple.
- Licencia MIT del port y del modelo upstream; el modelo base UltraBERT-380M es Apache-2.0, por lo que conviene verificar el cumplimiento de ambas licencias en produccion.
- Dependencia de `ttnn 0.85.0` y del rango concreto de la arquitectura UltraBERT; cambios de version de `tt-metal` pueden romper la ejecucion.
- Embeddings residen en el host: el rendimiento end-to-end depende tambien del host, no solo del dispositivo Tensix.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Haverbex/Robust-PII-Guard-Large-P150
- Modelo upstream base: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Large
- Modelo base UltraBERT: https://huggingface.co/dmis-lab/UltraBERT-380M
- Dataset de evaluacion: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Repositorio Tenstorrent (tt-metal/ttnn): no se aporta URL concreta en la informacion disponible
- Paper del modelo: no disponible

# Haverbex/Robust-PII-Guard-Small-P150

## Resumen

Robust-PII-Guard-Small-P150 es un port del modelo de clasificación de tokens `kalyan-ks/Robust-PII-Guard-Small` (68,4 millones de parámetros) al acelerador Tenstorrent Blackhole P150 mediante la pila TT-NN. El modelo detecta información personal identificable (PII) en textos en inglés etiquetando cada token con uno de 79 etiquetas BIO que cubren 39 categorías de PII. Está pensado para tareas de anonimización y cumplimiento normativo (RGPD, HIPAA) en pipelines de procesamiento de documentos.

El port mantiene los pesos FP32 originales sin modificar y ejecuta el encoder completo y la cabeza de clasificación sobre el dispositivo Tensix de Blackhole, dejando en el host únicamente la tokenización, el gather de embeddings, la construcción de tablas de RoPE/máscara y el postprocesado de spans. La verificación se ha realizado exclusivamente en el simulador oficial `tenstorrent/ttsim` configurado como P150 (grid de 12×10 Tensix, 8 bancos GDDR6); no se ha probado en silicio real (`real_silicon_verified=false`), por lo que los tiempos de ejecución reportados son tiempos de simulador y no deben citarse como latencia de P150.

El interés de este repositorio es doble: por un lado ofrece un detector de PII ligero (68 M de parámetros, 0,173 GB en DRAM del dispositivo) con resultados de fidelidad numérica frente a la referencia de transformers; por otro, sirve como ejemplo de portabilidad de un encoder ModernBERT a hardware Tenstorrent con precisión FP32 completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (encoder transformer con atención local/global alterna y RoPE) |
| Parametros totales | 68.447.823 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventanas de hasta 2048 tokens (buckets de verificación 128, 256, 512, 1024 y 2048); atención local con ventana de 128 en capas locales |
| Tipos de cuantizacion | No disponible (el port verifica únicamente en FP32 eager; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, `model.safetensors` sin modificar respecto al upstream) |

Detalles adicionales de arquitectura del encoder: 19 capas, dimensión oculta 512, 8 cabezas de atención (head_dim 64), intermedio GeGLU de 768, patrón de atención full:sliding(local=128) 1:2 y theta de RoPE 160.000. Modelo base: `jhu-clsp/ettin-encoder-68m` (MIT). Modelo upstream: `kalyan-ks/Robust-PII-Guard-Small` en el commit `f05ae9c7e6e7`. Objetivo de despliegue: Tenstorrent Blackhole P150 (variantes p150a/p150b/p150c) con `ttnn 0.85.0`.

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 19 capas con 68,4 M de parámetros afinado para clasificación de tokens (NER de PII). Cada capa alterna atención global y atención local deslizante con ventana de 128 tokens en proporción 1:2, lo que permite procesar secuencias largas con coste cuadrático reducido en la mayoría de capas. El encoder usa posiciones rotatorias (RoPE) con theta 160.000, activación GeGLU con dimensión intermedia 768 y 8 cabezas de atención de dimensión 64. La cabeza de clasificación produce 79 etiquetas BIO que mapean a 39 categorías de PII.

La información disponible no detalla el corpus de entrenamiento del modelo upstream (número de tokens, composición del dataset ni si se aplicó RLHF o DPO, algo poco habitual en un modelo de clasificación de tokens). Sí se menciona el conjunto de evaluación `kalyan-ks/Robust-PII-Dataset` (MIT) y su split de test OOD, usado por el port para la verificación numérica. El port a P150 no reentrena pesos: carga el `model.safetensors` FP32 original y ejecuta toda la pila en TT-NN con matemática HiFi4 y acumulación FP32, incluyendo LayerNorm puro en TT-NN y atención eager FP32 sin downcast a BF16.

La innovación técnica relevante de este repositorio no está en el modelo sino en el port: todas las operaciones usan tensores DRAM intercalados y configuraciones de programa TT-NN por defecto, sin grid de cores ni coordenadas ni sharding codificados a fuego, de modo que el port se adapta si el fast dispatch reserva cores en una tarjeta física. La verificación incluye comprobación de compatibilidad P150 (arquitectura BLACKHOLE, grid 12×10, 8 bancos DRAM con 34,22 GB asignables, residencia de las 19 capas en dispositivo, footprint de 0,173 GB y región L1 small de 32 KiB frente a 1495 KiB disponibles) y una batería de 33 documentos (34 ventanas) con PCC de logits mínimo 0,999315, acuerdo de argmax mínimo 99,88 %, F1 micro de spans OOD real de 1,0000 (69 verdaderos positivos, 0 falsos positivos, 0 falsos negativos) y F1 micro global de 0,9800 incluyendo concatenaciones sintéticas largas. La determinismo es exacto entre ejecuciones repetidas en el mismo proceso.

## Capacidades

- Clasificación de tokens (token classification) con esquema BIO de 79 etiquetas sobre 39 categorías de PII.
- Detección de entidades personales en texto en inglés: nombres, direcciones, identificadores, datos de contacto y otras categorías cubiertas por el esquema upstream.
- Procesamiento de documentos largos mediante ventanas de hasta 2048 tokens con atención local/global alterna.
- Postprocesado de spans con la agregación simple del `RobustPIIGuard` del README upstream a umbral 0,5.
- Ejecución determinista con logits bit a bit idénticos entre ejecuciones repetidas.
- Inferencia en dispositivo Tenstorrent Blackhole P150 (encoder y cabeza completamente en Tensix; tokenización y gather de embeddings en host).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Solo inglés; no se documenta soporte multilingüe.

## Casos de uso

- Anonimización previa a almacenamiento: pasar documentos de clientes por el modelo antes de persistirlos en un data lake, sustituyendo los spans detectados por marcadores para cumplir con requisitos de minimización de datos del RGPD.
- Redacción de expedientes sanitarios: detectar nombres, direcciones y otros identificadores en informes clínicos en inglés antes de compartirlos con terceros o de usarlos para entrenamiento de modelos, con verificación de F1 micro de spans de 0,98 en el conjunto de prueba del autor.
- Enmascarado en pipelines de atención al cliente: procesar transcripciones y correos entrantes para eliminar PII antes de enviarlos a sistemas de analítica o a modelos LLM externos.
- Auditoría de flujos de datos: ejecutar el modelo sobre muestras de logs y bases de datos para localizar campos que contienen PII no declarada, aprovechando su footprint reducido (0,173 GB en DRAM) para despliegues junto al dispositivo.
- Prototipado en simulación antes de comprar hardware: usar el port verificado en `ttsim` para validar pipelines de inferencia destinados a Blackhole P150 sin disponer de tarjeta física, con la advertencia de que los tiempos de simulador no reflejan latencia real.
- Evaluación de portabilidad de encoders a Tenstorrent: servir como referencia reproducible (scripts de compatibilidad y verificación incluidos) para portar otros encoders ModernBERT de tamaño similar a TT-NN.
- Filtrado de datasets de entrenamiento: preprocesar corpus en inglés para eliminar PII antes de usarlos en el entrenamiento de modelos, con la ventaja de un modelo de 68 M de parámetros que puede ejecutarse en paralelo sobre grandes volúmenes.

## Benchmarks y rendimiento

Datos de verificación del port en `ttsim` (P150 simulado) frente a la referencia `transformers 5.27.1` FP32 en CPU:

| Metrica | Resultado |
|---|---|
| PCC mínimo de logits (todas las ventanas) | 0,999315 |
| Acuerdo de argmax mínimo | 99,88 % |
| F1 micro de spans OOD real (`test.jsonl`) | 1,0000 (tp=69, fp=0, fn=0) |
| F1 micro de spans global (incluye `synthetic_long_concat`) | 0,9800 (tp=147, fp=3, fn=3) |
| Determinismo | PASS (logits y spans bit a bit idénticos) |
| Logits finitos | PASS |

Benchmarks del modelo upstream (referencia del autor, no medidos en `ttsim`):

| Metrica | Resultado |
|---|---|
| Char-F2 | 95,05 % |
| Strict F1 | 81,74 % |
| PII-Detect | 91,55 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/DRAM en dispositivo: 0,173 GB para los pesos FP32 (0,51 % de los 34,22 GB asignables del P150), con las 19 capas en dispositivo y los embeddings en host.
- L1 small: 32 KiB por core frente a 1495 KiB disponibles.
- Hardware objetivo: Tenstorrent Blackhole P150 (grid Tensix 12×10, 8 bancos GDDR6); el port declara compatibilidad con p150a, p150b y p150c.
- GPU convencionales: el repositorio no documenta requisitos de GPU; el modelo upstream puede ejecutarse en CPU o GPU con `transformers`, pero no se proporcionan cifras de VRAM para esos entornos.
- Consumer GPU: no disponible en la información proporcionada.
- Despliegue: pila TT-NN (`ttnn 0.85.0`, `tt-metal`) sobre Blackhole; para la referencia upstream, `transformers 5.27.1` en CPU o GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte explícitamente de que los tiempos de `ttsim` son de simulador y no deben citarse como latencia o FPS de P150. No se ha verificado en silicio real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| Robust-PII-Guard-Small-P150 | 68,4 M | Hasta 2048 tokens (ventanas) | Detección de PII (79 etiquetas BIO, 39 categorías) en inglés | MIT | Verificado solo en simulador `ttsim` para Blackhole P150 |
| kalyan-ks/Robust-PII-Guard-Small | 68,4 M | Igual que el port (mismo modelo) | Detección de PII en inglés | MIT | Modelo upstream de referencia, ejecutable con transformers |
| jhu-clsp/ettin-encoder-68m | 68 M | No disponible | Encoder general (modelo base, sin cabeza de PII) | MIT | Requiere afinado para NER de PII |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada para establecer una comparativa de métricas.

## Limitaciones y advertencias

- Verificación solo en simulador: todos los resultados proceden de `tenstorrent/ttsim` configurado como P150; `real_silicon_verified=false`. La latencia, el throughput y el comportamiento en tarjeta física no están medidos y los tiempos de simulación no son extrapolables.
- Solo inglés: el modelo no cubre textos en castellano ni otros idiomas; el esquema de 39 categorías de PII está sesgado a convenciones de identificación anglófonas.
- Modelo no generativo: no es apto para tareas de generación, agentes o razonamiento; su única salida es la etiqueta BIO por token.
- Riesgo de errores en span: aunque el F1 micro OOD reportado es 1,0000 en el conjunto de verificación, la evaluación del upstream da Strict F1 de 81,74 %, lo que indica que la delimitación exacta de entidades puede fallar en casos difíciles; se recomienda validación en el dominio propio antes de producción.
- Dependencia de versión: el port se declara para `ttnn 0.85.0`; cambios en la pila TT-NN o en la reserva de cores por fast dispatch pueden requerir revisión.
- Datos de entrenamiento no documentados: se desconoce la composición del dataset de entrenamiento, el número de tokens y los posibles sesgos demográficos o de dominio del modelo upstream.
- Uso comercial: la licencia MIT permite uso comercial, pero el autor no ofrece garantías de precisión ni de cumplimiento normativo; la detección de PII no exime de auditoría humana en contextos regulados.
- Repositorio recién publicado (0 descargas y 0 likes en el momento de la consulta): no hay evidencia de uso en producción ni comunidad que reporte incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/Haverbex/Robust-PII-Guard-Small-P150
- Modelo upstream: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Small
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m (referenciado en la model card)
- Dataset de verificación: `kalyan-ks/Robust-PII-Dataset` (referenciado en la model card; no se proporciona URL directa)
- Repositorio Tenstorrent tt-metal / TT-NN: no se proporciona URL directa en la información disponible
- Simulador Tenstorrent `tenstorrent/ttsim`: no se proporciona URL directa en la información disponible

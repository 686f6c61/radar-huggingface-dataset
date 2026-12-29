# Haverbex/Robust-PII-Guard-Base-P150

## Resumen

Robust-PII-Guard-Base-P150 es un port del modelo de clasificación de tokens `kalyan-ks/Robust-PII-Guard-Base` (150 millones de parámetros, 79 etiquetas BIO que cubren 39 categorías de datos personales) al acelerador Tenstorrent Blackhole P150 mediante la pila TT-NN. El modelo original es un fine-tuning de `dmis-lab/UltraBERT-150M` orientado a la detección de información personal identificable (PII) en textos en inglés, con una salida NER por token.

La relevancia de este repositorio no reside en el modelo en sí, sino en la verificación de portabilidad: todo el encoder de 24 capas y la cabeza de clasificación se ejecutan en el dispositivo Tensix de Blackhole, mientras que el host solo se encarga de la tokenización, la recogida de filas de embeddings, la construcción de tablas de RoPE/máscaras/índices y el postprocesado de spans. El autor proporciona resultados detallados de fidelidad numérica frente a la referencia FP32 en CPU.

Advertencia importante: todos los resultados publicados proceden del simulador oficial `tenstorrent/ttsim` configurado como P150 (rejilla Tensix de 12×10, 8 bancos GDDR6), no de una tarjeta física. Los tiempos de pared son tiempos de simulación y no deben citarse como latencia de P150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltrabertForTokenClassification (Transformer encoder con RoPE, RMSNorm, SiLU GLU) |
| Parametros totales | 151.093.327 (metadatos del Hub; el autor indica 150M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor nominal; ventanas evaluadas de 128, 256, 512, 1024 y 2048 tokens; atención deslizante ±128 con proporción 2:1 frente a atención completa |
| Tipos de cuantizacion | No disponible en el repositorio; la verificación se realizó en bf16 (pesos y activaciones), con RMSNorm/LayerNorm, cabeza y clasificador en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (upstream FP32 `model.safetensors` sin modificar); 0,6 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo es un `UltrabertForTokenClassification` con 24 capas, dimensión oculta de 768, 6 cabezas de atención con `head_dim` de 128, intermedio SiLU GLU de 1024, patrón de atención deslizante (±128) 2:1 frente a atención completa, RoPE con theta 10.000 y 2.560.000, y RMSNorm con epsilon 1e-6. La cabeza de clasificación emite 79 etiquetas BIO correspondientes a 39 categorías de PII. El punto de partida es `dmis-lab/UltraBERT-150M` (Apache-2.0), afinado para detección de PII en `kalyan-ks/Robust-PII-Guard-Base` (commit `b55270e6f618`, MIT).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. El conjunto de verificación sí está identificado: 18 documentos (20 ventanas) del split de test OOD de `kalyan-ks/Robust-PII-Dataset` (MIT), más una concatenación sintética de ventanas largas. El entrenamiento se infiere exclusivamente del modelo upstream.

La innovación técnica del repositorio es la implementación en TT-NN: el encoder completo y la cabeza corren en el dispositivo, con pesos y activaciones en bf16, LayerNorm/RMSNorm y clasificador en FP32, matemática HiFi4 con acumulación FP32 y SDPA en BF16. Ocupa 0,232 GB de los 34,22 GB de DRAM asignables (0,68 %). Todas las operaciones usan tensores DRAM intercalados y configuraciones de programa por defecto, sin rejillas de núcleos ni sharding fijos, de modo que el port puede adaptarse a una tarjeta física con fast dispatch reservando núcleos.

## Capacidades

- Detección de PII por token (NER con esquema BIO) sobre 79 etiquetas y 39 categorías.
- Clasificación de tokens en token-classification pipeline de Hugging Face.
- Procesamiento de documentos largos mediante ventanas de hasta 2048 tokens con agregación de spans.
- Ejecución determinista: logits y spans idénticos bit a bit en ejecuciones repetidas dentro del mismo proceso.
- Compatibilidad con `ttnn 0.85.0` en Blackhole P150 (p150a, p150b, p150c).
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.
- Multilingüe limitado a inglés.

## Casos de uso

- Redacción y anonimización de documentos antes de almacenar o enviar datos a terceros: el modelo etiqueta spans de PII con 39 categorías y permite sustituirlos o enmascararlos en un pipeline previo al almacenamiento.
- Cumplimiento de RGPD/GDPR en registros de atención al cliente: procesar transcripciones y tickets en inglés para localizar nombres, direcciones, teléfonos y números de documento antes de la persistencia o el análisis.
- Filtrado de datos antes del entrenamiento de modelos: aplicar el clasificador en un pipeline de curación para retirar registros con PII de corpus de preentrenamiento.
- Detección de fugas de información en registros de aplicaciones: analizar logs y trazas en inglés en busca de credenciales o identificadores personales antes de la retención.
- Egreso de datos en entornos con aceleradores Tenstorrent: ejecutar la inferencia en Blackhole P150 dentro de una infraestructura que ya use TT-Metal, reduciendo la dependencia de GPU de NVIDIA.
- Investigación en portabilidad de modelos: usar el repositorio y su verificador como referencia reproducible para validar otros modelos UltraBERT o clasificadores de tokens en TT-NN.
- Etiquetado previo de corpus anotados: generar anotaciones automáticas de spans para revisión humana, aprovechando la agregación de spans al umbral 0,5 del README upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para el modelo portado en hardware real. Los únicos datos numéricos son de fidelidad frente a la referencia FP32 en simulador.

| Metrica | Resultado |
|---|---|
| PCC mínimo de logits (todas las ventanas) | 0,999970 |
| Concordancia de argmax mínima | 99,72 % (el resto de ventanas: 99,95 %–100 %) |
| Micro span F1 OOD real | 1,0000 (tp=34, fp=0, fn=0) |
| Micro span F1 global (incluye concatenación sintética) | 1,0000 (tp=96, fp=0, fn=0) |
| Determinismo | PASS (logits y spans idénticos bit a bit) |
| Tiempo de pared por documento en `ttsim` slow-dispatch | 170,7–9016,2 s (tiempo de emulación, no latencia de P150) |
| Benchmark upstream (referencia, no ttsim) | Char-F2 97,88 %, Strict F1 90,89 %, PII-Detect 96,08 |

## Requisitos de hardware

- Inferencia en CPU: los pesos FP32 ocupan aproximadamente 0,6 GB; cabe en cualquier GPU de consumo con más de 1 GB de VRAM y también en CPU.
- Inferencia en Tenstorrent Blackhole P150: los pesos en bf16 ocupan 0,232 GB de 34,22 GB asignables de DRAM (0,68 %), con las 24 capas residiendo en el dispositivo y los embeddings en el host.
- Memoria L1 por núcleo: 32 KiB usados frente a 1495 KiB no reservados (PASS).
- Rejilla Tensix: 12×10 (120 núcleos) en el objetivo P150.
- No se ha verificado en silicio real (`real_silicon_verified=false`); todas las medidas proceden de `tenstorrent/ttsim`.
- Opciones de despliegue: TT-NN / tt-metal sobre Blackhole; en el lado de Hugging Face, la vía estándar con `transformers` en CPU o GPU (la arquitectura `UltrabertForTokenClassification` requiere `transformers 5.27.1` y código personalizado).
- Latencia y throughput reales: no disponibles. Los tiempos del simulador no son extrapolables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en acelerador |
|---|---|---|---|---|---|
| Robust-PII-Guard-Base-P150 | 151.093.327 | No disponible (ventanas hasta 2048) | en | MIT | Tenstorrent Blackhole P150 vía TT-NN (verificado en simulador) |
| kalyan-ks/Robust-PII-Guard-Base | 150M | No disponible | en | MIT | CPU/GPU estándar con transformers |
| dmis-lab/UltraBERT-150M | 150M | No disponible | en | Apache-2.0 | CPU/GPU estándar; modelo base sin cabeza de PII |

No se dispone de comparativas de rendimiento frente a otros clasificadores de PII en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de verificación proceden del simulador `ttsim`; no existe validación en silicio real (`real_silicon_verified=false`). No se debe asumir que el rendimiento en una P150 física coincida.
- Los tiempos de pared publicados son de emulación (hasta 9016,2 s por documento) y no representan latencia ni FPS reales.
- El modelo solo procesa inglés; textos en otros idiomas quedan fuera de su ámbito entrenado.
- El conjunto de verificación es pequeño (18 documentos, 20 ventanas); el F1 de 1,0000 no es una estimación robusta del rendimiento general.
- El modelo upstream puede tener sesgos no documentados en la detección de nombres y entidades según origen cultural o geográfico.
- Riesgo de alucinación de spans: en un clasificador de tokens se manifiesta como falsos positivos al detectar PII inexistente, especialmente con umbral bajo.
- El repositorio requiere código personalizado (`custom_code`) y una versión concreta de `transformers` (5.27.1) para la referencia en CPU.
- Licencia MIT: permite uso comercial, pero conviene mantener la atribución al modelo base UltraBERT (Apache-2.0) y al upstream `kalyan-ks/Robust-PII-Guard-Base`.
- El umbral de agregación de spans usado en la verificación es 0,5; otros umbrales pueden alterar la precisión y el recall.

## Enlaces

- Hugging Face: https://huggingface.co/Haverbex/Robust-PII-Guard-Base-P150
- Modelo upstream: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Base
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Dataset de verificación: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset

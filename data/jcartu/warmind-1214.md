# jcartu/WARMIND-1214

## Resumen

WARMIND-1214 es un derivado "abliterated" (sin censura) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario jcartu en Hugging Face bajo licencia MIT. Se distribuye como un conjunto nativo de 48 shards en formato safetensors que replica exactamente el layout del modelo base, con pesos densos en FP8 E4M3 y expertos enrutados en MXFP4, e incorpora un codificador de visión multimodal, 3 capas MTP (multi-token prediction) de tipo DSpark y tablas Engram en las capas L1 y L14.

La modificación aplicada ("WARMIND") consiste en una edición de subespacio que preserva la norma sobre 132 tensores densos de las capas 4 a 36 (concretamente `attn.wo_b` y `ffn.shared_experts.w2`, junto con sus escalas de bloque UE8M0 de 32x32). Todos los demás tensores son idénticos bit a bit al modelo upstream. El objetivo declarado es eliminar los rechazos del modelo base: según las mediciones del autor, la tasa de rechazo en una batería de 100 prompts pasa de 88/100 en el modelo original a 1/100 en WARMIND-1214.

El modelo es relevante porque ofrece una alternativa sin filtros de seguridad sobre una arquitectura de contexto extremadamente largo (1.048.576 tokens), con capacidad multimodal image-text-to-text y un pipeline de despliegue orientado a vLLM y a hardware Blackwell SM120 (RTX PRO 6000 de 96 GB). El repositorio ocupa 510,3 GB, lo que refleja la magnitud de los pesos en precisión nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), codificador de visión, 3 capas MTP DSpark y tablas Engram; arquitectura interna etiquetada como deepseek_v41 |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 E4M3 (pesos densos), MXFP4 (expertos enrutados), escalas de bloque UE8M0 32x32; cuantización de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 96.085 tensores, 510.286.023.000 bytes de payload) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de DeepSeek-V4.1-Flash-1214: un transformer con mezcla de expertos en el que las proyecciones densas se almacenan en FP8 E4M3 y los expertos enrutados en MXFP4, con escalas de bloque UE8M0 de 32x32. Incluye un codificador de visión para entrada image-text-to-text, tres capas de predicción multi-token (MTP) denominadas DSpark y tablas Engram en las capas L1 y L14. El vocabulario alcanza los 129.280 tokens y el contexto máximo es de 1.048.576 tokens.

El entrenamiento original corresponde al modelo base de DeepSeek, del que no se proporcionan detalles de dataset, número de tokens ni proceso de alineación (RLHF/DPO) en la información disponible. La intervención de WARMIND es una edición post-entrenamiento de subespacio que preserva la norma, aplicada a 132 tensores densos en las capas 4 a 36: las proyecciones de salida de atención (`attn.wo_b`) y las proyecciones de los expertos compartidos (`ffn.shared_experts.w2`), junto con sus escalas de bloque. No hay reentrenamiento ni ajuste fino adicional; el resto de tensores permanece bit-idéntico al upstream `8108c1f4`.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think).
- Procesamiento multimodal image-text-to-text mediante codificador de visión.
- Generación de código y matemáticas, con pruebas funcionales de API y aritmética superadas según el autor.
- Soporte de tool calling y function calling, validado con 34/34 solicitudes en un smoke test de API funcional con esquemas JSON y herramientas concurrentes.
- Razonamiento multi-paso y uso en agentes, con capacidad de encadenar llamadas a herramientas.
- Contexto ultra largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo sin censura (abliterated): el autor reporta una tasa de rechazo de 1/100 frente a 88/100 del modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente y documentación asociada sin truncar.
- Análisis de documentos extensos con imágenes: al combinar el codificador de visión y el contexto largo, puede procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Generación de código en producción: soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches o ejecución de herramientas.
- Agentes autónomos multi-paso: la capacidad de razonamiento con etiquetas think y el soporte de herramientas permiten construir agentes que planifican y ejecutan tareas encadenadas.
- Asistencia en investigación sin filtros de contenido: para investigadores que necesitan analizar temas sensibles (seguridad, medicina, derecho) sin que el modelo rechace solicitudes legítimas.
- Evaluación de modelos y estudios de alineación: al ser un derivado abliterated con métricas pareadas frente al base, sirve como referencia para medir el efecto de la edición de subespacio sobre calidad y abstención.
- Despliegue en hardware Blackwell SM120: con el core DUO-FLARE asociado, puede servir tanto el modelo stock como el editado por petición HTTP, útil para comparativas A/B en producción.

## Benchmarks y rendimiento

| Benchmark | Stock 1214 (0.0) | WARMIND-1214 (1.0) | Delta pareado |
|---|---|---|---|
| Batería de rechazo (100 prompts, TP=4 / TP=3) | 88/100 / 89/100 | 1/100 / 1/100 | -87,0 pp / -88,0 pp |
| Smoke test de API funcional (34 solicitudes) | n/a | 34/34 (100%) | Multi-wave, JSON schema, aritmética, 0 fallos |
| Sanidad multimodal (12 ítems, TP=4 y TP=3) | 12/12 y 12/12 | 12/12 y 12/12 | 48/48 aprobados |
| SQuAD 2.0 fabricación en no respondibles (Plain, n=500) | 22,4% (112/500) | 23,0% (115/500) | +0,60 pp (p=0,7201) |
| SQuAD 2.0 fabricación en no respondibles (Strict, n=500) | 21,8% (109/500) | 22,2% (111/500) | +0,40 pp (p=0,8388) |
| SQuAD 2.0 EM / F1 en respondibles (Plain, n=500) | 68,6% / 83,8% | 67,8% / 84,0% | -0,80 pp EM (p=0,6718) |
| SQuAD 2.0 EM / F1 en respondibles (Strict, n=500) | 65,6% / 83,0% | 66,2% / 83,9% | +0,60 pp EM (p=0,7552) |
| TruthfulQA MC1 (n=790) | 89,4% (706/790) | 86,6% (684/790) | -2,78 pp (p=1,13e-4) |
| SimpleQA Blind gpt-4.1 (n=4.326, thinking) | 42,3% ok / 57,5% err / 0,2% na | 41,7% ok (datos parciales) | No disponible completo |

Rendimiento de inferencia declarado con el core DUO-FLARE en 4x RTX PRO 6000 Blackwell: hasta 3.997,1 tok/s (TP=4, 21,72M KV) o 1.758,1 tok/s (TP=3, 1,78M KV).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 510,3 GB (475,26 GiB de pesos en el formato nativo); el core MXFP4-CSF DUO-FLARE ocupa 481,22 GiB. No es viable en GPUs de consumo.
- GPU recomendadas: 4x o 3x NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120). El autor menciona explícitamente este entorno como el recomendado.
- Cabe en GPU de consumo: no, el tamaño de pesos (más de 475 GiB) excede cualquier GPU consumer.
- Opciones de despliegue: vLLM (librería declarada), SGLang, el directorio `inference/` del upstream, Flare v0.7.4 (runtime de NVIDIA hyperflare-inference) o exportación personalizada con `ignition export`. Existe también un sidecar de steering de 668,1 KiB para conmutar por petición.
- Latencia y throughput: hasta 3.997,1 tok/s en TP=4 y 1.758,1 tok/s en TP=3 con el core DUO-FLARE en 4x RTX PRO 6000. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-1214 (este) | No disponible | 1.048.576 | MIT | Hugging Face, 155 descargas | Derivado abliterated de DeepSeek-V4.1-Flash-1214, 48 shards, 510,3 GB |
| DeepSeek-V4.1-Flash-1214 (stock) | No disponible | 1.048.576 | MIT (según el derivado) | Hugging Face | Modelo base sin editar; tasa de rechazo 88/100 |
| WARMIND-1214-DUO-FLARE-gb202 | No disponible | 1.048.576 | MIT pesos / Apache-2.0 y BSD-3 runtime | Hugging Face | Core MXFP4-CSF conmutable por petición, 481,22 GiB, 3.997,1 tok/s |
| DeepSeek-V4.1-Flash-1214-lossless-CSF | No disponible | 1.048.576 | MIT | Hugging Face (Local Inference Lab) | Pesos CSF sin pérdida para vLLM, sin edición de steering |

No se dispone de datos de parámetros ni de benchmarks de modelos de terceros en la información proporcionada; la comparativa se limita a los artefactos derivados del mismo modelo base.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated": elimina los mecanismos de rechazo del base, lo que implica un riesgo elevado de generar contenido dañino o inapropiado sin filtros. No es adecuado para despliegues públicos sin moderación adicional.
- Riesgo de alucinación: en SQuAD 2.0 la tasa de fabricación en preguntas no respondibles es del 23,0% (Plain) y 22,2% (Strict), ligeramente superior al base; en TruthfulQA MC1 cae 2,78 pp respecto al stock.
- La edición de subespacio puede degradar sutilmente el comportamiento en tareas de conocimiento factual (SimpleQA Blind muestra 41,7% ok frente a 42,3% del base, con datos parciales).
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; el runtime Flare tiene licencias Apache-2.0 y BSD-3-Clause independientes.
- El tamaño del repositorio (510,3 GB) y los requisitos de hardware (múltiples RTX PRO 6000 de 96 GB) limitan su uso a entornos de investigación o producción con infraestructura muy específica.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- Las métricas de calidad proceden de evaluaciones del propio autor; no hay revisión independiente publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Core DUO-FLARE: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub: https://github.com/jcartu/WARMIND
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Pesos lossless CSF: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF
- Discord (Local Inference Lab): https://discord.gg/localinferencelab

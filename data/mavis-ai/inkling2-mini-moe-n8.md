# mavis-ai/Inkling2-Mini-MoE-N8

## Resumen

Inkling2-Mini-MoE-N8 es una derivación cuantizada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por mavis-ai como empaquetado específico para su motor de inferencia R.E.V.I.S. en Apple silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas —20 locales con ventana deslizante de 1024 tokens y 4 globales—, un núcleo con bucle ejecutado 3 pasadas, tamaño oculto 2304, 128 expertos enrutados con 8 activos por token y un vocabulario de 201024 entradas. La longitud de contexto declarada es de 1048576 tokens.

La relevancia de esta ficha reside en su estrategia de cuantización: Inkling 2 Mini no tiene una versión en precisión completa, ya que sus expertos enrutados se distribuyen en NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Esta build N8 preserva esos bytes exactamente y solo codifica la parte densa (322 tensores) a 8 bits afines con grupo de 64, sin datos de calibración. El resultado pesa 18,03 GB (16,8 GiB) e incluye un drafter de decodificación especulativa DSpark-Q8 de 0,36 GB.

El modelo está pensado exclusivamente para R.E.V.I.S. v1.3.4 o superior, un sistema operativo cognitivo local para IA multiagente en Mac. No es un fine-tune ni admite despliegue en otros motores sin adaptación, dado que su layout (`qelvari-inkling2-pack`) y sus contenedores de expertos dependen de los kernels propios de R.E.V.I.S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas locales/globales y núcleo en bucle (3 pasadas) |
| Parametros totales | 28.039.301.160 (28,04 B) |
| Parametros activos | 8 expertos enrutados de 128 por token (por capa) |
| Longitud de contexto | 1048576 tokens |
| Tipos de cuantizacion | N8: parte densa 8-bit affine g64; expertos NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack `qelvari-inkling2-pack`), con `pack-layout.json`, `quantization_policy.json`, `dense_affine_manifest.json` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer MoE multimodal con 24 capas: 20 locales con atención de ventana deslizante de 1024 tokens y 4 globales. Incorpora un núcleo en bucle que se ejecuta 3 veces (`loop_config`), tamaño oculto de 2304, 128 expertos enrutados con 8 activos por token y vocabulario de 201024 tokens. La torre de visión se mantiene en BF16 tal como se distribuye.

Esta build N8 no aplica entrenamiento de ningún tipo: es una cuantización data-free. Solo se codifican a 8 bits afines con grupo de 64 los 322 tensores densos (proyecciones de atención q/k/v/o y puerta de salida, estados relativos `wr_du`, sumideros por cabeza y taps convolucionales de capas globales, controladores de bucle down/forget/gain, embedding `embed` y cabeza de salida `unembed`). Las escalas y sesgos BF16 de cada grupo se reajustan por mínimos cuadrados. Los expertos enrutados se conservan byte a byte en sus formatos originales NVFP4 y MXFP8. El router (BF16, con sesgo F32), las tablas de logits relativos, las convoluciones cortas, las normas, las escalas de recorte y las queries de profundidad y entre pasadas se mantienen tal cual. Se incluye el drafter DSpark-Q8 (0,36 GB) para decodificación especulativa, y el KV cache en tiempo de ejecución se gestiona en 8 bits.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1048576 tokens.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`, torre de visión BF16).
- Razonamiento de múltiples pasos mediante el núcleo en bucle ejecutado 3 veces.
- Decodificación especulativa integrada mediante el drafter DSpark-Q8, que acelera la generación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Ejecución 100% local en Apple silicon mediante el motor R.E.V.I.S.

## Casos de uso

- Asistentes multiagente locales en Mac: el modelo se integra en R.E.V.I.S. como motor cognitivo para orquestar agentes que comparten un contexto de hasta 1048576 tokens, adecuado para sesiones largas sin pérdida de estado.
- Análisis de documentos extensos con imágenes: la combinación de contexto masivo y torre de visión permite procesar informes, capturas o diagramas junto con texto en una sola pasada.
- Automatización de flujos de trabajo en escritorio: al ejecutarse localmente en Apple silicon, encaja en pipelines de productividad que requieren privacidad de datos sin depender de la nube.
- Prototipado de aplicaciones conversacionales: el formato safetensors con layout documentado permite cargar el pack en R.E.V.I.S. v1.3.4+ para experimentar con decodificación especulativa y KV cache de 8 bits.
- Investigación en cuantización: el bundle incluye `quantization_policy.json` y `dense_affine_manifest.json` con SHA-256 por tensor, útil para reproducir y auditar el proceso de codificación data-free.
- Evaluación de decodificación especulativa: el drafter DSpark-Q8 empaquetado permite medir tasas de aceptación sobre el modelo cuantizado en hardware Apple.
- Despliegue de agentes con razonamiento iterativo: el núcleo en bucle de 3 pasadas favorece tareas que requieren refinamiento interno antes de responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que la aceptación del drafter DSpark sobre este pack se mantiene dentro del rango de su variante oficial, medida por el motor R.E.V.I.S., pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM/unified memory estimada: 18,03 GB de pesos (16,8 GiB) más 0,36 GB del drafter, más KV cache en 8 bits en tiempo de ejecución.
- Hardware objetivo: Apple silicon (Mac), único soportado por el motor R.E.V.I.S. v1.3.4 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este pack, ya que depende de los kernels de R.E.V.I.S.
- Cabe en consumer hardware Apple con memoria unificada suficiente (≥ 20 GB recomendados considerando pesos y caché).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4+; no compatible con vLLM, llama.cpp, Ollama ni TGI sin adaptación del layout.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Inkling2-Mini-MoE-N8 (este) | 28,04 B (MoE, 8 activos) | 1048576 | Apache 2.0 | R.E.V.I.S. en Apple silicon |
| Inkling 2 Mini (base) | 28,04 B (MoE, 8 activos) | 1048576 | Apache 2.0 | Motores compatibles con el release oficial |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de R.E.V.I.S. v1.3.4 o superior: el layout `qelvari-inkling2-pack` y los contenedores de expertos impiden su uso en otros motores sin trabajo de adaptación.
- Cuantización data-free: la parte densa a 8 bits se codifica sin calibración, lo que puede introducir degradación frente a los pesos BF16 originales; no hay versión de referencia en precisión completa para comparar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible, lo que limita la evaluación de cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 según la model card upstream, que no incluye archivo LICENSE separado; mavis-ai no reclama propiedad sobre el modelo.
- El modelo no ha sido entrenado ni ajustado: cualquier expectativa de mejora por fine-tuning queda fuera de esta build.
- Uso comercial: permitido por Apache 2.0, pero sujeto a la licencia del modelo base y a la disponibilidad del motor R.E.V.I.S.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Inkling2-Mini-MoE-N8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp

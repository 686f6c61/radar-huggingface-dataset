# alphaedge-ai/mt5-base-slk-16384

## Resumen

`alphaedge-ai/mt5-base-slk-16384` es una version podada (trimmed) de `google/mt5-base` orientada al eslovaco (codigo ISO `sk`). El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para reducir el vocabulario original de 250.112 tokens a 16.384, lo que recorta el numero de parametros de 582.401.280 a 223.395.072 (un 61,64% menos) y el tamano del repositorio a 0,9 GB.

El modelo conserva la arquitectura transformer encoder-decoder de mT5 y mantiene los 256 byte tokens de fallback y los 100 sentinel tokens `<extra_id_N>` del vocabulario original. La reduccion de vocabulario elimina los tokens poco frecuentes en eslovaco, de modo que el modelo deberia comportarse de forma similar al original en esa lengua con una huella de memoria mucho menor, pero degrada su rendimiento en otros idiomas.

Su relevancia practica es la eficiencia: permite desplegar un encoder-decoder multilingue de referencia en entornos con recursos limitados para tareas de relleno de mascara, generacion condicionada, clasificacion y ajuste fino en eslovaco, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior via librerias externas) |
| Idiomas soportados | Eslovaco (`sk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 250.112 del original) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | google/mt5-base |
| Pipeline declarado | fill-mask / text2text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 descrita en el paper arXiv:2010.11934: un transformer encoder-decoder con atencion completa, preentrenado originalmente por Google sobre el corpus mC4 con un objetivo de denoising span-corruption. Este checkpoint no se ha reentrenado desde cero: es una version cuantizada/podada del vocabulario de `google/mt5-base` mediante la tecnica de trimming documentada en el blog de Hugging Face.

El proceso de trimming selecciona los tokens mas relevantes para el eslovaco a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, elimina del vocabulario los tokens no utilizados y reindexa las filas correspondientes de la matriz de embeddings y de la capa de salida. Se preservan explicitamente los 256 byte tokens (byte fallback) y los 100 sentinel tokens `<extra_id_N>`, necesarios para el objetivo span-corruption de mT5. No se documenta en la informacion disponible ningun ajuste fino adicional, RLHF ni DPO sobre este checkpoint.

## Capacidades

- Generacion de texto condicionada (text2text) en eslovaco, incluyendo resumen, traduccion interna y reescritura.
- Relleno de mascara (fill-mask) y denoising de spans mediante los sentinel tokens `<extra_id_N>`.
- Representaciones de texto para clasificacion, similitud semantica y extraccion de caracteristicas.
- Ajuste fino supervisado para tareas especificas en eslovaco (clasificacion, NER, QA extractiva).
- Capacidad multilingue residual: el vocabulario reducido limita el rendimiento fuera del eslovaco.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Relleno de mascara en eslovaco: el pipeline `fill-mask` permite completar huecos en frases para correccion ortografica, autocompletado o generacion de variantes lexicas, aprovechando que el vocabulario esta optimizado para `sk`.
- Clasificacion de documentos eslovacos: usar el encoder como extractor de embeddings y anadir una cabeza de clasificacion para moderacion de contenido, enrutado de tickets o analisis de sentimiento, con un coste de memoria muy inferior al mT5 completo.
- Resumen y reescritura de textos: el formato encoder-decoder permite ajustar el modelo para resumir noticias o informes en eslovaco con menos VRAM que el checkpoint original.
- Traduccion interna eslovaco-ingles: aunque el vocabulario se ha recortado, los byte tokens de fallback permiten codificar caracteres fuera del vocabulario; es adecuado para experimentos de bajo coste, no para produccion multilingue critica.
- Extraccion de informacion y NER: ajuste fino sobre el encoder para identificar entidades en textos eslovacos (nombres, fechas, importes) en pipelines de digitalizacion documental.
- Prototipado en entornos con GPU consumer: al ocupar 0,9 GB en safetensors, cabe en GPUs de 8 GB o menos y permite iterar rapidamente en tareas de NLP eslovaco antes de escalar a modelos mayores.
- Generacion aumentada por recuperacion (RAG) en eslovaco: usar el encoder para codificar consultas y pasajes en un indice vectorial de bajo coste, aunque requerira ajuste fino para tareas de similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de compresion: reduccion del vocabulario del 93,45% (250.112 a 16.384 tokens) y reduccion de parametros del 61,64% (582.401.280 a 223.395.072).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB para los pesos, mas overhead de activaciones (del orden de 1,5-2 GB en total segun longitud de secuencia).
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB de pesos, con overhead de activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con el pipeline `fill-mask`/`text2text-generation`, y exportacion a ONNX o cuantizacion posterior con librerias externas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-slk-16384 | 223.395.072 | 16.384 | No disponible | Eslovaco | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.176.640 | 250.112 | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-base (trimmed a otro idioma) | Variable | Variable | No disponible | Un idioma | Apache 2.0 | Hugging Face |

El modelo trimmed ofrece un 61,64% menos de parametros que `google/mt5-base` y un 25,6% menos que `google/mt5-small`, a cambio de perder cobertura multilingue. Frente a `mt5-small`, el checkpoint podado conserva la anchura de `mt5-base` (d_model de 768) y solo reduce el vocabulario, lo que suele preservar mejor la capacidad representacional en el idioma objetivo.

## Limitaciones y advertencias

- Rendimiento degradado fuera del eslovaco: los tokens eliminados del vocabulario afectan a otros idiomas, por lo que no es adecuado para tareas multilingues.
- Riesgo de alucinacion: como cualquier modelo generativo de la familia mT5, puede producir texto plausible pero incorrecto; no se ha evaluado su tasa de alucinacion.
- Sesgos: hereda los sesgos de los datos de preentrenamiento de mT5 (mC4) y de los 200.000 textos de fineweb-2 usados para el trimming; no se documenta analisis de sesgo.
- Longitud de contexto: no disponible en la informacion proporcionada; mT5-base original soporta secuencias de hasta 512 tokens, pero no se confirma para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base si se redistribuye.
- Caveat de produccion: el pipeline declarado es `fill-mask`, pero el modelo es encoder-decoder; verificar la tarea concreta antes de integrarlo en un servicio.
- No dispone de soporte documentado para tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-slk-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-16384.png

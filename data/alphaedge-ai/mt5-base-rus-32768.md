# alphaedge-ai/mt5-base-rus-32768

## Resumen

`alphaedge-ai/mt5-base-rus-32768` es una versión podada (trimmed) de `google/mt5-base`, optimizada para el idioma ruso mediante la reducción del vocabulario de 250.112 a 32.768 tokens. El modelo resultante tiene 248.560.896 parámetros frente a los 582.401.280 del original, lo que supone una reducción del 57,32% en tamaño y del 86,90% en vocabulario. Lo publica el usuario `alphaedge-ai` y se distribuye bajo licencia Apache 2.0.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original son relevantes para el ruso. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, lo que mantiene la compatibilidad con el esquema de preentrenamiento span-corruption de mT5.

Es relevante porque permite desplegar un modelo multilingüe de la familia mT5 con una huella de memoria mucho menor (el repositorio ocupa 2,0 GB) cuando la aplicación solo necesita ruso, a costa de perder cobertura en el resto de idiomas del vocabulario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ruso (ru); el resto de idiomas del vocabulario original quedan degradados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder preentrenado con el objetivo de span-corruption (denominado mT5, descrito en el paper arXiv:2010.11934). No se ha realizado un reentrenamiento desde cero: la operación aplicada es una poda del vocabulario y de las matrices de embeddings y de la capa de salida asociadas, lo que explica la reducción de parámetros de 582,4 M a 248,6 M.

El proceso de selección de tokens utilizó 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en ruso y conservar los 32.768 más relevantes, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se documenta en la información disponible ningún ajuste fino posterior, RLHF, DPO ni datos adicionales de entrenamiento tras la poda.

## Capacidades

- Generación de texto en ruso en formato text-to-text (encoder-decoder), incluyendo tareas de resumen, traducción y reescritura.
- Rellenado de máscaras (fill-mask) y reconstrucción de spans corruptos mediante los tokens centinela `<extra_id_N>`.
- Comprensión de texto en ruso: clasificación, extracción de respuestas y puntuación de similitud semántica.
- Capacidad multilingüe residual muy limitada: el vocabulario podado elimina tokens poco frecuentes en ruso, por lo que el rendimiento en otros idiomas no está garantizado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Rellenado de huecos y corrección de texto en ruso: el pipeline `fill-mask` permite sustituir tokens enmascarados en frases rusas, útil para autocompletado o limpieza de datos.
- Resumen de documentos en ruso: al ser un modelo text-to-text, puede recibir un texto ruso y devolver un resumen; la reducción de vocabulario no afecta a la tarea si el dominio es ruso.
- Traducción ruso-inglés (o viceversa) en entornos con recursos limitados: el modelo conserva la arquitectura encoder-decoder de mT5, aunque la calidad fuera del ruso no está garantizada.
- Preprocesamiento y normalización de corpus rusos: generación de variantes, paráfrasis o reescritura de frases para aumento de datos.
- Clasificación y etiquetado de textos rusos: usando la salida del encoder o el pipeline de fill-mask para tareas de zero-shot.
- Despliegue en entornos con VRAM reducida: con 248,6 M de parámetros y 2,0 GB de repositorio, cabe en GPUs de consumo y en CPU para inferencia por lotes.
- Prototipado de sistemas de búsqueda semántica en ruso: extracción de representaciones del encoder para indexar documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,6 M de parámetros × 4 bytes) más overhead de activaciones; en fp16/bf16 alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: `transformers` (biblioteca indicada en la model card), y por compatibilidad con safetensors, también herramientas que soporten modelos Hugging Face como vLLM o TGI (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-rus-32768 | 248,6 M | no disponible | Ruso | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | no disponible | Multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M aprox. | no disponible | Multilingüe | Apache 2.0 | Hugging Face |
| google/mt5-base (podado a otros idiomas) | variable | no disponible | según poda | Apache 2.0 | Hugging Face (blog de trimming) |

La ventaja principal frente a `google/mt5-base` es el menor tamaño (57,32% menos parámetros) y la menor huella de memoria, a cambio de perder cobertura multilingüe. Frente a `mt5-small`, el modelo podado tiene menos parámetros (248,6 M frente a ~300 M) pero mantiene la profundidad de `mt5-base`.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens poco frecuentes en ruso; el rendimiento en otros idiomas del mT5 original se degrada y no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos de la familia mT5; no se han publicado evaluaciones de fidelidad.
- No se documenta la longitud de contexto soportada; mT5-base original usa posiciones relativas, pero el autor no especifica el máximo efectivo tras la poda.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/mt5-base` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (13) y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad en producción.
- No se documentan cuantizaciones oficiales ni versiones GGUF; para despliegue en llama.cpp habría que convertir los pesos.
- El pipeline declarado es `fill-mask`, aunque la arquitectura es encoder-decoder text-to-text; conviene verificar la integración con `transformers` según la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-rus-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

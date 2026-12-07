# fastforks/tipsv2-b14-fp16

## Resumen

tipsv2-b14-fp16 es una conversión a float16 del modelo google/tipsv2-b14, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint original de Google DeepMind (bajo el repositorio tips) con los pesos convertidos de float32 a float16 mediante un script determinista. El objetivo es reducir el espacio en disco y el uso de memoria durante la inferencia, manteniendo la fidelidad numérica verificada contra el modelo original.

El modelo base, tipsv2-b14, pertenece a la familia TIPS (Text-Image Pre-training with Self-supervision, según el repositorio google-deepmind/tips) y se distribuye bajo licencia Apache-2.0. El sufijo "b14" sugiere una variante de tamaño base con parche de 14, aunque la información disponible no detalla la arquitectura interna ni el número de parámetros. El repo ocupa 0,4 GB, lo que sitúa al modelo en la categoría de modelos pequeños orientados a extracción de características (el tag "features" así lo indica).

La relevancia de esta ficha es doble: por un lado, documenta una conversión de precisión con verificación rigurosa (comparación byte a byte de tensores y test golden); por otro, advierte de que se trata de un artefacto de pesos, no de un modelo con model card propia de capacidades. Cualquier evaluador debe consultar el modelo base para entender qué tareas resuelve.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/tipsv2-b14; familia TIPS de Google DeepMind) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (conversión desde float32); 99 de 323 tensores en coma flotante convertidos a fp16, el resto permanece en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`tipsv2-b14-fp16.safetensors`, 443,2 MB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. El repositorio google-deepmind/tips sugiere una familia de modelos de preentrenamiento texto-imagen con autosupervisión, y el tag "features" indica que el checkpoint está pensado para extracción de representaciones más que para generación autoregresiva. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica documentada en esta ficha es la propia conversión de precisión. El script `convert_fp16.py` de fastforks convierte de forma determinista cada valor float32 a su redondeo float16, pero conserva en float32 224 de los 323 tensores de coma flotante: estadísticas de normalización, embeddings de posición y de tokens, tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma notable (valores con |x| > 65504 o error relativo > 1e-3). Los nombres de claves, las formas y los tensores enteros se mantienen intactos. La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comparando la salida del archivo convertido contra la del original: la salida es idéntica en modo portable y en modo kernels, y el test golden pasa con errores medios y máximos dentro de los límites establecidos.

## Capacidades

- Extracción de características: el tag "features" y la estructura del checkpoint apuntan a un uso como extractor de representaciones, no como modelo generativo.
- Procesamiento texto-imagen: la familia TIPS se asocia a preentrenamiento texto-imagen con autosupervisión, según el repositorio de Google DeepMind.
- Inferencia en float16 sobre CUDA: el archivo está diseñado para cargarse directamente en fp16 cuando el runner de fastforks lo detecta.
- Compatibilidad con `load_state_dict`: sin fastforks, el archivo es un safetensors estándar que castea los tensores fp16 al dtype del modelo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de embeddings para búsqueda semántica: al ser un modelo de características de tamaño reducido (0,4 GB), puede cargarse en memoria de GPU consumer y generar representaciones para índices vectoriales sin agotar VRAM.
- Prototipado rápido de pipelines texto-imagen: la conversión fp16 reduce el peso a la mitad (de 783,8 MB a 443,2 MB), lo que acelera la iteración en entornos de desarrollo con recursos limitados.
- Despliegue en GPUs de gama media: el checkpoint cabe holgadamente en tarjetas con 8 GB o menos, permitiendo ejecutar inferencia en fp16 en estaciones de trabajo sin aceleradores de datacenter.
- Validación de pipelines de conversión de precisión: el repositorio incluye scripts y tests golden que sirven como referencia para equipos que necesiten convertir otros checkpoints a fp16 con garantías numéricas.
- Reproducibilidad de experimentos: al ser una conversión determinista con SHA-256 documentado, permite verificar que los pesos cargados coinciden exactamente con los esperados en entornos de CI.
- Integración en fastforks: el archivo se carga automáticamente cuando el runner opera en float16 sobre CUDA, lo que simplifica el despliegue sin cambios de código en el pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única verificación numérica documentada es la fidelidad de la conversión:

| Modo | Error medio / máximo (last_hidden_state) | Límite | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,005004 / 0,0184 | 0,019 / 0,069 | idéntica | PASS |
| kernels | 0,01252 / 0,046 | 0,019 / 0,069 | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en fp16 (443,2 MB de archivo); el consumo real depende de los buffers y del lote.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16; la verificación se hizo en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: el runner de fastforks (modo portable o kernels); como safetensors estándar, puede cargarse con `load_state_dict` en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma familia o categoría en los datos proporcionados. La comparación natural sería contra el propio modelo base google/tipsv2-b14 en float32:

| Modelo | Precisión | Tamaño | Licencia | Salida verificada |
|---|---|---|---|---|
| fastforks/tipsv2-b14-fp16 | float16 (parcial) | 443,2 MB | Apache-2.0 | idéntica al original |
| google/tipsv2-b14 | float32 | 783,8 MB | Apache-2.0 | referencia |

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es una conversión de pesos; cualquier limitación del modelo base se hereda sin cambios.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento en idiomas concretos; no hay datos para evaluarlos.
- La conversión deja 224 tensores en float32 por diseño; asumir que todo el modelo es fp16 puede provocar estimaciones erróneas de memoria.
- El archivo está pensado para cargarse con fastforks en CUDA; fuera de ese runner, la carga mediante `load_state_dict` castea los tensores fp16 al dtype del modelo, lo que puede alterar el rendimiento numérico.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; el repositorio incluye el texto de licencia upstream y un NOTICE que describe el cambio.
- El proyecto fastforks no está afiliado a los autores del modelo base.
- No se documentan requisitos de contexto, idioma ni formato de entrada, por lo que no debe asumirse compatibilidad con pipelines de chat o generación sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/tipsv2-b14-fp16
- Modelo base: https://huggingface.co/google/tipsv2-b14
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` en el repositorio de fastforks (commit `cb2a142b8`)
- Repositorio de Google DeepMind TIPS: https://github.com/google-deepmind/tips
- Licencia upstream: https://github.com/google-deepmind/tips/blob/HEAD/LICENSE

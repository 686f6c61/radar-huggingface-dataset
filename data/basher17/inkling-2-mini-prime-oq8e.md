# Basher17/Inkling-2-Mini-Prime-oQ8e

## Resumen

Inkling-2-Mini-Prime-oQ8e es una cuantización mixta del modelo multimodal nokeepai/Inkling-2-Mini-Prime, publicada por el usuario Basher17. La conversión se ha realizado con la herramienta oQ (oMLX v0.8.6rc1), que asigna precisiones distintas por tensor según su sensibilidad, logrando un promedio efectivo de 5,619 bits por peso sobre un checkpoint de 26.707 miles de millones de parámetros lógicos (26.388B corresponden al modelo de lenguaje y 0.318B a la torre de visión).

El resultado ocupa 18,8 GB en disco (17,470 GiB) y se distribuye en cuatro formatos de almacenamiento: NVFP4 con grupo 16 para el 76,3% de los pesos, MXFP8 con grupo 32 para el 15,3%, affine 8-bit con grupo 64 para el 5,9% y una pequeña fracción en BF16 (2,4%) y FP32 (0,13%). Esta mezcla busca preservar la calidad en las capas críticas mientras reduce el peso de las capas tolerantes a cuantización.

El modelo está empaquetado en formato MLX y safetensors, orientado a ejecución en hardware Apple Silicon. No se dispone de información sobre la licencia, los idiomas soportados ni la arquitectura interna del modelo base en la información proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con torre de visión) |
| Parametros totales | 26.707B lógicos (26.388B lenguaje + 0.318B visión) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta: NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupo 64, BF16 y FP32; promedio 5,619 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 18,8 GB (17,470 GiB) |
| Modelo base | nokeepai/Inkling-2-Mini-Prime |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base nokeepai/Inkling-2-Mini-Prime en la documentación proporcionada. La presencia de una torre de visión de 0,318B parámetros confirma que se trata de un modelo multimodal, pero se desconoce si el backbone es un transformer denso, un MoE o una arquitectura híbrida, así como el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

La innovación técnica documentada corresponde al proceso de cuantización. oQ aplica precisión mixta por tensor: el 76,3% de los pesos se almacena en NVFP4 (4,50 bits efectivos por peso con grupo 16), el 15,3% en MXFP8 (8,25 bits con grupo 32), el 5,9% en affine 8-bit (8,50 bits con grupo 64) y el 2,4% restante se mantiene en BF16 (16 bits) junto con un 0,13% en FP32 (32 bits). Esta asignación selectiva permite reducir el checkpoint a 17,470 GiB manteniendo en alta precisión las capas que más lo requieren.

## Capacidades

- Generación de texto y razonamiento: el modelo base es de tipo lingüístico de gran escala (26.388B parámetros), por lo que se espera capacidad de generación y razonamiento, aunque no hay documentación específica en la información disponible.
- Procesamiento de visión: incluye una torre visual de 0.318B parámetros, lo que indica soporte de entrada de imágenes.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: al estar empaquetado en formato MLX con cuantización mixta de 5,619 bits/peso, el checkpoint de 18,8 GB puede ejecutarse en equipos Mac con memoria unificada suficiente (por ejemplo, 32 GB o más), lo que permite desplegar un modelo de 26.707B parámetros lógicos en hardware de escritorio.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en flujos documentales.
- Prototipado de asistentes multimodales: sirve para validar pipelines de visión-lenguaje antes de migrar a despliegues en servidor, gracias a su tamaño manejable en disco.
- Investigación sobre cuantización: el checkpoint es un caso de estudio de precisión mixta (NVFP4, MXFP8, affine 8-bit) para medir el impacto de cada formato en la calidad de un modelo grande.
- Evaluación comparativa de formatos: permite contrastar el rendimiento del modelo base en BF16 frente a esta versión de 5,619 bits/peso en tareas de razonamiento y visión.
- Desarrollo de aplicaciones offline: al no requerir conexión ni servidores remotos, encaja en escenarios con requisitos de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 17,470 GiB; para inferencia se recomienda al menos 24 GB de memoria unificada y, de forma holgada, 32 GB o más para acomodar el contexto y los buffers de activación.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra) al estar en formato MLX. No se documenta soporte para GPU NVIDIA o AMD en esta publicación.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada; en GPU dedicadas de consumo (por ejemplo, RTX 4090 con 24 GB) no se garantiza por el formato MLX.
- Opciones de despliegue: MLX (librería declarada) y ecosistema oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-oQ8e | 26.707B lógicos | no disponible | mixta, 5,619 bits/peso | no disponible | safetensors (MLX) |
| nokeepai/Inkling-2-Mini-Prime (base) | 26.707B lógicos | no disponible | sin cuantizar (presumiblemente BF16) | no disponible | no disponible |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización mixta a 5,619 bits/peso puede introducir degradación de calidad respecto al modelo base en BF16, especialmente en tareas sensibles a precisión numérica; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial; es imprescindible consultar la licencia del modelo base nokeepai/Inkling-2-Mini-Prime antes de cualquier despliegue en producción.
- El formato MLX limita la ejecución a hardware Apple Silicon; no es portable a GPUs NVIDIA sin conversión adicional.
- Se desconoce la longitud de contexto, los idiomas soportados y el comportamiento frente a tool calling o agentes, lo que impide garantizar su idoneidad en pipelines de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de su uso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado benchmarks que comparen esta cuantización con el modelo base ni con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Basher17/Inkling-2-Mini-Prime-oQ8e
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Herramienta oQ (oMLX): https://github.com/jundot/omlx

# Jundot/gemma-4-12B-it-oQ3e-mtp

## Resumen

gemma-4-12B-it-oQ3e-mtp es una cuantización mixta en formato MLX del modelo google/gemma-4-12B-it, desarrollada por el usuario Jundot mediante la herramienta oQ (oMLX v0.8.0). Se trata de un checkpoint de 12.383 millones de parámetros lógicos almacenados en 6,129 GiB, con un promedio efectivo de 4,252 bits por peso para el conjunto completo y 3,837 bits por peso en el backbone de lenguaje. El objetivo es hacer viable la inferencia local en hardware Apple Silicon de un modelo multimodal de gama alta.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind y es de tipo Unified: no dispone de encoders separados, sino que los parches de imagen y las formas de onda de audio se proyectan directamente al espacio de embeddings mediante capas lineales ligeras, y todas las modalidades se procesan en un único transformer decoder-only con una ventana de contexto de 256K tokens. Esta cuantización conserva esa arquitectura, incluyendo las proyecciones de visión y audio, y añade una cabeza de predicción multi-token (MTP) fusionada desde google/gemma-4-12B-it-assistant.

La relevancia de esta ficha radica en que permite ejecutar un modelo any-to-any de casi 12B parámetros en equipos con memoria unificada moderada, manteniendo licencia Apache-2.0 y capacidades multimodales completas. La cuantización se actualizó el 19 de noviembre de 2026 con un redondeo oQe refinado que reduce el error de cuantización sin alterar tamaño ni velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only unificado (gemma4_unified), sin encoders separados; proyecciones lineales para visión y audio; cabeza MTP |
| Parametros totales | 12.382.587.188 (12,383B lógicos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Mixta oQ3e: afín 3-bit grupo 64 (76,479%), afín 4-bit grupo 64 (12,305%), afín 5-bit grupo 64 (5,954%), afín 6-bit grupo 64 (1,556%), BF16 (3,705%); promedio 4,252 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a la licencia Gemma 4) |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |
| Tamano del repositorio | 6,6 GB (6,581 GB / 6,129 GiB de pesos) |
| Pipeline | any-to-any (texto, imagen, audio) |
| Descargas | 96 |
| Fecha de creacion | 2026-10-11 |
| Ultima actualizacion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only unificado de 11,95B parámetros (11,943B en el backbone de lenguaje) que procesa texto, imagen y audio en un único espacio de embeddings. Las imágenes se convierten en parches y el audio en formas de onda que se proyectan mediante capas lineales ligeras (0,015B y 0,002B de parámetros respectivamente) directamente al espacio del decoder. No hay torres de visión ni de audio independientes. La ventana de contexto alcanza los 256K tokens.

Esta versión concreta no ha sido reentrenada: es una cuantización del checkpoint original de Google DeepMind. El proceso oQ3e asigna bits según la sensibilidad medida de cada capa, redondea cada grupo con una matriz de importancia (128 muestras × 512 tokens) y reajusta escala y sesgo mediante mínimos cuadrados ponderados. Se añade una cabeza MTP de 0,423B parámetros (0,788 GiB en almacenamiento) fusionada desde el modelo assistant, que habilita decodificación especulativa multi-token. La distribución de almacenamiento es: backbone de lenguaje 5,335 GiB, proyección de visión 0,006 GiB, proyección de audio 0,001 GiB y cabeza MTP 0,788 GiB. No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en un decoder unificado con contexto de 256K tokens.
- Procesamiento de imagen: los parches visuales se proyectan al espacio de embeddings del decoder.
- Procesamiento de audio: las formas de onda se proyectan directamente al mismo espacio.
- Pipeline any-to-any: entrada y salida en múltiples modalidades dentro de un solo modelo.
- Decodificación especulativa mediante la cabeza MTP fusionada, que predice varios tokens por paso.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac con Apple Silicon: el checkpoint MLX de 6,1 GiB permite ejecutar texto, imagen y audio en un portátil con memoria unificada de 16 GB o superior, sin depender de la nube.
- Análisis de documentos con imágenes y audio: gracias al contexto de 256K tokens y a las proyecciones de visión y audio, se pueden procesar transcripciones largas junto con capturas o diagramas en una sola pasada.
- Prototipado de aplicaciones any-to-any: el pipeline any-to-any y el formato MLX facilitan experimentar con entrada y salida multimodal en entornos de desarrollo sobre macOS.
- Generación aumentada con recuperación sobre corpus extensos: la ventana de 256K tokens permite inyectar muchos fragmentos de contexto sin truncamiento agresivo.
- Inferencia con decodificación especulativa: la cabeza MTP fusionada acelera la generación en escenarios de baja latencia, útil para asistentes interactivos.
- Investigación en cuantización: el desglose por capas (3/4/5/6 bits y BF16) sirve como referencia para estudiar el impacto de la precisión mixta en modelos multimodales.
- Evaluación de modelos Gemma 4 sin GPU dedicada: al ser MLX, se puede comparar el comportamiento del modelo base en hardware de consumo antes de desplegarlo en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,129 GiB solo para los pesos; se recomienda al menos 8-10 GB libres para overhead de inferencia y caché KV con contexto largo.
- Hardware objetivo: Apple Silicon (MLX); el formato safetensors MLX no está pensado para CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está orientado a chips Apple M-series con memoria unificada. Para CUDA habría que recurrir a otras cuantizaciones del modelo base.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 16 GB o más de memoria unificada; en GPUs NVIDIA de consumo requeriría conversión a otro formato, no disponible en este repositorio.
- Opciones de despliegue: librería MLX y herramientas compatibles con MLX; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para mejorar la velocidad mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jundot/gemma-4-12B-it-oQ3e-mtp | 12,383B (4,252 bits/peso) | 256K | MLX safetensors | Apache-2.0 | Cuantización mixta con MTP, any-to-any |
| google/gemma-4-12B-it | 11,95B | 256K | Safetensors (BF16) | Apache-2.0 (Gemma 4) | Modelo base sin cuantizar, any-to-any |
| google/gemma-4-12B-it-assistant | No disponible | No disponible | No disponible | Apache-2.0 (Gemma 4) | Modelo assistant del que se extrae la cabeza MTP |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 3-6 bits: la precisión mixta introduce error respecto al modelo BF16 original, especialmente en las capas asignadas a 3 bits (76,479% de los pesos).
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a CUDA ni a servidores x86 con GPU NVIDIA.
- El repositorio declara licencia Apache-2.0, pero remite a la licencia Gemma 4 de Google; conviene revisar sus términos para uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El número de descargas es bajo (96) y no hay likes, por lo que la validación comunitaria es escasa.
- La cabeza MTP se fusiona desde un modelo assistant distinto; su comportamiento en producción no está validado en la documentación.
- No se publican benchmarks que permitan cuantificar la pérdida de calidad frente al modelo base.
- El contexto de 256K tokens exige gestión cuidadosa de la caché KV, que puede superar la memoria disponible en equipos pequeños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/gemma-4-12B-it-oQ3e-mtp
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo assistant (origen de la cabeza MTP): https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request oQe mejorado: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

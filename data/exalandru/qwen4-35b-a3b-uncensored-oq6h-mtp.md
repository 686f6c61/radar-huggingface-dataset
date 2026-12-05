# exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits en formato oQ (oMLX) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version "abliterated" de Qwen4-35B-A3B de Alibaba Qwen. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, con ventana de contexto de hasta 1 millon de tokens y capacidad de vision. La edicion uncensored elimina la direccion de rechazo mediante ablacion direccional de rango 2 en las capas 8 a 33.

Este checkpoint concreto lo publica el usuario exalandru y esta pensado para ejecutarse en Apple Silicon mediante la libreria oMLX (a partir de la version 0.8.5), con pesos cuantizados en 6 bits mixtos calibrados con imatrix. Conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa. Su relevancia practica es doble: permite desplegar un MoE de 35B con vision en hardware de consumo Apple con un tamano en disco de 48,7 GB, y ofrece una variante sin rechazos para investigacion sobre alineacion y seguridad.

El modelo hereda la licencia Apache 2.0 del Qwen4 original. Al ser una cuantizacion, su interes esta en la eficiencia de despliegue mas que en capacidades nuevas; las tasas de rechazo no se volvieron a medir tras cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision, cabeza MTP |
| Parametros totales | 31.389.186.707 (segun safetensors); la model card desglosa 56,82B incluyendo tabla n-gram |
| Parametros activos | Aproximadamente 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ6h (6 bits mixtos, calibracion imatrix); existe version oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, oQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa y un experto compartido, combinando capas de atencion DeltaNet (atencion lineal) con atencion estandar, lo que permite manejar contextos de hasta 1 millon de tokens. Incorpora una torre de vision para entrada de imagen y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo original.

La edicion uncensored aplica ablacion direccional sobre los escritores residuales de las capas 8 a 33 con la formula W' = W − 1,5 B Bᵀ W, eliminando una direccion de rechazo de rango 2; el resto de tensores es identico al release de Qwen. Esta cuantizacion concreta aplica oQ6h con calibracion imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens). Los expertos enrutados se almacenan a 6 bits (grupo 128), con 3,76B de pesos sensibles a 8 bits; atencion, DeltaNet, experto compartido y mixers a 8 bits; la tabla n-gram a 6 bits (grupo 32); la torre de vision en BF16. El promedio es de 6,85 bits por peso.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (desactivable con `reasoning_effort: off`).
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas, con calibracion especifica en dataset multilingue de codigo.
- Ventana de contexto de hasta 1 millon de tokens para documentos largos y conversaciones extensas.
- Decodificacion especulativa mediante cabeza MTP incluida.
- Modelo abliterated: respuestas sin rechazos en la mayoria de prompts daninos (2/100 con thinking off, 1/100 con thinking on segun la model card upstream).
- Soporte multilingue: no disponible en detalle.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin capas de rechazo para analizar sesgos y riesgos, comparando con el modelo original.
- Despliegue local en Apple Silicon: con 48,7 GB en disco y cuantizacion de 6 bits, se puede ejecutar en Mac con memoria unificada suficiente mediante oMLX, sin GPU dedicada.
- Procesamiento de documentos largos con vision: la ventana de 1M tokens y la torre de vision permiten analizar informes extensos con figuras y tablas en una sola pasada.
- Asistencia de codigo en local: la calibracion imatrix sobre codigo multilingue y el modo thinking lo hacen adecuado para autocompletado y explicacion de codigo en entornos sin conexion.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion o guiones donde el modelo original rechazaria tematicas sensibles.
- Prototipado rapido con decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de la decodificacion especulativa en latencia sobre pesos editados.
- Analisis de imagenes en pipelines de investigacion: clasificacion y descripcion de imagenes combinada con razonamiento textual largo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo upstream en BF16, no a esta cuantizacion:

| Metrica | Qwen4 35B A3B | Uncensored (BF16) |
|---|---|---|
| Rechazos en 100 prompts daninos (thinking off / on) | 97 / 99 | 2 / 1 |
| MMLU, 300 preguntas, thinking off | 70,0% | 71,3% |

No se han publicado resultados de benchmarks de esta cuantizacion oQ6h en la informacion disponible. La model card advierte que las tasas de rechazo no se volvieron a medir tras cuantizar.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 45,3 GiB en disco y en memoria al cargar; se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: no aplica de forma nativa; el formato oQ requiere oMLX sobre Apple Silicon. Para el modelo original en BF16 se necesitarian GPUs con 70 GB o mas (A100 80GB, H100).
- Cabe en GPU de consumo: no en el formato original; esta cuantizacion esta pensada para Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior, con Trust Remote Code habilitado. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la aceptacion de la decodificacion especulativa MTP sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 35B MoE, ~3B activos | 1M | Apache 2.0 | oQ6h, oMLX (Apple Silicon) |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B MoE, ~3B activos | 1M | Apache 2.0 | oQ8h, oMLX (mayor precision, mayor tamano) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE, ~3B activos | 1M | Apache 2.0 | BF16, safetensors |
| Qwen/Qwen4-35B-A3B | 35B MoE, ~3B activos | 1M | Apache 2.0 | BF16, safetensors |

La comparativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada salvo el MMLU del upstream.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o sensible sin filtros; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- La ablacion puede degradar capacidades no medidas; la model card upstream advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion, y no se han re-medido las tasas de rechazo en este checkpoint de 6 bits.
- Requiere oMLX 0.8.5 o superior y Trust Remote Code habilitado; no funciona en otros runners.
- Dependencia de hardware Apple Silicon; no hay soporte para CUDA ni para despliegue en servidores x86 convencionales en este formato.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; el comportamiento multilingue puede variar respecto al modelo original.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio oQ: https://github.com/jundot/omlx

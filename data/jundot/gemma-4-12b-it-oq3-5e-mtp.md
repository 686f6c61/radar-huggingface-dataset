# Jundot/gemma-4-12B-it-oQ3.5e-mtp

## Resumen

gemma-4-12B-it-oQ3.5e-mtp es una cuantizacion de precision mixta en formato MLX del modelo google/gemma-4-12B-it, desarrollado por Google DeepMind y publicado en Hugging Face por el usuario Jundot. El checkpoint original pertenece a la familia Gemma 4 y es un modelo "unified" de 11,95 mil millones de parametros que procesa imagen, audio y texto sin encoders separados: los parches de imagen y las formas de onda de audio se proyectan directamente al espacio de embeddings mediante capas lineales ligeras, y todas las modalidades pasan por un unico transformer decoder-only con una ventana de contexto de 256K tokens.

Esta version concreta aplica la herramienta oQ (oMLX v0.8.0) para asignar bits por sensibilidad medida de cada capa, con redondeo mediante matriz de importancia (128 muestras x 512 tokens) y un reajuste ponderado por minimos cuadrados de escala y sesgo. El resultado es un checkpoint de 6,9 GB con un promedio efectivo de 4,037 bits por peso en el backbone de lenguaje y 4,445 bits por peso en el conjunto completo, lo que reduce drasticamente los requisitos de memoria frente al modelo en BF16 y lo hace viable en equipos Apple Silicon.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion de 3 bits dominante (67% de los pesos logicos), un cabezal de prediccion multi-token (MTP) fusionado desde google/gemma-4-12B-it-assistant para acelerar la decodificacion especulativa, y soporte multimodal any-to-any. La actualizacion del 19 de noviembre de 2026 re-cuantizo el modelo con el redondeo oQe refinado, que reduce el error de cuantizacion manteniendo tamano y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only unificado (gemma4_unified), sin encoders separados para vision y audio |
| Parametros totales | 12.382.587.188 (12,38B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Precision mixta oQ3.5e: affine 3-bit grupo 64 (67,08%), 4-bit (12,32%), 5-bit (14,86%), 6-bit (2,03%) y BF16 (3,71%); 4,037 bits/peso en el backbone y 4,445 bits/peso en el total |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a la Gemma 4 license de Google) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only unificado de la familia Gemma 4. A diferencia de las arquitecturas multimodales clasicas que emparejan un LLM con encoders de vision y audio independientes, gemma-4-12B-it proyecta los parches de imagen y las formas de onda de audio directamente al espacio de embeddings mediante capas lineales ligeras, y todas las modalidades se procesan en un unico decoder con 256K tokens de contexto. Esta version cuantizada conserva la estructura completa: 11,943B de pesos en el backbone de lenguaje, 0,015B en la proyeccion de vision, 0,002B en la proyeccion de audio y 0,423B en el cabezal MTP.

El checkpoint incluye un cabezal de prediccion multi-token (MTP) fusionado desde google/gemma-4-12B-it-assistant, que permite decodificacion especulativa y acelera la generacion al predecir varios tokens por paso. La cuantizacion oQ3.5e asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia construida a partir de 128 muestras de 512 tokens, seguida de un reajuste ponderado por minimos cuadrados de escala y sesgo. La version actual (2026-11-19) aplica el redondeo oQe refinado de oMLX 0.8.0, que reduce el error de cuantizacion sin aumentar el tamano ni penalizar la velocidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un unico decoder con contexto de 256K tokens.
- Procesamiento de imagen: los parches visuales se proyectan al espacio de embeddings mediante capas lineales ligeras.
- Procesamiento de audio: las formas de onda se proyectan de forma analoga, sin encoder dedicado.
- Pipeline any-to-any: entrada y salida en multiples modalidades dentro del mismo modelo.
- Decodificacion especulativa mediante el cabezal MTP fusionado, que predice varios tokens por paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 6,9 GB en formato MLX permite ejecutar un modelo multimodal de 12B en equipos con memoria unificada de 16 GB o superior, usando la libreria mlx y el runtime oMLX. Es el escenario principal de esta cuantizacion.
- Asistentes multimodales de escritorio: al aceptar imagen, audio y texto en un unico decoder, el modelo puede gestionar conversaciones donde el usuario alterna capturas de pantalla, notas de voz y texto sin cambiar de pipeline.
- Analisis de documentos con imagenes: la proyeccion directa de parches visuales permite procesar capturas, diagramas o formularios junto con instrucciones textuales en una sola pasada, aprovechando los 256K tokens de contexto para documentos extensos.
- Transcripcion y comprension de audio: la proyeccion de formas de onda permite tareas de resumen o extraccion de informacion a partir de clips de audio, integradas en la misma sesion que el texto.
- Prototipado de investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de precision mixta oQ3.5e con distribucion de bits documentada, util para comparar tecnicas de cuantizacion sobre un modelo base conocido.
- Evaluacion de decodificacion especulativa: el cabezal MTP fusionado permite medir ganancias de throughput en entornos MLX frente al modelo base sin MTP, con el mismo peso de backbone.
- Despliegue en entornos con memoria limitada: con 4,445 bits/peso efectivos, el modelo cabe en GPUs de consumo con suficiente VRAM o en memoria unificada de Apple, habilitando demos y pruebas de concepto sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,9 GB solo para los pesos; el runtime MLX necesita memoria adicional para el estado de atencion y los buffers de contexto, por lo que conviene reservar entre 8 y 12 GB en funcion de la longitud de contexto.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y superiores con memoria unificada). No es un checkpoint compatible directamente con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o mas; en GPUs NVIDIA consumer requeriria conversion previa a otro formato (por ejemplo GGUF), no incluida en este repositorio.
- Opciones de despliegue: libreria mlx y runtime oMLX (v0.8.0 o superior para el redondeo oQe refinado). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en este checkpoint.
- Latencia y throughput estimados: no disponibles. El cabezal MTP esta disenado para acelerar la decodificacion especulativa, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Jundot/gemma-4-12B-it-oQ3.5e-mtp | 12,38B (4,445 bits/peso) | 256K | Texto, imagen, audio | Apache-2.0 (Gemma 4 license) | safetensors MLX | Hugging Face, 127 descargas |
| google/gemma-4-12B-it | 11,95B | 256K | Texto, imagen, audio | Apache-2.0 (Gemma 4 license) | safetensors BF16 | Hugging Face, modelo base |
| google/gemma-4-12B-it-assistant | no disponible | no disponible | no disponible | no disponible | safetensors | Hugging Face, origen del cabezal MTP |

La comparativa se limita a las variantes de la misma familia porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos multimodales de tamano similar. La diferencia clave frente al modelo base es el tamano: 6,9 GB frente al peso en BF16, con una perdida de precision acotada por la asignacion de bits por sensibilidad de capa.

## Limitaciones y advertencias

- La cuantizacion de 3 bits dominante (67% de los pesos logicos) introduce error numerico adicional respecto al modelo en BF16; la model card no publica evaluaciones de degradacion en tareas concretas.
- El checkpoint esta en formato MLX y depende de la libreria mlx y del runtime oMLX; no es portable directamente a ecosistemas CUDA, vLLM o llama.cpp sin conversion.
- La licencia declarada es Apache-2.0, pero remite a la Gemma 4 license de Google; conviene revisar los terminos de uso comercial de esa licencia antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Los idiomas soportados no estan documentados en esta ficha; no se puede garantizar un rendimiento uniforme fuera del ingles y otros idiomas mayoritarios del modelo base.
- El cabezal MTP fusionado anade 0,423B de parametros (0,788 GiB) que solo son utiles si el runtime implementa decodificacion especulativa; en caso contrario, ocupan memoria sin aportar velocidad.
- La version actual re-cuantizo el modelo el 2026-11-19; copias anteriores tienen mayor error de cuantizacion y deberian reemplazarse.
- No hay resultados de benchmarks publicados, por lo que las afirmaciones de calidad relativas al modelo base no estan verificadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/gemma-4-12B-it-oQ3.5e-mtp
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo asistente (origen del cabezal MTP): https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

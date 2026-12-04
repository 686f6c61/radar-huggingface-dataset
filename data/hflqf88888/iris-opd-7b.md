# hflqf88888/IRIS-OPD-7B

## Resumen

IRIS-OPD-7B es un modelo multimodal de tipo any-to-any derivado de BAGEL-7B-MoT de ByteDance-Seed, publicado por el usuario hflqf88888. Se trata de un ajuste fino (post-entrenamiento conjunto) sobre el modelo base mediante destilación on-policy (on-policy distillation), una tecnica que entrena al modelo estudiante sobre sus propias trayectorias de generacion para alinear su comportamiento con el de un profesor de mayor capacidad. El modelo cubre tres tareas: comprension multimodal (image-text-to-text), generacion de imagenes (text-to-image) y edicion de imagenes (image-to-image).

La relevancia de IRIS-OPD-7B radica en que unifica en un unico modelo de 7B las tres capacidades multimodales mencionadas, y ademas permite invocar cada tarea con o sin modo de razonamiento (thinking). Esto lo situa en la categoria de modelos any-to-any compactos, donde la eficiencia de parametros y la versatilidad de tareas son los criterios principales. El repositorio incluye los pesos finales en BF16 con EMA, el VAE congelado y los ficheros de tokenizer y configuracion necesarios para ejecutar el codigo de inferencia asociado.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y hereda la arquitectura y el tokenizer de BAGEL-7B-MoT. El repositorio ocupa 29,5 GB, coherente con pesos en BF16 de un modelo de 7B mas el VAE y artefactos auxiliares. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de BAGEL-7B-MoT; MoE segun el nombre del modelo base) |
| Parametros totales | 7B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (safetensors presumiblemente; no confirmado explicitamente) |

## Arquitectura y entrenamiento

IRIS-OPD-7B se construye sobre BAGEL-7B-MoT, un modelo multimodal de ByteDance-Seed. El nombre "MoT" del modelo base sugiere una arquitectura de tipo Mixture-of-Transformers, aunque la informacion proporcionada no detalla la configuracion interna (numero de expertos, distribucion de parametros activos, mecanismo de atencion). El modelo conserva el tokenizer y el VAE congelado del modelo base, y el repositorio incluye ambos artefactos junto con los ficheros de configuracion.

El entrenamiento consiste en un post-entrenamiento conjunto (jointly post-trained) mediante destilacion on-policy, aplicada simultaneamente a las tres tareas: comprension multimodal, generacion de imagenes y edicion de imagenes. La destilacion on-policy implica generar muestras con el propio modelo estudiante y optimizar contra las distribuciones del profesor, lo que suele mejorar la estabilidad y la calidad respecto a la destilacion offline. Los pesos publicados son los finales con media movil exponencial (EMA) en BF16. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Comprension multimodal image-text-to-text: el modelo acepta imagenes y texto como entrada y genera respuestas textuales.
- Generacion de imagenes text-to-image: produce imagenes a partir de descripciones textuales.
- Edicion de imagenes image-to-image: modifica imagenes de entrada segun instrucciones.
- Modo de razonamiento (thinking) opcional en las tres tareas: cada capacidad puede invocarse con o sin razonamiento explicito.
- Procesamiento any-to-any: combinacion de entradas y salidas multimodales en un mismo modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes para prototipado de producto: el modelo puede crear bocetos visuales a partir de descripciones textuales, lo que permite a equipos de diseno iterar conceptos antes de producir activos definitivos, aprovechando la modalidad text-to-image.
- Edicion de imagenes por instrucciones en lenguaje natural: util para retocar fotografias de catalogo o material de marketing indicando los cambios en texto, sin necesidad de herramientas de edicion manual, gracias a la modalidad image-to-image.
- Descripcion automatica de imagenes para accesibilidad: el modelo puede generar texto alternativo y descripciones detalladas de imagenes en pipelines de publicacion web, usando la modalidad image-text-to-text.
- Asistencia en documentacion tecnica con capturas: a partir de capturas de pantalla o diagramas, el modelo puede redactar explicaciones y pasos de uso, combinando comprension visual y generacion de texto.
- Moderacion y analisis de contenido visual: clasificacion y descripcion de imagenes enviadas por usuarios en plataformas, generando resumenes textuales que alimenten sistemas de revision.
- Creacion de variaciones visuales para campanas: partiendo de una imagen base, el modelo puede producir ediciones controladas por texto para adaptar un mismo creativo a distintos formatos o estilos.
- Modo thinking para tareas complejas: en escenarios que requieren razonamiento sobre la imagen (por ejemplo, interpretar un diagrama y proponer una modificacion), puede activarse el modo de razonamiento para mejorar la calidad de la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 de un modelo de 7B requieren aproximadamente 14 GB solo para los parametros; sumando el VAE, el tokenizer y estados de activacion, se recomienda un minimo de 24 GB de VRAM para inferencia en BF16.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en BF16 con margen; RTX 4090 (24 GB) como opcion consumer de gama alta, con posible necesidad de optimizaciones de memoria.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en BF16 con cuidado de la memoria; en GPUs de 16 GB o menos seria necesario cuantizar o descargar componentes, aunque no se documentan cuantizaciones disponibles.
- Opciones de despliegue: el modelo depende de la libreria bagel-mot y del codigo de IRIS-OPD; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRIS-OPD-7B | 7B | no disponible | Comprension multimodal, text-to-image, image-to-image | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT (modelo base) | 7B | no disponible | Multimodal any-to-any | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Al ser un ajuste fino derivado de BAGEL-7B-MoT, hereda los sesgos y limitaciones del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, tanto en la descripcion de imagenes como en la generacion y edicion visual.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles podria ser inferior y no esta documentado.
- La longitud de contexto no esta publicada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Aunque la licencia es Apache 2.0, el modelo incorpora el tokenizer y el VAE congelado de BAGEL, cuyas condiciones upstream deben verificarse en el fichero NOTICE antes de un uso comercial.
- El modelo depende de la libreria bagel-mot y del codigo especifico de IRIS-OPD; la integracion con frameworks de inferencia estandar no esta confirmada.
- El repositorio tiene 0 descargas y fue creado recientemente, por lo que no existe validacion comunitaria ni casos de produccion documentados.
- No se han publicado benchmarks que permitan estimar la calidad real frente al modelo base u otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hflqf88888/IRIS-OPD-7B
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Codigo de IRIS-OPD: https://github.com/Lqf-HFNJU/IRIS-OPD
- Licencia Apache 2.0: https://huggingface.co/hflqf88888/IRIS-OPD-7B/blob/main/LICENSE
- Fichero NOTICE con fuentes upstream: https://huggingface.co/hflqf88888/IRIS-OPD-7B/blob/main/NOTICE

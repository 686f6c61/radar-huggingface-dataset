# lightx2v/SenseNova-Realita-V1.0

## Resumen

SenseNova-Realita V1.0 es un modelo de generacion de video y audio en tiempo real desarrollado por SenseTime (OpenSenseNova) y publicado en Hugging Face bajo el espacio `lightx2v`. Se trata de un finetune de MiniMax-H3 orientado a la creacion de avatares parlantes: a partir de una unica imagen de referencia y una combinacion de prompt global y prompts de movimiento por segmentos, el modelo genera video y habla de forma sincronizada y en streaming. Su propuesta diferencial es la inferencia por chunks con solo cuatro pasos de denoising por fragmento, lo que permite cambiar instrucciones de movimiento cada 17 fotogramas a 24 fps (aproximadamente 0,71 s entre prompts).

El modelo aborda el problema de la generacion de avatares de larga duracion sin deriva visual ni perdida de identidad, con demos que muestran ejecuciones continuas de hasta 24 horas con un mismo personaje. Soporta tres modos de generacion: Ref2VA (texto a video y audio), RefA2V (audio de conduccion que fija palabras y timing) y RefA2VA (audio de referencia para clonar caracteristicas vocales mientras el texto define las nuevas lineas). Los pesos se distribuyen en safetensors (144 GB el repo completo), con variantes FP8 recomendada y GGUF para despliegues con menos recursos.

La relevancia actual del modelo reside en su enfoque de streaming audiovisual interactivo: no genera un clip cerrado, sino un flujo continuo que responde a instrucciones cambiantes en tiempo casi real, lo que lo situa en la categoria de modelos de avatar conversacional para produccion de video en directo, asistentes virtuales y creacion de contenido long-form.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (finetune de MiniMax-H3) con generacion audiovisual por chunks y 4 pasos de denoising por chunk |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (streaming por chunks; cambio de prompt cada 17 fotogramas a 24 fps) |
| Tipos de cuantizacion | safetensors (original), FP8 (recomendada), GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, FP8, GGUF |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Modalidad | image-text-to-video (con audio generado) |
| Tamano del repo | 144,0 GB |

## Arquitectura y entrenamiento

SenseNova-Realita V1.0 se construye sobre MiniMax-H3, un modelo base de generacion de video, y anade un transformer especifico de Realita (incluido en el checkpoint bajo `transformer_realita/`) que se combina con los componentes compartidos de H3. La generacion es autorregresiva por chunks: cada fragmento de audio y video se construye sobre el flujo acumulado hasta ese momento y sigue el prompt de movimiento activo. El uso de solo cuatro pasos de denoising por chunk es la clave que habilita la inferencia en streaming y la baja latencia entre cambios de instruccion.

El modelo acepta una imagen de referencia, un prompt global que describe personaje y escena, y una secuencia de prompts de movimiento por segmentos. En los modos con audio, una pista de conduccion fija las palabras y el timing (RefA2V) o una grabacion de referencia aporta las caracteristicas vocales mientras el texto define las nuevas lineas (RefA2VA). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion conjunta de video y audio sincronizados a partir de una imagen de referencia.
- Tres modos de generacion: Ref2VA (texto a video y voz), RefA2V (audio de conduccion) y RefA2VA (audio de referencia para clonacion de voz).
- Streaming audiovisual por chunks con cambio de prompt de movimiento cada 17 fotogramas a 24 fps.
- Ejecuciones de larga duracion: demos de hasta 24 horas con un mismo personaje sin perder identidad.
- Seguimiento de instrucciones de movimiento secuenciales (demo de 31 instrucciones en 22,2 segundos).
- Soporte de dos idiomas: ingles y chino.
- Control de la voz mediante descripcion textual del timbre en modo Ref2VA.
- Sincronizacion labial con audio de entrada en modo RefA2V.

## Casos de uso

- Presentadores virtuales de larga duracion: el modelo mantiene la identidad del personaje durante horas, lo que permite generar programas de estudio, canales de noticias sinteticos o retransmisiones continuas a partir de una sola imagen y un guion segmentado.
- Asistentes conversacionales con cara: integrado en un pipeline de ASR y LLM, el modo RefA2V permite animar un avatar en tiempo real a partir del audio del asistente, con sincronizacion labial y cambios de expresion por prompt.
- Creacion de contenido para redes sociales: el modo Ref2VA genera video y voz desde texto, util para producir clips de un personaje concreto de forma rapida y consistente sin grabar a un actor.
- Clonacion de voz para doblaje: el modo RefA2VA permite reutilizar las caracteristicas vocales de una grabacion de referencia mientras el texto define nuevas lineas, util para localizacion de contenido en ingles y chino.
- Prototipado de personajes para videojuegos y experiencias interactivas: la generacion por chunks con prompts de movimiento permite iterar sobre expresiones y acciones de un personaje sin regenerar el clip completo.
- Demos de producto y marketing interactivo: el cambio de instrucciones cada 17 fotogramas permite adaptar el discurso y los gestos del avatar en funcion de eventos o entradas del usuario durante una presentacion en directo.
- Investigacion en generacion audiovisual: al ser un finetune abierto de MiniMax-H3 con licencia Apache-2.0 y pesos en FP8 y GGUF, sirve como base para experimentar con streaming de difusion y control temporal de avatares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Configuracion por defecto del runtime nativo: cuatro GPU NVIDIA Hopper en un solo nodo.
- Entorno de referencia: Linux, Python 3.11.13, CUDA 12.6, PyTorch 2.13.0 y FlashAttention-3.
- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 144,0 GB, por lo que la variante FP8 o GGUF es la recomendada para reducir requisitos.
- GPU consumer: no confirmado; el despliegue por defecto exige GPUs Hopper (H100/H200), por lo que no se garantiza su funcionamiento en RTX 4090 u otras consumer.
- Opciones de despliegue: runtime nativo `sensenova_realita.infer` con `torchrun`; existen pesos GGUF, lo que sugiere soporte de llama.cpp u otros runners compatibles, aunque no se detalla en la informacion disponible.
- Latencia: aproximadamente 0,71 s entre cambios de prompt segun la demo del autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos alternativos en la informacion proporcionada. Como referencia estructural, el propio modelo base MiniMax-H3 es la alternativa mas directa, pero se desconoce si soporta streaming por chunks o generacion de audio sincronizado. Para modelos de avatar parlante de la competencia (por ejemplo, familias tipo EMO, Hallo o LivePortrait) no se dispone de datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseNova-Realita V1.0 | no disponible | streaming por chunks | Apache-2.0 | Hugging Face (safetensors, FP8, GGUF) |
| MiniMax-H3 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de avatar parlante | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de calidad en otros idiomas.
- El checkpoint base de MiniMax-H3 por si solo no es suficiente para ejecutar Realita: es necesario el transformer especifico incluido en `transformer_realita/`.
- El despliegue por defecto requiere cuatro GPUs Hopper, lo que limita su uso a infraestructura de datacenter; no se confirma viabilidad en GPU consumer.
- Riesgo de alucinacion visual y de deriva de identidad en ejecuciones muy largas, aunque las demos de 24 horas sugieren mitigacion; no hay metricas publicadas.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni evaluaciones de robustez.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base MiniMax-H3 puede tener condiciones adicionales que conviene revisar antes de produccion.
- La generacion de voz clonada (RefA2VA) plantea riesgos de suplantacion de identidad; es responsabilidad del usuario cumplir la normativa aplicable sobre sintesis de voz.
- No se dispone de informacion sobre latencia y throughput fuera de la configuracion de referencia de cuatro GPUs Hopper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0
- Pesos FP8: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Pesos GGUF: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Coleccion de modelos: https://huggingface.co/collections/sensenova/sensenova-realita
- Pagina del producto: https://www.sensenova.ai/realita
- Codigo de inferencia: https://github.com/OpenSenseNova/SenseNova-Realita
- Documentacion de cambio de prompts: https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Producto NIA: https://nia.sensetime.com/
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3

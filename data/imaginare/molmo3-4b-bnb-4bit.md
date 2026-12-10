# Imaginare/Molmo3-4B-bnb-4bit

## Resumen

Molmo3-4B-bnb-4bit es una cuantizacion no oficial, publicada por el usuario Imaginare, del modelo multimodal Molmo3-4B de Ai2 (Allen Institute for AI). Convierte el decoder de texto a NF4 con doble cuantizacion manteniendo en bf16 la torre de vision, el proyector de posiciones del adaptador, los embeddings y las normas. El resultado es un unico archivo `model.safetensors` de 3,69 GB frente a los 19,5 GB del release oficial en fp32, lo que permite ejecutar un modelo vision-lenguaje de casi 4.900 millones de parametros en hardware de consumo.

El modelo base resuelve tareas de image-text-to-text con capacidades de grounding: localizacion de objetos con cajas 2D y 3D, estimacion de profundidad, normales de superficie, distancia, campo de vision y pointing multi-vista. La cuantizacion esta pensada para entornos con memoria limitada, en particular GPUs Intel Arc e integradas, aunque el autor advierte que la precision no se ha medido contra el modelo original.

Es relevante ahora porque democratiza el acceso a un VLM con grounding 3D en equipos sin GPUs de datacenter, a costa de asumir riesgos de fidelidad no cuantificados y de una compatibilidad de dispositivo limitada (sin pruebas en NVIDIA, Apple ni AMD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + adaptador + decoder de texto); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 4.876.182.016 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion en el decoder de texto; vision tower, proyector de posiciones, embeddings y normas en bf16; expansion a bf16 en memoria como alternativa |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo, 3,69 GB); requiere bitsandbytes en carga |

## Arquitectura y entrenamiento

El modelo base Molmo3-4B es un VLM compuesto por una torre de vision y un decoder de texto conectados mediante un adaptador con proyeccion de posiciones. Esta version cuantizada aplica NF4 con doble cuantizacion exclusivamente a las capas lineales del decoder, manteniendo en bf16 los componentes sensibles a la precision numerica: la torre de vision, la proyeccion de posiciones del adaptador, los embeddings y las normas. El autor justifica esta separacion para preservar la calidad de las representaciones visuales, aunque no detalla el impacto numerico exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La cuantizacion se genero a partir del release oficial en fp32 (cuatro shards, aproximadamente 19,5 GB) y no incluye reentrenamiento ni calibracion adicional documentada. Como innovacion practica, la model card propone expandir cada capa NF4 a una capa lineal bf16 en memoria antes de mover el modelo a la GPU, lo que evita bitsandbytes en inferencia y corrige los fallos observados en GPUs integradas Intel.

## Capacidades

- Generacion de texto e image-text-to-text conversacional a partir de imagenes en formato RGB.
- Grounding visual: localizacion de objetos mediante cajas 2D y 3D (la model card menciona ejemplos de "3D boxes").
- Estimacion de profundidad, normales de superficie, distancia y campo de vision.
- Pointing multi-vista.
- Descripcion de escenas y respuesta a preguntas sobre el contenido de una imagen.
- Soporte de plantillas de chat mediante `apply_chat_template` con contenido multimodal (imagen + texto).
- Decodificacion con `return_dict_in_generate` y salida de grounding a traves de `processor.decode(..., out.grounding[0], images=[image])`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Inventario y catalogacion de espacios: el modelo puede localizar muebles y objetos con cajas 3D en fotografias de interiores, util para generar metadatos estructurados de inmuebles o activos en entornos de realidad aumentada.
- Accesibilidad visual: describir una escena en una frase concisa a partir de una imagen, como en el ejemplo probado por el autor ("Describe this room in one sentence."), adecuado para aplicaciones asistivas de bajo coste en hardware modesto.
- Robotica de interior y navegacion: la estimacion de profundidad, normales y campo de vision permite construir mapas de obstaculos aproximados a partir de capturas de camara en robots de bajo presupuesto.
- Anotacion semiautomatica de datasets: el pointing multi-vista y las cajas 2D/3D sirven para preetiquetar imagenes antes de una revision humana, reduciendo coste en pipelines de vision por computador.
- Prototipado en estaciones de trabajo sin GPU dedicada: con el modo expandido a bf16 en memoria (unos 10 GB de memoria de dispositivo) se puede ejecutar en GPUs integradas Intel y validar ideas antes de escalar al modelo oficial en bf16.
- Analisis de imagenes en campo con equipos Intel Arc: el modo 4-bit (unos 4,4 GB de memoria pico) permite desplegar el modelo en portatiles o mini-PC con Arc A770 y obtener respuestas correctas con latencias de decenas de segundos para salidas cortas.
- Educacion e investigacion: sirve como ejemplo reproducible de cuantizacion NF4 selectiva sobre un VLM, con scripts de expansion a bf16 incluidos en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas cualitativas con una imagen, el prompt "Describe this room in one sentence.", decodificacion greedy, 32 tokens nuevos, `torch 2.14.0+xpu`, `transformers 5.22.1` y `bitsandbytes 0.50.2` en Windows:

| Dispositivo | Modo | Carga | 32 tokens | Memoria pico | Resultado |
|---|---|---|---|---|---|
| CPU (Intel Core Ultra 5 135U) | 4-bit | 6 s | 904 s | no disponible | Correcto |
| Intel Arc A770 (16 GB) | 4-bit | 13 s | 169 s | 4,4 GB | Correcto |
| Intel Arc A770 (16 GB) | bf16 expandido | 65 s | 157 s | 10,1 GB | Correcto |
| GPU integrada Intel (Core Ultra 5 135U) | 4-bit | 6-18 s | 25-31 s | 4,4 GB | Incorrecto |
| GPU integrada Intel (Core Ultra 5 135U) | bf16 expandido | 45 s | 47 s | 10,1 GB (memoria compartida) | Correcto |
| NVIDIA (CUDA) | no probado | no disponible | no disponible | no disponible | no disponible |
| Apple, AMD | no probado | no disponible | no disponible | no disponible | no disponible |

"Correcto" significa que la respuesta describia el contenido real de la imagen (techo de tablones inclinados, viga blanca y pared marron) y coincidia palabra por palabra en todas las ejecuciones correctas. En la GPU integrada con 4-bit el modelo describio una chimenea y un suelo inexistentes, de forma consistente en cuatro ejecuciones con dos drivers distintos.

## Requisitos de hardware

- VRAM estimada en modo 4-bit con bitsandbytes: aproximadamente 4,4 GB de memoria pico.
- Memoria estimada en modo expandido a bf16: aproximadamente 10,1 GB de memoria de dispositivo; la carga tarda entre 45 y 65 segundos.
- GPU probadas: Intel Arc A770 de 16 GB y GPU integrada Intel en Core Ultra 5 135U.
- NVIDIA CUDA: el autor indica que `device_map={"": "cuda:0"}` "deberia funcionar", pero no esta probado.
- Apple Silicon y AMD: no probados.
- CPU: funciona en modo 4-bit, pero con latencia muy alta (904 s para 32 tokens en un Core Ultra 5 135U).
- GPUs de consumo: cabe en tarjetas con 8 GB o mas en modo 4-bit y en tarjetas con 12 GB o mas en modo expandido a bf16; no se han publicado pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue documentadas: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, `trust_remote_code=True` y bitsandbytes en carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- En maquinas con GPU integrada y dedicada Intel conviene fijar `ONEAPI_DEVICE_SELECTOR` antes de iniciar Python para elegir el dispositivo correcto.
- Throughput y latencia: solo se dispone de las mediciones de la tabla anterior para 32 tokens nuevos; no hay datos de generacion larga ni de procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imaginare/Molmo3-4B-bnb-4bit | 4.876.182.016 | no disponible | NF4 4-bit + bf16 parcial | apache-2.0 | Hugging Face, 114 descargas |
| allenai/Molmo3-4B (oficial) | 4.876.182.016 | no disponible | fp32 (19,5 GB) y presumiblemente bf16 | apache-2.0 | Hugging Face, release oficial de Ai2 |
| Otros VLM de ~4B con grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos alternativos, por lo que no es posible establecer una comparativa cuantitativa con otros VLM de tamano similar. La comparacion principal es contra el modelo oficial del que deriva: misma licencia y mismos parametros, con una reduccion de tamano de 19,5 GB a 3,69 GB y una precision no medida.

## Limitaciones y advertencias

- Cuantizacion no oficial: no es un release de Ai2 y el autor recomienda usar el modelo oficial en bf16 sobre GPU para el setup soportado.
- Precision no medida: no se ha evaluado la exactitud frente al modelo original; hay que validar en la tarea concreta antes de confiar en el resultado.
- Fallo documentado en GPUs integradas Intel en modo 4-bit: produce respuestas incorrectas de forma reproducible; en esos dispositivos debe usarse el modo expandido a bf16.
- La expansion a bf16 no restaura la calidad del fp32: ejecuta los mismos pesos redondeados a 4 bits con aritmetica bf16.
- Cobertura de hardware incompleta: sin pruebas en NVIDIA, Apple ni AMD; el comportamiento en CUDA es una suposicion del autor.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: el caso del modo 4-bit en GPU integrada demuestra que puede describir objetos inexistentes con total confianza.
- Sin datos publicados de benchmarks, contexto maximo ni composicion del entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Licencia apache-2.0: permite uso comercial, pero al ser una modificacion conviene revisar las condiciones del modelo base y citar correctamente a Ai2.
- Requiere `trust_remote_code=True` y bitsandbytes en carga, lo que anade dependencias y superficie de riesgo en el pipeline.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos que dependan de function calling.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Imaginare/Molmo3-4B-bnb-4bit
- Modelo base oficial: https://huggingface.co/allenai/Molmo3-4B
- Ai2 (Allen Institute for AI): https://allenai.org

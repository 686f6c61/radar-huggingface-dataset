# mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT

## Resumen

NVIDIA Nemotron 3.5 Decision 8B LiteRT es una conversion no oficial del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por el usuario mlboydaisuke, que empaqueta los pesos en un unico archivo LiteRT (`.tflite`) con cuantizacion de enteros de 8 bits. El modelo no genera texto libre: es un modelo de decision disenado para recibir un estado (evidencia) y una o varias preguntas estructuradas, y devolver respuestas tipadas (una opcion elegida, una probabilidad si/no o una puntuacion en una escala). La proyeccion del vocabulario se reduce a las 256 filas que leen las decisiones, por lo que el archivo no puede usarse para generacion de texto.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 8.000 millones de parametros en la GPU de un Apple silicon Mac (Metal) mediante `ai-edge-litert`, sin depender de PyTorch ni de un servidor de inferencia. El autor documenta una huella de memoria pico de 13,0 GiB del proceso sobre lecturas de hasta 8.190 tokens en un Apple M4 Max de 128 GB. Es, por tanto, una alternativa orientada a inferencia local y a clasificacion estructurada, no a chat.

El modelo base pertenece a la familia Nemotron 3.5 de NVIDIA en variante Decision, con licencia OpenMDW 1.1. Esta conversion mantiene la licencia del original y anade textos de atribucion (LICENSE, NOTICE y `licenses/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decision (modelo base NVIDIA Nemotron 3.5 Decision 8B); empaquetado como LiteRT/TFLite |
| Parametros totales | 8B (segun nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens por pregunta en esta conversion (el original soporta 131.072) |
| Tipos de cuantizacion | Pesos int8 con una escala por fila; activaciones en float32 en GPU |
| Idiomas soportados | Ingles y multilingue (se citan pruebas con japones, aleman y espanol) |
| Licencia | openmdw-1.1 |
| Formato de pesos | LiteRT/TFLite (`nemotron-3.5-decision-8b_int8.tflite`, 8.004.911.104 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su nombre y familia (NVIDIA Nemotron 3.5 Decision 8B, variante BF16). Lo que si se documenta es el proceso de conversion: los pesos se cuantizan a enteros de 8 bits con una escala por fila, y la proyeccion del vocabulario se recorta a 256 filas, correspondientes a las etiquetas de decision definidas en `decision.json`. El resultado es un unico archivo `.tflite` con firmas por longitud (`decide_256`, `decide_512`, `decide_1024`, `decide_2048`, `decide_4096`, `decide_8192`), entradas `tokens` (int32 `[1, N]`) y `mask` (float32 `[1, 1, 1, N]`, con 0 para token real y -30000 para padding, alineado a la izquierda), y salida `label_logits` float32 `[1, 256]`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del original como decodificacion especulativa o atencion lineal. La unica innovacion relevante de esta publicacion es el propio pipeline de conversion a LiteRT con ejecucion en Metal y la verificacion de equivalencia frente al original en float32 con PyTorch.

## Capacidades

- Clasificacion estructurada con tres tipos de pregunta: `choice` (entre 2 y 256 opciones con nombre), `noul` (si/no, devuelve la probabilidad de si) y `score` (entre 2 y 256 niveles, devuelve el nivel esperado contado desde 0).
- Salida con probabilidades por opcion y un campo `confidence` (el autor advierte que no es una probabilidad calibrada de acierto).
- Procesamiento de estado o evidencia en formato JSON junto con las preguntas, en una sola pasada hacia delante por pregunta.
- Soporte multilingue en la practica: las pruebas del autor incluyen texto en japones, aleman y espanol, ademas de ingles.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso: el recorte del vocabulario a 256 filas lo impide explicitamente.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y responde con preguntas `choice` (equipo responsable), `noul` (si requiere atencion urgente) y `score` (severidad). El ejemplo de la model card reproduce exactamente este flujo con confianza superior a 0,99 en las tres respuestas.
- Enrutamiento de correo o formularios: clasificacion de un mensaje entrante entre un conjunto cerrado de departamentos o categorias (hasta 256 opciones) con probabilidades por clase, util para automatizar bandejas compartidas.
- Moderacion de contenido con umbrales: preguntas `noul` encadenadas (por ejemplo, si el texto contiene una categoria prohibida) para decidir si se escala a revision humana, aprovechando la probabilidad devuelta como senal de umbral.
- Puntuacion de calidad o riesgo: preguntas `score` de 2 a 256 niveles para asignar una nota ordinal a resenas, incidencias o solicitudes, con el nivel esperado como valor continuo y la distribucion completa como informacion auxiliar.
- Clasificacion local en escritorio Apple: ejecucion en la GPU de un Mac con Apple silicon sin servidor externo, adecuada para flujos donde los datos no deben salir del equipo (documentos internos, expedientes, notas clinicas).
- Evaluacion de documentos largos: con hasta 8.192 tokens por pregunta, el modelo puede responder sobre contratos, informes o hilos de conversacion completos en una sola pasada, aunque el autor advierte de que en el original el limite era 131.072.
- Extraccion de decisiones en pipelines de datos: integracion via `decide.py` o llamando directamente a las firmas TFLite desde otro codigo, tomando `label_logits`, aplicando softmax sobre las primeras n entradas y mapeando contra `decision.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta medidas de acuerdo con el modelo original (pesos BF16 en float32 con PyTorch), no de calidad de las respuestas:

| Lecturas | Misma opcion top | Diferencia maxima | Diferencia media |
|---|---|---|---|
| 25 cortas (132-181 tokens) | 25/25 | 0,0076 | 0,0006 |
| 32 largas (664-5.956 tokens) | 32/32 | 0,0424 | 0,0020 |
| 12 amplias (152-8.190 tokens) | 12/12 | 0,0333 | 0,0032 |

Las lecturas cortas y largas tienen de 2 a 4 opciones y son texto en ingles; las amplias llegan hasta 256 opciones e incluyen japones, aleman y espanol, con una lectura de 8.190 tokens. `decide.py` genero los mismos token ids que el codigo original en las 73 lecturas probadas, incluyendo texto con tokens de control y estado vacio. El autor subraya que estas cifras miden acuerdo con el original, no correccion de las respuestas.

## Requisitos de hardware

- VRAM/memoria: el archivo de pesos ocupa 8.004.911.104 bytes (aproximadamente 7,45 GiB). El autor reporta una huella de memoria pico del proceso de 13,0 GiB sobre lecturas de hasta 8.190 tokens.
- GPU probada: Apple M4 Max con 128 GB, macOS 27.0, Python 3.12, `ai-edge-litert` 2.5.0, GPU via Metal. El autor indica que telefonos, otros Mac y otras GPU no han sido probados.
- Cabe en GPU de consumo: si, en Apple silicon con memoria unificada suficiente (el pico medido de 13 GiB sugiere configuraciones de 16 GB o superiores); no hay datos para GPU NVIDIA o AMD.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con `decide.py` del repositorio; tambien es posible llamar directamente a las firmas TFLite desde codigo propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Precision: debe mantenerse float32 en la GPU (`GpuOptions(enforce_f32=True)`); con la precision por defecto de la GPU las probabilidades difirieron hasta 0,26 respecto al original en las 32 lecturas largas.
- Latencia y throughput: no disponible (no se publican tiempos de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B LiteRT (esta ficha) | 8B | 8.192 tokens por pregunta | LiteRT/TFLite int8 | openmdw-1.1 | Conversion no oficial; solo decisiones, sin generacion de texto |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 (original) | 8B | 131.072 tokens | BF16 (formato no detallado) | openmdw-1.1 | Modelo oficial; soporta el layout que comparte estado entre preguntas |
| Otros modelos de clasificacion locales (BERT, DeBERTa, etc.) | 0,1B-0,4B | 512-4.096 tokens | safetensors, ONNX | variable | Menor tamano y coste, pero sin preguntas tipadas ni contexto largo; datos concretos no disponibles en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no la ha realizado NVIDIA; el autor no ofrece garantias de soporte ni mantenimiento.
- No genera texto: la proyeccion del vocabulario se recorta a 256 filas, por lo que el archivo no sirve para generacion libre, chat ni tool calling.
- Contexto reducido: 8.192 tokens por pregunta frente a los 131.072 del original; `decide.py` rechaza entradas mas largas con un error.
- No incluye el layout del original que comparte un mismo estado entre varias preguntas; cada pregunta es una pasada hacia delante independiente.
- Incompatibilidad de dependencias: `decide.py` no funciona con `tokenizers` 1.0.0; hay que fijar la version 0.23.3.
- Precision obligatoria en float32: con la precision por defecto de la GPU las probabilidades pueden desviarse hasta 0,26 respecto al original.
- Texto degenerado: con texto compuesto mayoritariamente por una palabra repetida la desviacion puede ser mayor que la reportada; una lectura de 2.048 tokens no incluida en la tabla dio P(si) 0,972 en esta conversion frente a 0,755 en el original.
- La `confidence` devuelta no es una probabilidad calibrada de acierto; no debe interpretarse como tal en produccion.
- Hardware no verificado: solo se ha probado en un Apple M4 Max; telefonos, otros Mac y otras GPU quedan sin validar.
- Licencia OpenMDW 1.1: deben revisarse los terminos antes de uso comercial; el repositorio incluye LICENSE, NOTICE y `licenses/` con las atribuciones correspondientes.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al tratarse de un modelo de decision, el riesgo se traslada a clasificaciones erroneas con confianza alta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 (revision `23d5cfcfa6df559b92b1d4be81c7d980055f829e`)
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/blob/main/NOTICE
- Directorio de licencias: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Decision-8B-LiteRT/tree/main/licenses

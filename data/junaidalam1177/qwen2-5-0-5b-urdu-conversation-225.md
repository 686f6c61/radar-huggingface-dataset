# junaidalam1177/qwen2.5-0.5b-urdu-conversation-225

## Resumen

Qwen2.5-0.5B Urdu Conversation 225 es un checkpoint de investigacion derivado de Qwen/Qwen2.5-0.5B, desarrollado por Hamza bin Abdul Hannan y Junaid Alam (autor del repositorio, junaidalam1177) como proyecto de la asignatura CS 417. Se trata de un ajuste fino completo realizado para habilitar conversacion bilingue urdu-ingles en un modelo de solo 494 millones de parametros, entrenado sobre 4.500 ejemplos de un pool de 6.000 con 3.000 ejemplos por idioma, y una fase previa de continuacion de preentrenamiento sobre 14.999.552 tokens (75% de urdu de la Asignatura 1, 25% de FineWeb-Edu en ingles).

El checkpoint corresponde al paso 225 de un run exploratorio distinto del modelo evaluado final (el checkpoint 125 del mismo autor). Su interes radica en ser un ejemplo de adaptacion linguistica de bajo coste para una lengua con escasos recursos como el urdu, dentro de la familia Qwen2.5 y sobre la arquitectura Qwen2. Los propios autores advierten de que es un checkpoint de investigacion con capacidad limitada y que puede repetir prompts, perder el hilo de las correcciones, traducir mal y alucinar con seguridad.

No dispone de licencia propia declarada en los metadatos del Hub; el README indica que el paquete incluye la licencia Apache 2.0 heredada del modelo original de Qwen (Alibaba Cloud, 2024) y que los datos de entrenamiento no se distribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivada de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (limite de longitud usada en el entrenamiento: 768 tokens) |
| Tipos de cuantizacion | No disponible (pesos exportados en FP32 y BF16; el Hub almacena safetensors) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No declarada en metadatos del Hub; el paquete incluye Apache 2.0 del modelo upstream (Alibaba Cloud, 2024) |
| Formato de pesos | safetensors (FP32 y BF16); tamano del repo 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, revision 060db649, una arquitectura transformer de tipo decoder-only de 494 millones de parametros. El proceso consta de dos fases: primero una continuacion de preentrenamiento (CPT) sobre 14.999.552 tokens compuestos por un 75% de texto en urdu y un 25% de FineWeb-Edu en ingles; despues un ajuste fino completo sobre los tokens del asistente con formato ChatML, optimizador AdamW, decaimiento coseno y semilla 42.

El run del paso 225 se inicio desde los pesos principales de CPT y consumio 4.500 ejemplos de un pool barajado de 6.000 (3.000 por idioma), con batch efectivo de 20, learning rate maximo de 1,5e-5 y limite de longitud de 768 tokens. La mayor parte de los ejemplos eran sinteticos e incluias plantillas repetidas; el resto procede de Tatoeba, UQA, XL-Sum, Urdu News, Dolly y No Robots. No se menciona RLHF ni DPO. La exportacion final se realizo a BF16 manteniendo el tokenizador y la plantilla de chat originales, con una implementacion de referencia que aplica decodificacion greedy, penalizacion de repeticion de 1,1 y limite de 384 tokens por respuesta.

## Capacidades

- Generacion de texto conversacional bilingue (urdu e ingles) en formato multi-turno mediante plantilla ChatML.
- Instrucciones de sistema en la plantilla de chat para fijar el idioma de respuesta (los ejemplos del README piden responder en el idioma del usuario).
- Resolucion de tareas sencillas de dialogo: gestion de nombres, ciudades y cambios de destino en escenarios guiados, con resultados desiguales (vease la seccion de benchmarks).
- Generacion de texto general en ambos idiomas gracias a la exposicion a FineWeb-Edu en la fase CPT.
- No dispone de modo pensamiento, vision, audio, tool calling ni capacidades de agente documentadas en la informacion disponible.
- Soporte de inferencia con Text Generation Inference por etiqueta del Hub (`text-generation-inference`, `endpoints_compatible`), si bien no se documenta su uso concreto.

## Casos de uso

- Prototipado academico de asistentes bilingues urdu-ingles: el checkpoint sirve para evaluar, en un aula o proyecto de investigacion, el efecto del CPT y del ajuste fino sobre una base Qwen2.5 pequena, sin coste de GPU relevante.
- Generacion de respuestas en ingles con motor local: al caber en CPU y en GPUs de gama baja, permite montar una demo de chat con Transformers y un limite de 384 tokens por respuesta.
- Evaluacion comparativa de tecnicas de adaptacion linguistica: su prevalencia de plantillas sinteticas lo convierte en un caso de estudio para medir el sesgo hacia formatos repetidos respecto al checkpoint 125 del mismo autor.
- Traduccion y generacion de texto auxiliar de baja exigencia en urdu: con verificacion humana obligatoria, puede usarse para borradores de frases cortas o ejercicios de vocabulario de la asignatura.
- Banco de pruebas de pipelines de inferencia: su exportacion dual (FP32 y BF16) y las huellas SHA-256 publicadas permiten validar flujos de despliegue en Transformers 5.27.1 y PyTorch con salidas deterministas (greedy).
- Demostraciones de dialogo multilingue para investigacion: por su licencia heredada Apache 2.0 y su descarga sin autenticacion, es util para pruebas internas de evaluacion con evaluadores humanos y clasificacion binaria asistida por modelo, tal como hicieron los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta pruebas internas de dialogo:

| Prueba | Urdu | Ingles | Notas |
|---|---|---|---|
| Ejercicio de dialogo previo | 16/24 escenarios | 23/24 escenarios | Incluye nombres y ciudades; falla los 4 cambios de destino en urdu |
| Puntuaciones de desarrollo | 1/32 | 12/32 | Paneles exploratorios pequenos con clasificacion binaria asistida por modelo |
| Prueba de confirmacion (Stage 4, 60 prompts) | No realizada | No realizada | El checkpoint no fue evaluado en ese benchmark formal |

Las mediciones describen el checkpoint fuente antes de la exportacion a BF16; los autores advierten de que el redondeo puede alterar las salidas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en BF16 (0,49 mil millones de parametros x 2 bytes) y cerca de 2 GB en FP32, mas memoria para el contexto segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Caben en GPU consumer sin cuantizacion: si, su tamano es de menos de 1 GB de pesos en BF16.
- Opciones de despliegue: Transformers 5.27.1 con PyTorch (procedimiento oficial del README); la etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints; no hay instrucciones oficiales para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles. Los parametros de generacion recomendados son greedy, penalizacion de repeticion 1,1 y maximo de 384 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| junaidalam1177/qwen2.5-0.5b-urdu-conversation-225 (este checkpoint) | 494 M | No disponible | ur, en | No declarada en Hub (Apache 2.0 heredada en el paquete) | Dialogo previo: 16/24 ur, 23/24 en; desarrollo: 1/32 ur, 12/32 en |
| junaidalam1177/qwen2.5-0.5b-urdu-chat-125 (checkpoint 125 del mismo autor) | 494 M (derivado de Qwen2.5-0.5B) | No disponible | ur, en | No declarada en la informacion disponible | Senalado como el modelo final evaluado en el proyecto; resultados concretos no disponibles |
| Qwen/Qwen2.5-0.5B (modelo base upstream) | 494 M | No disponible en la informacion del paquete | Mayoritariamente chino e ingles con soporte multilingue segun la model card de Qwen | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de resultados comparativos publicados entre estos modelos dentro de la informacion suministrada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Los autores advierten explicitamente de repeticiones de prompt, perdida del hilo de correcciones, traducciones erroneas y alucinaciones confiadas; conviene verificar las respuestas de forma independiente.
- El modelo presenta un comportamiento muy desigual en urdu: 1/32 en desarrollo frente a 12/32 en ingles, y falla todos los cambios de destino en urdu. No esta recomendado para produccion.
- La mayoria de los datos de entrenamiento son sinteticos y con plantillas repetidas, lo que limita la generalizacion fuera de los formatos vistos.
- El checkpoint no fue evaluado en el benchmark formal de 60 prompts del Stage 4; su rendimiento real puede diferir de las cifras de dialogo citadas.
- La model card indica un limite de longitud de 768 tokens durante el entrenamiento; la longitud de contexto maxima verificada no esta documentada, por lo que no conviene superar las secuencias cortas.
- La licencia no figura en los metadatos del Hub; antes de uso comercial o redistribucion hay que revisar los terminos del modelo upstream Apache 2.0 y los de las fuentes de datos (Tatoeba, UQA, XL-Sum, Urdu News, Dolly, No Robots), que no se distribuyen con los pesos.
- El export a BF16 puede cambiar las salidas respecto del checkpoint fuente en FP32; para reproducibilidad deben fijarse los hashes SHA-256 publicados.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/junaidalam1177/qwen2.5-0.5b-urdu-conversation-225
- Checkpoint 125: https://huggingface.co/junaidalam1177/qwen2.5-0.5b-urdu-chat-125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto e informe tecnico: https://github.com/HamzaHannan001/urdu-qwen-bilingual
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

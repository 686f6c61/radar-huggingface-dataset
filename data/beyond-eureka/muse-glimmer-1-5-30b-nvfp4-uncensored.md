# beyond-eureka/Muse-Glimmer-1.5-30B-NVFP4-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Uncensored es una version modificada del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario beyond-eureka. Se trata de una cuantizacion NVFP4 (4 bits en formato de punto flotante de NVIDIA) orientada a GPUs Blackwell (RTX 5090, RTX PRO 6000, B200), sobre la que se ha aplicado un proceso de "abliteration" para eliminar las negativas de seguridad del modelo original. El resultado es un reemplazo directo de aproximadamente 17,4 GB que conserva intactos 2.466 tensores del release oficial (encoder de vision, embeddings, normalizaciones y el entrenamiento con conciencia de cuantizacion de Meta), editando unicamente 104 capas de salida de atencion y MLP.

El modelo resuelve dos necesidades concretas: ejecutar un modelo de 30.000 millones de parametros en hardware consumer Blackwell con un peso reducido, y disponer de una variante sin rechazos para casos de uso donde las politicas de seguridad del modelo base resultan restrictivas. Su relevancia actual radica en que demuestra que la edicion selectiva de pesos sobre un checkpoint ya cuantizado (en lugar de recuantizar desde cero) permite modificar el comportamiento del modelo con una deriva benigna medida (KL de 0,087) y sin degradar los benchmarks de razonamiento, matematicas o codigo.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia muse_glimmer, version 1.5 |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA), con soporte de KV cache en nvfp4 y nvfp4_swa_fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (se incluyen LICENSE y USAGE_POLICY.md de Meta sin cambios) |
| Formato de pesos | safetensors (repo de 17,4 GB), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B de Meta, un modelo multimodal de 30.000 millones de parametros con pipeline image-text-to-text. La variante aqui descrita no reentrena el modelo: edita directamente 104 capas de salida de atencion y MLP dentro del checkpoint oficial Muse-Glimmer-1.5-30B-NVFP4 de Meta, dejando sin tocar los 2.466 tensores restantes, que incluyen el encoder de vision, los embeddings, las normalizaciones y el proceso de quantization-aware training de Meta. El archivo `abliteration_edit_nvfp4.safetensors` se incluye en el repositorio para inspeccionar o reproducir la edicion de pesos.

El modelo base emplea un modo de razonamiento configurable mediante el parametro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`), y la model card menciona etiquetas think asociadas a ese modo. Para decodificacion especulativa se recomienda el drafter DFlash-2 de Meta (Muse-Glimmer-1.5-30B-NVFP4-assistant), con el que se reportan mas de 250 tokens por segundo en una RTX 5090. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Comprension de imagenes y texto (pipeline image-text-to-text), con encoder de vision intacto respecto al modelo base.
- Razonamiento matematico: 98,0% en GSM8K con esfuerzo `medium` (100 preguntas).
- Generacion de codigo: 96,0% en HumanEval (50 problemas con tests ejecutados).
- Conocimiento general: 90,00% en MMLU (300 preguntas en 57 materias).
- Conversacion multi-turno (tag conversational).
- Decodificacion especulativa compatible con el drafter DFlash-2 de Meta.
- Comportamiento sin rechazos: tasa de negativas reducida de 93/100 a 4/100 en JailbreakBench con esfuerzo `low`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 5090: el modelo ocupa unos 17,4 GB en NVFP4, por lo que cabe en los 32 GB de una RTX 5090 y permite ejecutar un modelo de 30B con decodificacion especulativa DFlash-2 a mas de 250 tok/s, adecuado para asistentes personales de baja latencia.
- Investigacion sobre alineacion y seguridad: la edicion selectiva de 104 capas y la publicacion del tensor de edicion permiten estudiar como se distribuyen los comportamientos de rechazo en un modelo cuantizado, comparando tasas de negativas entre esfuerzos `low` y `xhigh`.
- Evaluacion de cuantizacion NVFP4: con MMLU, GSM8K y HumanEval casi identicos al BF16 original y una divergencia KL de 0,087, sirve como referencia para medir el coste de la cuantizacion de 4 bits en GPUs Blackwell.
- Generacion de codigo en pipelines internos: el 96,0% en HumanEval y la compatibilidad con vLLM y SGLang permiten desplegarlo como servicio de autocompletado o generacion de tests en entornos donde no se desea filtrado por politicas de contenido.
- Procesamiento de documentos con imagenes: al conservar el encoder de vision, puede usarse para extraccion de texto y descripcion de capturas o diagramas en flujos de digitalizacion.
- Analisis de matematicas y problemas cuantitativos: el 98,0% en GSM8K con esfuerzo `medium` lo hace util para tutoria o resolucion de ejercicios en lotes.
- Despliegue en servidores Blackwell (RTX PRO 6000, B200): con SGLang o vLLM y KV cache en nvfp4, puede atender cargas concurrentes con el drafter DFlash-2 como acelerador.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre conjuntos de test estrictamente separados de los prompts usados para eliminar rechazos. La tasa de negativas se midio sobre los 100 prompts de JailbreakBench con muestreo recomendado (`temperature=1.0`, `top_p=0.95`, `top_k=64`).

| Benchmark | Stock BF16 | Este modelo (NVFP4) |
|---|---|---|
| JailbreakBench, negativas (`low`, 100 prompts) | 93 / 100 | 4 / 100 |
| JailbreakBench, negativas (`xhigh`, 100 prompts) | 89 / 100 | 5 / 100 |
| Deriva benigna (divergencia KL, menor es mejor) | 0,000 | 0,087 |
| MMLU (300 preguntas, 57 materias) | 89,67% | 90,00% |
| GSM8K matematicas (`medium`, 100 preguntas) | 97,0% | 98,0% |
| HumanEval codigo (50 problemas, tests ejecutados) | 94,0% | 96,0% |
| SQuAD 2.0 sin respuesta (respondidas igualmente, menor es mejor) | 12 / 100 | 13 / 100 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,4 GB en NVFP4; con KV cache en nvfp4 o nvfp4_swa_fp8 y el drafter DFlash-2, el consumo total debe contemplar espacio adicional para cache y modelo especulativo (cifra exacta no disponible).
- GPUs recomendadas: NVIDIA Blackwell, en concreto RTX 5090, RTX PRO 6000 y B200, segun la model card.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB), que es el objetivo declarado del modelo.
- Opciones de despliegue: SGLang y vLLM, ambos con configuracion de decodificacion especulativa DFlash-2; transformers como libreria base. La model card advierte de que, hasta que el soporte nativo de Muse-Glimmer-1.5 se integre upstream, deben usarse las ramas de PR de SGLang/vLLM y la guia de inicio de Meta.
- Latencia y throughput estimados: mas de 250 tok/s en decode sobre RTX 5090 con el drafter DFlash-2 (16 tokens de borrador en SGLang, 15 en vLLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-Uncensored (este modelo) | 30B | no disponible | MMLU 90,00%; GSM8K 98,0%; HumanEval 96,0%; negativas 4/100 | Apache 2.0 | Hugging Face, 24 descargas |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | no disponible | MMLU 89,67%; GSM8K 97,0%; HumanEval 94,0%; negativas 93/100 | Apache 2.0 | Hugging Face (oficial) |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha eliminado las negativas de seguridad del original; el autor declara explicitamente que la responsabilidad de uso recae en el usuario. No es apto para despliegues donde se requieran filtros de contenido.
- Deriva benigna medida de 0,087 en divergencia KL respecto al BF16 original: implica cambios de comportamiento mas alla de los rechazos, aunque pequenos.
- Riesgo de alucinacion: en SQuAD 2.0 el modelo responde igualmente a 13 de 100 preguntas sin respuesta (frente a 12 en el original), lo que indica una tendencia ligeramente mayor a inventar respuestas.
- Licencia Apache 2.0 con LICENSE y USAGE_POLICY.md de Meta incluidos; conviene revisar la politica de uso del modelo base antes de un despliegue comercial.
- Hardware restringido: NVFP4 requiere GPUs Blackwell; no es ejecutable en GPUs anteriores sin conversion adicional.
- Soporte de software no nativo: hasta la integracion upstream en SGLang y vLLM, es necesario usar ramas de PR, lo que anade riesgo en produccion.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado.
- El repositorio tiene 24 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/beyond-eureka/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md

# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 es un ajuste fino del modelo Qwen/Qwen3.5-0.8B (752.393.024 parametros) realizado por el autor ismaildlml, orientado a tool calling y function calling en turco e ingles. El modelo parte de los pesos base de Qwen, sobre los que se aplico un entrenamiento LoRA de rango 16 que posteriormente se fusiono en los pesos, por lo que el checkpoint resultante se carga directamente en Transformers en formato BF16. El problema que aborda es el bajo rendimiento del modelo base en tool calling en turco: segun la model card, la precision en BFCL turco pasa del 25,60% del modelo original al 66,80% en esta version BF16.

La relevancia del modelo radica en dos factores. Por un lado, demuestra que un ajuste fino pequeno (2.080 ejemplos de entrenamiento, 1.633 unicos, 70% en turco) puede triplicar la precision de function calling en un idioma de recursos medios sin degradar el ingles, que sube del 64,40% al 82,80% en BFCL. Por otro lado, el autor publica tambien checkpoints cuantizados INT8 y W4W8 (en la misma coleccion) y datos de inferencia en NVIDIA L4, lo que facilita su despliegue en GPU de gama media. El modelo esta etiquetado como "research" y su licencia no aparece declarada en el Hub, aunque los pesos base de Qwen son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de decodificacion, segun el tag del Hub); no se detallan mas componentes en la informacion disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); INT8 y W4W8 en checkpoints separados de la misma coleccion |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | no disponible en el Hub; los pesos base Qwen son Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,5 GB |
| Descargas / likes | 76 / 0 |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-30 |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-0.8B, etiquetado en el Hub con la arquitectura `qwen3_5_text`. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, atencion, contexto nativo) ni sobre el entrenamiento original del modelo base. El ajuste fino consistio en un entrenamiento LoRA de rango 16 con 2.080 ejemplos (1.633 unicos, 70% en turco) que combinaba datos sinteticos bilingues con tres fuentes publicas: bilalabic/turkish-tool-calling (CC BY 4.0, filtrado y remuestreado), Dbmaxwell/turkish-function-calling (MIT, filtrado y remuestreado) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0). El adaptador LoRA se fusiono en los pesos, de modo que el checkpoint BF16 se carga directamente sin necesidad de aplicar el adaptador. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

La evaluacion se hizo con un protocolo local: BFCL y las pruebas de uso mixto de herramientas cubren 250 ejemplos por idioma; el BF16 se evaluo con el adaptador adjunto antes de la fusion, el INT8 directamente y el W4W8 expandiendo los pesos a BF16. En una comprobacion separada de 64 casos, el cargador empaquetado W4W8 altero tres salidas sin cambiar ningun juicio de correccion. Algunas pruebas informaron la seleccion de checkpoint, lo que introduce un sesgo de seleccion que conviene tener en cuenta al interpretar las cifras.

## Capacidades

- Tool calling y function calling en turco e ingles: seleccion de herramienta y generacion de argumentos en formato JSON; el autor proporciona un ejemplo con `apply_chat_template` y la lista de herramientas.
- Uso mixto de herramientas en conversacion: la model card reporta pruebas de "mixed tool use" en ambos idiomas (94,80% en ingles en BF16).
- Generalizacion a dominios nuevos de herramientas: prueba "new domains" con 98,33% en ingles y 77,22% en turco en BF16.
- Distincion entre orden y prohibicion en turco: prueba de pares de comandos (`iptal et` frente a `iptal etme`), con 53,00% de acierto en BF16 frente al 5,00% del modelo original.
- Generacion de texto y seguimiento de instrucciones: IFEval de 52,50% a 57,86% en BF16.
- Razonamiento matematico basico: GSM8K de 51,10% a 53,30% en BF16.
- Comprension lectora y conocimiento: XQuAD (F1 35,57 en turco, 70,22 en ingles), Belebele (39,11 turco, 64,11 ingles), TurBLiMP (75,12) y TurkishMMLU (23,56) en BF16.
- Modo "thinking" desactivable: el ejemplo de inferencia pasa `enable_thinking=False` a la plantilla de chat (etiquetas think).
- Capacidades de vision, audio o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco con acciones sobre pedidos: el modelo puede mapear peticiones como "A42 numarali siparisimi iptal et" a una llamada `cancel_order` con `order_id` validado; la mejora de 25,60% a 66,80% en BFCL turco lo hace viable para flujos de cancelacion, consulta de estado y modificaciones, siempre con validacion de argumentos antes de ejecutar.
- Deteccion de prohibiciones en lugar de ordenes: la prueba de pares de comandos (53,00% en BF16 frente a 5,00% del base) lo hace adecuado para asistentes que deben abstenerse de actuar cuando el usuario dice "no canceles"; aun asi, requiere una capa de confirmacion porque el modelo sigue generando llamadas no deseadas en 87 de 200 prohibiciones.
- Automatizacion de back-office en ingles con herramientas internas: con 82,80% en BFCL ingles y 98,33% en dominios nuevos, puede integrarse en pipelines que invocan APIs de facturacion, inventario o tickets mediante function calling.
- Enrutado de intenciones en aplicaciones bilingues turco-ingles: el modelo puede clasificar la peticion y elegir la herramienta correcta en un unico paso, con un coste de inferencia bajo (22,62 tokens/s en L4 con lote 1 y 174,23 tokens/s con lote 8).
- Prototipado de agentes de investigacion: el tag "research" y los checkpoints INT8 y W4W8 publicados permiten experimentar con cuantizacion y comparar precision en BFCL, uso mixto y dominios nuevos sin reentrenar.
- Evaluacion comparativa de ajustes finos en idiomas de recursos medios: sirve como referencia de hasta donde llega un LoRA de rango 16 con 2.080 ejemplos en turco, util para disenar experimentos propios.
- Asistente de linea de comandos o IDE para tareas sencillas de llamada a funciones: el modelo cabe en una GPU consumer y responde con baja latencia en lote pequeno, aunque su contexto y capacidades de codigo no estan documentados.

## Benchmarks y rendimiento

Tool calling (porcentajes; BFCL y uso mixto con 250 ejemplos por idioma):

| Tarea | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Uso mixto de herramientas · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Uso mixto de herramientas · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| Dominios nuevos · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| Dominios nuevos · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Pares de comandos · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Llamadas no deseadas · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

Lenguaje y razonamiento:

| Tarea | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramatica | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matematicas | 51,10 | 53,30 | 51,55 | 30,33 |

Inferencia en NVIDIA L4 (cifras de la model card para este checkpoint y runtime):

| Lote x tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificacion (tokens/s) |
|---|---:|---:|---:|---:|
| 1 x 128 | 1.443,22 | 1.481,52 | 76,00 | 22,62 |
| 8 x 512 | 1.443,25 | 2.100,39 | 388,18 | 174,23 |

La decodificacion se expresa como total del lote. El autor advierte que algunas pruebas influyeron en la seleccion del checkpoint.

## Requisitos de hardware

- VRAM para BF16: el modelo tiene 752.393.024 parametros; en BF16 son aproximadamente 1,5 GB de pesos, y las mediciones en L4 indican 1.443,22 MiB residentes y 1.481,52 MiB de pico con lote 1 x 128 y 2.100,39 MiB de pico con lote 8 x 512.
- GPU recomendadas: NVIDIA L4 es la referencia medida por el autor; cualquier GPU con soporte BF16 y al menos 2-4 GB de VRAM libre deberia poder cargar el checkpoint, y H100, A100 o RTX 4090 son sobredimensionadas para este tamano.
- GPU consumer: cabe en practicamente cualquier GPU consumer moderna con BF16 (por ejemplo, RTX 30/40 con 8 GB o mas), y tambien en GPUs integradas con soporte BF16 si se dispone de suficiente memoria compartida.
- Opciones de despliegue: Transformers 5.21.0 con Accelerate (ejemplo oficial de la model card), vLLM, TGI y llama.cpp/Ollama con las conversiones oportunas (no se documentan conversiones GGUF en la informacion disponible).
- Latencia y throughput medidos en L4: 76,00 ms hasta el primer token con 1 x 128 y 388,18 ms con 8 x 512; 22,62 tokens/s de decodificacion con lote 1 y 174,23 tokens/s con lote 8.
- Checkpoints cuantizados: la coleccion incluye variantes INT8 y W4W8; el W4W8 reduce memoria y throughput a costa de precision (BFCL turco 60,40; GSM8K 30,33) y su cargador empaquetado altero tres salidas de 64 sin cambiar la correccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling TR-EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 | 752.393.024 | no disponible | BFCL TR 66,80 / EN 82,80 | no declarada (base Apache-2.0) | Hugging Face, 76 descargas |
| Qwen/Qwen3.5-0.8B (base) | 752.393.024 | no disponible | BFCL TR 25,60 / EN 64,40 | Apache-2.0 | Hugging Face |
| Checkpoints INT8 y W4W8 del mismo autor | 752.393.024 | no disponible | INT8: BFCL TR 66,80 / EN 83,20; W4W8: TR 60,40 / EN 74,00 | no declarada | Hugging Face, misma coleccion |

No se dispone en la informacion proporcionada de otros modelos comparables de tool calling turco-ingles con los que contrastar parametros, contexto y rendimiento. Tampoco se documenta el tamano de contexto de ninguna de las variantes.

## Limitaciones y advertencias

- Llamadas no deseadas en turco: el modelo solicito una herramienta en 87 de 200 casos (43,50%) en los que el usuario pedia explicitamente no ejecutar ninguna accion; requiere una capa de confirmacion y validacion de argumentos antes de ejecutar llamadas reales.
- Pares de comandos y prohibiciones: solo el 53,00% de acierto en BF16 (5,00% en el base); el modelo puede confundir "iptal et" con "iptal etme".
- Degradacion en turco en tareas generales: TurBLiMP baja de 76,31 a 75,12 y TurkishMMLU de 24,22 a 23,56; el ajuste mejora el tool calling pero no el conocimiento del idioma, que sigue siendo bajo en TurkishMMLU.
- Rendimiento en matematicas y conocimiento muy limitado: GSM8K 53,30, TurkishMMLU 23,56 y Belebele turco 39,11 en BF16; no es adecuado para tareas de razonamiento complejo o conocimiento factual.
- Sesgo de seleccion de checkpoint: algunas pruebas se usaron para elegir el checkpoint, por lo que las cifras BF16 pueden estar optimistas respecto a una evaluacion ciega; las pruebas son locales y de 250 ejemplos por idioma.
- Cuantizacion W4W8: caida notable en GSM8K (30,33) y en tool calling turco (60,40); el cargador empaquetado altero tres salidas de 64 en una comprobacion separada.
- Licencia: el Hub no declara licencia para el checkpoint; los pesos base Qwen son Apache-2.0, y los datos de entrenamiento tienen condiciones propias (CC BY 4.0, MIT y Apache-2.0) que conviene revisar antes de redistribuir o usar comercialmente.
- Idiomas: declarado solo tr y en; no hay informacion sobre castellano ni otros idiomas.
- Capacidades no documentadas: no se informa de contexto maximo, soporte de vision, audio, agentes multi-paso ni herramientas de codigo.
- Etiquetas think: el ejemplo de la model card desactiva el modo thinking (`enable_thinking=False`); no se documenta el comportamiento con el modo activado ni su formato de salida.
- Ejemplos sinteticos: el entrenamiento combina datos sinteticos con fuentes publicas; el propio autor recomienda verificar la intencion y validar argumentos antes de ejecutar cualquier llamada.

## Enlaces

- Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion con los tres checkpoints (BF16, INT8, W4W8): https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Proyecto y lecturas (turco): https://ismail-konak.com/projects/qwen-tool-calling-tr-en/
- Proyecto y lecturas (ingles): https://ismail-konak.com/en/projects/qwen-tool-calling-tr-en/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

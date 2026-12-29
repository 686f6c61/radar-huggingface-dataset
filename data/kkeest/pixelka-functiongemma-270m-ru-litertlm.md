# kkeest/pixelka-functiongemma-270m-ru-litertlm

## Resumen

Pixelka FunctionGemma 270M RU (LiteRT-LM) es un ajuste fino en ruso de `google/functiongemma-270m-it`, un modelo de 270 millones de parametros orientado a function calling, desarrollado por el usuario kkeest. El modelo se ha convertido al formato LiteRT-LM (`.litertlm`) para su ejecucion en dispositivo y se ha disenado especificamente como router de intencion de capa 0 (Layer-0 intent router) dentro de Pixelka Offline, una aplicacion basada en Flutter y en el runtime `flutter_edge_ai` / LiteRT-LM.

Su relevancia radica en el despliegue offline: con una cuantizacion `dynamic_wi8_afp32` (pesos INT8, activaciones FP32) y un tamano de repositorio de unos 0,3 GB, el modelo cabe en dispositivos con recursos limitados sin conexion a red. El caso de uso principal es la clasificacion y enrutado de llamadas a herramientas en ruso, lo que permite que aplicaciones locales decidan que funcion invocar antes de delegar en modelos mayores o en servicios externos.

La informacion disponible es limitada: no se publican datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de su procedencia de la familia Gemma 3 y de la configuracion del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 3 (modelo base `google/functiongemma-270m-it`); detalles internos no disponibles |
| Parametros totales | 270 millones (segun el identificador y el modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (prefill 256 y 1024) |
| Tipos de cuantizacion | `dynamic_wi8_afp32`: pesos INT8, activaciones FP32 |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Gemma |
| Formato de pesos | LiteRT-LM (`.litertlm`), un unico archivo de 302.809.088 bytes (~289 MiB) |
| Runtime minimo | LiteRT-LM 0.19.0 |
| Muestreo recomendado | Greedy (`temperature: 0.0`, `top_k: 1`) |
| Tokens de parada | 1 (`<eos>`), 106 (`<end_of_turn>`), 50 (`<start_function_response>`) |
| Prompt de sistema | `You are a model that can do function calling with the following functions` |
| Tipo de modelo en runtime | `function_gemma` (`use_template_for_fc_format: true`) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un modelo de 270 millones de parametros de la familia Gemma 3 especializado en function calling. Esta variante se ha ajustado en ruso y convertido al formato LiteRT-LM para ejecucion en dispositivo, lo que implica una compresion a pesos INT8 con activaciones FP32 y una ventana de contexto de 2048 tokens con prefills de 256 y 1024.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la metodologia de ajuste (SFT, RLHF, DPO u otra) ni innovaciones tecnicas adicionales. Tampoco se detalla el esquema exacto de attention, normalizacion o activaciones mas alla de lo implicito en el modelo base. Toda esta informacion debe marcarse como no disponible.

## Capacidades

- Function calling y tool calling en ruso: claves para enrutar intenciones a funciones concretas.
- Router de intencion de capa 0: clasificacion de la peticion del usuario para decidir que herramienta o modelo invocar en primer lugar.
- Generacion de texto en ruso con un unico idioma declarado.
- Ejecucion en dispositivo con LiteRT-LM, sin dependencia de red.
- Generacion determinista por defecto (greedy, `temperature: 0.0`) para resultados reproducibles en tareas de enrutado.
- Plantilla de function calling integrada (`use_template_for_fc_format: true`).
- No se mencionan capacidades multimodales (vision, audio) ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente offline en movil: el modelo decide que herramienta local invocar (calendario, notas, contactos) a partir de la peticion en ruso, sin necesidad de conexion.
- Enrutado de capa 0 en aplicaciones Flutter: se usa como primer filtro para clasificar la intencion y derivar al modelo o servicio adecuado, evitando cargar modelos mayores si la tarea es simple.
- Automatizacion de tareas del sistema en dispositivo: con 2048 tokens de contexto y function calling, permite encadenar llamadas cortas a funciones del sistema operativo.
- Clasificacion de comandos en ruso: generacion determinista (greedy) adecuada para categorizar entradas de usuario en intenciones predefinidas.
- Prototipado de asistentes de voz offline: al caber en ~289 MiB, puede integrarse en pipelines de reconocimiento y respuesta local con latencia baja.
- Investigacion sobre function calling de bajo coste: util como baseline para estudiar tecnicas de ajuste y cuantizacion en modelos de 270M para enrutado.
- Integracion en CI o entornos sin red: ejecucion local reproducible para pruebas de rutas de intencion en aplicaciones moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: el archivo pesa ~289 MiB en cuantizacion INT8/FP32, por lo que cabe en memoria de moviles modernos y dispositivos con 1 GB o mas de RAM disponible.
- GPU recomendadas: no se especifican; el objetivo es CPU/NPU en dispositivo mediante LiteRT-LM. No se ha publicado soporte o rendimiento para A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPU: no disponible; el formato `.litertlm` no esta orientado a GPU de escritorio.
- Despliegue: LiteRT-LM >= 0.19.0 es el runtime indicado. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notes |
|---|---|---|---|---|---|---|
| kkeest/pixelka-functiongemma-270m-ru-litertlm | 270M | 2048 | Ruso | Gemma | LiteRT-LM | Polvo/ajuste en ruso, oriented on-device function calling |
| google/functiongemma-270m-it | 270M | No disponible | No disponible | Gemma | Ver repositorio original | Modelo base del que deriva esta variante |
| Otros routers de intencion on-device | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la informacion |

## Limitaciones y advertencias

- No se publican benchmarks que avalen el rendimiento en tareas de function calling.
- Ventana de contexto de 2048 tokens: insuficiente para conversaciones largas o prompts extensos.
- Entrenado y validado solo para ruso; el rendimiento en otros idiomas no esta garantizado.
- Cuantizacion INT8 con activaciones FP32 puede degradar ligeramente la precision frente al modelo base.
- Riesgo de alucinacion en la generacion de nombres de funciones o argumentos, ya que no se detalla validacion sintactica.
- Licencia Gemma con sus clausulas de uso: es necesario revisar las restricciones de uso comercial y redistribucion antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion por terceros.
- Modelo muy pequeno (270M): adecuado para enrutado simple, no para tareas de razonamiento complejo o generacion larga.
- No se especifica compatibilidad con otros runtimes ni herramientas estandar (vLLM, Ollama, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/kkeest/pixelka-functiongemma-270m-ru-litertlm
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio del runtime LiteRT-LM (referenciado): no disponible como enlace en la informacion
- Aplicacion Pixelka Offline: no disponible como enlace en la informacion

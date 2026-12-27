# ArkForge/ripper-20m

## Resumen

Ripper 20M es un modelo de decision de aproximadamente 20 millones de parametros desarrollado por ArkForge. Su objetivo es responder preguntas sobre un mensaje de texto en una sola pasada, con un diseno orientado a la maxima eficiencia en tamano y rendimiento. Se apoya en la arquitectura del encoder `microsoft/MiniLM-L12-H384-uncased`, del que parte como modelo base afinado.

A diferencia de un modelo generativo convencional, Ripper no produce texto libre: evalua consultas tipificadas (`choice`, `noul`, `score`, `span`) sobre un mensaje de entrada, devolviendo probabilidades, indices seleccionados y extracciones de fragmentos. El modelo fue entrenado en su totalidad en un portatil con un coste inferior a 50 USD y un plazo de dos semanas, segun el autor.

Su relevancia actual radica en la combinacion de un tamano reducido (11,45 MB en cuantizacion 4 bits) con ejecucion en CPU x86-64 y en WebAssembly directamente en el navegador, lo que lo hace idoneo para despliegues en el borde, entornos sin GPU y aplicaciones cliente-side. La licencia Apache 2.0 y la inclusion de un paquete de entrenamiento permiten reentrenarlo o afinarlo para casos de uso concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder post-norm, 12 capas, 320 unidades ocultas, 10 cabezas de atencion (dimension de cabeza 32), FFN de 1024; arquitectura personalizada segun el autor |
| Parametros totales | Aproximadamente 20 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens para el mensaje de entrada y 256 tokens por pregunta |
| Tipos de cuantizacion | q4 (4 bits, exportacion de despliegue) y f32 (precision completa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (q4: 11,45 MB, f32: 80,19 MB) |
| Vocabulario | 20.000 tokens |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Ripper emplea una arquitectura.

El modelo base es `microsoft/MiniLM-L12-H384-uncased`, sobre el que ArkForge aplica un afinado y una arquitectura personalizada etiquetada como `custom-architecture`. La configuracion descrita por el autor es de 12 capas post-norm con 320 unidades ocultas, 10 cabezas de atencion de 32 dimensiones, una red feed-forward de 1024 unidades y un vocabulario de 20.000 tokens, lo que suma unos 20 millones de parametros.

El entrenamiento completo, desde el conjunto de datos hasta el modelo final, se realizo en un solo portatil con un coste inferior a 50 USD y dos semanas de trabajo, segun la model card. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un paquete autocontenido de entrenamiento, y el autor anima explicitamente a reentrenar y afinar el modelo para casos de uso propios.

Una caracteristica funcional relevante es que todas las preguntas se responden en una unica pasada (one pass) y no se ven entre si, es decir, cada consulta se resuelve de forma independiente sobre el mismo mensaje, sin contexto compartido entre preguntas.

## Capacidades

- Evaluacion de mensajes de texto mediante cuatro tipos de consulta: `choice` (seleccion de una opcion de una lista con probabilidades), `noul` (probabilidad de que una afirmacion sea cierta), `score` (puntuacion sobre niveles ordenados de 0 a 1) y `span` (extraccion de un fragmento del mensaje o ausencia de texto).
- Respuesta de todas las preguntas en una sola pasada, sin dependencias entre ellas.
- Extraccion de informacion estructurada con probabilidades asociadas: probabilidades por opcion, confianza e indices (`pick`, `tok`, `char`).
- Procesamiento de mensajes de hasta 1024 tokens y consultas de hasta 256 tokens.
- Registro de tokens procesados y estado de truncado (`tokens.state`, `tokens.total`, `truncated`).
- Ejecucion en backend PyTorch, en backend nativo Rust (x86-64 con AVX2 + FMA) y en WebAssembly para navegador.
- Soporte de correcciones de prototipos en tiempo de ejecucion (`protos=...`) en los backends `torch` y `numpy`, no en el backend Rust.
- Capacidad de afinado y reentrenamiento mediante el paquete `train`.
- No se documentan capacidades de generacion libre, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: usando preguntas de tipo `choice` con una lista de intenciones predefinidas, el modelo asigna probabilidades a cada opcion sobre el mensaje del usuario, lo que permite encaminar la conversacion a un departamento o flujo concreto.
- Enrutado de peticiones en aplicaciones moviles: la variante q4 (11,45 MB) se ejecuta en CPU o en el navegador via WebAssembly, permitiendo decidir a que funcion o pantalla corresponde un texto del usuario sin depender de una llamada a red.
- Extraccion de entidades por `span`: para mensajes como reservas o recordatorios, el modelo devuelve el fragmento concreto (por ejemplo, una hora) junto con su probabilidad de presencia y sus indices de token y caracter.
- Linguisticamente, analisis de sentimiento y deteccion de emociones: las preguntas `score` y `choice` permiten puntuar sentimiento en niveles ordenados o seleccionar entre categorias como `joy`, `sadness`, `anger` y `fear`.
- Filtrado y moderacion de contenido en el cliente: la consulta `noul` ofrece la probabilidad de que una afirmacion sobre el mensaje sea cierta, util para senales de urgencia o riesgo evaluadas localmente antes de enviar el texto a un servidor.
- Sistemas de formularios y encuestas en el borde: con `score` sobre niveles ordenados, el modelo puede convertir texto libre en una valoracion estructurada sin GPU y con baja latencia, al ejecutarse en un portatil o en una CPU de servidor.
- Investigacion y prototipado rapido: por su tamano reducido, su licencia Apache 2.0 y la inclusion del paquete de reentrenamiento, sirve como base para experimentos de modelos de decision reentrenados sobre datasets propios, en poca malla de datos y computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye un ejemplo de salida sobre un mensaje en concreto (probabilidades de 0,9063 para la opcion `joy` en una consulta `choice`, 0,7775 en una consulta `noul`, 0,9600 en la opcion `positive` de una consulta `score` y extraccion exacta de `7:30` en una consulta `span`), pero se trata de un ejemplo cualitativo, no de una evaluacion estandarizada.

## Requisitos de hardware

- Variante q4: 11,45 MB de pesos, inferencia en CPU x86-64 (objetivo x86-64-v3 con AVX2 y FMA) y en WebAssembly; no requiere GPU.
- Variante f32: 80,19 MB de pesos, destinada a afinado e inferencia en precision completa, por lo que conviene una GPU para entrenar o ajustar.
- Cabe en cualquier GPU de consumo, dado el tamano; el diseno esta orientado explicitamente a CPU segun las etiquetas `q4` y `cpu`.
- Opciones de despliegue: ejecucion nativa en Rust (CLI compilada con Cargo, sin binarios precompilados), wrapper de Python con backends `torch`, `numpy` y `rust`, y demo en el navegador via WebAssembly.
- Plataformas del motor Rust: Linux, Windows e Intel macOS x86-64, compilando en la plataforma destino.
- Latencia y throughput: no disponible. La model card no publica cifras de rendimiento.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan comparar el rendimiento de Ripper 20M con alternativas. Se ofrece una comparacion estructural con el modelo base y con un modelo de la misma categoria de tamano.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripper 20M | ~20 M | 1024 tokens mensaje + 256 por pregunta | Modelo de decision con consultas tipificadas (`choice`, `noul`, `score`, `span`) | Apache 2.0 | Hugging Face (ArkForge/ripper-20m), demo en navegador |
| microsoft/MiniLM-L12-H384-uncased | ~33 M | 512 tokens | Encoder para embeddings y tareas de clasificacion | Apache 2.0 | Hugging Face (modelo base de Ripper) |
| Modelos encoder de ~20-30 M para clasificacion de texto | ~20-30 M | Variable segun modelo | Clasificacion por clases fijas | Variable | No disponible en la informacion proporcionada |

La diferencia funcional clave respecto a un encoder de clasificacion al uso es el mecanismo de consulta parametrizada: Ripper admite listas de opciones, puntuaciones ordenadas y extraccion de fragmentos en una misma pasada, en lugar de una cabeza de clasificacion fija. No se dispone de mediciones que permitan afirmar superioridad de rendimiento frente a esos modelos.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (`en`); no hay datos sobre comportamiento en castellano ni en otros idiomas.
- Ventana de contexto limitada: 1024 tokens para el mensaje y 256 tokens por pregunta; los mensajes mas largos se truncan (campo `truncated`).
- Las preguntas se resuelven de forma independiente y no se ven entre si, por lo que no es posible realizar razonamiento encadenado ni consultas dependientes del resultado de otra.
- Tipo de tarea restringido: no es un modelo generativo; solo admite los cuatro tipos de consulta documentados.
- Backend Rust: no soporta correcciones de prototipos en tiempo de ejecucion (`protos=...`); para esa funcionalidad hay que usar `torch` o `numpy`.
- El motor Rust no se distribuye con binarios precompilados; hay que compilarlo localmente con Cargo en la plataforma destino (x86-64-v3 con AVX2 y FMA).
- Riesgo de alucinacion: no se documenta ninguna evaluacion; en tareas de `span` el modelo puede devolver ausencia de texto o una extraccion incorrecta, por lo que conviene acotar umbrales de confianza.
- Sesgos: no se proporciona informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero no se especifican clausulas adicionales; para servicios de consultoria o licencias especializadas el autor remite a un contacto de negocio.
- Repo con 0 descargas en el momento de la consulta y creado en diciembre de 2026: ecosistema nuevo, con soporte comunitario escaso y sin terceros que hayan publicado validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArkForge/ripper-20m
- Demo en navegador (Space): https://huggingface.co/spaces/ArkForge/ripper-20m
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Documentacion de la API: `docs/api.md` del repositorio
- Motor Rust y CLI: `engine/README.md` del repositorio
- Contacto del autor: info@arkforge.net

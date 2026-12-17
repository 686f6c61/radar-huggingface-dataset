# bing756342471/tela-studio

## Resumen

Tela - MiniMax H3 - Studio es un proyecto de interfaz grafica de escritorio, no un modelo de lenguaje. Se trata de un "centro de creacion" (创作中台) local para generacion de video e imagen que envuelve la herramienta de linea de comandos sfumato-ai/tela, la cual a su vez ejecuta el modelo MiniMax-H3. El repositorio de Hugging Face bajo el identificador `bing756342471/tela-studio` contiene los artefactos de este proyecto (15,9 GB de tamano de repo), publicado por el usuario bing756342471.

El proyecto se distribuye en dos formas: una version "sin instalacion" (免安装版) para usuarios finales, que consiste en un ZIP con el ejecutable `tela studio.exe`, la libreria CUDA y el programa principal Tela (sin modelos, que el usuario debe preparar por su cuenta, tipicamente decenas de GB), y una version de codigo fuente con la interfaz `studio/` y un script de arranque. Es un proyecto no oficial de terceros, sin afiliacion con Sfumato AI ni con MiniMax.

La relevancia de este repositorio radica en que facilita el uso local de un pipeline de generacion de video e imagen (MiniMax-H3) mediante una GUI con cola de tareas, biblioteca de obras, servidor MCP con 24 herramientas para agentes externos y asistencia de prompt mediante APIs OpenAI-compatibles. No debe confundirse con una ficha de modelo de pesos abiertos: no hay informacion sobre arquitectura, parametros ni contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es una interfaz de escritorio; el modelo subyacente es MiniMax-H3, sin detalles en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona "estrategia de cuantizacion" configurable por esquema, sin detallar tipos) |
| Idiomas soportados | No disponible (la interfaz y la documentacion estan en chino y ingles) |
| Licencia | tela-studio-license |
| Formato de pesos | No disponible (el paquete no incluye modelos; los pesos de MiniMax-H3 se preparan aparte) |

Otros datos del repositorio: ID `bing756342471/tela-studio`, autor bing756342471, 0 descargas, 1 like, pipeline no disponible, etiqueta `region:us`, creado el 2026-12-06 y actualizado el 2026-12-11, tamano del repo 15,9 GB.

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). El repositorio no contiene una model card convencional de un modelo de pesos, sino la documentacion de una aplicacion de escritorio.

La arquitectura del proyecto, segun la documentacion, es la siguiente: una interfaz Electron (ventana sin bordes, maximizado con doble clic en la barra de titulo, temas claro y oscuro) que se comunica con un backend local encargado de lanzar el programa Tela (version recomendada v0.5.17) y la libreria CUDA. El backend expone un servidor MCP por Streamable HTTP con 24 herramientas (generacion de imagen, generacion de video, cambio de personaje, esquemas, cola, estado, etc.) para que software externo y agentes puedan invocarlo. La ejecucion en GPU es serial: un solo GPU procesa las tareas en orden de envio.

El proyecto envuelve tres modos nativos de H3 para video: texto-imagen (texto a video o imagen a video con una imagen), Ref2VA (combinacion multiparametro con hasta 12 referencias de imagen, video o audio) y FL2VA (primer y ultimo fotograma, con generacion automatica de movimiento de camara y efectos de sonido). Para imagen, admite de 1 a 9 imagenes de referencia combinadas y salidas de 4 MP (2K), 8 MP (4K) y 16 MP (5K) en relaciones 9:16, 3:4, 16:9, 1:1 y 21:9. No se detalla la arquitectura interna de MiniMax-H3.

## Capacidades

- Generacion de imagen a partir de descripcion textual, con 1 a 9 imagenes de referencia, salidas de 4 MP, 8 MP y 16 MP, cinco relaciones de aspecto, soporte de LoRA y semilla aleatoria.
- Generacion de video en tres modos: texto/imagen, Ref2VA (hasta 12 referencias de imagen, video y audio) y FL2VA (primer y ultimo fotograma), con 8 relaciones de aspecto, resoluciones de 360p a 1080p y duraciones de 3 a 20 segundos, con audio estereo sincronizado.
- Cambio de personaje en video (视频换人): identifica y sustituye personas en un video de referencia con estilos realista, 3D cartoon o anime; admite referencias adicionales de ropa, objetos y escenario, vistas de tres angulos, previsualizacion rapida de 5 segundos y videos de mas de 60 segundos; la pista de audio puede bloquearse al original o regenerarse con IA.
- Servidor MCP con 24 herramientas invocables por agentes y software externo por Streamable HTTP, con autoarranque, autorecuperacion ante fallos y logs.
- Cola de tareas por lotes con ejecucion serial en una GPU, historial persistente en disco, busqueda, filtrado por estado, paginacion y regeneracion.
- Biblioteca de obras agrupada por fecha, con deteccion automatica de tipo (imagen o video) y metadatos completos por obra (modelo principal, semilla, pasos, LoRA, prompt, dimensiones, relacion de aspecto, tiempo de generacion, tamano de archivo) en archivos sidecar.
- Asistencia de prompt mediante cualquier API compatible con OpenAI (Zhipu, DeepSeek, Tongyi, OpenAI, Ollama, etc.): generacion de prompts a partir de imagenes, identificacion automatica de materiales y normalizacion de prompts de H3 en seis secciones con validacion previa al envio.
- Monitorizacion de rendimiento en la barra superior: CPU, VRAM y memoria, con sondeo cada 3 segundos y cache en el backend; modelo de GPU y estado del entorno.
- Actualizacion automatica del cliente en la version sin instalacion (descarga, descompresion, reemplazo y reinicio, con rollback si falla).

## Casos de uso

- Generacion de videos cortos para redes sociales: el modo texto/imagen con 8 relaciones de aspecto y duraciones de 3 a 20 segundos permite producir clips verticales u horizontales de forma local, sin cuentas en la nube, usando la cola de tareas para procesar lotes de prompts.
- Creacion de imagenes de producto con referencias: el soporte de 1 a 9 imagenes de referencia y salidas de hasta 16 MP en relaciones 21:9 o 1:1 encaja en flujos de diseno grafico donde se necesita mantener consistencia de estilo o de objeto entre variantes.
- Prototipado de anuncios con primer y ultimo fotograma (FL2VA): a partir de dos imagenes fijas se genera la transicion con movimiento de camara y audio, util para previsualizar storyboards antes de una produccion mayor.
- Sustitucion de personajes en metraje existente: el modulo de cambio de personaje con estilos realista, 3D o anime permite rehacer escenas con otro actor o personaje manteniendo el audio original o regenerandolo.
- Automatizacion de pipelines creativos mediante MCP: un agente externo puede invocar las 24 herramientas del servidor MCP para encadenar generacion de imagenes, videos y cambios de personaje, con las reglas de planificacion inyectadas en las respuestas de las herramientas.
- Gestion de una biblioteca de activos con trazabilidad: los archivos sidecar con modelo, semilla, pasos, LoRA, prompt y dimensiones permiten auditar y reproducir cualquier pieza generada, algo relevante en equipos con requisitos de trazabilidad.
- Asistencia de redaccion de prompts con un LLM externo: configurando una API compatible con OpenAI, el modelo de lenguaje describe imagenes de referencia y normaliza los prompts de H3 en seis secciones con validacion previa, reduciendo errores de formato en el envio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 6 GB segun la documentacion del proyecto (requisito de arranque para Windows 10/11 con GPU NVIDIA).
- VRAM para el modelo: no disponible; el paquete no incluye los pesos de MiniMax-H3, que el usuario debe preparar y que la documentacion cifra en "decenas de GB".
- GPU recomendadas: no disponible; la documentacion solo exige GPU NVIDIA y menciona la inclusion de la libreria CUDA en el paquete sin instalacion.
- Cabe en GPU de consumo: si, segun el requisito minimo de 6 GB de VRAM, aunque el rendimiento real con resoluciones de hasta 1080p y videos de 20 segundos no esta documentado.
- Opciones de despliegue: aplicacion de escritorio Electron en Windows 10/11 (version sin instalacion con `tela studio.exe` o version de codigo fuente con `启动Tela创作中台.bat`), con backend Tela (v0.5.17 recomendada) y servidor MCP por Streamable HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pipeline.
- Latencia y throughput: no disponibles. La documentacion menciona una "previsualizacion rapida de 5 segundos" para el cambio de personaje y ejecucion serial en una sola GPU, sin cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de MiniMax-H3 frente a alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo de pesos: es una interfaz de escritorio de terceros, no oficial, sin afiliacion con Sfumato AI ni con MiniMax.
- La licencia es `tela-studio-license`, cuyo texto no se proporciona; no se puede confirmar si permite uso comercial. Habria que consultar el archivo de licencia del repositorio antes de cualquier despliegue en produccion.
- Los pesos del modelo MiniMax-H3 no se incluyen y deben obtenerse por separado; sus condiciones de uso son independientes de las de esta interfaz.
- La asistencia de prompt con LLM externo envia imagenes de referencia y capturas de video al proveedor configurado (Zhipu, DeepSeek, Tongyi, OpenAI, Ollama, etc.), lo que implica salida de datos a terceros; para identificacion visual se requiere un modelo con capacidad de vision.
- Dependencia de Windows 10/11 y de GPU NVIDIA; no se documenta soporte para Linux, macOS ni aceleradores distintos de CUDA.
- La ejecucion es serial en una sola GPU, lo que limita el throughput en cargas por lotes.
- El proyecto se encuentra en desarrollo activo (version v1.3.0 del cliente, v0.5.17 del motor Tela recomendado) y la documentacion esta principalmente en chino.
- No hay informacion sobre sesgos, tasas de alucinacion, calidad de generacion ni evaluaciones cuantitativas del modelo subyacente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bing756342471/tela-studio
- Repositorio GitHub del proyecto (releases v1.3.0): https://github.com/hb88888888/Tela-MinimaxH3-Studio/releases/tag/v1.3.0
- Motor Tela (sfumato-ai/tela): https://github.com/sfumato-ai/tela
- Modelo MiniMax-H3 (MiniMax-AI): https://github.com/MiniMax-AI/MiniMax-H3

# ganzoai/tinyasr-models

## Resumen

`ganzoai/tinyasr-models` es un repositorio espejo (mirror) de los ficheros del sistema TinyASR, un conjunto de modelos de reconocimiento automatico del habla (ASR) que el motor Ganzo instala en tiempo de ejecucion. No es un modelo unico, sino una coleccion de 38 reconocedores que cubren 78 espacios de idioma, distribuidos en formato ONNX y con un total de 1,6 GB en el repositorio.

El origen de los ficheros es el proyecto upstream `dkaraush/tinyasr`, fijado a la revision `c2e03f26442ab2e4b9e14c3919a85eede2f86d84`. El repositorio incluye un `manifest.json` con la revision de origen y el SHA-256 de cada fichero, de modo que el motor Ganzo valida cada descarga antes de cargarla. Esta verificacion por integridad es el principal motivo de que exista el espejo: garantizar que los artefactos servidos coinciden exactamente con los esperados.

La relevancia del paquete radica en su perfil de despliegue: modelos ASR ligeros en ONNX, pensados para instalarse bajo demanda segun el idioma de la interfaz, sin necesidad de descargar la totalidad del catalogo. La model card no documenta arquitectura, parametros ni datos de entrenamiento, por lo que buena parte de las especificaciones tecnicas no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedores ASR en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 78 espacios de idioma (cobertura por reconocedor; sin listado detallado) |
| Licencia | gpl-3.0 en el repositorio espejo; el autor declara origen Apache-2.0 en el proyecto upstream |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los reconocedores: no se indica si se trata de transformers encoder-decoder, modelos CTC, arquitecturas convolucionales o combinaciones hibridas, ni el numero de parametros de cada uno. El unico dato estructural es que los artefactos se distribuyen en formato ONNX, lo que facilita la inferencia portable en CPU y GPU sin depender de un framework de entrenamiento concreto.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio, ni sobre etapas de ajuste fino o alineacion. El paquete se organiza en 38 reconocedores que dan servicio a 78 espacios de idioma, y la seleccion se realiza por el idioma de la interfaz, instalando un unico pack cada vez. El repositorio incorpora `manifest.json` con la revision upstream y hashes SHA-256 por fichero, verificados por el motor Ganzo antes de la carga.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante 38 reconocedores especializados.
- Cobertura de 78 espacios de idioma, seleccionables segun la configuracion de idioma de la interfaz.
- Distribucion en ONNX, apta para ejecucion en entornos sin GPU dedicada.
- Verificacion de integridad de cada fichero mediante SHA-256 declarado en `manifest.json`.
- Instalacion selectiva de un unico pack por vez, lo que reduce el espacio en disco requerido frente a la descarga completa del catalogo.
- No se dispone de informacion sobre soporte de puntuacion, diarizacion, timestamps, traduccion, tool calling ni otras capacidades adicionales.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el motor instala el pack del idioma de la interfaz y transcribe en local con modelos ONNX, evitando el envio de audio a servicios en la nube.
- Subtitulado de contenido audiovisual: los reconocedores por idioma permiten generar subtitulos en el idioma de la interfaz sin depender de APIs externas.
- Aplicaciones de escritorio con dictado por voz: al ser paquetes ONNX ligeros, encajan en clientes de escritorio que necesitan ASR embebido sin requisitos de GPU.
- Procesamiento por lotes de archivos de audio en servidor: la carga mediante ONNX Runtime permite integrar la transcripcion en pipelines de datos sin infraestructura de entrenamiento.
- Asistentes de accesibilidad para personas con dificultades motoras: el modelo cubre el reconocimiento de voz local y la seleccion por idioma de forma automatica.
- Verificacion de integridad en despliegues corporativos: el `manifest.json` con SHA-256 permite auditar que los ficheros servidos coinciden con la revision `c2e03f26442ab2e4b9e14c3919a85eede2f86d84` del upstream antes de cargarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El formato ONNX permite ejecucion en CPU; el tamano del repositorio completo es de 1,6 GB, aunque solo se instala un pack por vez.
- GPU recomendadas: no disponible. No se especifican modelos de GPU soportados ni requisitos minimos.
- Ejecucion en GPU consumer: probable en CPU sin GPU dedicada, dado el formato ONNX, pero no hay confirmacion en la documentacion proporcionada.
- Opciones de despliegue: ONNX Runtime como runtime natural; el motor Ganzo gestiona la instalacion y verificacion de los packs. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| ganzoai/tinyasr-models | Espejo de 38 reconocedores ASR | 78 espacios de idioma | ONNX | gpl-3.0 en el espejo; origen Apache-2.0 | Verificacion SHA-256 por fichero; instalacion selectiva por idioma |
| Whisper (OpenAI) | Modelo unico multi-idioma | 99 idiomas | safetensors, GGUF, ONNX | MIT | Referencia comun en ASR; no disponible en la informacion proporcionada como comparacion oficial |
| wav2vec2 (Meta) | Modelo unico | multi-idioma (variantes) | safetensors | MIT / Apache-2.0 (segun variante) | No disponible en la informacion proporcionada |

La comparativa se limita a la categoria funcional, ya que la model card no aporta metricas ni parametros que permitan una confrontacion cuantitativa.

## Limitaciones y advertencias

- La informacion disponible no detalla la arquitectura, el tamano de los modelos ni el rendimiento; cualquier evaluacion cuantitativa requiere consultar el proyecto upstream.
- El repositorio es un espejo de terceros: la procedencia y la actualizacion dependen de `dkaraush/tinyasr` en la revision fijada.
- Existe una discrepancia de licencia: el repositorio de Hugging Face declara gpl-3.0, mientras que la model card afirma que el codigo y los ficheros del upstream son Apache-2.0. Debe verificarse antes de un uso comercial.
- La licencia GPL-3.0 del espejo puede imponer obligaciones de copyleft a quien redistribuya los ficheros; conviene revisar el uso previsto con asesoramiento legal.
- No se documentan sesgos, tasas de alucinacion ni limitaciones por idioma de los reconocedores.
- Solo se instala un pack a la vez, elegido por el idioma de la interfaz; escenarios con multiples idiomas simultaneos no estan cubiertos por esta descripcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ganzoai/tinyasr-models
- Proyecto upstream TinyASR: https://github.com/dkaraush/tinyasr
- Revision fijada del upstream: `c2e03f26442ab2e4b9e14c3919a85eede2f86d84`
- Manifest de integridad: `manifest.json` dentro del repositorio de Hugging Face

# manateelazycat/PP-OCRv6-Runtime

## Resumen

PP-OCRv6-Runtime es un repositorio de artefactos de despliegue preparados por el usuario manateelazycat para ejecutar los modelos de reconocimiento óptico de caracteres (OCR) de la familia PaddleOCR PP-OCRv6 sobre hardware NVIDIA Jetson. No contiene un modelo entrenado propio, sino imagenes Docker precargadas y cachés de motores TensorRT en FP16, generadas a partir de los modelos ONNX oficiales PP-OCRv6 Tiny, Small y Medium publicados por PaddlePaddle bajo licencia Apache-2.0.

El repositorio cubre dos plataformas concretas: AGX Orin (Jetson Linux R36.4.3, TensorRT 10.7, arquitectura SM87) y AGX Thor (Jetson Linux R39.2.0, TensorRT 10.16.2, CUDA 13.2, SM110), en la version de runtime 0.1.12. Su relevancia reside en que evita al desarrollador tener que compilar y optimizar manualmente los motores TensorRT en cada dispositivo, un proceso lento y sensible a las versiones exactas de CUDA, TensorRT y del propio runtime.

El repositorio ocupa 1,3 GB e incluye ocho archivos comprimidos con sus sumas SHA256 documentadas en `checksums.json`. Es un artefacto de infraestructura, no un modelo con pesos publicados directamente en el hub: las imagenes de runtime contienen las dependencias de inferencia pero no los pesos ONNX, que el instalador descarga por separado desde PaddlePaddle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (motores TensorRT FP16 derivados de modelos PP-OCRv6 Tiny, Small y Medium; la arquitectura interna de la red OCR no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision para OCR, no de lenguaje) |
| Tipos de cuantizacion | FP16 (motores TensorRT); los ONNX originales se distribuyen aparte |
| Idiomas soportados | No disponible |
| Licencia | other (el repositorio no relicencia los archivos de terceros; los pesos derivan de PP-OCRv6 con licencia Apache-2.0 y las dependencias de runtime conservan sus licencias, incluida la de NVIDIA) |
| Formato de pesos | Cachés de motor TensorRT (no safetensors ni GGUF); los ONNX se descargan por separado desde PaddlePaddle |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de PP-OCRv6; lo que describe es el pipeline de despliegue. Se parte de los modelos ONNX oficiales PP-OCRv6 en sus variantes Tiny, Small y Medium, publicados por PaddlePaddle, y se compilan a motores TensorRT en precision FP16 especificos para cada plataforma. Se generan seis cachés de motor separadas (tres variantes de modelo por dos plataformas) y dos imagenes Docker de runtime, una por target de hardware.

La innovacion practica es la reproducibilidad del despliegue: cada caché esta ligada a la identidad exacta de la imagen de runtime y a la version de TensorRT y CUDA del dispositivo, de modo que el autor advierte explicitamente de que no deben mezclarse targets de hardware ni versiones de runtime. El repositorio incluye `checksums.json` con los tamanos y digests SHA256 de los ocho archivos publicados para verificar la integridad antes de importar. No se proporciona informacion sobre datos de entrenamiento, numero de tokens ni procesos de ajuste (RLHF/DPO), ya que el entrenamiento corresponde a PaddlePaddle y no a este repositorio.

## Capacidades

- Reconocimiento optico de caracteres (OCR) mediante los modelos PP-OCRv6 en variantes Tiny, Small y Medium, con distinto equilibrio entre precision y coste computacional.
- Inferencia acelerada por hardware en NVIDIA Jetson AGX Orin y AGX Thor gracias a los motores TensorRT en FP16.
- Despliegue reproducible mediante imagenes Docker precargadas con las dependencias de inferencia.
- Verificacion de integridad de los artefactos mediante sumas SHA256 documentadas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo thinking: el alcance es exclusivamente OCR.
- El soporte multilingue depende de los modelos PP-OCRv6 subyacentes y no se detalla en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivos edge: el runtime permite ejecutar OCR sobre imagenes de documentos directamente en una Jetson AGX Orin o Thor, sin depender de conectividad ni de servidores externos, aprovechando los motores TensorRT precompilados.
- Lectura de matriculas o senalizacion en vision por computador embebida: la variante Tiny ofrece el menor coste computacional para tareas de OCR en tiempo real dentro de pipelines de video sobre Jetson.
- Procesamiento de formularios y facturas en oficina: la variante Medium, con mayor capacidad, se emplearia cuando la precision de reconocimiento prima sobre la latencia, en un servidor edge con AGX Thor.
- Extraccion de texto en sistemas de archivo y gestion documental: el runtime se integra como servicio Docker en la infraestructura existente y procesa lotes de imagenes escaneadas.
- Prototipado rapido en robótica e IoT industrial: al estar las dependencias empaquetadas, el equipo evita la compilacion manual de TensorRT y puede validar el OCR en el dispositivo en minutos.
- Despliegue de flotas de dispositivos homogeneos: al exigir que cada caché coincida con la identidad de hardware y runtime, el repositorio encaja en flotas con una unica configuracion de Jetson Linux y TensorRT, donde la verificacion SHA256 garantiza artefactos identicos.
- Investigacion en OCR comparativo: permite medir el rendimiento de las tres variantes PP-OCRv6 (Tiny, Small, Medium) sobre el mismo hardware con motores optimizados de forma uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni throughput para ninguna de las tres variantes ni para las dos plataformas.

## Requisitos de hardware

- Plataformas soportadas exclusivamente: NVIDIA Jetson AGX Orin (Jetson Linux R36.4.3, TensorRT 10.7, SM87) y NVIDIA Jetson AGX Thor (Jetson Linux R39.2.0, TensorRT 10.16.2, CUDA 13.2, SM110).
- No es compatible con GPU de escritorio ni con GPUs consumer (RTX 4090, etc.): los motores TensorRT estan compilados para las arquitecturas SM87 y SM110 de Jetson y no son portables a otras.
- VRAM estimada: no disponible. El repositorio pesa 1,3 GB, pero ese tamano incluye imagenes Docker y seis cachés de motor, no la huella de inferencia en memoria.
- Despliegue mediante imagenes Docker precargadas (runtime 0.1.12); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Verificacion obligatoria de tamano y SHA256 antes de importar; no mezclar targets de hardware ni versiones de runtime.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Plataformas | Licencia | Disponibilidad |
|---|---|---|---|---|
| PP-OCRv6-Runtime (este repositorio) | Imagenes Docker y cachés TensorRT FP16 | Jetson AGX Orin y AGX Thor | other (pesos derivados Apache-2.0) | Hugging Face, 0 descargas |
| Modelos PP-OCRv6 oficiales (PaddlePaddle) | Pesos ONNX | Multiples (se compilan a medida) | Apache-2.0 | Hugging Face / PaddlePaddle |
| Otros runtimes TensorRT para OCR en Jetson | No disponible | No disponible | No disponible | No disponible |

La comparacion con modelos de lenguaje no procede: este repositorio es un artefacto de despliegue de OCR, no un modelo generativo. Frente a los ONNX oficiales de PaddlePaddle, la ventaja es la optimizacion y el empaquetado listos para usar; la desventaja es la rigidez de plataforma y version.

## Limitaciones y advertencias

- No es un modelo entrenado ni publica pesos propios: es un conjunto de artefactos de despliegue. Quien busque un modelo OCR reutilizable debe acudir a los PP-OCRv6 oficiales de PaddlePaddle.
- Acoplamiento estricto a hardware y versiones: cada caché solo funciona con su plataforma y su imagen de runtime exactas; mezclar targets o versiones produce fallos.
- Licencia "other": el autor no relicencia los archivos de terceros; los pesos derivan de PP-OCRv6 (Apache-2.0) y las dependencias de runtime conservan sus licencias, incluidas las de NVIDIA. Es necesario revisar cada licencia antes de un uso comercial.
- Sin datos de rendimiento ni de precision publicados: no hay benchmarks que permitan comparar las variantes Tiny, Small y Medium en estas plataformas.
- Idiomas soportados no documentados; dependen de los modelos PP-OCRv6 subyacentes.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: no aplica en el sentido de los modelos generativos, pero el OCR puede producir errores de reconocimiento cuya tasa no se documenta.
- Las imagenes de runtime no incluyen los pesos ONNX; es necesario descargarlos aparte desde PaddlePaddle, lo que anade un paso de red al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/PP-OCRv6-Runtime
- Modelos PP-OCRv6 oficiales de PaddlePaddle: no disponible en la informacion proporcionada (el repositorio indica que el instalador los descarga desde PaddlePaddle, sin enlace concreto)
- Documentacion de PaddleOCR: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Archivo de sumas de verificacion: `checksums.json` dentro del repositorio

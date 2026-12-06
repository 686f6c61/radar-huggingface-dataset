# Lucasgitguy-co/Photo-Layer-1-GGUF

## Resumen

Photo-Layer-1-GGUF es la version cuantizada en formato GGUF del modelo Photo-Layer-1, un modelo de segmentacion de imagen especializado en matting (extraccion de mascaras alfa) y descomposicion en capas de fotografias. Lo desarrolla el autor independiente Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo resuelve un problema clasico de vision por computador: separar un objeto (o un primer plano) del fondo y generar una mascara de opacidad por pixel, devolviendo ademas las capas de primer plano y fondo.

A diferencia de los modelos de lenguaje, este es un modelo de vision de proposito especifico con tan solo 7.987.390 parametros (unos 8 millones), lo que lo situa en la categoria de modelos ligeros. El repositorio GGUF ocupa 0.1 GB, lo que refleja su reducido tamano. La model card indica que la arquitectura no puede ejecutarse con llama.cpp, y que la inferencia se realiza mediante un runtime propio en MLX (`photo_runtime.py`) que carga tanto los checkpoints originales como los archivos GGUF.

Su relevancia es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a flujos de trabajo de edicion fotografica y generacion de capas. Es util para quien necesite un matting ligero ejecutable en local con MLX (entorno Apple Silicon) y no requiera un modelo de segmentacion de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision para matting y descomposicion en capas (detalle de capas no disponible) |
| Parametros totales | 7.987.390 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la model card) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. Se sabe que el modelo recibe un tensor de imagen en formato MLX float32 con forma [batch, height, width, 3] con valores en el rango 0..1 y devuelve tres salidas: logits de la mascara (matte), primer plano (foreground) y fondo (background). El runtime de referencia es `photo_runtime.py`, que ejecuta la red completa en MLX y requiere el paquete `gguf` para cargar los pesos cuantizados.

El repositorio incluye dos checkpoints entrenados, ubicados en `local/` y `modal/`, y un archivo `validation.json` que compara cada exportacion (GGUF, MLX) con el modelo original en PyTorch. La carpeta `calibration/` documenta que calibracion aplica a este repositorio, y `training/` explica el proceso de entrenamiento y el fine-tuning. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo de vision de este tipo). El autor publica herramientas de calibracion en el repositorio `lvw-calibrate`.

## Capacidades

- Matting de imagen: genera una mascara alfa por pixel para separar primer plano y fondo.
- Descomposicion en capas: devuelve de forma conjunta la mascara, el primer plano y el fondo.
- Segmentacion de imagen (pipeline declarado: image-segmentation).
- Ejecucion en local mediante MLX, orientada a hardware Apple Silicon.
- Carga de pesos cuantizados en GGUF a traves del runtime propio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No es compatible con llama.cpp.

## Casos de uso

- Edicion fotografica con capas: usar la mascara y las capas de primer plano y fondo para separar sujetos y recomponer la imagen en un editor, aprovechando la salida triple del modelo.
- Eliminacion o sustitucion de fondos: la mascara alfa permite reemplazar el fondo de retratos o productos de forma automatica en un pipeline de procesado por lotes.
- Generacion de assets para diseno grafico: extraer recortes con transparencia para su uso en maquetas o composiciones, dado el reducido tamano del modelo (8 M de parametros).
- Prototipado en local sobre Apple Silicon: el runtime MLX permite iterar rapidamente en un Mac sin depender de servicios en la nube.
- Preprocesado para otros modelos de vision: generar mascaras que alimenten etapas posteriores de segmentacion o edicion generativa.
- Automatizacion de catalogos de producto: procesar imagenes de e-commerce para aislar el objeto y estandarizar fondos, con la ventaja de que el modelo cabe holgadamente en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona un archivo `validation.json` que compara las exportaciones GGUF y MLX con el modelo original en PyTorch, pero no se proporcionan cifras de metricas como IoU, SAD o MSE.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8 M de parametros y pesos GGUF, el modelo ocupa del orden de decenas de MB, y el repositorio completo pesa 0.1 GB.
- GPU recomendadas: el runtime de referencia es MLX, por lo que el entorno objetivo son los chips de Apple (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA.
- Cabe en cualquier GPU consumer y en equipos con memoria unificada de gama Apple; el cuello de botella sera la resolucion de la imagen, no el modelo.
- Opciones de despliegue: runtime propio `photo_runtime.py` con MLX y el paquete `gguf`. llama.cpp no puede ejecutar esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de matting ligeros ni datos de rendimiento que permitan una comparacion rigurosa con alternativas como los modelos de matting clasicos o los segmentadores de proposito general.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La model card no documenta sesgos, composicion del dataset ni evaluacion de robustez; el riesgo de sesgo en la segmentacion (por ejemplo, en tonos de piel o tipos de imagen) es desconocido.
- No ejecutable con llama.cpp; requiere el runtime MLX propio, lo que limita el despliegue a entornos Apple Silicon.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni soporte multilingue.
- No se especifican los niveles de cuantizacion GGUF incluidos ni la perdida de calidad asociada; conviene consultar `validation.json` antes de usarlo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Version MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/photo-layer-model
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate

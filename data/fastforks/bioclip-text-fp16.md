# fastforks/bioclip-text-fp16

## Resumen

`fastforks/bioclip-text-fp16` es una conversion a precision mixta (FP16) del checkpoint original `imageomics/bioclip`, un modelo de vision-lenguaje desarrollado por el Imageomics Institute y colaboradores para tareas de biologia y biodiversidad. La conversion la realiza el proyecto FastForks sin reentrenamiento: los vectores y tensores sensibles a la precision se mantienen en FP32, mientras que los embeddings de tokens de texto se almacenan en FP16 porque el runner de CUDA los convierte antes de usarlos.

El objetivo de esta version es reducir el peso en disco y la descarga del checkpoint original de 598,60 MB a 300,07 MB (aproximadamente la mitad), manteniendo salidas identicas al modelo fuente en inferencia CUDA FP16. Es relevante para desarrolladores que despliegan BioCLIP en entornos con limitaciones de almacenamiento o ancho de banda, y que necesitan clasificacion zero-shot de imagenes o busqueda imagen-texto en dominios biologicos.

Este repositorio contiene unicamente los pesos convertidos del encoder de texto; no incluye datos de entrenamiento ni el indice de texto completo para busqueda taxonomica, que se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo CLIP (OpenCLIP 4.3.0 como referencia de salidas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (embeddings de tokens de texto) y FP32 (vectores y tensores sensibles a la precision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo `bioclip-text-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es BioCLIP, un modelo de vision-lenguaje basado en la arquitectura CLIP de OpenCLIP, orientado a representaciones de imagenes y texto en el dominio de la biologia y la biodiversidad. Esta version concreta no ha sido reentrenada: es una conversion de precision del checkpoint original `imageomics/bioclip` realizada por FastForks el 17 de diciembre de 2026.

La conversion aplica FP16 a los embeddings de tokens de texto y mantiene en FP32 los vectores y los tensores sensibles a la precision. Segun la model card, en una NVIDIA RTX 5060 Ti cada modo de ejecucion (portable y kernels) produjo tensores materializados y salidas de referencia identicos al cargar los checkpoints fuente y convertido para inferencia CUDA FP16. La validacion reporta 400 tensores y 1 llamada de referencia en modo portable, y 352 tensores y 1 llamada de referencia en modo kernels.

## Capacidades

- Clasificacion zero-shot de imagenes: se le proporcionan los nombres candidatos y el modelo puntua su correspondencia con la imagen.
- Busqueda imagen-texto y texto-imagen mediante embeddings conjuntos.
- Generacion de embeddings de imagen y de texto con OpenCLIP 4.3.0 como referencia.
- Aplicaciones en dominios biologicos y de biodiversidad, dada la naturaleza del modelo base BioCLIP.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling ni capacidades de agente.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Clasificacion taxonomica zero-shot de fotografias de campo: se pasan al modelo las especies candidatas como etiquetas de texto y se obtiene la puntuacion de similitud con la imagen, sin necesidad de reentrenar un clasificador por especie.
- Busqueda de imagenes en repositorios de biodiversidad: se indexan los embeddings de imagen y se consultan con descripciones en lenguaje natural para localizar especimenes o habitats concretos.
- Etiquetado asistido de grandes volumenes de imagenes biologicas: el modelo genera embeddings que se usan para agrupar o prefiltrar imagenes antes de la revision humana.
- Sistemas de monitorizacion de fauna en camaras trampa: clasificacion zero-shot de las capturas para filtrar especies de interes en pipelines de vision por computador.
- Herramientas de educacion y divulgacion cientifica: busqueda imagen-texto sobre colecciones de historia natural para identificar organismos a partir de descripciones.
- Despliegue en entornos con almacenamiento limitado: la version FP16 reduce el checkpoint a 300,07 MB, adecuada para edge devices o contenedores con cuotas de disco estrictas donde el checkpoint original de 598,60 MB no cabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia de salidas entre el checkpoint fuente y el convertido en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti (400 tensores y 1 llamada de referencia en modo portable; 352 tensores y 1 llamada de referencia en modo kernels).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint convertido ocupa 300,07 MB en disco, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: la model card valida el modelo en una NVIDIA RTX 5060 Ti; no se documentan otras GPU.
- Cabe en GPU consumer: si, segun la validacion con RTX 5060 Ti.
- Opciones de despliegue: runner de FastForks (libreria `fastforks`), con modos portable y kernels; el modelo base es compatible con OpenCLIP 4.3.0 como referencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/bioclip-text-fp16 | no disponible | no disponible | Equivalente al checkpoint fuente en CUDA FP16 (validado en RTX 5060 Ti) | MIT | Hugging Face, 0 descargas, 0 likes |
| imageomics/bioclip (original) | no disponible | no disponible | Referencia de salidas | MIT | Hugging Face |
| Otros modelos CLIP de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint original, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: no ha sido reentrenado y su comportamiento depende integramente del checkpoint original `imageomics/bioclip`.
- El repositorio contiene solo los pesos del encoder de texto; el indice de texto completo para busqueda taxonomica se distribuye por separado.
- No incluye datos de entrenamiento; las licencias de las fotografias originales son independientes de la licencia MIT del checkpoint.
- Para precision completa debe usarse el checkpoint original.
- Requiere una version de FastForks que liste este archivo en la model card; una descarga CUDA FP16 nueva selecciona esta copia automaticamente y FastForks obtiene los archivos complementarios por separado.
- El modelo no esta pensado para generacion de texto, razonamiento ni tareas de agente.
- Riesgo de alucinacion en clasificacion zero-shot cuando las etiquetas candidatas no cubren la clase real de la imagen.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/bioclip-text-fp16
- Modelo base: https://huggingface.co/imageomics/bioclip
- Checkpoint fuente: https://huggingface.co/imageomics/bioclip/resolve/ce901ab3c6a913f9e9ef94ce6d27761069f4f01c/open_clip_pytorch_model.bin
- README del modelo base: https://huggingface.co/imageomics/bioclip/blob/ce901ab3c6a913f9e9ef94ce6d27761069f4f01c/README.md
- Aviso de copyright original: https://raw.githubusercontent.com/Imageomics/bioclip/fe4bd610759e03a4235dd5ff4651e5c6ed37f41a/LICENSE
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/b4c50e7a3b2d0773a4b055c273dc20f98d2e35f8/tools/convert_fp16.py
- Licencia de la conversion (Apache-2.0): LICENSE-conversion (referenciada en el repositorio)

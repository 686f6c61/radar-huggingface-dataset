# dentis3248/Bad-UnCensoring_v1

## Resumen

Bad-UnCensoring_v1 es un conjunto de checkpoints experimentales de visión por computador publicados por el usuario dentis3248 en Hugging Face, orientados a la detección y restauración de regiones censuradas en imágenes y vídeos (mosaicado, desenfoque y pixelado de texto, rostros y, ocasionalmente, objetos). No es un modelo único, sino una colección de entrenamientos independientes: modelos generales de imagen, modelos de recortes de texto, un modelo de rostros, un modelo multi-fotograma para vídeo y lectores de texto mosaicado en vídeos con desplazamiento.

El autor lo describe explícitamente como un trabajo amateur ("it's an ok de-censoring model", "mine is also inaccurate"), entrenado en una GPU de portátil RTX 4090 durante aproximadamente una o dos semanas en sesiones intermitentes. El repositorio ocupa 1,0 GB e incluye tanto pesos (`best.pt`, `last.pt` por carpeta) como scripts de inferencia (`infer.py`, `infer_video.py`, `read_mosaic.py`).

Es relevante ahora por su carácter poco habitual: se trata de un proyecto de des-censurado de imágenes publicado con licencia CC0-1.0, sin restricciones de uso comercial declaradas por el autor, y con código y pesos abiertos. Su valor es más documental y experimental que de producción: el propio autor reconoce que los resultados son irregulares y que no debe depositarse demasiada confianza en ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de PyTorch; la model card no especifica la arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato `.pt` (PyTorch) sin versiones cuantizadas publicadas |
| Idiomas soportados | no disponible (el modelo opera sobre imagenes; la model card no declara idiomas) |
| Licencia | cc0-1.0 |
| Formato de pesos | PyTorch (`.pt`); checkpoints `best.pt` y `last.pt` por carpeta |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de red de los checkpoints. Lo que sí documenta es la organización del repositorio en entrenamientos separados, cada uno con su propio conjunto de datos y objetivo: `runs/` (modelo general de imagen original), `runs_overnight/` (modelo general entrenado con distintos efectos de desenfoque y censura y escenas de texto), `runs_clip/` (modelo general entrenado con fotogramas de vídeo y texto sintético), `runs_text_crops/` y `runs_text_crops_v2/` (modelos de recortes de texto, el segundo actualizado), `runs_web_faces/last.pt` (modelo de rostros entrenado con imágenes de rostros generadas), `runs_multi/` (modelo multi-fotograma para texto en vídeos con desplazamiento), `runs_mosaic/` y `runs_mosaic_v2/` (lectores de texto mosaicado en desplazamiento, el segundo actualizado), `runs_panel/` (lector de texto mosaicado ajustado a un diseño de chat concreto), `runs_real/` (otro modelo general experimental) y `runs_charrec/` y `runs_charrec2/` (checkpoints experimentales de reconocimiento de caracteres).

El entrenamiento se realizó en una GPU de portátil RTX 4090, con sesiones de aproximadamente 6 horas de trabajo seguidas de unas 19 horas de entrenamiento, a lo largo de una o dos semanas, con una pausa de alrededor de un mes. El autor menciona que el portátil se sobrecalentó y sufrió BSOD durante el entrenamiento. No se reportan cifras de tokens, composición del dataset, técnicas de RLHF/DPO ni innovaciones técnicas. Tampoco se documenta métrica de validación concreta más allá de la existencia de un "validation score" del entrenador que determina el `best.pt`.

## Capacidades

- Detección de regiones censuradas en imágenes: localiza zonas con mosaicado, desenfoque o pixelado.
- Clasificación del efecto aplicado sobre la región censurada y estimación de su intensidad.
- Restauración aproximada de la imagen en la región afectada, incluyendo texto, rostros y, en ocasiones, objetos.
- Combinación de múltiples posiciones extraídas de un vídeo con desplazamiento compatible para estimar texto pixelado.
- Restauración de rostros de forma irregular: según el autor, a veces apenas modifica el mosaico, a veces produce un rostro parcialmente correcto y a veces se equivoca.
- Procesamiento multi-fotograma de vídeo mediante `infer_video.py` y el checkpoint `runs_multi/best.pt`.
- Lectura de texto mosaicado en vídeos con desplazamiento mediante `read_mosaic.py`, con checkpoints ajustados a un diseño de chat concreto.
- Reconocimiento de caracteres en fase experimental (`runs_charrec/`, `runs_charrec2/`), sin integración con `infer.py`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Auditoría de material propio censurado: recuperar parcialmente texto pixelado en capturas o vídeos propios para verificar contenido antes de republicarlo, usando `infer.py` con `runs_text_crops_v2/best.pt` sobre recortes de la zona afectada.
- Reconstrucción de texto en vídeos de desplazamiento: extraer múltiples fotogramas de un vídeo y aplicar `infer_video.py` con `runs_multi/best.pt` para combinar información de posiciones distintas y estimar caracteres pixelados.
- Investigación sobre límites de la restauración de censura: usar los distintos checkpoints como línea base experimental para medir cuánta información recupera realmente un modelo de este tipo frente a la censura aplicada, comparando `runs/`, `runs_overnight/` y `runs_real/`.
- Análisis forense preliminar de capturas: aplicar el modelo de rostros (`runs_web_faces/last.pt`) para obtener una aproximación grosera a la zona facial y decidir si merece la pena un análisis manual posterior, asumiendo que el resultado puede ser incorrecto.
- Evaluación de robustez de pipelines de censura: comprobar si el mosaicado o desenfoque aplicado por un sistema propio resiste el intento de restauración con este modelo, para ajustar la intensidad de la censura.
- Docencia y demostración técnica: ilustrar en un taller o artículo cómo funcionan los modelos de de-censurado y por qué sus resultados son poco fiables, usando el código y los checkpoints como ejemplo reproducible sin coste de licencia (CC0-1.0).
- Lectura de chat mosaicado con `read_mosaic.py` y `runs_panel/best.pt`: solo aplicable a vídeos con el diseño de chat concreto al que se ajustó el checkpoint, y requiriendo modificaciones para otros formatos según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (PSNR, SSIM, exactitud de OCR, etc.) ni comparaciones numéricas con otros modelos. El autor ofrece únicamente valoraciones cualitativas: describe el modelo como "inaccurate" pero "slightly better than the online website ones I've tried", y afirma que sobre alucinaciones el comportamiento típico es no hacer nada, dar un resultado aceptable o agudizar y estirar texto pixelado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,0 GB, por lo que cada checkpoint individual es sustancialmente menor, pero no se documenta el tamaño de cada uno ni su huella en memoria.
- GPU recomendadas: el autor entrenó en una GPU de portátil RTX 4090, lo que indica que el entrenamiento cabe en una GPU consumer de gama alta; no se indican requisitos mínimos de inferencia.
- Cabe en GPU consumer: sí, según la evidencia indirecta del entrenamiento en una RTX 4090 de portátil; no se especifica si funciona en GPU de gama media o en CPU.
- Opciones de despliegue: el repositorio proporciona scripts de inferencia en Python (`infer.py`, `infer_video.py`, `read_mosaic.py`) que requieren Python, PyTorch, NumPy, Pillow, OpenCV y wordfreq, más FFmpeg para exportar vídeo. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bad-UnCensoring_v1 (dentis3248) | Coleccion de checkpoints de restauracion de censura en imagen y video | 1,0 GB | no aplica | no disponible | CC0-1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en el material proporcionado. El autor menciona de forma genérica "online website ones" y "website ai image generation unblur slop" como referencia cualitativa, sin nombres, versiones ni cifras, por lo que no pueden incluirse en una comparativa técnica.

## Limitaciones y advertencias

- Precisión muy limitada: el propio autor declara que el modelo es inexacto y que no debe generarse expectativas altas ("I don't think anyone should get their hopes up for this").
- Restauración de rostros altamente irregular: puede no modificar el mosaico, producir un rostro parcialmente correcto o equivocarse por completo.
- Lectores de texto mosaicado ajustados a formatos concretos: `runs_panel/` se entrenó para un diseño de chat específico y probablemente necesite cambios para otros vídeos.
- Checkpoints de reconocimiento de caracteres en estado experimental y sin integración con el script de inferencia principal.
- Riesgo de artefactos: el autor señala que en modelos posteriores el resultado puede ser texto pixelado agudizado y estirado, que no corresponde al contenido original.
- Sesgos conocidos: no disponibles; no se documenta composición del conjunto de entrenamiento ni evaluación de sesgos.
- Idiomas: no disponibles; no se declara qué alfabetos o idiomas se han entrenado ni con qué cobertura.
- Licencia CC0-1.0: sin restricciones de uso comercial declaradas por el autor, que responde a la pregunta sobre uso comercial con "Sure man". Aun así, conviene verificar que el uso previsto del modelo sea legal en la jurisdicción correspondiente, dado que la finalidad del modelo es revertir censura aplicada por terceros.
- Uso en producción: no recomendado sin validación propia; no hay métricas, ni pruebas automatizadas, ni mantenimiento garantizado (el autor indica que no planea nuevas versiones salvo que consiga mejor hardware).
- Calidad del código y de la documentación: repositorio personal con instrucciones informales y dependencias no fijadas en versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dentis3248/Bad-UnCensoring_v1
- Descarga mediante CLI: `hf download dentis3248/Bad-UnCensoring_v1 --local-dir .\Bad-UnCensoring_v1`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

# larsbackup/wam_extra_outputs

## Resumen

`larsbackup/wam_extra_outputs` no es un modelo de lenguaje, sino un repositorio de artefactos de investigacion (8,76 GB, 62.721 ficheros) asociado al proyecto "wam", centrado en el sesgo de supervivencia de los world models de conduccion autonoma: los modelos entrenados con datos mayoritariamente de conduccion segura rara vez predicen una colision. El repositorio empaqueta, en tres ficheros tar, las salidas de lineas laterales y experimentos auxiliares que no entraron en el articulo final.

El contenido principal son fotogramas generados por modelos publicos de conduccion (Epona, DrivingWorld) sobre 300 eventos de test en escenas CARLA controladas del municipio Town13, y fotogramas generados por modelos de video (Vista, GEM) sobre 700 ventanas de accidente de los conjuntos MM-AU (CAP-DATA y DADA-2000). Se incluyen tambien reconstrucciones via tokenizer o autoencoder de video, bancos de latentes de una prueba de recuperacion descartada, estadisticas FID de calidad de pixel y salidas de un juez de colisiones basado en Qwen2.5-VL (3B y 7B).

Es relevante ahora porque documenta de forma reproducible el comportamiento de world models de conduccion ante situaciones de riesgo, y porque expone material auxiliar (evaluacion de calidad, calibracion en bucle cerrado, jueces VLM) que habitualmente no se publica. No debe confundirse con los pesos del modelo, que residen en `larsbackup/wam_weights`, ni con los datos CARLA, que estan en `larsbackup/wam_carla_*`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos mixtos: CC BY-NC 4.0 para fotogramas derivados de MM-AU; licencia CARLA para los de simulacion) |
| Formato de pesos | no aplica; ficheros `.tar` con fotogramas `.jpg`, JSON y estadisticas |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino salidas de inferencia de terceros. Los fotogramas de `x7e` provienen de Epona y DrivingWorld, evaluados sobre los 300 eventos de test de Town13 (`e7_Town13_...`), en los que el vehiculo lider y el ego frenan de forma aleatoria. Para cada modelo y peticion se generan variantes con dos plantillas de velocidad fijas (`*_t0`, `*_t1`), con las poses registradas del ego (`*_own`, un control que ve el desenlace), con el futuro real pasado solo por el tokenizer (`*_recon`), y una variante nativa de Epona con 10 fotogramas de contexto y el perfil de velocidad comandado del evento. Cada evento tiene su carpeta con fotogramas `gNN.jpg` y una tira resumen `strip.jpg`.

Los fotogramas de `pixelwm` provienen de Vista y GEM sobre 700 ventanas de accidente MM-AU, con variantes a velocidad constante y con la accion ejecutada (350 ventanas cada una) y reconstrucciones via autoencoder de video (`vae_recon`). El resto de carpetas recoge material auxiliar: estadisticas de caracteristicas Inception para FID (`pixel_quality`), bancos de latentes de una prueba de recuperacion descartada sobre escenas HUGSIM (`wajepa_gs`), benchmarks de velocidad y puntuaciones de calibracion de una ejecucion en bucle cerrado (`px_closed`), salidas de Qwen2.5-VL 3B y 7B como juez de colisiones (`x3_vlm`) y una primera ejecucion reducida de `pixelwm` (`pixelwm_smoke`).

## Capacidades

- No es un modelo ejecutable: no genera texto, codigo ni respuestas. Es un corpus de artefactos para analisis offline.
- Fotogramas de world models de conduccion (Epona, DrivingWorld) sobre escenas CARLA controladas con frenada aleatoria del lider y del ego.
- Fotogramas de modelos de video (Vista, GEM) sobre ventanas de accidente de MM-AU (CAP-DATA, DADA-2000).
- Reconstrucciones controladas: futuro real pasado por el tokenizer del modelo (`*_recon`) y por el autoencoder de video (`vae_recon`), utiles como linea base.
- Metricas de calidad de imagen: estadisticas de caracteristicas Inception para FID de fotogramas reales, reconstruidos y generados.
- Puntuaciones de calibracion y benchmarks de velocidad de una ejecucion en bucle cerrado con modelos de pixel.
- Salidas de un juez de colisiones basado en Qwen2.5-VL (3B y 7B) sobre fotogramas generados.
- Manifiesto completo (`manifest.tsv.gz`, con ruta, bytes y tar de cada fichero) y sumas de verificacion (`SHA256SUMS.txt`).

## Casos de uso

- Auditoria del sesgo de supervivencia en world models: comparar los fotogramas generados por Epona y DrivingWorld en los eventos `e7_Town13_...` frente a las reconstrucciones `*_recon` para medir si el modelo reproduce la frenada o predice una colision.
- Evaluacion de calidad visual de modelos generativos de conduccion: reutilizar las estadisticas FID de `pixel_quality` como referencia para calcular distancias entre fotogramas reales, reconstruidos y generados en nuevos experimentos.
- Analisis de sensibilidad a la accion: contrastar las variantes `*_constant` y `*_executed` de Vista y GEM sobre las mismas 350 ventanas de MM-AU para aislar el efecto de la condicion de control.
- Validacion de jueces VLM: usar las salidas de Qwen2.5-VL 3B y 7B de `x3_vlm` como punto de partida para calibrar un clasificador de colisiones sobre fotogramas generados.
- Reproducibilidad de resultados descartados: los bancos de latentes de `wajepa_gs` y los benchmarks de `px_closed` permiten reconstruir pruebas que no llegaron al articulo y evitar repetir ejecuciones costosas.
- Docencia e investigacion en simulacion CARLA: los fotogramas de Town13 con perfiles de velocidad fijos sirven como material de referencia para cursos sobre world models y evaluacion en bucle abierto.
- Construccion de pipelines de evaluacion: el manifiesto y las sumas SHA256 facilitan la integracion del corpus en herramientas de verificacion y en procesos de descarga selectiva por carpeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye estadisticas FID y puntuaciones de calibracion en `pixel_quality` y `px_closed`, pero la model card no proporciona los valores numericos.

## Requisitos de hardware

- Almacenamiento: 8,76 GB para los tres tar; se recomienda espacio adicional para descomprimir (los 62.721 ficheros ocupan mas que el archivo comprimido).
- VRAM: no aplica para el repositorio en si; el consumo depende del modelo que se use para analizar los fotogramas (por ejemplo, Qwen2.5-VL 3B o 7B para tareas de juicio visual).
- GPU recomendadas: no disponible para el corpus; para el juez VLM citado, una RTX 4090 o A100 es suficiente segun el tamano (3B o 7B).
- Cabe en GPU de consumo: si, para el analisis con modelos pequenos; el corpus es de CPU y disco.
- Despliegue: no aplica a este repositorio; los pesos del proyecto estan en `larsbackup/wam_weights` y los datos CARLA en `larsbackup/wam_carla_*`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| `larsbackup/wam_extra_outputs` | Artefactos auxiliares del proyecto wam (fotogramas, FID, latentes, salidas VLM) | 8,76 GB | other (mixta) | Investigacion |
| `larsbackup/wam_weights` | Pesos ajustados del proyecto wam | no disponible | no disponible | Inferencia |
| `larsbackup/wam_carla_*` | Datos de simulacion CARLA | no disponible | licencia CARLA | Entrenamiento y evaluacion |

No se dispone de informacion sobre otros repositorios de artefactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede invocarse para inferencia ni genera respuestas; es un corpus de ficheros para analisis offline.
- Licencia mixta y restrictiva: los fotogramas derivados de MM-AU conservan CC BY-NC 4.0 (solo investigacion no comercial); los de CARLA se rigen por la licencia de CARLA. El uso comercial requiere revision legal caso por caso.
- Los modelos que produjeron los fotogramas (Vista, GEM, Epona, DrivingWorld, Qwen2.5-VL) son de terceros, con sus propias licencias, y no se incluyen en el repositorio.
- Algunos JSON pequenos contienen rutas absolutas del servidor original; son solo procedencia y no deben interpretarse como configuracion reutilizable.
- Se excluyeron logs por rango, ficheros marcadores, bytecode Python y una copia de `pytorch-fid` con sus pesos Inception; hay que instalar `pytorch-fid` por separado para reproducir las metricas FID.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validacion por terceros.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no deben inferirse cifras de rendimiento a partir del contenido.
- El sesgo de supervivencia que motiva el proyecto sigue presente en los datos: los modelos evaluados se entrenaron con conduccion mayoritariamente segura y su prediccion de colisiones es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/wam_extra_outputs
- Pesos del proyecto: https://huggingface.co/larsbackup/wam_weights
- Datos CARLA: https://huggingface.co/larsbackup/wam_carla_weights (referencia generica; la model card cita `larsbackup/wam_carla_*`)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repos de codigo ni demos.

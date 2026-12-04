# fomofo/cvpr-fm-challenge-docker

## Resumen

`fomofo/cvpr-fm-challenge-docker` no es un modelo de lenguaje, sino un contenedor Docker autocontenido que empaqueta la solucion ganadora del reto CVPR 2026 CT Foundation Model Challenge, tarea 1 (linear probing), alojado en Codabench. Lo desarrolla el usuario `fomofo` y esta pensado para extraer caracteristicas de imagenes de tomografia computarizada (CT) y aplicar cabezas de clasificacion lineal sobre 17 objetivos clinicos distintos. Es, por tanto, un artefacto de evaluacion reproducible, no un modelo conversacional: no procesa texto ni genera lenguaje.

Tecnicamente, el contenedor integra pesos de dos modelos base fusionados: `fomofo/tap-ct-b-3d`, un modelo 3D especifico de CT, y `cclaess/SPECTRE-Large`, un foundation model de imagen medica. La imagen incluye tanto los pesos como las cabezas de linear probe ya entrenadas, y no realiza llamadas de red en tiempo de ejecucion. Su relevancia radica en que demuestra un pipeline completo de evaluacion de foundation models medicos sobre datos CT reales, con inferencia GPU obligatoria y un formato de salida estandarizado (HDF5 con la clave `y_hat`).

El repositorio pesa 9,4 GB e incluye la imagen comprimida `fomofo_alldata_lp.tar.gz` de 8,8 GB. La licencia es CC-BY-4.0 y la pipeline declarada es `image-classification`. No se dispone de informacion sobre parametros, contexto ni idiomas, ya que el modelo no opera sobre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fusion de modelos base: `tap-ct-b-3d` y `SPECTRE-Large`; probablemente transformer 3D para CT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa un caso CT por invocacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos empaquetados dentro de imagen Docker (`fomofo_alldata_lp.tar.gz`, 8,8 GB); salida en HDF5 (`.h5`) y `.pth` para cabezas |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. Por los tags y los modelos base se infiere una fusion (`base_model_relation: merge`) entre `fomofo/tap-ct-b-3d`, un modelo 3D para tomografia computarizada, y `cclaess/SPECTRE-Large`, un foundation model de imagen medica. El contenedor resultante se emplea para extraer un vector de caracteristicas por caso CT y aplicar cabezas de linear probe entrenadas para 17 objetivos. El tag `distillation` sugiere que el proceso de entrenamiento pudo incluir destilacion, aunque no se especifican detalles.

No se dispone de informacion sobre numero de tokens, composicion del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de vision). El codigo de entrenamiento esta publicado en el repositorio de GitHub `nki-radiology/cvpr-challenge-vfm-2026`, que es la fuente principal para reconstruir el pipeline.

## Capacidades

- Extraccion de caracteristicas de imagenes CT 3D: procesa un caso `.nii.gz` por invocacion y genera un vector de caracteristicas en un fichero `.h5` con la clave `y_hat`.
- Clasificacion lineal (linear probing) sobre 17 objetivos clinicos mediante cabezas `.pth` incluidas en la imagen.
- Soporte opcional de mascara de primer plano (foreground mask) para restringir el analisis a la region de interes, mediante la variable de entorno `MASKS_DIR`.
- Inferencia autocontenida: no realiza llamadas de red en tiempo de ejecucion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Evaluacion reproducible de foundation models de CT: el contenedor permite a organizadores y participantes reproducir exactamente la submission ganadora del reto, comparando resultados sobre el mismo pipeline de extraccion y linear probe.
- Investigacion en imagen medica: sirve como punto de partida para extraer representaciones de estudios CT y entrenar clasificadores ligeros sobre ellas, sin necesidad de reentrenar el modelo base.
- Benchmarking de modelos de CT: al estandarizar la salida (vector de caracteristicas + cabezas), facilita comparaciones objetivas entre arquitecturas candidatas.
- Prototipado de pipelines clinicos: un equipo puede integrar el contenedor en un flujo de preprocesado para obtener caracteristicas y alimentar modelos posteriores de analisis.
- Docencia y divulgacion: ejemplo real de como empaquetar un modelo medico en Docker con GPU para garantizar reproducibilidad en publicaciones.
- Validacion de infraestructura: permite probar entornos con GPU (drivers, CUDA, Docker) antes de desplegar pipelines mas complejos, dado que la imagen es autocontenida y determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la submission gano la tarea 1 (linear probing) del CVPR 2026 CT Foundation Model Challenge, pero no se incluyen metricas numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la imagen requiere GPU y se ejecuta con `-m 32G` de memoria del contenedor, lo que sugiere un consumo de memoria considerable.
- GPU recomendadas: no especificadas; el comando de ejemplo usa `--gpus "device=0"`, por lo que se asume una GPU con soporte CUDA (A100, H100 o similar para produccion).
- Cabe en GPU de consumo: no confirmado; dado el tamano de los modelos base fusionados y el requisito de memoria, es probable que requiera GPUs de gama alta, pero no hay datos para afirmarlo.
- Opciones de despliegue: Docker con soporte GPU (`docker load` + `docker container run --gpus`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (foundation models de CT empaquetados como contenedor). Los modelos base citados (`fomofo/tap-ct-b-3d` y `cclaess/SPECTRE-Large`) son los unicos referenciados, pero no se ofrecen sus especificaciones ni metricas para comparar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni genera contenido; cualquier uso conversacional es inadecuado.
- Requiere GPU: la model card indica explicitamente que se necesita GPU, lo que limita su despliegue en entornos sin acelerador.
- Procesa un unico caso CT por invocacion: no esta disenado para lotes grandes ni para streaming.
- Dependencia de formato de entrada: espera ficheros `.nii.gz` en `inputs/`; otros formatos no estan soportados segun la documentacion.
- Sin informacion sobre sesgos: no se documentan sesgos de poblacion, equipo de adquisicion ni protocolos clinicos, lo que es un riesgo en contexto medico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones clinicas deben validarse externamente; el modelo no sustituye el juicio medico.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de los modelos base (`tap-ct-b-3d` y `SPECTRE-Large`) antes de un despliegue productivo.
- Sin mantenimiento declarado: creado y actualizado el mismo dia (2026-12-01), sin garantias de soporte futuro.

## Enlaces

- Hugging Face: https://huggingface.co/fomofo/cvpr-fm-challenge-docker
- Competicion en Codabench: https://www.codabench.org/competitions/12650/
- Codigo de entrenamiento (GitHub): https://github.com/nki-radiology/cvpr-challenge-vfm-2026
- Modelo base `fomofo/tap-ct-b-3d`: https://huggingface.co/fomofo/tap-ct-b-3d
- Modelo base `cclaess/SPECTRE-Large`: https://huggingface.co/cclaess/SPECTRE-Large

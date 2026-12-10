# mxk1998/RoboDemo-Docker

## Resumen

RoboDemo-Docker es un artefacto de distribucion (una imagen Docker de Linux amd64) que empaqueta el entorno de evaluacion reproducible del proyecto RoboDemo, un sistema de investigacion en robotica orientado a politicas de imitacion y prediccion de acciones a partir de video humano. No se trata de un modelo de lenguaje: el repositorio contiene el entorno fijado de Python, CUDA y PyTorch junto con el codigo fuente del simulador Imitator Game, mientras que los pesos de los modelos y los activos del dataset se montan por separado. Lo desarrolla el equipo del proyecto RoboDemo (cuenta de Hugging Face mxk1998) y se asocia al paper arXiv:2611.32256.

La relevancia de esta ficha es acotada: el artefacto sirve para que terceros reproduzcan la evaluacion de los cinco checkpoints publicados (full50, c30, c45, c15 y c15-wo) sin reconstruir manualmente un entorno CUDA/PyTorch/Triton. La imagen omite las descargas de la fase de compilacion y las herramientas del compilador CUDA, pero conserva el compilador de C que necesita Triton. El repositorio ocupa 17,6 GB y acumula 15 descargas y 0 likes en el momento de la consulta.

Conviene subrayar que la model card describe una imagen de contenedor, no un modelo con parametros, contexto o licencia de pesos propia. Por tanto, la mayoria de los campos de especificacion habituales (parametros totales, longitud de contexto, cuantizacion, idiomas) no son aplicables o no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplicable (imagen Docker de evaluacion; el sistema RoboDemo usa un encoder temporal y Qwen3-VL-4B-Instruct como componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplicable |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (upstream-component-licenses; enlace a NOTICE.md del repositorio GitHub) |
| Formato de pesos | imagen Docker en tar.gz (robodemo-evaluation-cu124-amd64.tar.gz); los checkpoints se montan aparte como pytorch_model.pt |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | mxk1998/RoboDemo-Docker |
| Autor | mxk1998 |
| Pipeline declarado | robotics |
| Tamano del repositorio | 17,6 GB |
| Plataforma | Linux amd64 |
| Version | v0.1-evaluation (20 de noviembre de 2026) |
| Entorno | Python/CUDA 12.4/PyTorch fijados; Triton incluido |
| Descargas / likes | 15 / 0 |
| Fecha de creacion | 2026-11-19 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de un modelo, sino la construccion de una imagen de contenedor. La imagen se genera a partir de un Dockerfile reproducible mantenido en GitHub (rama v0.1-evaluation) y contiene el entorno fijado de Python, CUDA y PyTorch, el codigo fuente del simulador Imitator Game y el codigo del encoder temporal. La imagen de runtime excluye las descargas de la fase de compilacion y las herramientas del compilador CUDA, pero mantiene el compilador de C necesario para Triton.

El ecosistema RoboDemo evalua politicas de robotica sobre el dataset IG-10K-Dataset y el simulador ManiSkill, con cinco variantes de checkpoint (full50, c30, c45, c15 y c15-wo). Los activos compartidos incluyen IG-10K-Dataset/, maniskill/, Qwen3-VL-4B-Instruct/, vjepa2-ac-vitg.pt y checkpoints/. La preparacion de activos se realiza con scripts/prepare_assets.py usando perfiles (por ejemplo, smoke o evaluation). La validacion publicada de la version v0.1-evaluation incluye 113 tests de regresion de CPU por variante de politica ejecutados dentro de una copia recien importada de la imagen, ademas de una comprobacion de entorno GPU y el ejemplo publicado de prediccion de acciones de Full50.

## Capacidades

- Ejecucion reproducible de evaluaciones de politica robotica sobre el simulador Imitator Game y tareas de ManiSkill.
- Evaluacion de cinco checkpoints distintos (full50, c30, c45, c15 y c15-wo) con el mismo entorno fijado.
- Prediccion de acciones a partir de video humano (ejemplo minimo validado en H200).
- Recuperacion de referencias a partir de medios crudos en CPU (ejemplo minimo validado).
- Renderizado Vulkan/OptiX dentro del contenedor, con descubrimiento de Vulkan y runtime OptiX proporcionados por el host.
- Soporte de ejecucion con Docker Engine mas NVIDIA Container Toolkit y, alternativamente, con Apptainer sin demonio de Docker.
- Ejecucion multi-GPU mediante workers por GPU (recomendacion de un worker en 32 GB o dos en 80 GB).
- Comprobacion de entorno mediante environments/check_environment.py --assets.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues propias de este artefacto.

## Casos de uso

- Reproduccion de resultados del paper: un investigador descarga la imagen, monta los activos con el perfil evaluation y ejecuta scripts/evaluate/c15-single.sh para replicar las metricas publicadas de un checkpoint concreto.
- Verificacion de integridad del entorno: el comando check_environment.py --assets permite confirmar que CUDA, PyTorch, Triton y los activos montados son compatibles antes de lanzar una evaluacion costosa.
- Evaluacion comparativa de checkpoints: sustituir c15 por full50, c30, c45 o c15-wo en el mismo script permite comparar variantes bajo un entorno identico, reduciendo la varianza por diferencias de dependencias.
- Pruebas de humo (smoke test): con --task-level L0_TwoRobotFoldTowel-v1 --max-episodes 1 y el perfil smoke se valida el pipeline completo en pocos minutos antes de escalar al plan de pruebas completo.
- Despliegue en clusters sin Docker: mediante la guia de importacion y lanzamiento con Apptainer se ejecuta la misma imagen en notebooks gestionados o entornos HPC donde no hay demonio de Docker.
- Dimensionado de recursos: las mediciones en H200 (21,38 GiB de memoria pico de proceso en un episodio Full50 de 500 pasos) sirven para planificar workers por GPU en hosts de 32 GB u 80 GB.
- Integracion en CI: los informes container-check.json, container-regression.json y container-gpu-validation.json permiten automatizar la validacion de nuevas compilaciones de la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta resultados de validacion del contenedor:

| Prueba | Entorno | Resultado |
|---|---|---|
| Tests de regresion de CPU (v0.1-evaluation) | Copia recien importada de la imagen | 113 tests por variante de politica, superados |
| Tests de CPU (imagen original del 19 de noviembre) | Compilacion limpia | 100 tests por variante, superados |
| Episodio Full50 de 500 pasos | H200, Apptainer 1.5.5-1, driver NVIDIA 570.195.03 | 500 llamadas de politica, 499 actualizaciones de memoria, tarea completada, 21,38 GiB de memoria pico de proceso |
| Comprobacion de entorno GPU | Apptainer | Superada |
| Ejemplo de prediccion de acciones Full50 | H200 | Superado |
| Ejemplo de recuperacion de referencias en CPU | CPU | Superado |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; la medicion publicada es de 21,38 GiB de memoria pico de proceso en un episodio Full50 de 500 pasos en H200.
- GPU recomendadas: H200 para las pruebas publicadas; la guia de escalado recomienda un worker en GPUs de 32 GB o dos workers en GPUs de 80 GB.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el renderizado requiere Vulkan y runtime OptiX proporcionados por el host.
- Despliegue: Docker Engine con NVIDIA Container Toolkit o Apptainer 1.5.5-1 (sin demonio de Docker). Tambien se ofrece un docker-compose.yml en environments/.
- Almacenamiento: la imagen descomprimida requiere espacio en disco adicional al archivo tar.gz; la descarga por streaming evita conservar una segunda copia del archivo.
- Latencia y throughput: no disponibles; solo se documenta que un episodio Full50 de 500 pasos se completo con exito en H200.
- Requisito de host: el driver NVIDIA, el descubrimiento de Vulkan y el runtime OptiX los aporta el host; no se debe instalar un driver de kernel dentro de la imagen. Si el host expone OptiX por separado, deben mantenerse juntos libnvoptix.so.1 y nvoptix.bin y usarse la anulacion de montaje documentada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye artefactos comparables de evaluacion de robotica ni datos de otros contenedores de referencia.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni responde a prompts; es una imagen de evaluacion para un pipeline de robotica.
- La licencia es "other" con nombre upstream-component-licenses; el uso comercial queda sujeto a los terminos de los componentes upstream recogidos en NOTICE.md, que no se detallan en la informacion disponible.
- Los pesos de los modelos y los activos del dataset no se incluyen en la imagen; deben montarse por separado, lo que anade pasos de preparacion y posibles errores de configuracion.
- La ejecucion con Docker Engine mas NVIDIA Container Toolkit no se probo en el host de validacion GPU; las pruebas GPU se realizaron con Apptainer.
- El renderizado depende de Vulkan y OptiX del host; discrepancias de driver o de runtime pueden impedir la ejecucion.
- La validacion GPU publicada cubre un unico episodio Full50 de 500 pasos; no se documenta comportamiento a mayor escala ni en otras tareas.
- No se dispone de datos de sesgos, alucinacion ni cobertura idiomatica porque el artefacto no es un modelo generativo.
- El numero de descargas (15) y la ausencia de likes indican una adopcion muy limitada; la comunidad de soporte es reducida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mxk1998/RoboDemo-Docker
- Paper: https://arxiv.org/abs/2611.32256
- Notas de la version: https://github.com/robodemo-2027/RoboDemo/releases/tag/v0.1-evaluation
- Archivos versionados: https://huggingface.co/mxk1998/RoboDemo-Docker/tree/v0.1-evaluation
- Pagina del proyecto: https://robodemo-2027.github.io/
- Codigo y releases: https://github.com/robodemo-2027/RoboDemo/releases
- Coleccion de checkpoints: https://huggingface.co/collections/mxk1998/robodemo-6afc7693656d0965ce5466bc
- Aviso de licencias: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/NOTICE.md
- Guia de Apptainer: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/docs/apptainer.md
- Preparacion de datos: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/docs/data-preparation.md
- Escalado de evaluacion: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/docs/evaluation-scaling.md
- Guia de entorno: https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/environments
- Dockerfile: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/environments/Dockerfile
- Runtime OptiX independiente: https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/environments#standalone-optix-runtime
- Ejemplos minimos: https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/examples#run-the-examples-in-docker
- Validacion de la release: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/docs/validation/20261120-release.json
- Informe de entorno CPU: https://huggingface.co/mxk1998/RoboDemo-Docker/blob/main/container-check.json
- Informe de tests de CPU: https://huggingface.co/mxk1998/RoboDemo-Docker/blob/main/container-regression.json
- Informe de validacion GPU: https://huggingface.co/mxk1998/RoboDemo-Docker/blob/main/container-gpu-validation.json

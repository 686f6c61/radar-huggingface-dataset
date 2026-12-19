# gavinlaw/judge-audit-rl-offsite-runtime

## Resumen

`gavinlaw/judge-audit-rl-offsite-runtime` no es un modelo de lenguaje, sino un paquete de runtime empaquetado como repositorio de Hugging Face. Contiene un archivo `runtime.tgz` (0,6 GB) con las dependencias que necesitan los trabajos Q1 del proyecto judge-audit-rl para ejecutarse sobre la imagen oficial `docker.io/vllm/vllm-openai` en su version 0.32.0, sin modificar la imagen base. El job desempaqueta el archivo en su propio directorio de salida.

El paquete agrupa cuatro componentes: una base de usuario de Python (`PYTHONUSERBASE`) con peft 0.22.0, Playwright 1.44.0 y otros paquetes del lado del entrenador ausentes en la imagen; Chromium para Playwright 1.44.0; las librerias y fuentes del sistema que Chromium necesita (libnss3, libnspr4, atk, cups, extensiones X11 y fuentes), extraidas de paquetes de Ubuntu 24.04; y las paginas de tareas de MiniWoB++ en el commit 7fd85d71 (licencia MIT).

Su relevancia es operativa: permite reproducir un entorno de evaluacion de agentes web (MiniWoB++ con Playwright/Chromium) y de entrenamiento (peft) sobre vLLM sin reconstruir la imagen Docker. No incluye pesos de ningun modelo, por lo que no es utilizable como modelo generativo por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un paquete de runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (cada componente conserva su propia licencia) |
| Formato de pesos | no disponible; artefacto `runtime.tgz` (0,6 GB) con manifiesto `runtime.members.sha256` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni codigo de entrenamiento. Es un contenedor de dependencias para ejecutar trabajos de evaluacion y entrenamiento sobre una imagen vLLM concreta (`docker.io/vllm/vllm-openai@sha256:befccf0e7e4089aa23926bb6f887a85c0d46c2a99e6de5c5ffdf5cb7957c5b34`, vLLM 0.32.0).

La estructura interna es la siguiente:

| Directorio | Contenido | Origen |
|---|---|---|
| `pyuser/` | Base de usuario Python (`PYTHONUSERBASE`): peft 0.22.0, Playwright 1.44.0 y otros paquetes del lado del entrenador | PyPI |
| `ms-playwright/` | Chromium para Playwright 1.44.0 | Descarga de navegador de Playwright |
| `sys/` | Librerias y fuentes que necesita Chromium (libnss3, libnspr4, atk, cups, extensiones X11, fuentes) | Archivo de Ubuntu 24.04 |
| `miniwob-plusplus/` | Paginas de tareas de MiniWoB++ en el commit 7fd85d71 | github.com/Farama-Foundation/miniwob-plusplus (MIT) |

Integridad: el sha256 de `runtime.tgz` es `5b3f5fdb7d076f6da253ccaa08dc4b5289c41d8a46b4cdff1e1bd7c8435e1027` y `runtime.members.sha256` lista cada miembro con su hash. Los ficheros de copyright de los paquetes de Ubuntu estan en `sys/usr/share/doc/`.

## Capacidades

- No es un modelo generativo: no tiene capacidades de generacion de texto, razonamiento, codigo ni vision.
- Proporciona un entorno Python con peft 0.22.0 para tecnicas de ajuste fino eficiente en parametros (LoRA y similares) sobre modelos servidos por vLLM.
- Proporciona Playwright 1.44.0 junto con Chromium y sus dependencias de sistema para automatizacion de navegador headless.
- Incluye las paginas de MiniWoB++ (commit 7fd85d71) para evaluar agentes en tareas web sinteticas.
- No soporta tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento por si mismo; esas capacidades dependerian del modelo que se sirva en la imagen vLLM subyacente.
- Se distribuye como archivo comprimido que el job desempaqueta en su directorio de salida, sin alterar la imagen Docker base.

## Casos de uso

- Evaluacion de agentes web en MiniWoB++: el paquete incluye las paginas de tareas y un Chromium funcional, de modo que un job puede lanzar episodios de MiniWoB++ con Playwright sin instalar navegador ni librerias del sistema en tiempo de ejecucion.
- Ajuste fino con peft sobre un modelo servido por vLLM: `pyuser/` aporta peft 0.22.0 y el resto de dependencias del entrenador ausentes en la imagen oficial, lo que permite ejecutar LoRA/QLoRA en el mismo contenedor que sirve el modelo.
- Reproducibilidad de experimentos: el manifiesto `runtime.members.sha256` y el sha256 del tarball permiten verificar que el entorno de evaluacion es identico entre ejecuciones, algo critico en auditorias de jueces automaticos.
- Despliegue en clusters con imagenes inmutables: al no modificar la imagen `vllm-openai`, se puede usar en entornos donde no se permite reconstruir imagenes o donde el registro solo admite imagenes firmadas.
- Integracion en pipelines de CI de investigacion: un job descarga `runtime.tgz`, lo desempaqueta en su directorio de salida y ejecuta pruebas de agente sin privilegios de root para instalar paquetes del sistema.
- Entornos sin acceso a PyPI ni a los repositorios de Ubuntu en tiempo de ejecucion: todas las dependencias (ruedas de Python, Chromium, librerias de sistema, fuentes y paginas de tareas) viajan dentro del tarball, lo que permite ejecucion offline una vez descargado.
- Auditoria de jueces automaticos: el nombre del proyecto (judge-audit-rl) sugiere el uso de este runtime para ejecutar trabajos de evaluacion de jueces con modelos RL; el paquete aporta el sustrato de navegador y entrenamiento necesario para esos jobs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica al paquete en si; depende del modelo que se sirva en la imagen vLLM subyacente (vLLM 0.32.0).
- GPU: no especificadas en la informacion disponible. El runtime no impone requisitos de GPU propios; los requisitos vendran del modelo cargado en vLLM.
- GPU de consumo: no disponible.
- Almacenamiento: el tarball ocupa 0,6 GB; el espacio en disco tras desempaquetar (incluido Chromium y las librerias de sistema) sera mayor, aunque no se indica la cifra exacta.
- Opciones de despliegue: la imagen base es `docker.io/vllm/vllm-openai` (vLLM 0.32.0); el runtime se desempaqueta en el directorio de salida del job. No se mencionan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles; dependen del modelo servido por vLLM y del hardware.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni tokenizador, por lo que no puede usarse para inferencia por si solo.
- Licencia `other`: cada componente conserva su propia licencia (PyPI, Playwright, paquetes de Ubuntu 24.04 y MiniWoB++ MIT). Es necesario revisar los ficheros de copyright en `sys/usr/share/doc/` y las licencias de los paquetes de PyPI antes de un uso comercial o de redistribucion.
- Dependencia fuerte de la imagen base: el runtime esta pensado para la imagen `vllm-openai` en su version 0.32.0 con el digest indicado; cambios de version o de digest pueden romper la compatibilidad de las librerias de sistema y de Python.
- Tamano del repositorio (0,6 GB) y descargas registradas (0) y likes (0): no hay evidencia de uso o validacion por parte de la comunidad en el momento de la consulta.
- Fecha de creacion y actualizacion (2026-12-19): el repositorio es muy reciente y no se dispone de historial de mantenimiento.
- Idiomas no disponibles: no se declara ningun idioma soportado.
- Riesgo de seguridad: incluye un navegador Chromium y librerias de sistema extraidas de paquetes de Ubuntu; conviene verificar los sha256 de `runtime.members.sha256` antes de ejecutarlo en produccion.
- No se documentan pruebas de rendimiento ni de estabilidad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gavinlaw/judge-audit-rl-offsite-runtime
- Imagen base vLLM: https://hub.docker.com/r/vllm/vllm-openai (digest `sha256:befccf0e7e4089aa23926bb6f887a85c0d46c2a99e6de5c5ffdf5cb7957c5b34`, vLLM 0.32.0)
- MiniWoB++: https://github.com/Farama-Foundation/miniwob-plusplus (commit 7fd85d71, licencia MIT)
- Playwright: https://playwright.dev/
- peft: https://pypi.org/project/peft/ (version 0.22.0)

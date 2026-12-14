# JymNils/sdcpp-cuda-sm75

## Resumen

`JymNils/sdcpp-cuda-sm75` no es un modelo de IA generativa en sentido estricto, sino un paquete de binarios precompilados para Linux x86_64 de `stable-diffusion.cpp` (el proyecto de `leejet`), compilados con soporte CUDA exclusivamente para la arquitectura NVIDIA Turing (`sm_75`), lo que cubre GPUs como la Tesla T4 habitual en entornos de Google Colab. El repositorio contiene los ejecutables `sd-cli` (interfaz de linea de comandos para generacion de imagen y video, con soporte declarado para Ideogram 4.6 dev) y `sd-server` (servidor HTTP con interfaz web integrada).

El problema que resuelve es practico: `stable-diffusion.cpp` no distribuye binarios CUDA oficiales para `sm_75`, y compilarlos en cada sesion de Colab o en una maquina con T4 consume tiempo y requiere toolchain CUDA. Este repo ofrece el build ya hecho, de aproximadamente 0,3 GB, con licencia MIT, para descargar y ejecutar directamente.

Su relevancia es acotada y muy especifica: sirve a quien quiera correr modelos de difusion (Stable Diffusion, FLUX, SDXL, Ideogram y similares) sobre GPUs Turing sin compilar, pero no aporta pesos de modelo ni codigo fuente. El commit upstream de referencia es `master-1243-999f489-1-g40ed8c4` (`40ed8c4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de binarios CUDA de `stable-diffusion.cpp`, no un modelo de red neuronal) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (los formatos de cuantizacion los soporta la herramienta upstream, no este repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; los artefactos son ejecutables ELF (`sd-cli`, `sd-server`) para Linux x86_64 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado: el repositorio empaqueta artefactos compilados. El build se realizo con `-DSD_CUDA=ON` y `-DCMAKE_CUDA_ARCHITECTURES=75` en modo `Release`, sobre Linux x86_64 (Ubuntu / runtime de Google Colab), tomando como fuente el commit `40ed8c4` de `leejet/stable-diffusion.cpp`.

Los dos binarios incluidos son `sd-cli`, que expone generacion de imagen y video y escalado (upscaling) por linea de comandos, y `sd-server`, que levanta un servidor HTTP con interfaz web. La innovacion tecnica relevante no es del repo en si, sino del proyecto upstream: `stable-diffusion.cpp` implementa inferencia de modelos de difusion en C/C++ con backend CUDA, lo que permite ejecutar checkpoints de difusion en GPUs con poca VRAM y en entornos sin Python.

## Capacidades

- Generacion de imagenes a partir de texto mediante `sd-cli` y `sd-server`, usando los checkpoints que el usuario descargue por separado.
- Generacion de video y escalado de imagen (upscaling), segun la descripcion del binario `sd-cli`.
- Servidor HTTP con interfaz web integrada a traves de `sd-server`.
- Soporte declarado de "Day-0" para Ideogram 4.6 dev en `sd-cli`.
- Ejecucion en GPUs NVIDIA Turing (`compute_75` / `sm_75`), incluida la Tesla T4 de Google Colab.
- No incluye pesos de modelo, tokenizadores ni pipeline de Python; esas piezas se obtienen del proyecto upstream y de los repositorios de checkpoints.

## Casos de uso

- Prototipado rapido en Google Colab con GPU T4: descargar `sd-cli` con `hf_hub_download`, aplicar `chmod 755` y ejecutar generacion de imagenes sin compilar CUDA en cada sesion, que es exactamente el flujo documentado en la model card.
- Servicio local de generacion de imagenes en una maquina con Tesla T4: levantar `sd-server` como daemon HTTP y consumirlo desde una aplicacion web o un script, evitando dependencias de Python y de PyTorch.
- Pipelines de generacion por lotes: usar `sd-cli` en scripts de shell para producir imagenes de forma reproducible con parametros fijos (seed, pasos, resolucion) sobre un checkpoint descargado aparte.
- Entornos con restricciones de instalacion: en servidores o contenedores donde no se puede instalar el toolchain CUDA ni PyTorch, el binario precompilado elimina esa dependencia y reduce el tiempo de puesta en marcha.
- Evaluacion comparativa de checkpoints de difusion: al ser un unico ejecutable con backend CUDA, permite cambiar de checkpoint (SDXL, FLUX, Ideogram) sin tocar el entorno, lo que simplifica pruebas A/B de calidad y latencia.
- Escalado de imagenes en produccion ligera: emplear la funcion de upscaling de `sd-cli` como paso posterior a la generacion dentro de un flujo de trabajo con T4, donde el coste por hora de GPU es bajo.
- Reproducibilidad de builds: fijar el commit `40ed8c4` y la arquitectura `sm_75` permite reconstruir el mismo entorno en otra maquina Turing sin depender de la version de `master` en el momento de la instalacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU obligatoria con arquitectura NVIDIA Turing (`sm_75`): Tesla T4, RTX 2060, RTX 2070, RTX 2080, Quadro RTX 4000/5000/6000, entre otras. El binario no funcionara en GPUs de arquitecturas distintas (Ampere, Ada, Hopper) sin recompilar.
- VRAM estimada: no disponible en la informacion proporcionada; depende del checkpoint de difusion que se cargue (los modelos SDXL o FLUX suelen requerir entre 6 y 12 GB en cuantizaciones habituales, pero el repo no publica cifras).
- GPU recomendada segun el propio repo: NVIDIA Tesla T4, por ser el objetivo declarado del build (`sm_75`) y la GPU estandar de Google Colab.
- No cabe en GPU de consumo sin CUDA: el binario requiere CUDA y una GPU Turing; en CPU no aplica este build.
- Opciones de despliegue: ejecucion directa de `sd-cli` o `sd-server` en Linux x86_64; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Arquitectura objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `JymNils/sdcpp-cuda-sm75` | Binarios CUDA de `stable-diffusion.cpp` | `sm_75` (Turing / Tesla T4) | MIT | Hugging Face, 0 descargas, 0 likes |
| Compilacion propia de `leejet/stable-diffusion.cpp` | Codigo fuente + build local | Cualquiera que soporte el usuario | MIT (proyecto upstream) | GitHub |
| Releases oficiales de `stable-diffusion.cpp` | Binarios precompilados | Segun release (no garantizado `sm_75`) | MIT | GitHub Releases |
| `stable-diffusion-webui` / ComfyUI | Aplicacion Python con backend PyTorch | Multiples arquitecturas CUDA | GPL/Apache segun proyecto | GitHub |

La diferencia clave frente a las alternativas es el publico objetivo: este repo solo es util si la GPU es Turing y se quiere evitar compilar o instalar Python. Frente a ComfyUI o `stable-diffusion-webui`, sacrifica interfaz y ecosistema de extensiones a cambio de un despliegue minimo en un unico ejecutable.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni pipeline; quien lo descargue debe obtener los checkpoints de difusion por su cuenta.
- Restriccion dura de hardware: el binario solo funciona en GPUs NVIDIA con `compute_75` / `sm_75`; en Ampere, Ada, Hopper o en CPU fallara o no arrancara.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad ni pruebas publicadas.
- Build ligado a un commit concreto (`40ed8c4`): no recibira actualizaciones automaticas de `stable-diffusion.cpp` y puede quedarse desfasado respecto a mejoras de rendimiento o soporte de nuevos modelos.
- Sin benchmarks ni cifras de latencia o VRAM publicadas: el rendimiento real depende del checkpoint y de la resolucion, y debe medirse en el entorno de destino.
- Licencia MIT del empaquetado, pero el uso comercial de los checkpoints de difusion que se carguen depende de la licencia de cada checkpoint (por ejemplo, las condiciones de Stability AI o Black Forest Labs), no de este repositorio.
- El soporte de "Day-0" para Ideogram 4.6 dev es una afirmacion del autor sin verificacion independiente en la informacion disponible.
- Riesgo de seguridad: ejecutar binarios precompilados de un autor con 0 descargas implica confiar en el artefacto sin auditoria publica; conviene verificar el hash o recompilar desde el codigo upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JymNils/sdcpp-cuda-sm75
- Proyecto upstream `stable-diffusion.cpp`: https://github.com/leejet/stable-diffusion.cpp
- Commit de referencia del build: `40ed8c4` (`master-1243-999f489-1-g40ed8c4`)

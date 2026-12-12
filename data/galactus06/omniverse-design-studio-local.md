# GALACTUS06/omniverse-design-studio-local

## Resumen

OMNIVERSE Design Studio Local es un instalador y conjunto de flujos de trabajo (workflows) para ComfyUI orientado a la generacion de imagenes de arquitectura y joyeria mediante Stable Diffusion. Lo publica el usuario GALACTUS06 en Hugging Face y no contiene pesos de modelo ni imagenes de entrenamiento: el repositorio incluye scripts de instalacion, flujos preconfigurados y la logica para descargar desde sus fuentes oficiales los modelos base de Stability AI (SD 1.5, SD 2.1 y SD 3 Medium) junto con los LoRA propios de OMNIVERSE.

El objetivo es que un usuario pueda montar en su propio ordenador, de forma offline tras la primera descarga, un estudio de diseno generativo con presets listos para arquitectura y joyeria. Tecnicamente no es un modelo de lenguaje ni un modelo generativo nuevo, sino una capa de orquestacion sobre ComfyUI v0.46.0 que combina modelos de difusion latent (SD 1.5, SD 2.1 y SD 3 Medium) con adaptadores LoRA entrenados por el autor.

Es relevante para desarrolladores y disenadores que quieran un entorno local reproducible de generacion de imagenes con licencia MIT en los scripts, aunque las licencias de los modelos base y de los LoRA imponen restricciones de uso no comercial. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo unico; orquesta modelos de difusion SD 1.5, SD 2.1 y SD 3 Medium con LoRA) |
| Parametros totales | no disponible (depende del modelo base cargado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el codificador de texto de Stable Diffusion trunca prompts de mas de aproximadamente 75 palabras) |
| Tipos de cuantizacion | no disponible (el instalador descarga los pesos en su formato original) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT para los scripts y workflows del repositorio; modelos base y LoRA con licencias propias (ver limitaciones) |
| Formato de pesos | no disponible en este repositorio (los pesos se descargan desde las fuentes oficiales de SD 1.5, SD 2.1 y SD 3 Medium) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia de red neuronal. Su funcion es instalar ComfyUI v0.46.0, descargar PyTorch y dependencias, y obtener los pesos de tres modelos de difusion de Stability AI: SD 1.5 (UNet con encoder de texto CLIP, aproximadamente 4,3 GB), SD 2.1 (aproximadamente 5,2 GB) y SD 3 Medium (aproximadamente 6,0 GB, con arquitectura MMDiT y modelo con acceso restringido que requiere token de Hugging Face). Sobre esos modelos base se aplican los LoRA de OMNIVERSE, entrenados por el autor sobre un conjunto de referencia de laboratorio comun, con palabras de activacion `omniarch` (arquitectura, SD 1.5), `omniring` (joyeria, SD 1.5) y `omnilab` (estilo compartido en SD 1.5, SD 2.1 y SD 3).

No se publican en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset de los LoRA, ni si se emplearon tecnicas de ajuste fino adicionales. El instalador verifica cada modelo base contra su SHA-256 publicado tras la descarga y permite anadir modelos despues con comandos como `python studio.py add sd21` o `python studio.py add sd3 --hf-token hf_xxxxxxxx`.

## Capacidades

- Generacion de imagenes de arquitectura y joyeria mediante difusion latent, con presets especificos por modelo base.
- Estilos controlados por LoRA con fuerza recomendada de 0,85 y palabras de activacion (`omniarch`, `omniring`, `omnilab`).
- Flujos preconfigurados para SD 1.5, SD 2.1 y SD 3 Medium, incluyendo variantes de arquitectura, joyeria, estilo compartido y cross-scale.
- Ejecucion local y offline tras la primera descarga, con interfaz web en `http://127.0.0.1:8194`.
- Compatibilidad con GPU NVIDIA (Windows/Linux) y Apple Silicon (macOS 13 o posterior); funciona sin GPU pero con latencia muy alta.
- Soporte de prompts en ingles; el codificador de texto trunca prompts de mas de aproximadamente 75 palabras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio.

## Casos de uso

- Generacion de conceptos arquitectonicos: con el preset `SD1.5 - Architecture` y la palabra `omniarch` se pueden producir variaciones rapidas de fachadas o volumetrias a partir de un brief corto en ingles, util para fases tempranas de diseno.
- Diseno de joyeria: el preset `SD1.5 - Jewelry` con `omniring` permite explorar anillos y piezas con un estilo consistente, reduciendo el tiempo de ideacion frente al modelado manual.
- Comparativa de estilos entre modelos base: lanzar el mismo brief en SD 1.5, SD 2.1 y SD 3 Medium con el LoRA `omnilab` permite evaluar como cambia el resultado segun la arquitectura del modelo de difusion.
- Docencia e investigacion en generacion de imagenes: el instalador reproducible y la verificacion SHA-256 facilitan montar laboratorios de practicas sin depender de servicios en la nube.
- Prototipado offline en entornos sin conectividad: tras la primera descarga, todo el flujo funciona en local, adecuado para estudios con requisitos de confidencialidad.
- Exploracion de escalado cruzado: el preset `Cross-Scale` de SD 2.1 y SD 3 Medium sirve para generar variaciones coherentes de una misma pieza a distintas escalas o niveles de detalle.
- Automatizacion de pipelines creativos: los workflows de ComfyUI son ficheros reutilizables que se pueden versionar y encadenar en scripts propios, aunque con las restricciones de licencia indicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para SD 1.5, 8 GB para SD 2.1 y 10 GB para SD 3 Medium.
- GPU recomendadas: NVIDIA en Windows/Linux o Apple Silicon en macOS 13 o posterior; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, segun la VRAM indicada por el autor (6-10 GB), lo que encaja en tarjetas de gama media-alta, aunque no se detallan modelos exactos.
- Espacio en disco: aproximadamente 15 GB libres para el primer modelo, ya que PyTorch ocupa varios GB adicionales.
- Software: Python 3.10 o superior; ComfyUI v0.46.0 como interfaz de ejecucion.
- Opciones de despliegue: instalacion local mediante `Start Studio (Windows).cmd`, `./start-studio.sh` o `python studio.py`; alternativa en Google Colab mediante el notebook enlazado.
- Tiempo de primera ejecucion: entre 10 y 30 minutos para descargar todo; arranques posteriores en segundos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio Local | Instalador y workflows sobre SD 1.5/2.1/3 con LoRA | no disponible | no disponible (prompts de aproximadamente 75 palabras) | MIT (scripts) y no comercial (LoRA) | Hugging Face, 0 descargas |
| Stable Diffusion 1.5 | Modelo de difusion | no disponible en la informacion | no disponible | CreativeML OpenRAIL-M | Amplia, comunidad |
| Stable Diffusion 2.1 | Modelo de difusion | no disponible en la informacion | no disponible | CreativeML OpenRAIL++-M | Amplia, comunidad |
| Stable Diffusion 3 Medium | Modelo de difusion (MMDiT) | no disponible en la informacion | no disponible | Stability AI Community License | Acceso restringido con token |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; la ficha se ha redactado adaptando la estructura al tipo real de artefacto.
- Los LoRA de OMNIVERSE se publican solo para uso no comercial, de investigacion y docencia.
- SD 3 Medium se distribuye bajo Stability AI Community License: uso comercial, incluido el alojamiento para terceros, requiere registro en Stability AI, y organizaciones con mas de 1 millon de dolares de ingresos anuales necesitan licencia Enterprise.
- SD 1.5 y SD 2.1 usan licencias CreativeML OpenRAIL-M y OpenRAIL++-M, con restricciones de uso recogidas en dichas licencias.
- El codificador de texto de Stable Diffusion trunca prompts de mas de aproximadamente 75 palabras, lo que limita la precision de instrucciones largas.
- Solo se documenta soporte de ingles.
- Riesgo de resultados genericos o de baja calidad con prompts ambiguos; el autor recomienda fuerza de LoRA de 0,85 y palabras clave al inicio.
- Puede producir imagenes con sesgos o artefactos propios de los modelos base; no se documentan evaluaciones de sesgo.
- En caso de falta de memoria, el autor sugiere usar SD 1.5 y resolucion 512 x 512.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- No se dispone de informacion sobre cuantizaciones, formato de pesos propio ni benchmarks.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- LoRA para SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA para SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- LoRA para SD 3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Stable Diffusion 2.1 base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Stable Diffusion 3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium
- Tokens de Hugging Face: https://huggingface.co/settings/tokens
- Python: https://www.python.org/downloads/

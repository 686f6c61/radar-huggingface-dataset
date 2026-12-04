# Crisdxdxxd/stack-amigo

## Resumen

stack-amigo no es un modelo de lenguaje en sentido estricto, sino un kit de instalación y despliegue publicado en Hugging Face por el usuario Crisdxdxxd. Su propósito es levantar en un pod de RunPod con GPU de 48 GB (A40, A6000 o L40S) un stack completo compuesto por Ollama con un modelo de chat sin filtros (denominado Qwen3.8 27B en cuantización Q8_0), Open WebUI en el puerto 8080, ComfyUI en el puerto 8188 con modelos de generación de imágenes (Krea 2 Turbo fp8 o bigLove KreaLife 1) y un agente llamado Hermes configurado contra el modelo local.

El repositorio contiene scripts de instalación (`instalar-stack-llm.sh`, `instalar-comfyui.sh`), utilidades de diagnóstico y reparación (`doctor.sh`), adaptadores de workflows de ComfyUI (`adaptar_workflows.py`, `graph2api.py`), plantillas de workflow y documentación en castellano (`GUIA-AMIGO.txt`, `docs/NODOS-COMFY.md`, `docs/USO-LLM-COMFY.md`). El objetivo declarado es ofrecer un entorno de chat e imágenes NSFW sin filtros, autohospedado y sin dependencia de claves de terceros.

Es relevante ahora como ejemplo de empaquetado de infraestructura de IA generativa sobre GPU alquilada: automatiza la instalación de Ollama, Open WebUI y ComfyUI, gestiona la convivencia de ambos en 48 GB de VRAM y documenta los compromisos de memoria entre el LLM y el pipeline de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define un modelo propio; orquesta modelos de terceros) |
| Parametros totales | no disponible para el modelo de chat; el stack instala un LLM referido como "Qwen3.8 27B" (27B nominales) |
| Parametros activos | no disponible |
| Longitud de contexto | 16k en la variante rápida (`qwen3-fast`); 65k en la variante completa, según la model card |
| Tipos de cuantizacion | Q8_0 para el LLM; fp8 para el modelo de imagen Krea 2 Turbo |
| Idiomas soportados | no disponible |
| Licencia | MIT (el repositorio); las licencias de los modelos descargados dependen de sus respectivos repositorios |
| Formato de pesos | no aplica al repositorio; descarga pesos para Ollama y checkpoints de ComfyUI (safetensors en los repos de origen) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos de un modelo propio. Se trata de un conjunto de scripts de shell y Python que automatizan el aprovisionamiento de software en un pod de RunPod: instalación de Ollama, descarga del LLM en cuantización Q8_0, despliegue de Open WebUI, instalación de ComfyUI con sus modelos (Krea 2 Turbo fp8 de 13 GB, text encoder qwen3vl 4B de 5,3 GB, VAE qwen_image de 0,25 GB, LoRAs de edición) y configuración del agente Hermes apuntando al endpoint local de Ollama (`http://127.0.0.1:11434/v1`).

La innovación técnica del paquete es la orquestación de memoria: documenta que en una A40 de 46 GB el chat rápido (16k de contexto) y ComfyUI Turbo caben simultáneamente con 43,7 GB medidos, mientras que con el modelo de 65k, upscale, H3 o batches grandes es necesario liberar uno de los dos. Para uso intensivo propone dos pods separados. Los scripts son idempotentes y `adaptar_workflows.py` reapunta los workflows al modelo instalado y desactiva los LoRAs ausentes. No se documenta composición de dataset, número de tokens de entrenamiento ni fases de RLHF o DPO, porque no hay entrenamiento implicado.

## Capacidades

- Despliegue automatizado de un stack de chat con LLM local vía Ollama y Open WebUI en el puerto 8080.
- Despliegue de ComfyUI en el puerto 8188 con workflows de texto a imagen, edición de fotos y upscale con FaceDetailer.
- Configuración de un agente (Hermes) con dos skills: `runpod-stack-doctor` (diagnóstico y reparación) y `krea2-prompt` (refinado de prompts).
- Conmutación del backend del agente entre modelo local (Ollama) y proveedores en la nube vía OpenRouter mediante comandos `hermes config`.
- Diagnóstico y autorreparación del stack con `doctor.sh --fix` y pruebas del LLM con `doctor.sh --test-llm`.
- Ejecución de workflows de ComfyUI desde terminal sin navegador mediante `graph2api.py`.
- Arranque desacoplado de ComfyUI (`comfyui_up.sh`) para que el proceso sobreviva al cierre de la sesión SSH.
- Contenido sin filtros declarado por el autor, orientado a chat e imágenes NSFW.

## Casos de uso

- Despliegue de un entorno de chat privado autohospedado: el instalador levanta Ollama con un LLM de 27B en Q8_0 y Open WebUI, de modo que un equipo puede disponer de una interfaz de chat sin enviar datos a terceros.
- Generación de imágenes en producción creativa: ComfyUI con Krea 2 Turbo fp8 y workflows de texto a imagen permiten iterar prompts y obtener resultados en un pod con GPU de 48 GB.
- Edición fotográfica asistida: los workflows de edición con LoRAs de identidad (`conradlocke/krea2-identity-edit`) permiten modificar fotografías manteniendo rasgos, útil para estudios de retrato o contenido editorial.
- Upscale con FaceDetailer: el workflow de escalado con restauración facial sirve para recuperar imágenes de baja resolución antes de impresión o publicación.
- Automatización de prompts con agente: Hermes con la skill `krea2-prompt` refina prompts de generación de imágenes usando el LLM local, reduciendo la iteración manual.
- Diagnóstico de infraestructura GPU: `doctor.sh --fix` y la skill `runpod-stack-doctor` permiten detectar y reparar fallos de instalación en pods recién creados, útil para equipos sin experiencia en DevOps.
- Separación de cargas en dos pods: para flujos con contexto de 65k y upscale simultáneos, la guía documenta el despliegue en dos instancias, una para LLM y otra para ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una medición de ocupación de VRAM: 43,7 GB en una A40 de 46 GB al ejecutar conjuntamente el chat rápido (16k) y ComfyUI Turbo.

## Requisitos de hardware

- GPU: RunPod con 48 GB de VRAM (A40, A6000 o L40S). El autor reporta 46 GB útiles en A40.
- Disco de contenedor: 150 GB recomendados (mínimo real aproximado de 100 GB).
- Puertos HTTP que deben exponerse al crear el pod: 8080 y 8188.
- Tiempo de instalación inicial: entre 25 y 40 minutos.
- VRAM del LLM: el modelo de chat en Q8_0 más el contexto consume la mayor parte de la GPU; con la variante de 16k convive con ComfyUI Turbo en 43,7 GB.
- VRAM del pipeline de imagen: Krea 2 Turbo fp8 ocupa 13 GB; bigLove KreaLife 1 ocupa 25,6 GB; el text encoder qwen3vl 4B ocupa 5,3 GB y el VAE 0,25 GB.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 de 24 GB u otras); el kit está diseñado para 48 GB.
- Opciones de despliegue: Ollama para el LLM, Open WebUI como interfaz, ComfyUI para imagen y Hermes como agente. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con LLM o modelos de difusión individuales, sino un kit de despliegue. Sus alternativas serían otros paquetes de instalación de stacks (por ejemplo, imágenes de contenedor preconfiguradas para RunPod o Vast.ai), pero no se dispone de datos de comparación en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo propios; cualquier evaluación de calidad debe hacerse sobre los modelos de terceros que descarga (Ollama/Qwen y Krea 2), cuyas licencias y condiciones no se detallan en la model card.
- El autor declara contenido NSFW y sin filtros; su uso conlleva responsabilidad legal y de cumplimiento en función de la jurisdicción y del contexto de despliegue.
- La URL del pod es pública con un identificador difícil de adivinar, pero no hay autenticación por defecto más allá del registro del primer usuario como administrador en Open WebUI; si se comparte la URL antes de registrarse, un tercero puede quedar como admin.
- La API key de Civitai, si se usa, se solicita en tiempo de instalación y no se almacena en el pod salvo que se defina como variable de entorno; el manejo de secretos queda a cargo del usuario.
- La convivencia de LLM y ComfyUI en 48 GB es ajustada: con contexto de 65k, upscale, H3 o batches grandes es necesario liberar uno de los dos, lo que limita flujos concurrentes.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni evaluaciones de calidad; no hay datos para valorar robustez en producción.
- El nombre "Qwen3.8 27B" no corresponde a una designación oficial conocida de la familia Qwen; conviene verificar el modelo real descargado antes de asumir capacidades o licencia.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad que valide su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Crisdxdxxd/stack-amigo
- Modelo de imagen por defecto (Krea 2): https://huggingface.co/Comfy-Org/Krea-2
- LoRAs de edición: https://huggingface.co/conradlocke/krea2-identity-edit
- Checkpoint opcional en Civitai: https://civitai.com/models/3153561
- LoRA smartphone slider en Civitai: https://civitai.com/models/3151907
- Ollama: https://ollama.com
- Open WebUI: https://github.com/open-webui/open-webui
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- RunPod: https://www.runpod.io

# GALACTUS06/omniverse-design-studio-local

## Resumen

OMNIVERSE Design Studio Local es un instalador y conjunto de flujos de trabajo para ComfyUI que permite ejecutar en local modelos de difusion de Stable Diffusion (SD 1.5, SD 2.1 y SD 3 Medium) junto con las LoRAs de la familia OMNIVERSE, orientadas al diseno de arquitectura y joyeria. Lo desarrolla el usuario GALACTUS06 y se distribuye como repositorio de scripts y workflows, sin incluir pesos ni imagenes de entrenamiento: el instalador descarga cada archivo grande desde su fuente oficial.

El repositorio resuelve el problema de montar un entorno local de generacion de imagenes con LoRAs especializadas sin configurar manualmente ComfyUI, PyTorch, modelos base y flujos de trabajo. Incluye scripts de arranque para Windows, macOS (Apple Silicon) y Linux, verificacion SHA-256 de los pesos descargados y nueve presets de workflow con palabras de activacion (`omniarch`, `omniring`, `omnilab`).

Es relevante porque ofrece una via reproducible y offline para investigacion y docencia en diseno generativo, con requisitos de hardware moderados (desde unos 6 GB de VRAM con SD 1.5) y una licencia MIT para los scripts, aunque las LoRAs y algunos modelos base tienen restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de instalador y workflows para modelos de difusion Stable Diffusion (SD 1.5, SD 2.1, SD 3 Medium) con LoRAs |
| Parametros totales | No disponible (no se distribuyen pesos en el repositorio) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible; el codificador de texto de Stable Diffusion trunca prompts de mas de aproximadamente 75 palabras |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT para scripts y workflows; LoRAs con uso no comercial, investigacion y docencia; modelos base con sus licencias propias (CreativeML OpenRAIL-M, CreativeML OpenRAIL++-M, Stability AI Community License) |
| Formato de pesos | No disponible en el repositorio; los pesos se descargan desde las fuentes oficiales de cada modelo base y LoRA |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio, sino una capa de orquestacion sobre ComfyUI v0.46.0. Los modelos subyacentes son Stable Diffusion 1.5, Stable Diffusion 2.1 y Stable Diffusion 3 Medium, todos ellos modelos de difusion latente con codificador de texto, a los que se aplican LoRAs de la familia OMNIVERSE entrenadas sobre un conjunto de referencia denominado OMNIVERSE Labs. No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO, ya que no aplican a este tipo de modelo.

Como innovacion practica, el instalador automatiza la descarga y verificacion de integridad de los pesos mediante SHA-256, gestiona el acceso al modelo restringido SD 3 Medium mediante token de lectura de Hugging Face, y ofrece arranque en un solo paso con `studio.py` o los scripts `Start Studio (Windows).cmd` y `start-studio.sh`. El servidor local se expone en `http://127.0.0.1:8194`.

## Capacidades

- Generacion de imagenes a partir de texto con Stable Diffusion 1.5, 2.1 y 3 Medium mediante ComfyUI.
- Aplicacion de LoRAs especializadas en arquitectura y joyeria con palabras de activacion: `omniarch` (arquitectura, SD 1.5), `omniring` (joyeria, SD 1.5) y `omnilab` (estilo compartido en SD 1.5, SD 2.1 y SD 3).
- Nueve workflows preconfigurados: `SD1.5 - Architecture`, `SD1.5 - Jewelry`, `SD1.5 - Shared Style`, `SD2.1 - Architecture`, `SD2.1 - Cross-Scale`, `SD2.1 - Jewelry`, `SD3 Medium - Architecture`, `SD3 Medium - Cross-Scale` y `SD3 Medium - Jewelry`.
- Ejecucion completamente local y offline tras la primera descarga.
- Control de la intensidad del estilo mediante el parametro de fuerza de LoRA (valor recomendado inicial de 0,85).
- Comparacion de un mismo brief entre los tres modelos base gracias a los presets de estilo compartido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.

## Casos de uso

- Docencia de diseno generativo: el instalador permite montar un aula con ComfyUI y los presets de arquitectura y joyeria en pocos minutos, sin que el alumnado configure dependencias manualmente.
- Exploracion de conceptos arquitectonicos: con el preset `SD1.5 - Architecture` y la palabra `omniarch` se generan variaciones rapidas de fachadas o volumetrias en una GPU de unos 6 GB de VRAM.
- Diseno de joyeria asistido: el preset `SD1.5 - Jewelry` con `omniring` permite iterar sobre anillos y piezas con un estilo consistente ajustando la fuerza de LoRA.
- Comparativa de modelos base: los presets `Cross-Scale` y `Shared Style` permiten lanzar el mismo brief en SD 1.5, SD 2.1 y SD 3 Medium para evaluar diferencias de calidad y fidelidad al estilo.
- Investigacion reproducible: la verificacion SHA-256 de los pesos y el registro de licencias en `licenses/` facilitan entornos auditables para experimentos academicos.
- Prototipado offline en entornos sin conexion: tras la primera descarga, todo el pipeline funciona sin red, util en laboratorios con acceso restringido a internet.
- Ejecucion en portatiles Apple Silicon: los scripts de arranque para macOS 13 o posterior permiten usar el flujo en equipos sin GPU NVIDIA, aunque con mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para SD 1.5, unos 8 GB para SD 2.1 y unos 10 GB para SD 3 Medium.
- GPU recomendadas: NVIDIA en Windows o Linux; Apple Silicon en macOS 13 o posterior. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo con al menos 6 GB de VRAM usando SD 1.5 a 512 x 512; con memoria insuficiente se recomienda reducir resolucion o cerrar otros programas que usen GPU.
- Despliegue: ComfyUI v0.46.0 como interfaz y motor, con PyTorch y dependencias de PyPI; el arranque se realiza con `studio.py`, `Start Studio (Windows).cmd` o `start-studio.sh`.
- Tamano de descarga: 4,3 GB para SD 1.5, 5,2 GB para SD 2.1 y 6,0 GB para SD 3 Medium; unos 15 GB de disco libre para el primer modelo.
- Latencia y throughput: no disponibles. La primera ejecucion tarda entre 10 y 30 minutos por las descargas; las posteriores arrancan en segundos. Sin GPU el modelo funciona pero muy lentamente.

## Comparativa con modelos similares

| Aspecto | OMNIVERSE Design Studio Local | Stable Diffusion WebUI (AUTOMATIC1111) | ComfyUI con modelos base sin LoRAs |
|---|---|---|---|
| Tipo | Instalador y workflows con LoRAs especializadas | Interfaz web de generacion de imagenes | Motor de grafos de nodos |
| Modelos incluidos | SD 1.5, SD 2.1, SD 3 Medium y LoRAs OMNIVERSE | No incluye pesos por defecto | No incluye pesos por defecto |
| VRAM minima | Unos 6 GB (SD 1.5) | No disponible en esta ficha | Depende del modelo base |
| Licencia de scripts | MIT | AGPL-3.0 (no disponible en esta ficha, verificar) | GPL-3.0 |
| Uso comercial | Restringido por las LoRAs y por la licencia de SD 3 Medium | Depende de los modelos base | Depende de los modelos base |
| Enfoque | Arquitectura y joyeria con estilo consistente | Uso general | Uso general |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar los modelos base de Stable Diffusion, son previsibles los sesgos tipicos de estos modelos.
- Riesgo de alucinacion: los modelos de difusion pueden generar detalles arquitectonicos o joyeros fisicamente inconsistentes; no hay evaluacion publicada de fidelidad.
- Limitacion de contexto: el codificador de texto trunca prompts de mas de aproximadamente 75 palabras; se recomienda colocar las palabras clave al principio.
- Idioma: el repositorio esta etiquetado solo para ingles; no se garantiza calidad con prompts en castellano.
- Restricciones de licencia: los scripts y workflows son MIT, pero las LoRAs OMNIVERSE son solo para uso no comercial, investigacion y docencia. SD 3 Medium se rige por la Stability AI Community License: el uso comercial, incluido el alojamiento para terceros, requiere registro, y las organizaciones con mas de 1 millon de dolares de ingresos anuales necesitan licencia Enterprise. SD 1.5 y SD 2.1 usan CreativeML OpenRAIL-M y OpenRAIL++-M respectivamente.
- SD 3 Medium es un modelo restringido: requiere aceptar la licencia en su pagina y un token de lectura de Hugging Face; sin el, la descarga falla con error 403.
- El repositorio no almacena pesos: sin conexion a internet en la primera ejecucion no puede completarse la instalacion.
- Sin GPU, la generacion es funcional pero muy lenta; con memoria insuficiente puede fallar por falta de VRAM.

## Enlaces

- Repositorio principal: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- LoRA SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- LoRA SD 3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Stable Diffusion 3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium
- Tokens de Hugging Face: https://huggingface.co/settings/tokens
- Python: https://www.python.org/downloads/

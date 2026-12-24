# GALACTUS06/omniverse-design-studio-local

## Resumen

OMNIVERSE Design Studio Local es un paquete de instalacion y flujo de trabajo para ComfyUI publicado por el usuario GALACTUS06, orientado a la generacion local de imagenes de arquitectura y joyeria mediante LoRAs sobre modelos base de Stable Diffusion (SD 1.5, SD 2.1 y SD 3 Medium). No es un modelo de lenguaje ni un modelo de pesos unicos, sino un instalador que automatiza la descarga de ComfyUI, los checkpoints oficiales de Stability AI y los LoRAs de la familia OMNIVERSE, ademas de proporcionar workflows preconfigurados.

El repositorio no contiene pesos ni imagenes de entrenamiento: el instalador descarga cada archivo grande desde su fuente oficial y verifica los checkpoints mediante SHA-256. La propuesta es ejecutar todo en local (Windows, macOS con Apple Silicon o Linux), con funcionamiento offline tras la primera descarga, y con una alternativa en Google Colab para equipos sin GPU.

Su relevancia actual es acotada: se trata de un proyecto con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, que actua como capa de orquestacion sobre modelos de difusion ampliamente conocidos en lugar de aportar una arquitectura nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: instalador y workflows para modelos de difusion Stable Diffusion (SD 1.5, SD 2.1, SD 3 Medium) con LoRAs |
| Parametros totales | No disponible (no se publican pesos en el repositorio) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; el prompt se divide en secciones CLIP de hasta 75 tokens de contenido |
| Tipos de cuantizacion | No disponible (los checkpoints se descargan en el formato publicado por cada fuente: fp16 y safetensors) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT para los scripts y workflows del repositorio; los LoRAs OMNIVERSE son de uso no comercial segun sus model cards; los modelos base tienen licencias propias (CreativeML OpenRAIL-M, CreativeML OpenRAIL++-M y Stability AI Community License) |
| Formato de pesos | No se incluyen pesos; los checkpoints descargados son safetensors (por ejemplo `v2-1_512-ema-pruned.safetensors`, `sd3_medium_incl_clips.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Su funcion es instalar ComfyUI v0.46.0, PyTorch y dependencias, descargar los checkpoints base de Stable Diffusion y los LoRAs OMNIVERSE, y registrar workflows listos para usar. Los modelos subyacentes son modelos de difusion latente de la familia Stable Diffusion: SD 1.5 (checkpoint de 4,3 GB), SD 2.1 (5,2 GB) y SD 3 Medium (6,0 GB, modelo con acceso restringido que requiere token de Hugging Face).

Los LoRAs se entrenaron sobre un conjunto de referencia denominado OMNIVERSE Labs y se distribuyen en tres variantes (sd15, sd21 y sd3) en repositorios separados. La model card indica que los presets de SD 2.1 y SD 3 comparten los LoRAs de estilo entrenados sobre ese mismo conjunto de referencia. No se publican datos sobre numero de imagenes de entrenamiento, pasos, tasa de aprendizaje, composicion del dataset ni uso de tecnicas como RLHF o DPO, que por otra parte no aplican a modelos de difusion. Como innovacion practica, el instalador verifica cada checkpoint base contra su SHA-256 publicado tras la descarga.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante Stable Diffusion 1.5, 2.1 y 3 Medium.
- Aplicacion de estilos especializados mediante LoRAs con palabras de activacion: `omniarch` (arquitectura, SD 1.5), `omniring` (joyeria, SD 1.5) y `omnilab` (estilo compartido en SD 1.5, SD 2.1 y SD 3).
- Workflows preconfigurados: `SD1.5 - Architecture`, `SD1.5 - Jewelry`, `SD1.5 - Shared Style`, `SD2.1 - Architecture`, `SD2.1 - Cross-Scale`, `SD2.1 - Jewelry`, `SD2.1 - Detailed Description`, `SD3 Medium - Architecture`, `SD3 Medium - Cross-Scale`, `SD3 Medium - Jewelry` y `SD3 Medium - Detailed Description`.
- Modo de descripcion detallada: dos campos de texto (asunto y composicion en el primero; detalles menores, luz y materiales en el segundo) que el preset combina y codifica junto con `omnilab`.
- Control de reproducibilidad mediante semilla fija para comparar cambios pequenos.
- Ajuste de intensidad del LoRA (valor recomendado inicial de 0,85).
- Ejecucion local offline tras la primera descarga, con interfaz web en `http://127.0.0.1:8194`.
- Alternativa en Google Colab mediante notebook para equipos sin GPU local.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision por computador, tool calling, soporte de agentes ni capacidades de audio.

## Casos de uso

- Generacion de conceptos de arquitectura: con el preset `SD1.5 - Architecture` y la palabra de activacion `omniarch`, un estudio puede producir variaciones rapidas de fachadas, volumetrias y materiales antes de pasar a modelado 3D, manteniendo la semilla fija para comparar alternativas.
- Diseno de joyeria: el preset `SD1.5 - Jewelry` con `omniring` permite explorar anillos, colgantes y engastes con un estilo consistente, util para presentar opciones a clientes en fases tempranas.
- Comparativa entre versiones de modelo: los presets `Cross-Scale` de SD 2.1 y SD 3 permiten lanzar el mismo brief sobre tres modelos distintos y evaluar cual se ajusta mejor a un estilo de marca.
- Docencia e investigacion sobre difusion: el instalador reduce la friccion de montar ComfyUI desde cero, lo que facilita practicas de laboratorio sobre LoRAs, fuerza de adaptacion y tokenizacion CLIP.
- Prototipado de direccion de arte: el preset `Shared Style` con `omnilab` sirve para generar tableros de referencia coherentes entre arquitectura y joyeria dentro de un mismo lenguaje visual.
- Flujos de trabajo reproducibles en local: al fijar version de ComfyUI (v0.46.0), checkpoints verificados por SHA-256 y workflows en JSON, un equipo puede versionar sus presets y compartirlos sin depender de servicios en la nube.
- Evaluacion de requisitos de hardware: las tablas de consumo (aproximadamente 6 GB para SD 1.5, 8 GB para SD 2.1 y 10 GB para SD 3 Medium) permiten decidir que modelo desplegar en estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad de imagen (FID, CLIP score u otras) ni comparativas medidas frente a otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para SD 1.5, 8 GB para SD 2.1 y 10 GB para SD 3 Medium, segun la tabla de la model card.
- GPU recomendadas: no se especifican modelos concretos; se indica una GPU NVIDIA en Windows/Linux o un Mac con Apple Silicon (macOS 13 o posterior). Cualquier GPU NVIDIA con al menos 10 GB de VRAM cubriria los tres modelos base.
- Compatibilidad con GPU de consumo: si, segun los requisitos de VRAM indicados (6 a 10 GB), lo que incluye tarjetas de gama media y alta con esa capacidad; no se detallan modelos concretos.
- Ejecucion sin GPU: posible pero muy lenta, segun la model card.
- Opciones de despliegue: ComfyUI v0.46.0 (incluido por el instalador), con lanzadores `Start Studio (Windows).cmd`, `./start-studio.sh` y `python studio.py`; tambien notebook de Google Colab.
- Almacenamiento: aproximadamente 15 GB libres para el primer modelo, mas varios GB para PyTorch.
- Software: Python 3.10 o superior.
- Tiempo de puesta en marcha: primera ejecucion de 10 a 30 minutos para descargas; arranques posteriores en segundos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos base | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio Local | Instalador y workflows para ComfyUI con LoRAs de arquitectura y joyeria | SD 1.5, SD 2.1, SD 3 Medium | Secciones CLIP de hasta 75 tokens | MIT en scripts; LoRAs no comerciales; bases con licencias propias | Repositorio publico con 0 descargas y 0 likes |
| ComfyUI (Comfy-Org) | Interfaz y motor de ejecucion de flujos de difusion | Cualquiera compatible | Depende del modelo | GPL-3.0 | Proyecto ampliamente adoptado; v0.46.0 es la version fijada por este instalador |
| Stable Diffusion WebUI (AUTOMATIC1111) | Interfaz alternativa para difusion | SD 1.5, SD 2.x y otros | Depende del modelo | AGPL-3.0 (segun el proyecto original) | Proyecto ampliamente adoptado |
| Repositorios de LoRAs individuales (sd15, sd21, sd3) | Pesos LoRA sueltos | SD 1.5, SD 2.1, SD 3 Medium | No aplica | No comercial segun sus model cards | Publicados por el mismo autor en repositorios separados |

La diferencia principal frente a ComfyUI o WebUI es que OMNIVERSE no aporta motor de inferencia, sino un instalador con workflows y LoRAs tematicos ya integrados. Frente a los repositorios de LoRAs individuales, anade la automatizacion de descargas, la verificacion SHA-256 y presets listos para usar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al heredar los modelos base de Stable Diffusion, arrastra los sesgos de sus datos de entrenamiento, no descritos en la model card.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles arquitectonicos o de joyeria fisicamente inconsistentes o no construibles; la model card no ofrece garantias de fidelidad estructural.
- Limitaciones de prompt: ComfyUI divide las descripciones largas en secciones CLIP de hasta 75 tokens de contenido, y la model card advierte de que codificar todas las secciones no garantiza que aparezca cada detalle. Conviene colocar asunto y composicion al principio.
- Idioma: solo se declara soporte de ingles (`en`); no hay evidencia de rendimiento con prompts en castellano.
- Restricciones de licencia: los scripts y workflows son MIT, pero los LoRAs OMNIVERSE se distribuyen para uso no comercial segun sus model cards, y SD 3 Medium se rige por la Stability AI Community License, que exige registro para uso comercial y licencia Enterprise a organizaciones con mas de 1 millon de dolares de ingresos anuales. SD 1.5 y SD 2.1 usan CreativeML OpenRAIL-M y OpenRAIL++-M respectivamente, con sus propias restricciones de uso.
- SD 3 Medium es un modelo con acceso restringido: requiere aceptar la licencia y disponer de un token de lectura de Hugging Face.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que indica un proyecto muy reciente y sin validacion comunitaria.
- Dependencia de terceros: el instalador descarga ComfyUI, PyTorch y checkpoints desde fuentes externas; la reproducibilidad depende de que esas fuentes y versiones sigan disponibles.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan estimar la calidad de los LoRAs frente a alternativas.

## Enlaces

- Repositorio principal: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- LoRA para SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA para SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- LoRA para SD 3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Notebook de Google Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- Workflow SD 2.1 Detailed Description: https://huggingface.co/GALACTUS06/omniverse-design-studio-local/resolve/main/workflows/SD2.1%20-%20Detailed%20Description.json?download=true
- Workflow SD3 Medium Detailed Description: https://huggingface.co/GALACTUS06/omniverse-design-studio-local/resolve/main/workflows/SD3%20Medium%20-%20Detailed%20Description.json?download=true
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Stable Diffusion 2.1 base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Stable Diffusion 3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium
- Tokens de Hugging Face: https://huggingface.co/settings/tokens
- Python: https://www.python.org/downloads/

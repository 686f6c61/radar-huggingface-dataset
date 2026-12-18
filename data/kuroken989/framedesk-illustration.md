# kuroken989/framedesk-illustration

## Resumen

`kuroken989/framedesk-illustration` es un repositorio espejo de pesos en formato SafeTensors para generacion de imagenes de estilo ilustracion/animacion, publicado por el usuario kuroken989. No es un modelo entrenado por el autor ni un merge: agrupa un checkpoint de la familia Illustrious XL (WAI-illustrious-SDXL v14.0), tres adaptadores LoRA de estilo y un modelo de superresolucion (2x-AnimeSharpV3), todos ellos redistribuidos sin modificar salvo la normalizacion de nombres de fichero.

El repositorio ocupa 8,6 GB y su relevancia es practica: permite descargar en un unico lugar los pesos necesarios para un pipeline de generacion de ilustraciones con SDXL (checkpoint base mas LoRAs de estilo) y posterior reescalado, con las sumas SHA-256 documentadas para verificar integridad. No incluye prompts, scripts, datos de entrenamiento ni servicio de generacion alojado.

La licencia es heterogenea por fichero (`other`, `per-file-see-model-card`): cada peso conserva las condiciones de su autor original, con restricciones variables sobre uso comercial, venta de salidas, merges y servicios externos de generacion, ademas de una licencia CC BY-NC-SA 4.0 para el upscaler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL / Illustrious XL (difusion latente, UNet + VAE), con LoRAs y un upscaler independiente |
| Parametros totales | no disponible (el checkpoint principal pesa 6.938.040.682 bytes; no se declara numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible; solo se distribuyen pesos SafeTensors sin cuantizar |
| Idiomas soportados | no disponibles (no es un modelo de texto) |
| Licencia | `other` / `per-file-see-model-card`; por fichero: FAIPL 1.0-SD y CreativeML Open RAIL++-M (checkpoint y LoRAs Illustrious), CC BY-NC-SA 4.0 (upscaler) |
| Formato de pesos | SafeTensors (`.safetensors`) |

Contenido del repositorio:

| Fichero | Tipo | Tamano (bytes) | Licencia / condiciones |
|---|---|---|---|
| `checkpoints/illustrious-model-1761560-bdb59bac77d9.safetensors` | Checkpoint WAI-illustrious-SDXL v14.0 (WAI0731) | 6.938.040.682 | FAIPL 1.0-SD + Open RAIL++-M; salidas vendibles, pero no se permite vender modelos ni merges ni ofrecer servicios externos de generacion |
| `loras/illustrious-lora-2331697-f9ba53f3287d.safetensors` | LoRA karyln Style v1.0 (mzzzzzhang) | 456.495.884 | No vender salidas, modelos ni merges; no hacer merge |
| `loras/illustrious-lora-2081881-3d5cca5ccdfa.safetensors` | LoRA 0Haribo0 Style v1.0 (yeetyah145), trigger `0haribo0` | 114.447.964 | Terminos upstream |
| `loras/illustrious-lora-2495179-49b674c4de08.safetensors` | LoRA PornMaster Aesthetics V2 (iamddtla) | 1.018.661.344 | Credito a iamddtla; no merges, relicencia, venta de modelos/merges ni servicios externos de generacion |
| `upscale_models/2x-AnimeSharpV3.safetensors` | Upscaler 2x (Kim2091) | 33.478.206 | CC BY-NC-SA 4.0: atribucion, solo no comercial, share alike |

## Arquitectura y entrenamiento

El componente principal es un checkpoint SDXL de la familia Illustrious XL (WAI-illustrious-SDXL v14.0), es decir, una red de difusion latente con UNet, VAE y codificadores de texto, orientada a ilustracion de estilo anime. Sobre ese checkpoint se aplican tres LoRAs de estilo de distintos autores, que actuan como adaptadores de bajo rango sobre las capas del UNet. El cuarto componente es un modelo de superresolucion independiente (2x-AnimeSharpV3) que reescala la salida por un factor de 2, pensado para ilustracion.

No se dispone de informacion sobre datos de entrenamiento, numero de imagenes o pasos, composicion del dataset, ni sobre tecnicas de alineacion o ajuste fino. El repositorio es un espejo de pesos: no incluye scripts, prompts, datos de entrenamiento ni artefactos de entrenamiento. La unica garantia tecnica documentada es la integridad de los ficheros mediante sumas SHA-256.

## Capacidades

- Generacion de imagenes de texto a imagen con el checkpoint Illustrious XL (estilo ilustracion/anime).
- Aplicacion de estilos concretos mediante LoRAs: `karyln Style v1.0`, `0Haribo0 Style v1.0` (requiere el trigger `0haribo0` en el prompt) y `PornMaster Aesthetics V2`.
- Superresolucion 2x de imagenes generadas u otras imagenes de entrada con `2x-AnimeSharpV3`.
- Verificacion de integridad de los pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni procesamiento de audio: es un pipeline de difusion de imagen.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Generacion de ilustraciones para prototipado visual: cargar el checkpoint WAI-illustrious-SDXL v14.0 en una interfaz compatible con SDXL (por ejemplo, ComfyUI o A1111/Forge) y usar los LoRAs para fijar un estilo coherente en una serie de imagenes.
- Creacion de personajes y escenas con estilo consistente: aplicar el LoRA `0Haribo0 Style v1.0` con el trigger `0haribo0` en el prompt para reproducir el estilo del autor en distintos sujetos.
- Reescalado de assets de baja resolucion: usar `2x-AnimeSharpV3` para duplicar la resolucion de ilustraciones generadas antes de publicarlas o integrarlas en una web.
- Investigacion sobre composicion de LoRAs: el repositorio agrupa tres adaptadores sobre una misma base, lo que facilita experimentos comparativos de peso y mezcla de estilos en un entorno controlado.
- Flujos locales sin dependencia de servicios alojados: al ser pesos SafeTensors, se pueden ejecutar en equipos propios con GPU, respetando las restricciones de cada licencia.
- Verificacion de cadena de custodia: las sumas SHA-256 permiten auditar que los pesos desplegados coinciden con los originales de cada autor antes de usarlos en un pipeline.
- Generacion de contenido para uso personal no comercial: el upscaler es CC BY-NC-SA 4.0 y el LoRA karyln prohibe vender salidas, por lo que el conjunto encaja en escenarios personales o de investigacion sin explotacion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia de tamano, el checkpoint principal pesa 6,94 GB en SafeTensors, los LoRAs suman unos 1,59 GB y el upscaler 33 MB.
- GPU recomendadas: no disponible; no se indican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan herramientas concretas (vLLM, llama.cpp, Ollama, TGI, ComfyUI, etc.) en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kuroken989/framedesk-illustration` | Espejo SDXL + LoRAs + upscaler | 8,6 GB en repo (checkpoint 6,94 GB) | no aplica | `other`, por fichero (FAIPL 1.0-SD, Open RAIL++-M, CC BY-NC-SA 4.0) | Hugging Face |
| Illustrious XL (OnomaAIResearch) | Checkpoint SDXL base | no disponible | no aplica | FAIPL 1.0-SD / Open RAIL++-M | Hugging Face |
| WAI-illustrious-SDXL v14.0 (WAI0731) | Checkpoint SDXL ajustado | 6.938.040.682 bytes | no aplica | Terminos del autor (salidas vendibles, sin venta de modelos/merges) | Civitai |
| 2x-AnimeSharpV3 (Kim2091) | Upscaler 2x | 33.478.206 bytes | no aplica | CC BY-NC-SA 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia heterogenea y restrictiva: no se puede asumir que la combinacion permita uso comercial; cada fichero tiene condiciones propias.
- El LoRA `karyln Style v1.0` prohibe vender salidas, modelos o merges y prohibe hacer merge.
- El LoRA `PornMaster Aesthetics V2` prohibe merges, relicencia, venta de modelos o merges y servicios externos de generacion; su nombre indica contenido para adultos, lo que exige controles de moderacion en produccion.
- El upscaler `2x-AnimeSharpV3` es CC BY-NC-SA 4.0: solo uso no comercial, con atribucion y share alike.
- El checkpoint WAI-illustrious-SDXL v14.0 permite vender salidas, pero prohibe vender modelos o merges y ofrecer servicios externos de generacion.
- El repositorio no incluye prompts, scripts ni datos de entrenamiento, por lo que no hay guia de reproduccion de resultados.
- Riesgo de sesgos y de contenido inapropiado propio de modelos de difusion de ilustracion; no se documentan evaluaciones de seguridad.
- No hay informacion sobre idiomas, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- El autor no es el entrenador de los pesos: es un espejo, y cualquier problema de calidad o legal debe verificarse contra las fuentes originales enlazadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kuroken989/framedesk-illustration
- Licencia del repositorio (README): https://huggingface.co/kuroken989/framedesk-illustration/blob/main/README.md
- Illustrious XL (OnomaAIResearch): https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- WAI-illustrious-SDXL v14.0 (Civitai): https://civitai.red/models/827184?modelVersionId=1761560
- karyln Style v1.0 (Civitai): https://civitai.red/models/2060504?modelVersionId=2331697
- 0Haribo0 Style v1.0 (Civitai): https://civitai.red/models/1839687?modelVersionId=2081881
- PornMaster Aesthetics V2 (Civitai): https://civitai.red/models/998657?modelVersionId=2495179
- 2x-AnimeSharpV3 (Kim2091): https://huggingface.co/Kim2091/AnimeSharpV3/tree/f22f9185d715491586ace0eb2a3acd7b4f49a6d6
- CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/

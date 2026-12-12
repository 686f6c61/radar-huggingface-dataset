# kartashovt/RenderVision

## Resumen

RenderVision (publicado como Render Vision SD) no es un modelo de lenguaje ni una red neuronal entrenada por el autor, sino una distribucion portable y preconfigurada de la interfaz de generacion de imagenes Forge Neo, un fork de Stable Diffusion WebUI bajo licencia AGPL-3.0. El repositorio de Hugging Face actua como empaquetado de conveniencia: incluye un entorno Python portable, scripts de instalacion y actualizacion para Windows, y copias de los ficheros de pesos de terceros que necesita la interfaz para funcionar aunque sus paginas originales desaparezcan.

El autor, kartashovt, no entrena ni ajusta ningun modelo; su aportacion es la integracion (gestor de modelos, scripts de arranque, tema visual) sobre el codigo de Forge Neo de Haoming02. Los pesos que se descargan durante la instalacion son modelos de difusion de terceros: Dark Beast BlitZ ZiT (derivado de Z-Image Turbo, Apache-2.0), Z-Image Turbo con su text encoder Qwen3 4B y VAE, ademas de ControlNet 1.1 para SD 1.5, IP-Adapter, LoRAs y upscalers.

Su relevancia es practica y acotada: ofrece un entorno reproducible de generacion de imagenes por difusion en Windows sin necesidad de gestionar dependencias de Python manualmente. El repositorio ocupa 51,4 GB y no declara pipeline, idiomas ni descargas, lo que confirma que es un contenedor de herramientas y pesos, no un modelo publicable en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Distribucion de software (Forge Neo) sobre modelos de difusion de terceros; los pesos principales son Z-Image Turbo y su derivado Dark Beast BlitZ ZiT |
| Parametros totales | No disponible (no se declara el tamano de los modelos de difusion incluidos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (generacion de imagenes); el text encoder Qwen3 4B impone el limite de tokens de prompt, no especificado |
| Tipos de cuantizacion | BF16 y FP8 para Dark Beast; pesos fp16 safetensors para los ControlNet; el resto de pesos en sus formatos originales |
| Idiomas soportados | No disponible (los prompts dependen del text encoder Qwen3 4B y de CLIP, no declarados por el autor) |
| Licencia | AGPL-3.0 para el empaquetado y el codigo de Forge Neo; cada modelo incluido tiene su propia licencia (Apache-2.0, OpenRAIL, condiciones de Civitai) |
| Formato de pesos | safetensors (ControlNet, IP-Adapter), archivos de difusion en el formato nativo de Forge; entorno Python y codigo en `sys.tar.lz4` y `sdw.tar.lz4` |

## Arquitectura y entrenamiento

El componente software es Forge Neo, una interfaz de inferencia para modelos de difusion que gestiona pipelines de Stable Diffusion, carga de LoRAs, ControlNet, IP-Adapter y upscalers. El paquete anade un gestor de modelos propio, scripts de arranque (`cs_1_lite.bat` para interfaz simple, `cs_2_full.bat` para completa), un instalador que descarga un Python portable y un mecanismo de actualizacion que aplica parches desde el propio repositorio (`setup/setup_patch.bat`).

Los modelos de imagen no se entrenan aqui: se copian sin modificar desde sus fuentes. El nucleo es Z-Image Turbo (original de Tongyi-MAI, redistribuido por Comfy-Org), un modelo de difusion acompanado de un text encoder Qwen3 de 4B parametros y un VAE. Sobre el se ofrece Dark Beast BlitZ ZiT en BF16 y FP8, un ajuste derivado de Z-Image Turbo del que no se documentan datos de entrenamiento, numero de pasos ni composicion del dataset. Los ControlNet 1.1 para SD 1.5 (canny, depth, inpaint, lineart, tile) y el IP-Adapter plus permiten condicionamiento estructural y por imagen de referencia. No hay informacion sobre RLHF, DPO ni innovaciones de decodificacion; el unico mecanismo destacable es la cuantizacion FP8 para reducir huella de VRAM.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante Z-Image Turbo y Dark Beast BlitZ ZiT, en precision BF16 o FP8.
- Control estructural con ControlNet 1.1 SD 1.5: canny, depth, inpaint, lineart y tile.
- Condicionamiento por imagen de referencia con IP-Adapter SD 1.5 plus.
- Ajuste de estilo y detalle mediante LoRAs: Advanced Enhancer, Detail Slider v4 y Realistic Snapshot ZIT v5 (fuerza recomendada 0,6-0,7).
- Escalado de imagen con el upscaler 4x NMKD-Siax 200k.
- Estimacion de profundidad mediante Depth Anything ControlNet.
- Preprocesado automatico con CLIP-ViT-H y BLIP, descargados por Forge en el primer uso.
- Interfaz con dos modos de UI (simple y completa) y gestor de modelos integrado.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de audio.

## Casos de uso

- Estudio de generacion de imagenes local: un artista o disenador instala el paquete en un PC Windows con unos 20 GB libres y obtiene un entorno funcional sin configurar Python ni dependencias, usando `cs_1_lite.bat` para sesiones rapidas.
- Prototipado de pipelines de difusion: el entorno completo con Forge Neo permite probar combinaciones de ControlNet, IP-Adapter y LoRAs antes de trasladar la configuracion a un servidor de produccion.
- Reproducibilidad a largo plazo: al conservar copias de los pesos en `models/`, el build sigue funcionando aunque las paginas originales de Civitai o Hugging Face se retiren, algo util para archivos y auditorias.
- Control de composicion en ilustracion: con ControlNet canny y lineart se puede partir de un boceto o de una foto y mantener la estructura mientras se cambia el estilo con prompts.
- Edicion e inpainting: el ControlNet de inpaint permite retocar regiones concretas de una imagen existente sin regenerar el resto del lienzo.
- Transferencia de estilo fotografico: IP-Adapter plus junto con la LoRA Realistic Snapshot ZIT v5 permite generar retratos o escenas realistas a partir de una referencia visual.
- Restauracion y ampliacion de imagenes: el upscaler 4x NMKD-Siax 200k sirve para reescalar resultados de baja resolucion en flujos de trabajo de impresion o publicacion web.
- Entorno de ensenanza: al estar todo empaquetado, es util en talleres donde los alumnos no pueden instalar dependencias globales en sus equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas FID, CLIP score, tiempos de inferencia ni comparaciones cuantitativas con otros modelos de difusion.

## Requisitos de hardware

- Espacio en disco: unos 20 GB libres durante la instalacion; el repositorio completo ocupa 51,4 GB y los pesos se descargan aparte.
- VRAM estimada: no disponible de forma explicita; la existencia de variantes BF16 y FP8 de Dark Beast sugiere que FP8 esta pensada para GPUs con menos memoria, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. Por la naturaleza del stack (Z-Image Turbo con text encoder Qwen3 4B) se requiere una GPU NVIDIA con soporte CUDA, sin que se indique modelo minimo.
- Cabe en GPU de consumo: previsiblemente si en configuraciones FP8, pero no hay confirmacion ni lista de modelos soportados.
- Opciones de despliegue: el paquete esta disenado para Windows con scripts `.bat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion de este tipo. La interfaz subyacente es Forge Neo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos incluidos | Licencia | Distribucion |
|---|---|---|---|---|
| RenderVision (este) | Paquete portable de Forge Neo para Windows | Z-Image Turbo, Dark Beast, ControlNet 1.1, IP-Adapter, LoRAs | AGPL-3.0 (empaquetado) y licencias por modelo | Hugging Face, scripts `.bat` |
| Forge Neo (Haoming02) | Interfaz de inferencia | Ninguno incluido; el usuario aporta los pesos | AGPL-3.0 | GitHub |
| ComfyUI | Interfaz de inferencia por grafos | Ninguno incluido; ecosistema amplio de nodos | GPL-3.0 | GitHub, portable builds |
| Automatic1111 WebUI | Interfaz de inferencia | Ninguno incluido | AGPL-3.0 | GitHub |

La comparativa se limita a herramientas de despliegue porque RenderVision no es un modelo entrenado y no admite comparacion por parametros, contexto o benchmarks frente a otros modelos de difusion.

## Limitaciones y advertencias

- No es un modelo propio: el autor no entrena ni evalua los pesos; cualquier problema de calidad, sesgo o alucinacion visual proviene de los modelos de terceros incluidos.
- Licencias heterogeneas: el empaquetado es AGPL-3.0, pero cada peso tiene su licencia (Apache-2.0, OpenRAIL, condiciones de Civitai). Antes de uso comercial hay que revisar `models/LICENSES.md`, y varios modelos de Civitai exigen consultar su pagina original.
- Riesgo de contenido no deseado: al ser un pipeline de difusion sin filtros declarados, puede generar imagenes sesgadas, estereotipadas o inapropiadas segun el prompt; no se documentan mitigaciones.
- Dependencia de Windows: la instalacion se basa en scripts `.bat` y un Python portable; no hay soporte documentado para Linux o macOS.
- Paginas de origen inestables: el propio autor reconoce que algunos modelos (Dark Beast, epiCPhotoGasm) ya no estan disponibles en su fuente original, lo que complica verificar procedencia y licencia.
- Sin metricas de calidad ni de rendimiento: no hay benchmarks, tiempos de inferencia ni requisitos de VRAM publicados, lo que dificulta planificar despliegues.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusion publica que permita contrastar su funcionamiento.
- Actualizaciones mediante parches descargados del propio repositorio: implica confiar en el autor para aplicar cambios sobre el entorno instalado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kartashovt/RenderVision
- Instalador: https://huggingface.co/kartashovt/RenderVision/resolve/main/Install_RenderVision.bat
- Actualizador: https://huggingface.co/kartashovt/RenderVision/resolve/main/update_RenderVision.bat
- Forge Neo (base del build): https://github.com/Haoming02/sd-webui-forge-classic
- Z-Image Turbo (Comfy-Org): https://huggingface.co/Comfy-Org/z_image_turbo
- ControlNet 1.1 fp16 safetensors: https://huggingface.co/comfyanonymous/ControlNet-v1-1_fp16_safetensors
- IP-Adapter y coleccion de control: https://huggingface.co/lllyasviel/sd_control_collection
- Upscaler 4x NMKD-Siax 200k: https://huggingface.co/gemasai/4x_NMKD-Siax_200k
- Depth Anything: https://github.com/LiheYoung/Depth-Anything
- LoRA Advanced Enhancer (Civitai): https://civitai.com/models/106717
- LoRA Detail Slider v4 (Civitai): https://civitai.com/models/153562
- LoRA Realistic Snapshot ZIT v5 (Civitai): https://civitai.com/models/2268008
- Modelo epiCPhotoGasm (Civitai): https://civitai.com/models/132632

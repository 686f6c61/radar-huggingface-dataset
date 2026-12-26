# Ironhammer/MOSS-Image-SFT

## Resumen

MOSS-Image-SFT es un modelo de generacion de imagenes a partir de texto (text-to-image) de la familia MOSS-Image, desarrollado por OpenMOSS y publicado en Hugging Face por el usuario Ironhammer como un ajuste supervisado (SFT) derivado de OpenMOSS-Team/MOSS-Image-Base. El modelo esta orientado a la generacion de imagenes de alta fidelidad con control preciso de la disposicion de textos y objetos, y su variante SFT mejora respecto a la base en la agrupacion de texto y la organizacion de composiciones complejas.

Entre sus caracteristicas distintivas destaca la capacidad de interpretar instrucciones en lenguaje natural, secuencias de etiquetas y layouts en formato JSON para controlar la colocacion del texto y la disposicion de los objetos. El modelo utiliza la canalizacion `MOSSImagePipeline` de diffusers, con un transformer y un codificador de texto en bfloat16 y un VAE en float32 (que emplea el decodificador pequeno de FLUX.2). Su licencia Apache 2.0 y su arquitectura abierta lo convierten en una alternativa relevante para equipos que necesitan generar imagenes con texto integrado de forma controlada en entornos de produccion.

El modelo soporta los idiomas ingles y chino, lo que lo hace util para aplicaciones que requieran renderizado de texto en ambos idiomas, como carteles, vallas publicitarias, interfaces de usuario o documentacion visual. Su tamano no esta verificado en la informacion disponible y el repo ocupa 27,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (MOSS-Image); transformer y codificador de texto en bfloat16, VAE en float32 con decodificador pequeno de FLUX.2 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE, o no se especifica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, fp16/bf16; el ejemplo usa bfloat16 y float32 para el VAE) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, empaquetado para diffusers |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un ajuste supervisado de MOSS-Image-Base. La arquitectura subyacente es un modelo de difusion text-to-image con un transformer (posiblemente DiT o una variante similar) y un codificador de texto, ambos operando en bfloat16, mientras que el VAE y el ruido inicial utilizan float32. El VAE incluido emplea el decodificador pequeno de FLUX.2. La inferencia se realiza mediante la canalizacion personalizada `MOSSImagePipeline` de la libreria diffusers, y se recomienda el uso de un scheduler reconfigurado a partir de la configuracion del propio pipeline.

El modelo es capaz de procesar prompts en lenguaje natural, secuencias de etiquetas y layouts JSON para controlar la disposicion de textos y objetos. Respecto al modelo base, el SFT mejora la claridad en la agrupacion de texto y la organizacion de composiciones complejas (por ejemplo, pizarras o notas adhesivas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El modelo base y el SFT estan documentados en el informe tecnico asociado (arXiv:2610.23374) y en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de imagenes a partir de texto en ingles y chino.
- Control de la disposicion de textos y objetos mediante prompts en lenguaje natural, secuencias de etiquetas y layouts JSON.
- Renderizado de texto legible integrado en la imagen (notas, carteles, etiquetas, pantallas).
- Generacion de composiciones complejas con organizacion mejorada gracias al ajuste SFT.
- Compatibilidad con la libreria diffusers (pipeline `MOSSImagePipeline`) y con ComfyUI mediante un plugin nativo.
- Soporte para distintos tamanos de imagen (el ejemplo utiliza 1024x1024) y parametros de inferencia como `num_inference_steps`, `guidance_scale` y `uncond_skip_layers`.
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de tool calling, agentes, vision por computador ni audio.

## Casos de uso

- **Generacion de carteles y material publicitario con texto en ingles y chino**: el modelo puede crear carteles con textos legibles y bien ubicados gracias a su soporte de prompts descriptivos y layouts JSON, ideal para campanas en mercados bilingues.
- **Maquetacion de paneles informativos y pizarras**: la variante SFT produce agrupaciones de texto mas claras y organizadas, adecuada para generar imagenes de pizarras, guias visuales o infografias con estructura controlada.
- **Prototipado de interfaces de usuario**: permite generar mockups con texto integrado mediante JSON layouts que definen la posicion de elementos, util para iterar disenos de forma rapida.
- **Creacion de notas adhesivas y etiquetas de producto**: el ejemplo de la model card muestra una nota manuscrita en chino sobre una nevera, lo que demuestra su utilidad para generar imagenes con texto manuscrito o de rotulacion.
- **Generacion de imagenes para educacion y documentacion**: puede ilustrar conceptos con anotaciones textuales en ambos idiomas, apoyando materiales didacticos o manuales visuales.
- **Pipeline creativo en ComfyUI**: al existir un plugin nativo, se puede integrar en flujos de trabajo de diseno donde se encadenan generaciones con control de texto y composicion.
- **Investigacion en generacion condicionada por layout**: su soporte de layouts JSON lo hace util para experimentos sobre control espacial en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. El repo ocupa 27,2 GB, y el ejemplo usa bfloat16 para transformer y codificador de texto y float32 para el VAE; se recomienda una GPU con al menos 24 GB de VRAM para ejecutar el pipeline completo en 1024x1024, aunque no se confirma en la documentacion.
- **GPU recomendadas**: se menciona una GPU NVIDIA con soporte CUDA (PyTorch 2.9 o superior) y se indica que el ejemplo usa `pipe.to("cuda")`. No se detallan modelos concretos como A100, H100 o RTX 4090.
- **Compatibilidad con GPU de consumo**: no confirmada; por el tamano del repo (27,2 GB) es probable que requiera GPU de gama alta, pero no hay datos oficiales.
- **Opciones de despliegue**: diffusers (`MOSSImagePipeline` con `trust_remote_code=True`), integracion con ComfyUI mediante plugin nativo, y opciones de CPU offload y compilacion mencionadas en la guia rapida del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-Image-SFT | No disponible | No disponible | Apache 2.0 | Hugging Face, ModelScope | Variante SFT de MOSS-Image-Base, enfocada en layout y texto |
| MOSS-Image-Base | No disponible | No disponible | Apache 2.0 segun la familia | Hugging Face, ModelScope | Modelo base sin ajuste SFT |
| Otros modelos text-to-image open source (p. ej. FLUX.2, SDXL) | No disponible en la informacion | No disponible | Variable | Variable | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos similares. La informacion solo permite comparar conceptualmente con el modelo base de la misma familia.

## Limitaciones y advertencias

- **Idiomas**: solo se soportan ingles y chino; no se documenta cobertura para otros idiomas.
- **Tamano y requisitos**: el repo ocupa 27,2 GB y no se especifican requisitos de VRAM; es probable que no quepa en GPU de consumo, aunque no se confirma.
- **Riesgo de alucinacion**: como modelo generativo de imagenes, puede producir textos ilegibles o malformados, especialmente en composiciones complejas.
- **Sesgos**: no se dispone de informacion sobre sesgos conocidos.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las dependencias (VAE de FLUX.2, pipeline personalizado) por si tienen condiciones adicionales.
- **Dependencias externas**: el uso de `custom_pipeline="pipeline_moss_image"` y `trust_remote_code=True` implica ejecutar codigo del repositorio, lo que requiere confianza en la fuente.
- **Soporte limitado de layouts**: aunque se aceptan layouts JSON, no se detallan las limitaciones o esquemas exactos en la informacion disponible.
- **Actualizacion reciente**: el modelo fue creado el 26 de diciembre de 2026 y tiene 0 descargas y 0 likes, por lo que la comunidad apenas lo ha validado.

## Enlaces

- Hugging Face: https://huggingface.co/Ironhammer/MOSS-Image-SFT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Variante SFT de referencia: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- ModelScope Base: https://modelscope.cn/models/openmoss/MOSS-Image-Base
- ModelScope SFT: https://modelscope.cn/models/openmoss/MOSS-Image-SFT
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Image
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image
- Plataforma API MOSI: https://platform.mosi.cn/
- Pagina del proyecto: https://openmoss.github.io/MOSS-Image/
- Informe tecnico (PDF): https://github.com/OpenMOSS/MOSS-Image/blob/main/paper/MOSS_Image_Technical_Report.pdf
- arXiv: https://arxiv.org/abs/2610.23374
- Guia de usuario (EN): https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Guia de usuario (ZH): https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md
- ComfyUI: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- X (Twitter): https://x.com/Open_MOSS
- Discord: https://discord.gg/nXFWEyvbb

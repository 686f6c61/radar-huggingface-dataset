# CaaretAI/MOSS-Image-SFT

## Resumen

MOSS-Image-SFT es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por OpenMOSS y publicado en Hugging Face bajo el identificador CaaretAI/MOSS-Image-SFT. Se trata de un ajuste fino supervisado (SFT) derivado del modelo base OpenMOSS-Team/MOSS-Image-Base, con el que comparte arquitectura y pipeline de inferencia. Su proposito es mejorar la organizacion visual y el agrupamiento de texto en escenas complejas, un aspecto en el que el modelo base mostraba carencias.

El modelo emplea la arquitectura propia de la familia MOSS-Image, integrada en la libreria diffusers mediante el pipeline personalizado MOSSImagePipeline. Cuenta con aproximadamente 5.082 millones de parametros en formato safetensors y un repositorio de 27,2 GB. Soporta indicaciones en lenguaje natural, secuencias de etiquetas y disposiciones en formato JSON para controlar la ubicacion del texto y la composicion de los objetos, lo que lo hace especialmente util para generar imagenes con texto legible y bien estructurado.

Es relevante ahora porque aborda uno de los problemas mas persistentes de los modelos de difusion: la representacion fiable de texto dentro de la imagen generada, incluyendo texto en chino. Su licencia Apache 2.0 y su integracion con diffusers, ComfyUI y una API alojada lo convierten en una opcion accesible tanto para experimentacion como para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image de la familia MOSS-Image (pipeline MOSSImagePipeline en diffusers) |
| Parametros totales | 5.082.308.624 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 para transformer y text encoder; VAE y ruido inicial en float32) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un modelo de difusion para generacion de imagenes condicionada por texto, construido sobre la misma arquitectura y pipeline que MOSS-Image-Base. El pipeline personalizado MOSSImagePipeline gestiona la inferencia, con el transformer y el text encoder en bfloat16 y el VAE en float32. El VAE incluido utiliza el decodificador pequeno de FLUX.2. El modelo acepta tres modalidades de indicacion: lenguaje natural, secuencias de etiquetas y disposiciones en formato JSON que permiten controlar la colocacion del texto y la disposicion de los objetos en la escena.

El entrenamiento consiste en un ajuste fino supervisado (SFT) sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. Segun la informacion disponible, el SFT produce un agrupamiento de texto mas claro y una disposicion mas organizada (por ejemplo, en escenas de pizarra blanca). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El informe tecnico referenciado (arXiv:2610.23374) probablemente contiene estos detalles, pero no se incluyen en el material disponible.

## Capacidades

- Generacion de imagenes a partir de descripciones en lenguaje natural.
- Generacion condicionada por secuencias de etiquetas (tag sequences).
- Control de composicion mediante disposiciones en formato JSON, incluyendo ubicacion de texto y disposicion de objetos.
- Renderizado de texto dentro de la imagen, con soporte destacado para texto en chino (por ejemplo, notas manuscritas).
- Soporte bilingue: ingles y chino.
- Integracion con diffusers mediante pipeline personalizado (MOSSImagePipeline).
- Compatibilidad con ComfyUI a traves de un plugin nativo disponible en ComfyUI Manager.
- Parametros de inferencia ajustables: num_inference_steps, guidance_scale, altura y anchura, y uncond_skip_layers.
- No se menciona soporte de tool calling, agentes ni vision de entrada en la informacion disponible.

## Casos de uso

- Generacion de material promocional con texto integrado: el modelo puede crear carteles, banners o publicaciones donde el texto debe aparecer legible y bien agrupado, aprovechando el control mediante JSON para fijar la posicion del texto.
- Diseno de pizarras y esquemas visuales: gracias a la mejora en agrupamiento de texto del SFT, es adecuado para generar pizarras blancas, diagramas anotados y material educativo con rotulos claros.
- Creacion de imagenes con rotulacion en chino: util para equipos que necesitan generar contenido visual con texto en chino, como notas, etiquetas o senaletica, sin recurrir a edicion posterior.
- Prototipado rapido de conceptos visuales: con soporte en diffusers y ComfyUI, se integra en flujos de diseno iterativos para explorar composiciones antes de la produccion final.
- Generacion de escenas con disposicion controlada: el modo JSON permite especificar la colocacion de objetos, lo que resulta util para maquetas de producto, escenas de interior o ilustraciones con requisitos espaciales.
- Automatizacion de contenido visual via API: la plataforma MOSI ofrece acceso por API, lo que permite integrar la generacion de imagenes en pipelines de publicacion automatizada.
- Experimentacion e investigacion: al ser Apache 2.0 y estar integrado en diffusers, sirve como base para estudios sobre generacion de texto en imagenes o para ajustes finos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.082 millones de parametros en bfloat16, los pesos ocupan aproximadamente 10 GB, a lo que hay que sumar el VAE en float32 y las activaciones, por lo que se recomienda un margen adicional.
- GPU recomendadas: no se especifican en la informacion; el ejemplo oficial requiere una GPU NVIDIA con soporte CUDA.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el volumen de pesos, es probable que requiera GPU de gama alta o el modo de offload a CPU que menciona el proyecto.
- Opciones de despliegue: diffusers (>=0.38), ComfyUI (plugin nativo via ComfyUI Manager), interfaz Gradio del proyecto y API alojada MOSI. No se mencionan vLLM, llama.cpp ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles.
- Requisitos de software: Python 3.10 o superior, PyTorch 2.9 o superior, transformers >=5.3, accelerate >=1.10, safetensors >=0.6, Pillow >=10.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni especificaciones de modelos comparables de la misma categoria. Se indica como "no disponible".

## Limitaciones y advertencias

- El modelo solo soporta oficialmente ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Al ser un modelo de difusion, puede generar texto malformado o incoherente en escenas complejas, aunque el SFT mejora el agrupamiento respecto al modelo base.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Riesgo de alucinacion visual: puede producir elementos no solicitados o interpretaciones erroneas de indicaciones ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el informe tecnico y las condiciones de los componentes derivados (por ejemplo, el VAE basado en FLUX.2).
- El uso del pipeline requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo en entornos de produccion.
- No se especifican limitaciones de longitud de contexto ni de resolucion maxima mas alla de los ejemplos a 1024x1024.
- El numero de descargas (15) y de likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaaretAI/MOSS-Image-SFT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT oficial: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Image
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image
- Pagina del proyecto: https://openmoss.github.io/MOSS-Image/
- Informe tecnico (PDF): https://github.com/OpenMOSS/MOSS-Image/blob/main/paper/MOSS_Image_Technical_Report.pdf
- arXiv: https://arxiv.org/abs/2610.23374
- Guia de usuario: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Guia de usuario en chino: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md
- Integracion ComfyUI: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- Plataforma API MOSI: https://platform.mosi.cn/
- ModelScope (base): https://modelscope.cn/models/openmoss/MOSS-Image-Base
- ModelScope (SFT): https://modelscope.cn/models/openmoss/MOSS-Image-SFT
- X (Twitter) de OpenMOSS: https://x.com/Open_MOSS
- Discord de la comunidad: https://discord.gg/nXFWEyvbb

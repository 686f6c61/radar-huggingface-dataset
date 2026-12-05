# ExclusiveMovies/stable-diffusion-xl-base-1.0

## Resumen

Stable Diffusion XL base 1.0 (SDXL) es un modelo de difusion latente texto-a-imagen desarrollado por Stability AI. Esta ficha corresponde a un espejo del repositorio oficial publicado bajo el identificador `ExclusiveMovies/stable-diffusion-xl-base-1.0`, que replica los pesos originales de `stabilityai/stable-diffusion-xl-base-1.0`. El modelo genera imagenes de alta resolucion (hasta 1024x1024 de forma nativa) a partir de descripciones textuales y puede emplearse como modulo autonomo o combinado con el modelo refinador de la misma familia.

Tecnicamente es un UNet de difusion latente con atencion cruzada, acompanado de dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L) y un VAE. El conjunto de pesos suma aproximadamente 2.567 millones de parametros, con un repositorio de 76,9 GB que incluye variantes en safetensors, ONNX y pesos fp16/fp32. La licencia es CreativeML Open RAIL++-M, que permite uso comercial con restricciones de uso responsable.

Su relevancia actual radica en que SDXL sigue siendo una de las bases mas utilizadas del ecosistema open source de generacion de imagenes, con amplio soporte en diffusers, ComfyUI, Automatic1111 y herramientas de despliegue como Optimum (OpenVINO y ONNX Runtime). Este espejo concreto no anade mejoras tecnicas respecto al original y presenta cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet con atencion cruzada) + ensemble of experts con refinador opcional |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | fp16, fp32 (variantes publicadas); cuantizaciones de la comunidad no verificadas en este repositorio |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el model card no declara lista de idiomas) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors, ONNX, diffusers |

## Arquitectura y entrenamiento

SDXL emplea un pipeline de difusion latente en el que un UNet denoisa latentes en el espacio comprimido del VAE. El condicionamiento textual se realiza mediante dos codificadores fijos: OpenCLIP-ViT/G (el mas grande) y CLIP-ViT/L. La innovacion principal frente a versiones anteriores es el esquema "ensemble of experts": el modelo base genera latentes ruidosos de la resolucion objetivo y un modelo refinador especializado completa los ultimos pasos de denoising. El refinador es opcional y se distribuye por separado; el modelo base funciona de forma autonoma. Tambien se puede emplear una tecnica tipo SDEdit (img2img) sobre los latentes generados.

El model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Se documenta que el modelo se evaluo mediante preferencia de usuarios frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, con mejores resultados para la version base y aun mejores al combinar base y refinador. El repositorio incluye pesos en safetensors y ONNX, y la inferencia con diffusers requiere version >= 0.19.0, ademas de `transformers`, `accelerate`, `safetensors` e `invisible_watermark` para la marca de agua invisible.

## Capacidades

- Generacion de imagenes texto-a-imagen con resolucion nativa de hasta 1024x1024.
- Generacion de imagenes de alta resolucion mediante el pipeline base + refinador (ensemble of experts).
- Modificacion de imagenes existentes mediante SDEdit / img2img.
- Condicionamiento textual dual (dos codificadores CLIP) para mejor adherencia al prompt.
- Soporte de marca de agua invisible integrada.
- Compatibilidad con torch.compile para acelerar la inferencia entre un 20 % y un 30 % con PyTorch >= 2.0.
- Soporte de CPU offloading para reducir el uso de VRAM.
- Exportacion y ejecucion via Optimum con OpenVINO y ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagenes.

## Casos de uso

- Generacion de ilustraciones y concept art: el modelo produce imagenes de 1024x1024 a partir de prompts descriptivos, adecuado para equipos de diseno que necesitan iterar rapidamente sobre conceptos visuales.
- Creacion de assets para videojuegos y prototipado: permite generar texturas, personajes y escenarios base que luego se retocan manualmente, reduciendo el tiempo de preproduccion.
- Marketing y publicidad: generacion de variaciones de imagenes de producto o fondos creativos con el pipeline base + refinador para calidad final alta.
- Edicion y retoque de imagenes (img2img): partiendo de una foto o boceto, el modelo reestiliza o completa la imagen manteniendo la composicion original mediante SDEdit.
- Generacion de contenido para redes sociales y blogs: imagenes de portada y material grafico con resolucion suficiente para publicacion web directa.
- Investigacion en difusion: al ser un modelo de referencia ampliamente documentado, sirve como linea base para experimentos de fine-tuning, LoRA, ControlNet y tecnicas de destilacion.
- Despliegue en entornos con hardware limitado: gracias al CPU offloading y a la exportacion ONNX/OpenVINO, puede ejecutarse en maquinas sin GPU dedicada de gama alta, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la informacion disponible. El model card unicamente presenta una grafica de preferencia de usuarios que situa a SDXL por encima de SDXL 0.9, Stable Diffusion 1.5 y 2.1, sin cifras numericas asociadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-10 GB en fp16 para el pipeline base a 1024x1024; el pipeline completo base + refinador requiere del orden de 12-16 GB en fp16.
- GPU recomendadas: NVIDIA A100 o H100 para produccion de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso profesional en estacion de trabajo.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) usando fp16; con `enable_model_cpu_offload` puede ejecutarse en GPUs con menos VRAM a costa de latencia.
- Opciones de despliegue: diffusers (referencia oficial), Optimum con OpenVINO y ONNX Runtime, ComfyUI, Automatic1111, InvokeAI.
- Aceleracion: torch.compile con PyTorch >= 2.0 mejora la velocidad entre un 20 % y un 30 %; xformers recomendado con torch < 2.0 para atencion eficiente en memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Licencia | Disponibilidad |
|---|---|---|---|---|
| SDXL base 1.0 (este modelo) | 2.567 M | 1024x1024 | OpenRAIL++-M | Hugging Face, diffusers, ONNX |
| Stable Diffusion 1.5 | no disponible en esta ficha | 512x512 | CreativeML OpenRAIL-M | Hugging Face, amplio ecosistema |
| Stable Diffusion 2.1 | no disponible en esta ficha | 768x768 | CreativeML OpenRAIL++-M | Hugging Face, amplio ecosistema |
| SDXL 0.9 | no disponible en esta ficha | 1024x1024 | licencia de investigacion | Hugging Face (historico) |

Segun el model card, SDXL base supera en preferencia de usuarios a SDXL 0.9, SD 1.5 y SD 2.1, y la combinacion base + refinador obtiene el mejor resultado global. No se dispone de cifras cuantitativas adicionales para completar la comparativa.

## Limitaciones y advertencias

- Riesgo de sesgos: el modelo puede reproducir estereotipos de genero, raza, cultura o profesion presentes en los datos de entrenamiento; no se documenta mitigacion especifica en el model card.
- Alucinacion visual: puede generar anatomias incorrectas, texto ilegible en la imagen y detalles incoherentes con el prompt, especialmente en escenas complejas o con muchos objetos.
- Idioma: el model card no declara una lista de idiomas soportados; la calidad con prompts en idiomas distintos del ingles no esta garantizada.
- Licencia: la CreativeML Open RAIL++-M permite uso comercial pero impone restricciones de uso responsable (prohibicion de usos daninos, difamatorios o ilegales); es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- Espejo no oficial: este repositorio (`ExclusiveMovies/...`) replica los pesos de Stability AI; conviene verificar la integridad de los ficheros y considerar el repositorio oficial como fuente primaria.
- Repositorio de gran tamano (76,9 GB) con multiples formatos; la descarga completa no es necesaria si solo se usa una variante concreta.
- Sin garantias de soporte ni mantenimiento por parte del autor del espejo (cero descargas y cero likes en la fecha de consulta).
- No apto para tareas de texto, codigo, razonamiento o agentes: su unica funcion es la generacion y modificacion de imagenes.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/ExclusiveMovies/stable-diffusion-xl-base-1.0
- Repositorio oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0/
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Codigo fuente: https://github.com/Stability-AI/generative-models
- Demo: https://clipdrop.co/stable-diffusion
- Documentacion diffusers SDXL: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_xl
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP: https://github.com/openai/CLIP/tree/main
- Optimum: https://github.com/huggingface/optimum
- OpenVINO: https://docs.openvino.ai/latest/index.html
- ONNX Runtime: https://onnxruntime.ai/

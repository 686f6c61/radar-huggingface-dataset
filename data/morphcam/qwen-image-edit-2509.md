# morphcam/Qwen-Image-Edit-2509

## Resumen

Qwen-Image-Edit-2509 es un modelo de edicion de imagenes (image-to-image) desarrollado por el equipo Qwen de Alibaba. Se trata de la iteracion mensual de Qwen-Image-Edit, publicada en septiembre de 2025, y su principal novedad es la capacidad de editar multiples imagenes de entrada simultaneamente, ademas de mejoras sustanciales en la consistencia de identidad de personas, productos y texto. El modelo se distribuye a traves de la libreria diffusers con el pipeline `QwenImageEditPlusPipeline`.

El modelo cuenta con aproximadamente 20.430 millones de parametros (20,4B) en formato safetensors y un repositorio de 57,7 GB. Esta disenado para tareas de edicion de imagen guiada por prompt textual, incluyendo edicion multi-imagen, preservacion de identidad facial, edicion de texto en imagenes (contenido, fuente, color y material) y soporte nativo de ControlNet (mapas de profundidad, bordes y keypoints). Su licencia Apache 2.0 facilita el uso comercial.

La relevancia de esta version radica en que amplia el caso de uso desde la edicion de una sola imagen hacia composiciones multi-imagen (persona + persona, persona + producto, persona + escena) con hasta 1-3 imagenes de entrada, manteniendo coherencia visual. Esto lo posiciona como una herramienta practica para flujos de trabajo de diseno grafico, publicidad y edicion fotografica automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen (image-to-image), basado en la arquitectura Qwen-Image-Edit; pipeline `QwenImageEditPlusPipeline` en diffusers |
| Parametros totales | 20.430.401.088 (aprox. 20,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto textual en tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se usa torch_dtype bfloat16 en el ejemplo oficial) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen-Image-Edit-2509 se construye sobre la arquitectura de Qwen-Image-Edit, un modelo de difusion orientado a edicion de imagenes condicionada por texto. La innovacion principal de esta version es el entrenamiento mediante concatenacion de imagenes, lo que permite procesar multiples imagenes de entrada en una sola pasada y habilitar la edicion multi-imagen. El modelo incorpora soporte nativo de ControlNet, incluyendo mapas de profundidad, mapas de bordes y mapas de keypoints, lo que permite un control estructural preciso sobre la edicion.

En cuanto a los datos de entrenamiento, la model card no especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las mejoras declaradas se centran en la consistencia de identidad (rostros, productos y texto) y en la capacidad multi-imagen, con un rendimiento optimo documentado para 1 a 3 imagenes de entrada. No se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Edicion de imagenes guiada por prompt textual (image-to-image).
- Edicion multi-imagen: soporta combinaciones como persona + persona, persona + producto y persona + escena, con optimo entre 1 y 3 imagenes de entrada.
- Preservacion mejorada de identidad facial en edicion de retratos, incluyendo cambios de pose y diversos estilos de retrato.
- Preservacion de identidad de producto para edicion de posters y material comercial.
- Edicion de texto en imagenes: modificacion de contenido, fuente, color y material del texto renderizado.
- Soporte nativo de ControlNet: mapas de profundidad, mapas de bordes y mapas de keypoints (por ejemplo, para cambiar la pose de una persona).
- Generacion de imagenes con soporte de prompt negativo y escalas de guia (`true_cfg_scale`, `guidance_scale`).
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (es un modelo de imagen, no de texto).

## Casos de uso

- Edicion de retratos con preservacion de identidad: el modelo mantiene la identidad facial al cambiar poses o estilos, lo que resulta util para estudios fotograficos que necesitan variaciones de un mismo sujeto sin perder el parecido.
- Composicion publicitaria persona + producto: permite integrar a una persona con un producto en una escena coherente, adecuado para catalogos y campanas de marketing que requieren montajes realistas.
- Edicion de posters y material de marca: la preservacion de identidad de producto y la edicion de texto (fuente, color, material) facilitan la adaptacion de posters a distintas versiones sin rehacer el diseno.
- Composicion de escenas con multiples sujetos: la entrada persona + persona permite crear escenas con dos individuos interactuando, util para ilustracion editorial y contenido narrativo.
- Control de pose mediante ControlNet: el uso de mapas de keypoints permite cambiar la postura de una persona en una imagen existente, aplicable a animacion, previsualizacion y diseno de personajes.
- Retoque y sustitucion de texto en imagenes: la edicion de contenido y estilo tipografico sirve para localizar material grafico o corregir rotulos en imagenes de producto.
- Flujos automatizados de edicion por lotes: al integrarse en diffusers con el pipeline `QwenImageEditPlusPipeline`, puede incorporarse en pipelines de procesamiento por lotes para estudios de diseno y agencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,4B parametros en bfloat16, los pesos ocupan aproximadamente 40,9 GB, por lo que se requiere una GPU con al menos 48 GB de VRAM para inferencia en precision completa, o bien tecnicas de offloading.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) y GPUs profesionales con 48 GB o mas.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantizacion u offloading; no se documentan opciones de cuantizacion oficiales.
- Opciones de despliegue: diffusers (pipeline `QwenImageEditPlusPipeline`), con soporte de `torch_dtype=torch.bfloat16` y `.to('cuda')`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de este tipo en la informacion disponible).
- Latencia y throughput: no disponibles. El ejemplo oficial usa 40 pasos de inferencia (`num_inference_steps=40`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion multi-imagen | ControlNet nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-Edit-2509 | 20,4B | no aplica | Si (1-3 imagenes) | Si | Apache 2.0 | Hugging Face, ModelScope |
| Qwen-Image-Edit (agosto 2025) | no disponible | no aplica | No documentado | No documentado | Apache 2.0 | Hugging Face |
| Otros modelos de edicion de imagen | no disponible | no aplica | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; la referencia mas directa es la version anterior Qwen-Image-Edit, respecto a la cual 2509 anade edicion multi-imagen, mayor consistencia y ControlNet nativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; como modelo entrenado con datos de imagen a gran escala, puede reflejar sesgos de representacion.
- Riesgo de alucinacion visual: no cuantificado; la edicion generativa puede alterar detalles no solicitados, especialmente en texto y rostros.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de entrenamiento.
- Caveats para produccion: el rendimiento optimo se documenta para 1-3 imagenes de entrada; con mas imagenes no se garantiza la calidad. No se publican benchmarks ni metricas de latencia, lo que dificulta la planificacion de capacidad.
- El modelo es de edicion de imagen, no de texto; no dispone de tool calling ni de razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/morphcam/Qwen-Image-Edit-2509
- Hugging Face (modelo original): https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-Edit-2509
- Tech Report: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog: https://qwenlm.github.io/blog/qwen-image-edit/
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-Edit
- GitHub: https://github.com/QwenLM/Qwen-Image
- Discord: https://discord.gg/CV4E9rpNSD
- Qwen Chat: https://chat.qwen.ai/

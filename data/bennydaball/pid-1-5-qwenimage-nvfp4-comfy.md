# BennyDaBall/PiD-1.5-qwenimage-nvfp4-comfy

## Resumen

PiD 1.5 qwenimage NVFP4 es una cuantización del decodificador PiD v1.5 de NVIDIA, publicada por BennyDaBall para su uso directo en ComfyUI. PiD (Pixel Diffusion) es un decodificador de difusión de píxeles en 4 pasos que sustituye al VAE tradicional en la familia de latentes qwen-image y devuelve una imagen con 4× la resolución de entrada. El modelo original lo desarrolla NVIDIA; la versión que nos ocupa es una reconversión del repaquete bf16 de Comfy-Org (PixelDiT) a formato NVFP4 con grupo de 16, manteniendo en bf16 las capas críticas para la calidad.

La relevancia de esta ficha es práctica: reduce el peso del fichero de 2,61 GB a 1,09 GB (un 42 % del tamaño original) y acelera ligeramente la decodificación (16 s frente a 20 s para un máster de 33 MP en una RTX 5090), sin exigir hardware Blackwell ni parches del núcleo de ComfyUI. Se carga con un `UNETLoader` estándar y se acompaña de flujos de trabajo listos para usar, tanto en modo de una sola pasada como con mosaico (tiling) para resoluciones muy altas.

Se trata de un modelo de imagen a imagen (image-to-image) especializado en superresolución y upscaling, no de un modelo de lenguaje. La licencia NSCLv1 restringe el uso a investigación y evaluación no comercial, incluidas las obras derivadas, lo que condiciona cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de píxeles (PixelDiT) para decodificación latente a píxeles; decodificador de 4 pasos destilado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | NVFP4 con grupo de 16; capas críticas para la calidad en bf16 |
| Idiomas soportados | no disponible (no aplica; el texto lo aporta el codificador Gemma 2 2B IT) |
| Licencia | NSCLv1 (uso no comercial, investigación y evaluación; incluye derivados) |
| Formato de pesos | diffusion-single-file (safetensors de ComfyUI); repo de 2,2 GB, fichero de 1,09 GB |
| Modelo base | nvidia/PiD v1.5 qwenimage (repaquete bf16 de Comfy-Org/PixelDiT) |
| Pasos de inferencia | 4 (destilado) |
| Factor de escala | 4× resolución por pasada |
| Codificador de texto | gemma_2_2b_it_elm_bf16.safetensors (CLIPLoader tipo `pixeldit`) |
| VAE de decodificación final | pixel_space_vae.safetensors |
| Requisitos de software | ComfyUI ≥ 0.32 (probado en 0.33.0) |

## Arquitectura y entrenamiento

El modelo es un decodificador de difusión de píxeles (PixelDiT) que opera en el espacio de píxeles en lugar de en el espacio latente del VAE. Partiendo de un latente de la familia qwen-image, ejecuta una difusión destilada de 4 pasos que reconstruye la imagen a 4× la resolución del latente de entrada. La variante aquí publicada no reentrena el modelo: es una conversión de precisión del repaquete bf16 de Comfy-Org, en la que la mayoría de los pesos se cuantizan a NVFP4 con granularidad de grupo 16 y se preservan en bf16 las capas sensibles a la calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas por NVIDIA en el modelo original. La model card del autor tampoco detalla el proceso de calibración de la cuantización más allá de la mención a la conservación selectiva de capas en bf16. La innovación técnica destacable es doble: por un lado, la propia naturaleza del decodificador PiD, que sustituye al VAE y multiplica la resolución en una sola pasada; por otro, la cuantización NVFP4 funcional en GPUs no Blackwell, algo que el autor subraya explícitamente.

## Capacidades

- Decodificación latente a píxeles con factor de escala 4× sobre latentes de la familia qwen-image.
- Superresolución y upscaling de imágenes: de aproximadamente 1 MP a 5376×3072 en una sola pasada.
- Generación de imágenes de muy alta resolución mediante mosaico (tiling): hasta 7680×4352 (33 MP) sin costuras visibles.
- Decodificación en 4 pasos, lo que reduce el coste computacional frente a decodificadores de difusión de más pasos.
- Integración nativa en ComfyUI mediante nodos estándar (`UNETLoader`, `PiDConditioning`, KSampler de 4 pasos).
- Compatibilidad con flujos de trabajo de una sola pasada y con flujos con tiling a través de la extensión ComfyUI-Latent-Tiled-PiD.
- Preservación de detalle fino en rostros, rotulación y desenfoque de fondo (bokeh), según las comparativas A/B incluidas por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio; no es un modelo multimodal de texto.

## Casos de uso

- Restauración y ampliación de material fotográfico de archivo: a partir de un render o escaneo de baja resolución se obtiene una versión de hasta 33 MP con detalle en rostros y texto, adecuada para impresión o catalogación.
- Pipeline de ilustración digital en ComfyUI: el artista genera un boceto a ~1 MP con un modelo qwen-image y lo decodifica a 4× en una sola pasada, manteniendo el flujo dentro de la interfaz estándar.
- Producción de fondos y assets para videojuegos: la decodificación por mosaico permite obtener texturas de gran formato (7680×4352) sin costuras, listas para su recorte y empaquetado.
- Postproducción de cartelería y material promocional: la preservación de rotulación en las pruebas A/B del autor sugiere utilidad en piezas donde el texto debe permanecer legible tras el escalado.
- Investigación en decodificadores de difusión: la variante NVFP4 permite estudiar el impacto de la cuantización de 4 bits con grupo 16 en la calidad de reconstrucción frente al bf16 de referencia.
- Prototipado en estaciones de trabajo con GPU de consumo: al no requerir Blackwell ni parches del núcleo, se puede validar el flujo completo en equipos modestos antes de escalar a infraestructura mayor.
- Evaluación comparativa de decodificadores VAE frente a decodificadores de difusión de píxeles en tareas de superresolución, usando los flujos incluidos como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente aporta métricas de tiempo de decodificación y tamaño de fichero:

| Metrica | NVFP4 (esta version) | bf16 (referencia) |
|---|---|---|
| Tamano del fichero | 1,09 GB | 2,61 GB |
| Tiempo de decodificacion de un master de 33 MP (RTX 5090) | 16 s | 20 s |
| Resolucion maxima en una sola pasada | 5376×3072 | no disponible |
| Resolucion maxima con tiling | 7680×4352 | no disponible |

No se aportan cifras de PSNR, SSIM, LPIPS ni comparativas cuantitativas de calidad frente al modelo bf16; las pruebas incluidas son comparativas visuales A/B con la misma semilla y el mismo latente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 1,09 GB, por lo que el consumo vendrá dominado por las activaciones y por el tamaño del latente de entrada y de la imagen de salida.
- GPU recomendadas: el autor reporta tiempos en una RTX 5090; el modelo funciona en cualquier GPU que ejecute la versión bf16 de PiD, sin requisito de arquitectura Blackwell.
- Cabe en GPU de consumo: sí, siempre que la GPU soporte la ejecución del modelo bf16 original; el recorte de tamaño facilita el ajuste en VRAM.
- Opciones de despliegue: ComfyUI ≥ 0.32 (probado en 0.33.0) con `UNETLoader` estándar; para tiling, la extensión ComfyUI-Latent-Tiled-PiD disponible en ComfyUI Manager y en Comfy Registry.
- Latencia y throughput: 16 s para un máster de 33 MP en RTX 5090 (20 s en bf16); no se publican cifras para otras GPU ni para el modo de una sola pasada.
- Dependencias adicionales: codificador de texto `gemma_2_2b_it_elm_bf16.safetensors` (CLIPLoader tipo `pixeldit`) y `pixel_space_vae.safetensors` en `ComfyUI/models/vae/`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiD 1.5 qwenimage NVFP4 (esta ficha) | Decodificador de difusión de píxeles, 4 pasos | 1,09 GB | 4× por pasada; hasta 33 MP con tiling | NSCLv1 (no comercial) | Hugging Face, ComfyUI |
| nvidia/PiD v1.5 qwenimage (bf16) | Decodificador de difusión de píxeles, 4 pasos | 2,61 GB | 4× por pasada | NSCLv1 (no comercial) | Hugging Face |
| PiD 1.5 flux2 NVFP4 (BennyDaBall) | Decodificador de difusión de píxeles, 4 pasos | no disponible | 4× por pasada; latentes FLUX.2 | NSCLv1 (no comercial) | Hugging Face |
| Decodificador VAE estándar de qwen-image | VAE convolucional | no disponible | 8× espacial típico, sin difusión | según el modelo base | ComfyUI |

La comparación con decodificadores VAE convencionales no es directa: PiD aplica difusión en espacio de píxeles y no una simple convolución, lo que explica su mayor coste por paso pero también su capacidad de recuperar detalle. No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre estas alternativas.

## Limitaciones y advertencias

- Licencia NSCLv1: uso exclusivamente no comercial, de investigación y evaluación; las obras derivadas heredan la restricción. No apta para producción comercial sin licencia adicional de NVIDIA.
- El modelo es un decodificador: no genera imágenes desde texto por sí solo, requiere un latente previo de la familia qwen-image.
- Solo admite latentes qwen-image; para FLUX.2 existe una conversión separada del mismo autor.
- En modo de una sola pasada, el autor advierte que PiD colapsa por encima de ~4K de salida; para resoluciones mayores es obligatorio el flujo con tiling.
- La cuantización NVFP4 puede introducir degradación sutil de calidad frente al bf16; las pruebas publicadas son visuales y no incluyen métricas objetivas.
- No se dispone de información sobre sesgos del modelo original ni sobre el comportamiento con material de entrada de dominios muy alejados del dataset de entrenamiento.
- Riesgo de artefactos y de alucinación de detalle en zonas de la imagen con poca información (texturas repetitivas, texto pequeño, caras lejanas), inherente a los modelos de superresolución generativa.
- No se documentan los idiomas soportados ni el comportamiento del codificador de texto asociado; la ficha del modelo original debe consultarse antes de construir sobre él.
- El autor no está afiliado a NVIDIA ni a Comfy-Org; la validación de la conversión corre a su cargo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyDaBall/PiD-1.5-qwenimage-nvfp4-comfy
- Modelo base NVIDIA PiD: https://huggingface.co/nvidia/PiD
- Paper de PiD: https://arxiv.org/abs/2605.23902
- Variante para FLUX.2: https://huggingface.co/BennyDaBall/PiD-1.5-flux2-nvfp4-comfy
- Extensión de tiling: https://github.com/BennyDaBall930/ComfyUI-Latent-Tiled-PiD
- Comfy Registry del autor: https://registry.comfy.org/publishers/bennydaball
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Ko-fi del autor: https://ko-fi.com/bennydaball

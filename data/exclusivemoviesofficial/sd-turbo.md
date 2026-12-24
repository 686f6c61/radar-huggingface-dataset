# ExclusiveMoviesOfficial/sd-turbo

## Resumen

SD-Turbo es un modelo de difusion texto-a-imagen destilado de Stable Diffusion 2.1, desarrollado por Stability AI y entrenado para sintesis en tiempo real con tan solo una a cuatro evaluaciones de red. Este repositorio concreto (`ExclusiveMoviesOfficial/sd-turbo`) es una copia byte a byte de los pesos originales de `stabilityai/sd-turbo` republicada por EXCLUSIVE MOVIES LTD el 9 de diciembre de 2026, sin entrenamiento ni evaluacion adicionales por parte de esa organizacion.

La innovacion tecnica clave es Adversarial Diffusion Distillation (ADD), una tecnica que combina score distillation sobre un modelo teacher de gran escala con una perdida adversarial para mantener la fidelidad de imagen en regimenes de muy pocos pasos. El modelo genera imagenes de 512x512 en una sola pasada, lo que reduce drasticamente la latencia frente a pipelines tradicionales de 20-50 pasos.

Es relevante para desarrolladores que necesitan generar imagenes de forma iterativa o interactiva (previsualizacion en UI, prototipado rapido), aunque su licencia no es open source y su rendimiento en alineacion de prompt queda por debajo de SDXL-Turbo, recomendado por los propios autores para mayor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de Latent Diffusion (destilado de Stable Diffusion 2.1, autoencoder VAE + U-Net + encoder de texto) |
| Parametros totales | No disponible (el recuento del hub no esta verificado; el tamano del repo es 13,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (texto de entrada condicionado, sin contexto autoregresivo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se distribuyen en safetensors fp16 |
| Idiomas soportados | No disponible |
| Licencia | Stability AI Community License (no es open source, no es openrail++) |
| Formato de pesos | safetensors (repo compartido con diffusers) |

## Arquitectura y entrenamiento

SD-Turbo parte de Stable Diffusion 2.1 y se destila mediante Adversarial Diffusion Distillation. El proceso usa score distillation para aprovechar un modelo difusion teacher de gran escala como senal de supervision, combinado con una perdida adversarial que preserva la fidelidad de imagen cuando se finaliza en uno o dos pasos de muestreo. El modulo VAE comprime latentes, la U-Net realiza la difusion en espacio latente y el encoder de texto puede anularse al enviar `guidance_scale=0.0`. Segun la model card, el modelo funciona con `num_inference_steps=1` para texto-a-imagen y con `num_inference_steps * strength >= 1` para imagen-a-imagen.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no figuran en la informacion disponible. Los autores describen el modelo como un artefacto de investigacion para estudiar modelos de difusion destilados de tamano pequeno. La evaluacion en usuario humano reportada por los autores indica preferencia de calidad y alineacion de prompt de SD-Turbo en un paso frente a LCM-LoRA XL y LCM-LoRA 1.5.

## Capacidades

- Generacion de texto a imagen fotorrealista en una sola evaluacion de red.
- Generacion imagen a imagen con `strength` configurable (requiere `num_inference_steps * strength >= 1`).
- Salida nativa de 512x512 (se pueden usar tamanos superiores, aunque el modelo esta entrenado para 512x512).
- Muestreo en muy pocos pasos (1-4), adecuado para inferencia interactiva.
- Sin necesidad de `negative_prompt` ni `guidance_scale` (se recomienda `guidance_scale=0.0`).
- Integracion directa con la libreria `diffusers` mediante `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible` en el hub).
- No soporta tool calling, function calling, agentes, multi-step reasoning ni modalidades de audio o video.

## Casos de uso

- Prototipado visual de interfaces: generar miniaturas de 512x512 en un solo paso para previsualizar prompts en una herramienta de diseno o un editor de prompts, reduciendo el tiempo de feedback a una fraccion respecto a modelos de 20-50 pasos.
- Aplicaciones de investigacion academica sobre difusion de pocos pasos: usar el modelo como referencia para estudiar ADD, compararla con metodos de destilacion como LCM o DMD en entornos de laboratorio.
- Herramientas educativas interactivas: un aula o demostracion en navegador puede mostrar visualmente efecto prompt a imagen con latencia baja y sin infraestructura pesada.
- Generacion de variaciones sobre una imagen existente (imagen a imagen): aplicar estilizacion o repintado rapido con `strength` y `num_inference_steps` calibrados para 1 paso efectivo.
- Generacion de arte conceptual y bocetos: producir multiples candidatos en segundos para explorar direcciones creativas antes de refinar con un modelo de mayor calidad como SDXL-Turbo.
- Pipelines de investigacion sobre seguridad y sesgos: exponer el modelo a conjuntos de prompts adversarios para medir alucinaciones visuales y sesgos de generacion, tal como proponen los propios autores.
- No es adecuado como generador de produccion de alta fidelidad: los autores recomiendan SDXL-Turbo para mayor calidad y comprension de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada son graficos de estudio de usuario que muestran preferencia de SD-Turbo (a un paso) sobre LCM-LoRA XL y LCM-LoRA 1.5 en calidad de imagen y seguimiento de prompt, sin cifras numericas publicadas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo completo pesa 13,0 GB; con `torch_dtype=torch.float16` y `variant="fp16"` (configuracion recomendada por la model card), la huella es sustancialmente menor, pero el calculo exacto no figura en la informacion proporcionada.
- La model card recomienda ejecutar con `torch.float16` y `.to("cuda")`.
- GPU recomendadas: no disponible. No se especifican GPUs concretas en la informacion.
- Compatibilidad con GPU de consumo: no disponible. No se confirma ni descarta compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: `diffusers` (pipeline oficial en la model card); la etiqueta `endpoints_compatible` sugiere uso con Inference Endpoints del hub, aunque la model card declara `inference: false`.
- Latencia y throughput: no disponibles numericamente; los autores destacan que una sola evaluacion de red basta para generar una imagen de alta calidad, lo que situa la latencia muy por debajo de pipelines multi-paso.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Tamano de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo (este) | No disponible (13,0 GB de repo) | 1-4 | 512x512 | Stability AI Community License | Hugging Face (copia de tercero) |
| SDXL-Turbo | No disponible | 1-4 | 512x512+ | Stability AI Community License | Hugging Face (stabilityai/sdxl-turbo) |
| LCM-LoRA XL | No disponible | Variable | 1024x1024 | No disponible en la informacion | Hugging Face (referencia en model card) |
| LCM-LoRA 1.5 | No disponible | Variable | 512x512 | No disponible en la informacion | Hugging Face (referencia en model card) |

Los propios autores recomiendan SDXL-Turbo sobre SD-Turbo cuando se necesita mejor calidad y comprension de prompt. En el estudio de usuario citado, SD-Turbo a un paso fue preferido sobre LCM-LoRA XL y LCM-LoRA 1.5 en calidad de imagen y alineacion de prompt. No hay datos cuantitativos de MMLU, FID, CLIP Score ni otros benchmarks de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es una copia no oficial de los pesos de `stabilityai/sd-turbo` republicada por EXCLUSIVE MOVIES LTD; los pesos son byte a byte identicos al original (verificado el 9 de diciembre de 2026), pero el autor de la copia no ha entrenado ni evaluado el modelo.
- La licencia es la Stability AI Community License, que no es open source y exige consultar https://stability.ai/license para uso comercial; no es openrail++.
- SD-Turbo se distribuye como artefacto de investigacion; su calidad y alineacion de prompt son inferiores a las de SDXL-Turbo segun los propios autores.
- Riesgo de alucinacion visual y de sesgos de generacion: los prompts pueden producir contenido sesgado o inesperado; el modelo no incorpora un sistema de moderacion propio.
- No ofrece soporte ni garantia por parte de Stability AI ni del republicador.
- Longitud de contexto y componentes de texto: la model card no detalla la longitud maxima del prompt ni los idiomas soportados; los idiomas aparecen como no disponibles en el hub.
- Para imagen a imagen es necesario que `num_inference_steps * strength >= 1`; un ajuste menor provoca que no se ejecute ningun paso de denoising.
- No requiere `guidance_scale` ni `negative_prompt`; usar `guidance_scale > 0` puede degradar la salida.
- En produccion conviene auditar sesgos y casos de uso potencialmente dañinos antes de exponer el modelo a usuarios, dado el alcance amplio de generacion texto-a-imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Repositorio original: https://huggingface.co/stabilityai/sd-turbo
- Repositorio original SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo/
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Licencia: https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Informe sobre uso comercial: https://stability.ai/license
- Membresia comercial: https://stability.ai/membership
- Paper tecnico: https://stability.ai/research/adversarial-diffusion-distillation
- Codigo de entrenamiento e inferencia: https://github.com/Stability-AI/generative-models
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Manifiesto de procedencia de la copia: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md

# DharunSN/densepose-fashion-controlnet

## Resumen

DensePose Fashion ControlNet es un adaptador ControlNet para Stable Diffusion 2.1-base, desarrollado por el usuario DharunSN, que permite generar imagenes de personas vestidas siguiendo una pose corporal especifica codificada como mapa DensePose. El modelo resuelve un problema concreto del ambito de la moda: visualizar prendas sobre cuerpos en posiciones arbitrarias sin necesidad de fotografias reales del modelo, manteniendo la coherencia entre la pose de entrada y la ropa descrita en el prompt.

Tecnicamente se trata de un ControlNet de 364.228.240 parametros (aproximadamente 364 M) almacenado en safetensors float32 (1,46 GB de pesos), que se acopla a los pesos de `stabilityai/stable-diffusion-2-1-base`. La condicion de entrada es un mapa DensePose de tres canales RGB sobre fondo negro, no un esqueleto OpenPose. El modelo esta pensado exclusivamente para prompts en ingles y su dominio de entrenamiento es la visualizacion de prendas de vestir.

Es relevante ahora porque cubre un nicho poco servido dentro del ecosistema ControlNet: la combinacion de condicionamiento denso de superficie corporal (DensePose) con generacion textil, lo que resulta util para prototipado rapido de catalogo, previsualizacion de colecciones y herramientas de e-commerce. El autor advierte que es un modelo experimental entrenado en una sola GPU con precision mixta, por lo que su calidad queda por detras de los ControlNets de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (adaptador para UNet de Stable Diffusion 2.1-base) |
| Parametros totales | 364.228.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; ventana de texto la del tokenizador CLIP de SD 2.1, 77 tokens) |
| Tipos de cuantizacion | float32 en safetensors (1,46 GB); compatible con carga en float16 via `torch_dtype` |
| Idiomas soportados | ingles (en) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (formato diffusers) |
| Modelo base | stabilityai/stable-diffusion-2-1-base |
| Condicionamiento | mapa DensePose RGB de 3 canales |
| Tamano del repo | 30,1 GB |
| Pipeline | text-to-image |
| Descargas | 18 |
| Likes | 7 |

## Arquitectura y entrenamiento

El modelo es un `ControlNetModel` de Diffusers, es decir, una copia parcial de los bloques del encoder de la UNet de Stable Diffusion 2.1 con conexiones zero-convolution que inyectan la condicion de pose en la UNet congelada. La entrada de control es un mapa DensePose de tres canales que codifica la superficie corporal con colores sobre fondo negro; el adaptador aprende a alinear esa informacion espacial con la generacion de la prenda y del cuerpo. Los pesos se distribuyen en safetensors float32 con un total de 364.228.240 parametros.

Segun la model card, el entrenamiento se realizo con precision mixta en una unica GPU, lo que el propio autor identifica como causa de que la fidelidad de pose y la calidad de imagen queden por detras de los ControlNets de produccion. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de difusion de este tipo). El dominio declarado es moda y visualizacion de prendas, y los ejemplos del repositorio proceden de mapas DensePose de prendas denim masculinas y salidas en 512x512 y 768x1152.

## Capacidades

- Generacion text-to-image condicionada por pose: produce una persona vestida que sigue el mapa DensePose de entrada.
- Control de la prenda mediante prompt en ingles, con recomendacion de describir primero el tipo, color y material de la ropa.
- Generacion de escenas y fondos junto al sujeto (playa, calle, estudio, etc.) segun el prompt.
- Soporte de multiples poses: de pie, agachado, piernas cruzadas, manos al pecho, etc., siempre que el mapa DensePose este en el estilo de los ejemplos del repositorio.
- Resoluciones de 512x512 por defecto y salidas verticales de 768x1152 en los ejemplos.
- Ajuste de la fuerza de condicionamiento mediante `controlnet_conditioning_scale`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Prototipado de catalogo de moda: a partir de un mapa DensePose de una pose concreta, generar variantes de una prenda con distintos colores y materiales para previsualizar una coleccion antes de fabricar muestras fisicas.
- E-commerce y fichas de producto: generar imagenes de una prenda sobre un cuerpo en poses estandarizadas (frontal, tres cuartos, sentado) sin sesion fotografica, usando el prompt para fijar tipo, color y tejido.
- Previsualizacion de outfits combinados: describir en el prompt varias prendas (por ejemplo, abrigo verde, jersey y pantalon blanco) y comprobar como se combinan sobre una misma pose.
- Herramientas de diseno para ilustradores: usar el ControlNet como capa de condicionamiento de pose dentro de un flujo Stable Diffusion 2.1 para generar personajes vestidos con una silueta controlada.
- Investigacion en condicionamiento denso: servir de punto de partida o referencia para experimentos que comparen DensePose frente a OpenPose u otras representaciones de pose en tareas de generacion textil.
- Generacion de material para campanas: producir imagenes de ambiente (playa, calle) con un modelo vestido en una pose fijada, reduciendo coste frente a produccion fotografica, siempre con revision humana por las limitaciones del modelo.
- Aumento de datos sinteticos: generar pares pose-ropa para entrenar o evaluar modelos de segmentacion de prendas o de estimacion de pose en dominio moda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, precision de pose) ni comparaciones numericas con otros ControlNets.

## Requisitos de hardware

- VRAM estimada: el ControlNet en float32 ocupa unos 1,46 GB; en float16 aproximadamente 0,73 GB. Sumado a la UNet y al VAE de SD 2.1-base en float16, la inferencia completa requiere del orden de 6-8 GB de VRAM en 512x512.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para lotes grandes o resoluciones 768x1152.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB) usando `torch_dtype=torch.float16` y `enable_model_cpu_offload()` si es necesario.
- Opciones de despliegue: Diffusers con `StableDiffusionControlNetPipeline`, `enable_model_cpu_offload()` para memoria baja; tambien es compatible con runners basados en Diffusers (por ejemplo, servidores de inferencia que envuelvan ese pipeline). No se documenta soporte nativo en llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran de la GPU y del numero de pasos (el ejemplo usa 30 pasos de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DharunSN/densepose-fashion-controlnet | 364 M | DensePose RGB | SD 2.1-base | CreativeML OpenRAIL-M | Hugging Face, 18 descargas |
| lllyasviel/control_v11p_sd15_openpose | no disponible en la informacion | OpenPose (esqueleto) | SD 1.5 | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| ControlNets oficiales de SD 2.1 (p. ej. de la familia thibaud/controlnet-sd21) | no disponible en la informacion | Canny, depth, openpose, etc. | SD 2.1-base | CreativeML OpenRAIL-M | Hugging Face |

La diferencia principal frente a los ControlNet OpenPose es el tipo de condicionamiento: DensePose aporta informacion de superficie corporal (silueta y partes del cuerpo coloreadas) en lugar de solo articulaciones, lo que puede favorecer el ajuste de la prenda a la forma del cuerpo, a costa de requerir mapas DensePose en el estilo exacto del repositorio. Frente a los ControlNets oficiales de SD 2.1, este modelo esta especializado en moda y entrenado de forma experimental en una sola GPU, por lo que su calidad general probablemente sea inferior.

## Limitaciones y advertencias

- Modelo experimental entrenado en una sola GPU con precision mixta: el propio autor advierte que la calidad de imagen y la fidelidad de pose estan por detras de los ControlNets de produccion.
- Requiere mapas DensePose en el mismo estilo que los ejemplos del repositorio; las imagenes tipo esqueleto OpenPose no son el formato esperado.
- Solo funciona con Stable Diffusion 2.x (embeddings de texto de 1024 dimensiones); no es compatible con pipelines de SD 1.5 ni SDXL.
- Solo admite prompts en ingles; el rendimiento con otros idiomas no esta soportado ni documentado.
- Riesgo de alucinacion visual: puede generar prendas, cuerpos o fondos incoherentes con el prompt, especialmente con poses poco representadas en el entrenamiento.
- Sesgos conocidos: al estar entrenado en un dominio de moda acotado (los ejemplos usan prendas denim masculinas), puede reproducir sesgos de genero, corporalidad y etnia presentes en los datos; no se documentan mitigaciones.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibicion de usos daninos descritos en la licencia); conviene revisar las clausulas de atribucion y de uso antes de integrarlo en produccion.
- Repositorio de 30,1 GB: la descarga completa es pesada aunque los pesos del ControlNet sean solo 1,46 GB.
- Para produccion se recomienda revision humana de las salidas y no usar el modelo como unica fuente en comunicacion comercial sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DharunSN/densepose-fashion-controlnet
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1-base
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Documentacion de ControlNet en Diffusers: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/controlnet
- Documentacion de DensePose (Facebook AI Research): https://github.com/facebookresearch/DensePose

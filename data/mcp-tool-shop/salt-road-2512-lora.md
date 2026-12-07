# mcp-tool-shop/salt-road-2512-lora

## Resumen

Salt Road Style LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusion texto-a-imagen Qwen-Image-2512, desarrollado por el usuario mcp-tool-shop. Su funcion es inyectar un estilo visual concreto, denominado "saltroad style", que reproduce la estetica de laminas pintadas al gouache de puertos del norte de Europa de principios de la Edad Moderna. El adaptador se entrena sobre 73 laminas sinteticas de 1344x768 generadas previamente con el propio Qwen-Image-2512, lo que lo convierte en un caso de destilacion de estilo autorreferente.

El modelo resuelve el problema de obtener coherencia estilistica en la generacion de arte de entorno (environment art) sin necesidad de reentrenar el modelo base. Con un rango de 16 y 1.500 pasos de entrenamiento, el adaptador modifica unicamente el bloque UNet/MMDiT del pipeline, manteniendo congelado el codificador de texto. El repositorio ocupa 0.3 GB y los pesos se distribuyen en un unico archivo safetensors de 295.145.280 bytes.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de evaluacion de LoRAs con metricas objetivas (DINOv2, SigLIP2 y auditorias con Qwen3-VL-8B) sobre 1.020 renders retenidos, algo poco habitual en adaptadores de estilo. La licencia Apache-2.0 tanto del adaptador como del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusion texto-a-imagen (Qwen-Image-2512, MMDiT) |
| Parametros totales | no disponible (adaptador LoRA; pesos de 295.145.280 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp16; el modelo base admite bf16) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (`salt_road_2512_armA_s202.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado exclusivamente a los bloques UNet/MMDiT del modelo Qwen-Image-2512, con el codificador de texto congelado. Se entreno con `ostris/ai-toolkit` version 0.13.41, usando el trainer `sd_trainer` en su variante `qwen_image:2512`. La configuracion incluye 1.500 pasos, semilla de entrenamiento 202, buckets multi-aspecto de resolucion `[512, 768, 1024]` (Arm A), optimizador `adamw8bit`, tasa de aprendizaje 1e-4, scheduler `flowmatch` con timesteps ponderados, computo en bf16, guardado en fp16 y caption dropout de 0.05.

El dataset de entrenamiento son 73 laminas sinteticas de 1344x768 del conjunto `mcp-tool-shop/salt-road-style` (CC-BY-4.0), todas generadas con Qwen-Image-2512. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de seleccion: se compararon cuatro checkpoints (armA_s101, armA_s202, armB_s101, armB_s202) mas el modelo base sobre 1.020 renders retenidos, usando embeddings DINOv2, alineacion texto-imagen SigLIP2 y 540 auditorias de defectos con Qwen3-VL-8B. Se aplico una regla de empate por varianza de semilla: una diferencia entre brazos solo cuenta si supera la varianza intra-brazo `|s101 - s202|`. Bajo esa regla, Arm A y Arm B empatan en las tres metricas principales, por lo que se eligio la receta mas barata (Arm A). Dentro de Arm A, la semilla s202 gano por mayor tasa de aprobacion VLM (0.9917 frente a 0.9750) y menor tasa de defecto `text_leak` (0.0083 frente a 0.0250).

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo "saltroad style": ilustracion pintada al gouache con estetica de puertos del norte de Europa de principios de la Edad Moderna.
- Aplicacion de estilo coherente sobre tres categorias de prompt: personajes (`char`), entornos (`env`) y objetos (`prop`).
- Transferencia de estilo sobre el modelo base Qwen-Image-2512 sin reentrenar el codificador de texto.
- Soporte multi-aspecto mediante buckets de resolucion 512, 768 y 1024.
- Integracion con la libreria `diffusers` mediante `QwenImagePipeline` y `load_lora_weights`.
- Capacidad multilingue limitada: la model card declara unicamente ingles (`en`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no de texto.

## Casos de uso

- Arte conceptual de entornos para videojuegos: generar variaciones rapidas de puertos, muelles y arquitectura costera con un estilo pictorico homogeneo, usando prompts de categoria `env` que obtuvieron tasa de aprobacion VLM de 1.0000 en la evaluacion.
- Ilustracion editorial con identidad visual consistente: producir laminas de acompanamiento para articulos o libros manteniendo la paleta y textura gouache caracteristica del estilo saltroad.
- Diseno de personajes secundarios: generar retratos y figuras con el estilo del adaptador (categoria `char`, aprobacion VLM de 0.9667) para prototipado rapido de reparto visual.
- Creacion de assets de props y atrezo: objetos y utileria de escena con el estilo aplicado (categoria `prop`, aprobacion VLM de 1.0000), utiles para bibliotecas de assets en produccion de animacion o juegos.
- Generacion de material de referencia para artistas: servir como punto de partida estilistico que el ilustrador humano refina despues, dado que los pesos son ligeros (0.3 GB) y se cargan sobre el base en `diffusers`.
- Investigacion sobre evaluacion de LoRAs: reutilizar el protocolo de metricas (DINOv2, SigLIP2, auditoria VLM) y los conjuntos de evaluacion publicados para comparar adaptadores de estilo de forma objetiva.
- Prototipado de direccion de arte: iterar rapidamente sobre propuestas visuales antes de comprometer recursos de produccion, gracias a la licencia Apache-2.0 que permite uso comercial.

## Benchmarks y rendimiento

Resultados de la evaluacion wave-0 sobre 1.020 renders retenidos (segun la model card):

| Metrica | base | armA (512/768/1024) | armB (768/1024/1328) |
|---|---:|---:|---:|
| Renders (`n_vlm`) | 60 (60) | 480 (240) | 480 (240) |
| DINOv2 centroid cos | 0.19633 | 0.34029 | 0.34480 |
| DINOv2 max train cos (mean / p95) | 0.32740 / 0.55719 | 0.45081 / 0.77481 | 0.45899 / 0.77542 |
| SigLIP2 no-trig cos | 0.21061 | 0.21630 | 0.21641 |
| Qwen3-VL-8B pass | 0.9667 | 0.9833 | 0.9958 |
| `text_leak` | 0.0167 | 0.0167 | 0.0042 |

Comparativa por semilla dentro de Arm A y Arm B (`n_embed = 240`, `n_vlm = 120` cada uno):

| Checkpoint | DINOv2 centroid cos | DINOv2 max train cos (mean / p95) | SigLIP2 full cos | SigLIP2 no-trig cos | Qwen3-VL-8B pass | `text_leak` |
|---|---:|---:|---:|---:|---:|---:|
| armA_s101 | 0.34144 | 0.44711 / 0.75840 | 0.21307 | 0.21567 | 0.9750 | 0.0250 |
| armA_s202 (publicado) | 0.33913 | 0.45451 / 0.79939 | 0.21302 | 0.21692 | 0.9917 | 0.0083 |
| armB_s101 | 0.33618 | 0.45362 / 0.77542 | 0.21204 | 0.21567 | 1.0000 | 0.0000 |
| armB_s202 | 0.35342 | 0.46436 / 0.76100 | 0.21419 | 0.21715 | 0.9917 | 0.0083 |

Desglose de Arm A por categoria de prompt:

| Categoria | Renders (`n_vlm`) | DINOv2 centroid cos | SigLIP2 no-trig cos | Qwen3-VL-8B pass | `text_leak` |
|---|---:|---:|---:|---:|---:|
| `char` | 240 (120) | 0.37796 | 0.22749 | 0.9667 | 0.0333 |
| `env` | 120 (60) | 0.36021 | 0.21772 | 1.0000 | 0.0000 |
| `prop` | 120 (60) | 0.24501 | 0.19249 | 1.0000 | 0.0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; depende del modelo base Qwen-Image-2512 y del pipeline `diffusers` en bf16. El adaptador en si ocupa 0.3 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base requiere una GPU con soporte CUDA y memoria suficiente para un modelo de difusion de imagen en bf16.
- Cabida en GPU consumer: no confirmado en la informacion disponible; el adaptador es ligero pero el modelo base condiciona el requisito.
- Opciones de despliegue: `diffusers` con `QwenImagePipeline` y `load_lora_weights` (unico metodo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salt-road-2512-lora (este) | Qwen-Image-2512 | LoRA r16, 295 MB | no aplica | apache-2.0 | Hugging Face |
| saltroad-style-lora | Qwen-Image (anterior) | LoRA sobre mismo dataset | no aplica | no disponible | Hugging Face |
| Qwen-Image-2512 (base) | — | no disponible | no aplica | apache-2.0 | Hugging Face |

La model card menciona explicitamente el adaptador anterior `mcp-tool-shop/saltroad-style-lora`, entrenado sobre el mismo dataset de laminas pero con el modelo base `Qwen/Qwen-Image` en lugar de `Qwen/Qwen-Image-2512`. No se han publicado metricas comparativas entre ambos adaptadores en la informacion disponible.

## Limitaciones y advertencias

- Todas las imagenes de entrenamiento son sinteticas, generadas con Qwen-Image-2512; los resultados son por tanto AI-generated y pueden heredar sesgos del modelo base.
- El estilo esta acotado a la estetica de puertos del norte de Europa de principios de la Edad Moderna; fuera de ese dominio el adaptador puede degradar la fidelidad al prompt.
- La categoria `char` presenta la peor tasa de aprobacion VLM (0.9667) y la mayor tasa de `text_leak` (0.0333) dentro de Arm A; conviene revisar los renders de personajes.
- El p95 de DINOv2 max train cos alcanza 0.79939, por debajo del umbral de memorizacion de 0.92 declarado por los autores, pero indica cierta proximidad a las imagenes de entrenamiento.
- Idioma declarado unicamente ingles (`en`); no hay evidencia de soporte multilingue en los prompts.
- Licencia Apache-2.0 en adaptador y modelo base, lo que permite uso comercial; el dataset de entrenamiento es CC-BY-4.0 y requiere atribucion.
- No es un modelo de texto: no soporta razonamiento, codigo, tool calling ni agentes. Cualquier expectativa en ese sentido es erronea.
- Solo 75 descargas y 0 likes en el momento de la consulta; comunidad y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/salt-road-2512-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/mcp-tool-shop/salt-road-style
- Dataset de evaluacion: https://huggingface.co/datasets/mcp-tool-shop/qwen-image-2512-lora-evals
- Adaptador anterior sobre Qwen-Image: https://huggingface.co/mcp-tool-shop/saltroad-style-lora
- Trainer utilizado: https://github.com/ostris/ai-toolkit

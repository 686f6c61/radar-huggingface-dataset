# maryanlup/OT-RF

## Resumen

OT-RF (Optimal Transport for Rectified Flow Image Editing) es un pipeline de edición de imágenes zero-shot presentado en WACV 2026 por Marian Lupașcu y Mihai Sorin Stupariu. No es un modelo generativo con pesos propios: es una implementación de código sobre Diffusers que aplica una guía basada en transporte óptimo (optimal transport, OT) al proceso de inversión y edición de modelos de rectified flow, concretamente FLUX.1-dev. El repositorio de Hugging Face solo aloja el código del pipeline; los pesos se descargan del modelo base FLUX.1-dev, que está sujeto a su propia licencia con acceso restringido (gated).

El problema que aborda es la inversión de imágenes en modelos de flujo rectificado: dado que estos modelos no tienen un proceso inverso trivial como los modelos de difusión clásicos, la edición fiel de una imagen de entrada requiere técnicas de inversión aproximadas. OT-RF propone un enfoque unificado que combina métodos de inversión con métodos directos mediante una guía de transporte óptimo, permitiendo editar una imagen preservando su estructura sin reentrenamiento.

Es relevante para investigadores y desarrolladores que trabajen en edición de imágenes con FLUX y quieran control fino sobre la fidelidad estructural frente a la adherencia al prompt, con parámetros ajustables como `transport_strength`, `ot_guidance_phase` y `eta`. El pipeline opera a 1024x1024 píxeles con 28 pasos de inversión e inferencia en el ejemplo publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de inversión y edición sobre rectified flow (modelo base FLUX.1-dev, transformer) |
| Parametros totales | No disponible (depende de FLUX.1-dev; el repo OT-RF no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen); resolución de trabajo 1024x1024 |
| Tipos de cuantizacion | No disponible (heredados de FLUX.1-dev: bfloat16 en el ejemplo; cuantizaciones de la comunidad aplicables al modelo base) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el ejemplo usa inglés) |
| Licencia | MIT (código del pipeline); los pesos de FLUX.1-dev tienen licencia propia con acceso gated |
| Formato de pesos | No aplica al repo OT-RF (solo código Python); pesos del base en safetensors vía Diffusers |

## Arquitectura y entrenamiento

OT-RF no entrena un modelo nuevo. Se construye sobre FLUX.1-dev, un transformer de flujo rectificado, y añade un pipeline (`OptimalTransportRFInversionPipeline`) que envuelve al `FluxPipeline` mediante `from_pipe`. El método realiza una inversión de la imagen de entrada (`invert`) que devuelve latentes invertidos, latentes de imagen e IDs de latentes, y luego aplica la edición con guía de transporte óptimo controlada por parámetros como `transport_strength` (0.3 en el ejemplo), `ot_guidance_phase` (0.3), `eta` (0.9) y los timesteps de inicio y parada (`start_timestep=0`, `stop_timestep=7/28`).

La innovación técnica es la formulación unificada de métodos de inversión y métodos directos bajo un marco de transporte óptimo, que guía la trayectoria de edición para preservar la estructura de la imagen original mientras se aplica el cambio solicitado por el prompt. El paper asociado (arXiv:2508.02363) detalla la formulación; no se dispone en la información proporcionada de detalles sobre datos de entrenamiento, número de tokens o uso de RLHF/DPO, ya que el método es zero-shot y no entrena sobre un dataset propio.

## Capacidades

- Edición de imágenes guiada por prompt en modo image-to-image sobre FLUX.1-dev.
- Inversión de imágenes en el espacio latente de modelos de flujo rectificado (`invert`).
- Control fino de la fidelidad estructural frente a la adherencia al prompt mediante `transport_strength` y `ot_guidance_phase`.
- Edición zero-shot: no requiere entrenamiento ni fine-tuning adicional.
- Control del rango de edición mediante `start_timestep` y `stop_timestep`.
- Control de estocasticidad mediante `eta`.
- Opción de desactivar la guía de prompt (`respect_prompt_guidance=False`) para priorizar la preservación de la imagen.
- Integración nativa con Diffusers y con el ecosistema de FLUX.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking (es un pipeline de imagen).

## Casos de uso

- Edición de retratos y rostros: el ejemplo oficial invierte una cara a 1024x1024 y aplica el prompt "a person wearing glasses", preservando la identidad gracias a la guía OT sobre la estructura original.
- Restauración selectiva de imágenes: invertir una foto y editar solo una región o atributo ajustando `stop_timestep` para limitar cuánto se aparta la generación del original.
- Prototipado en investigación de métodos de inversión: el pipeline expone parámetros de OT y timesteps que permiten reproducir y comparar experimentos del paper de forma directa en Diffusers.
- Edición de producto en e-commerce: cambiar atributos (color, accesorios, fondo) manteniendo la geometría del objeto, útil para generar variantes sin re-fotografiar.
- Post-producción creativa: aplicar cambios guiados por texto sobre bocetos o renders conservando la composición, con control de fuerza de transporte para evitar deformaciones.
- Evaluación comparativa de pipelines de edición: al ser código MIT sobre FLUX.1-dev, sirve como baseline reproducible frente a métodos de inversión alternativos en benchmarks de edición de imagen.
- Demos e integración en Spaces: el autor publica un Space de demostración, lo que facilita desplegar una interfaz de edición sin infraestructura propia más allá de la GPU para FLUX.1-dev.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo OT-RF no contiene pesos; los requisitos vienen determinados por FLUX.1-dev.
- VRAM estimada para FLUX.1-dev en bfloat16: en torno a 24 GB o más para inferencia a 1024x1024; el ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`.
- GPU recomendadas: A100, H100, L40S o RTX 4090 (24 GB) para el modelo base en precisión completa de bfloat16.
- En GPUs consumer de 24 GB (RTX 3090, RTX 4090) es viable con el modelo base; para 16 GB o menos se requieren cuantizaciones o técnicas de offloading del ecosistema FLUX, no documentadas en este repo.
- Opciones de despliegue: Diffusers (vía `custom_pipeline="pipeline_flux_rf_inversion"` y `OptimalTransportRFInversionPipeline`), además de las opciones habituales de FLUX.1-dev (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de imagen de este tipo).
- Latencia y throughput: no disponibles; el ejemplo usa 28 pasos de inversión y 28 de inferencia, lo que implica un coste doble respecto a una generación simple de FLUX.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OT-RF | Pipeline de edición sobre FLUX.1-dev | No aplica (sin pesos propios) | 1024x1024 | MIT (código) | Hugging Face, GitHub, Space |
| FLUX.1-dev | Modelo base de rectified flow | No disponible en la informacion | 1024x1024 | Gated, licencia propia | Hugging Face (gated) |
| Métodos de inversión para difusión (p. ej. DDIM inversion) | Técnicas de inversión | No aplica | Depende del modelo base | Variable | Implementaciones en Diffusers y repos de la comunidad |

No se dispone en la información proporcionada de comparativas numéricas con otros métodos de edición de imagen ni de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar FLUX.1-dev, cuyo acceso está restringido y cuya licencia debe aceptarse por separado; la licencia MIT del repo OT-RF no cubre los pesos del base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB: es un repositorio de código recién publicado, sin validación comunitaria amplia.
- El método es zero-shot y depende de la calidad de la inversión; pueden aparecer artefactos o pérdida de detalle en imágenes complejas.
- El ejemplo solo documenta prompts en inglés; no hay información sobre soporte multilingüe.
- Riesgo de que el resultado no respete el prompt si se prioriza la preservación estructural (`respect_prompt_guidance=False`).
- Requiere hardware de gama alta para FLUX.1-dev; no se documentan recetas de cuantización específicas para este pipeline.
- Al ser un pipeline de investigación presentado en WACV 2026, la API puede cambiar y no hay garantías de mantenimiento a largo plazo.
- No se documentan sesgos específicos; los sesgos del modelo base FLUX.1-dev son aplicables.

## Enlaces

- Hugging Face del pipeline: https://huggingface.co/maryanlup/OT-RF
- Paper (Hugging Face Papers): https://huggingface.co/papers/2508.02363
- arXiv: https://arxiv.org/abs/2508.02363
- Código en GitHub: https://github.com/marianlupascu/OT-RF
- Demo (Space): https://huggingface.co/spaces/maryanlup/OT-RF
- Vídeo: https://www.youtube.com/watch?v=ceJxfEnBIxQ
- Póster WACV 2026: https://wacv.thecvf.com/virtual/2026/poster/955
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev

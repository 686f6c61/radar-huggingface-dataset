# data-archetype/moss_image_base_dmd2

## Resumen

moss_image_base_dmd2 es un adaptador LoRA de destilación para el modelo de difusión de texto a imagen MOSS-Image-Base, desarrollado por el usuario data-archetype sobre los pesos de OpenMOSS-Team. Su función es reducir drásticamente el coste de inferencia: sustituye las 50 pasos guiados del modelo base (con classifier-free guidance) por 8 pasos a CFG 1 y sin prompt negativo, gracias a una destilación por distribución (distribution matching distillation, DMD2). El resultado es un adaptador de rango 128 (v1) o 256 (v2) que se carga junto al modelo base sin modificar sus pesos.

El modelo pertenece a la familia MOSS-Image, una arquitectura de difusión transformer con text encoder basado en Qwen3.5 de 9B y VAE derivado de Flux2. El adaptador está pensado para integrarse en ComfyUI o en Diffusers mediante PEFT, y es compatible tanto con MOSS-Image-Base como con MOSS-Image-SFT y la mayoría de sus fine-tunes, además de poder combinarse con otros LoRAs. Su licencia Apache 2.0 y su reducido tamaño (5,5 GB de repositorio) lo hacen atractivo para despliegues de generación de imágenes con latencia baja.

La relevancia actual del adaptador reside en que permite generar imágenes de aproximadamente 1 megapíxel en 8 pasos con una sola pasada por paso, lo que multiplica el throughput frente al modelo base y facilita su uso en entornos con recursos limitados o en pipelines de producción que exigen tiempos de respuesta ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación sobre difusión transformer (MOSS-Image-Base); sampler de ruido fresco con FlowMatchEulerDiscreteScheduler |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a imagen); resolución de salida ~1 megapíxel, cualquier relación de aspecto soportada por el base |
| Tipos de cuantizacion | bf16 (pesos del adaptador); el modelo base admite variantes int8 y w4a8 del text encoder en ComfyUI |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA para ComfyUI y adaptador PEFT para Diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de destilación por distribución (DMD2) aplicado sobre el transformer de difusión de MOSS-Image-Base. La versión v1 es un único estudiante de rango 128; la v2, recomendada, emplea rango 256 y se entrenó sobre un dataset más amplio y variado, fusionando dos estudiantes destilados con guiado distinto: uno que omite los bloques 22 y 24 (más nítido pero menos diverso) y otro que omite el bloque 22 con CFG 2.5. El entrenamiento sustituye el muestreo guiado de 50 pasos del modelo base por 8 pasos a CFG 1 sin prompt negativo, con el guiado incorporado en los pesos del adaptador.

El sampler asociado es específico: en cada paso se toma la estimación limpia del modelo y se vuelve a añadir ruido fresco hasta el siguiente nivel (equivalente al sampler `lcm` de ComfyUI), con un schedule de 8 tiempos equiespaciados bajo un flow shift de 4,4817 (aproximadamente 1, 0,969, 0,931, 0,882, 0,818, 0,729, 0,599 y 0,39). El adaptador debe cargarse sin fusionar en los pesos bf16, ya que el cambio de pesos es menor que el paso de redondeo de bf16 y se perdería la mayor parte; en ComfyUI se usa el loader de bypass y en Diffusers se aplica mediante PEFT. Los detalles completos de entrenamiento están en el TECH_REPORT.md del repositorio.

## Capacidades

- Generación de imágenes de texto a imagen en 8 pasos a CFG 1, sin prompt negativo, a partir de prompts en inglés o chino.
- Resolución de salida de aproximadamente 1 megapíxel con cualquier relación de aspecto soportada por el modelo base.
- Compatibilidad con MOSS-Image-Base, MOSS-Image-SFT y la mayoría de sus fine-tunes.
- Combinación con otros LoRAs cargados simultáneamente a fuerza 1.
- Integración nativa en ComfyUI mediante workflow incluido (arrastrable) y en Diffusers mediante adaptador PEFT.
- Soporte de dos formatos de pesos equivalentes: LoRA para ComfyUI (claves kohya sobre módulos de ComfyUI, q/k/v fusionados en `qkv`) y adaptador PEFT para el `MOSSImageTransformer` de Diffusers.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio; es exclusivamente un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en producción con latencia baja: al reducir de 50 pasos guiados a 8 pasos a CFG 1, el coste por imagen cae aproximadamente a una sexta parte del modelo base, lo que permite servir peticiones de texto a imagen en tiempo casi interactivo.
- Iteración rápida de prompts en estudios de diseño: los 8 pasos permiten probar variaciones de prompt y relación de aspecto con un ciclo de retroalimentación corto, manteniendo la calidad del modelo base.
- Creación de ilustraciones para blogs y documentación técnica: el adaptador genera imágenes de ~1 MP en inglés o chino, adecuadas para cabeceras y figuras sin necesidad de postprocesado intensivo.
- Integración en ComfyUI para pipelines de posproducción: el workflow incluido y el loader de bypass permiten encadenar el LoRA con otros adaptadores y nodos de upscaling o inpainting dentro de un flujo visual.
- Personalización de estilos sobre fine-tunes de MOSS-Image: al ser compatible con MOSS-Image-SFT y otros fine-tunes, se puede aplicar sobre modelos ya ajustados a un dominio concreto para acelerar su inferencia sin reentrenar.
- Despliegue en entornos con recursos limitados: el adaptador es pequeño (5,5 GB de repositorio) y el modelo base puede usar variantes int8 o w4a8 del text encoder en ComfyUI, lo que reduce los requisitos de VRAM frente a configuraciones bf16 completas.
- Generación bilingüe de contenido para mercados en inglés y chino: los prompts en ambos idiomas están soportados de forma nativa por el text encoder Qwen3.5 del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas como FID, CLIP score ni comparaciones numéricas con otros modelos; únicamente describe el régimen de muestreo (8 pasos, CFG 1, shift 4,4817) y las diferencias cualitativas entre v1 y v2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base MOSS-Image-Base y del text encoder Qwen3.5 de 9B, no solo del adaptador LoRA (5,5 GB de repositorio).
- GPU recomendadas: no especificadas en la información; el modelo base, por su tamaño, requiere GPUs de gama alta tipo A100 o H100 para bf16 completo, y podría ejecutarse en RTX 4090 con cuantización del text encoder.
- Compatibilidad con GPU de consumo: no confirmada en la información; las variantes int8 y w4a8 del text encoder en ComfyUI sugieren que se busca reducir el consumo para GPUs de consumo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image (loader de bypass para el LoRA, sampler `lcm`, scheduler `simple`, nodo ModelSamplingAuraFlow con shift 4,4817) y Diffusers ≥0.38 con transformers ≥5.3, accelerate ≥1.10, safetensors ≥0.6, peft ≥0.21 y Pillow ≥10.
- Latencia y throughput estimados: no disponibles; la reducción de 50 pasos guiados a 8 pasos a CFG 1 implica un coste computacional aproximadamente seis veces menor por imagen, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros adaptadores de destilación comparables (por ejemplo, LoRAs LCM, Turbo o Lightning sobre MOSS-Image) ni métricas que permitan una comparación cuantitativa. La única comparación interna es entre v1 (rango 128, un solo estudiante) y v2 (rango 256, fusión de dos estudiantes, recomendada por mayor variedad de dataset y mejor equilibrio nitidez/diversidad).

## Limitaciones y advertencias

- El adaptador está entrenado para un único sampler y schedule; usar otros samplers o schedulers produce resultados peores, y usar ModelSamplingSD3 en lugar de ModelSamplingAuraFlow o ModelSamplingFlux convierte la salida en ruido.
- El LoRA debe cargarse sin fusionar (loader de bypass en ComfyUI, PEFT en Diffusers); fusionarlo en bf16 pierde la mayor parte del cambio de pesos por el redondeo.
- La v2 fusiona dos estudiantes con guiado distinto; uno de ellos es más nítido pero menos diverso (más colapsado), lo que puede reducir la variedad de salidas en ciertos prompts.
- Solo soporta prompts en inglés y chino; no se documentan otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación; como modelo generativo de imágenes, puede producir contenido inexacto o estereotipado según el prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image-Base tiene su propia licencia que debe verificarse por separado.
- La información de hardware y benchmarks es escasa; para producción conviene validar la VRAM real y la latencia con el modelo base y el text encoder elegidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/data-archetype/moss_image_base_dmd2
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pesos para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Informe técnico: TECH_REPORT.md dentro del repositorio
- Workflow ComfyUI v2: workflows/moss_image_base_dmd2_v2_8step.json (en el repositorio)
- Workflow ComfyUI v2 en formato API: workflows/moss_image_base_dmd2_v2_8step_api.json (en el repositorio)
- Imagen de ejemplo v2 con workflow embebido: images/example_goose_v2.png (en el repositorio)
- PyTorch: https://pytorch.org/get-started/locally/

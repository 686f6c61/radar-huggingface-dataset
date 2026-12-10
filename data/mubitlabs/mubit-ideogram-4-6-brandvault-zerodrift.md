# MubitLabs/Mubit-Ideogram-4.6-BrandVault-ZeroDrift

## Resumen

Mubit-Ideogram-4.6-BrandVault-ZeroDrift es un adaptador de tipo SkillBank desarrollado por MubitLabs para el modelo de edición y generación de imágenes Ideogram 4.6-dev. Se distribuye como un único archivo safetensors de 10,82 MB que aprende un producto industrial ficticio (KESTREL-9, activado con el trigger "KESTRELNINE espresso cube") a partir de 12 imágenes de referencia, sin redistribuir ningún peso del modelo base. Su propuesta central es resolver el drift catastrófico que introduce el fine-tuning LoRA estándar: en lugar de actualizar libremente las matrices de atención, proyecta las actualizaciones sobre el nullspace de un subespacio de preservación de 48 ejemplos.

Técnicamente replica exactamente la configuración de un LoRA Rank-16 de control (rank 16, alpha 32.0, capas 14-33, feed_forward.w2, 5.406.720 parámetros entrenables, 240 pasos, learning rate 3e-4) pero con una restricción de nullspace que bloquea el 98,17 % de la varianza del subespacio de preservación, con una fuga media de 6,2e-7. El resultado es una fidelidad de marca alta (CLIP-I de 0,74532 frente a 0,63295 del base) manteniendo la precisión de edición multietapa y el renderizado tipográfico del modelo original.

Es relevante porque demuestra una alternativa práctica a LoRA para personalización de marcas en modelos de difusión de gama alta: permite inyectar identidad visual concreta sin degradar las capacidades de edición secuencial ni la tipografía, algo crítico en flujos de producción de diseño gráfico y marketing. El adaptador se publica bajo Apache-2.0, aunque el modelo base requiere la licencia no comercial de Ideogram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador SkillBank con proyección de nullspace sobre DiT flow-matching (Ideogram 4.6-dev) |
| Parámetros totales | 5.406.720 parámetros entrenables en el adaptador |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador); modelo base bajo Ideogram 4.6 Non-Commercial License |
| Formato de pesos | safetensors (`brandvault_skillbank.safetensors`, 10,82 MB) |
| Módulo objetivo | `layers.14..33.feed_forward.w2` (12288 → 4608) |
| Rank / Alpha / Scale | 16 / 32.0 / 2.0 |
| Pasos de entrenamiento | 240 |
| Learning rate | 3e-4 |
| Subespacio de preservación | 48 ejemplos (24 edición de retrato + 24 tipografía), 75.624 tokens/capa, 98,17 % varianza bloqueada |
| Fuga media de nullspace | 6,2e-7 |
| Librería | diffusers |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El adaptador se construye sobre Ideogram 4.6-dev, un modelo de difusión basado en transformer (DiT) con flow matching que soporta edición de imágenes multietapa y renderizado tipográfico de alta precisión. El SkillBank de Mubit no modifica la arquitectura del base: inyecta actualizaciones de bajo rango en las capas feed_forward.w2 de los bloques 14 a 33, replicando la geometría de un LoRA Rank-16 convencional para que la comparación sea directa y controlada.

La innovación clave es la proyección de nullspace. Antes del entrenamiento se calcula un subespacio de preservación a partir de 48 ejemplos (24 de edición de retrato y 24 de tipografía), que ocupa 75.624 tokens por capa. Las actualizaciones de los pesos se restringen al complemento ortogonal de ese subespacio, bloqueando el 98,17 % de la varianza (3.898,8 dimensiones bloqueadas frente a 8.389,1 libres). El entrenamiento usa 12 imágenes de referencia del producto KESTREL-9, 240 pasos y un learning rate de 3e-4, con una pérdida final media (últimas 20 iteraciones) de 0,62133 frente a 0,61064 del LoRA estándar, y una magnitud relativa de actualización ‖ΔW‖/‖W‖ de 0,01795. La fuga media de nullspace de 6,2e-7 confirma que las actualizaciones respetan la restricción de forma casi exacta.

## Capacidades

- Generación y edición de imágenes de producto con identidad de marca concreta mediante el trigger "KESTRELNINE espresso cube".
- Edición secuencial multietapa (por ejemplo, cadena lipstick → earrings → coat_color → sunglasses → lighting → background) preservando la coherencia fuera de la región editada.
- Renderizado tipográfico de alta fidelidad, incluyendo carteles con texto como "READ BETWEEN THE LINES" o "YUZU FM".
- Preservación de layout y lettering en imágenes no relacionadas con el producto entrenado.
- Inferencia image-to-image compatible con la librería diffusers.
- Compatibilidad con el modo de edición raw DiT y con el mecanismo opcional snapback del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni audio, al tratarse de un adaptador de imagen.

## Casos de uso

- Creación de material de marketing de producto: el adaptador genera el producto KESTREL-9 en escenas nuevas con alta fidelidad de referencia (CLIP-I 0,74532), adecuado para catálogos y campañas sin sesión de fotografía física.
- Edición de retratos en flujos de estudio: la cadena de seis ediciones secuenciales mantiene el drift fuera de la región editada en 0,01439 LPIPS, lo que permite retoques iterativos sin degradar el resto de la imagen.
- Diseño de carteles y packaging con tipografía: la preservación tipográfica (SSIM 0,93247, LPIPS 0,08249) permite integrar el producto en piezas gráficas con texto sin que el adaptador corrompa el lettering.
- Sustitución de LoRA en pipelines de personalización de marca: al compartir rank, alpha y capas con un LoRA Rank-16, puede intercambiarse en infraestructuras existentes basadas en diffusers sin reconfigurar el pipeline.
- Prototipado rápido de variantes de producto: con 12 imágenes de referencia y 240 pasos de entrenamiento se obtiene un adaptador ligero de 10,82 MB, útil para explorar identidades visuales antes de invertir en un modelo dedicado.
- Producción editorial con consistencia de personaje y producto: la combinación de edición multietapa estable y fidelidad de marca permite generar secuencias de viñetas o ilustraciones manteniendo coherencia entre pasos.
- Evaluación interna de técnicas de regularización: sirve como referencia reproducible para comparar proyección de nullspace frente a LoRA estándar en tareas de preservación de capacidades.

## Benchmarks y rendimiento

Fidelidad de marca en escenas no vistas (N=10):

| Modelo | Ref CLIP-I medio ↑ | Ref CLIP-I máximo ↑ | CLIP-T descripción de marca ↑ |
|---|---:|---:|---:|
| Base Ideogram-4.6-dev | 0,63295 | 0,67564 | 0,17992 |
| LoRA Rank-16 estándar | 0,76339 | 0,80743 | 0,22577 |
| Mubit Nullspace SkillBank | 0,74532 | 0,78678 | 0,21173 |

Drift en edición secuencial de retrato de 6 pasos (raw DiT, snapback=False):

| Métrica | LoRA Rank-16 | Mubit SkillBank | Mejora |
|---|---:|---:|---:|
| SSIM medio fuera de edición (pasos 1-6) ↑ | 0,95916 | 0,98536 | +0,02620 |
| PSNR medio fuera de edición (pasos 1-6) ↑ | 35,802 dB | 41,737 dB | +5,935 dB |
| LPIPS medio fuera de edición (pasos 1-6) ↓ | 0,03461 | 0,01439 | 2,41× menos drift |
| SSIM / LPIPS fuera de edición en paso 6 | 0,86743 / 0,11632 | 0,95520 / 0,05459 | 2,13× menos drift |
| SSIM / LPIPS imagen completa | 0,93523 / 0,05593 | 0,97569 / 0,02770 | 2,02× menos drift |

Preservación tipográfica en 8 carteles no vistos:

| Modelo | SSIM ↑ | LPIPS ↓ | CLIP-I ↑ |
|---|---:|---:|---:|
| LoRA Rank-16 estándar | 0,72748 | 0,50449 | no disponible |
| Mubit Nullspace SkillBank | 0,93247 | 0,08249 | 0,98218 |

## Requisitos de hardware

- El adaptador pesa 10,82 MB, pero la inferencia requiere cargar el modelo base Ideogram-4.6-dev completo; los requisitos de VRAM vienen determinados por el base, no por el adaptador.
- No se especifican en la información disponible los requisitos de VRAM del modelo base; para un DiT de generación de imágenes a 1024×1024 se recomienda consultar la model card de Ideogram-4.6-dev.
- Las evaluaciones se realizaron a 1024×1024 con el sampler V4_6_TURBO_12, 12 pasos, CFG-free y la opción `--no-magic-prompt`.
- Opciones de despliegue: librería diffusers (pipeline image-to-image), requisito declarado en la model card.
- No se publican datos de latencia ni throughput en la información disponible.
- No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a pipelines de difusión de imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Ideogram-4.6-BrandVault-ZeroDrift | SkillBank con nullspace sobre DiT | 5.406.720 | 1024×1024 evaluado | Apache-2.0 (adaptador) | Hugging Face |
| LoRA Rank-16 estándar (control) | LoRA sobre DiT | 5.406.720 | 1024×1024 evaluado | según autor | configuración de referencia en la model card |
| Ideogram-4.6-dev (base) | DiT flow-matching | no disponible | no disponible | Non-Commercial | Hugging Face |

Frente al LoRA estándar, el SkillBank sacrifica una pequeña parte de fidelidad de marca (CLIP-I 0,74532 frente a 0,76339) a cambio de reducir el drift de edición entre 2,4× y 3,4× y de preservar la tipografía con SSIM 0,93247 frente a 0,72748. Frente al base, mejora la fidelidad de marca y mantiene las capacidades de edición y tipografía.

## Limitaciones y advertencias

- El adaptador está entrenado para un único producto ficticio (KESTREL-9) con un trigger específico; no generaliza a otras marcas sin reentrenamiento.
- El modelo base Ideogram-4.6-dev se distribuye bajo licencia no comercial; el uso comercial del adaptador requiere verificar los términos de dicha licencia, ya que Apache-2.0 solo cubre el archivo del adaptador.
- No se redistribuyen pesos del base: es obligatorio descargar Ideogram-4.6-dev por separado.
- No hay información sobre sesgos, alucinación visual o comportamiento en idiomas distintos del inglés.
- Los benchmarks se limitan a N=10 escenas no vistas y 8 carteles tipográficos; la significación estadística es limitada.
- La preservación se ha validado sobre un subespacio de 48 ejemplos concretos; otros dominios de edición podrían presentar drift no medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-BrandVault-ZeroDrift
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Resultados completos: `results/exp_i2_brand_vault.json` (en el repositorio)
- Comparativa visual de marca: `assets/exp_i2_brand_vs_lora_grid.png`
- Comparativa de drift en retrato: `assets/exp_i2_multistep_portrait_grid.png`
- Comparativa tipográfica: `assets/exp_i2_typography_grid.png`

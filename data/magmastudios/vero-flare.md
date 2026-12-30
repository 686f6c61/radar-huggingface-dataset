# MagmaStudios/VERO-Flare

## Resumen
VERO-Flare es un modelo de generación de texto a imagen de la familia VERO desarrollado por Magma Studios (Angelo Fontela). Se trata de un pipeline Diffusers completo en fp16 derivado de `stabilityai/sdxl-turbo`, con un LoRA de estilo cinematográfico y fotorrealista fusionado directamente en los pesos del UNet (46,42 M de parámetros de atención), de modo que se carga sin adaptadores externos. El modelo cuenta con 2,57B de parámetros contados a partir de los `.safetensors` (la insignia de la ficha los redondea a 3B) y el repositorio ocupa 15,4 GB.

El modelo resuelve la generación rápida de imágenes con una estética fotográfica concreta: retratos con luz lateral dramática, escenas urbanas de neón y paisajes con niebla en hora dorada. Funciona en 1 a 8 pasos de inferencia con `guidance_scale=0`, y el autor señala 4 pasos como punto dulce. Es relevante ahora porque permite obtener resultados fotorrealistas coherentes con muy pocos pasos (lo que abarata la inferencia) sobre una base ampliamente disponible como SDXL-Turbo, y porque se publica en diciembre de 2026 con documentación reproducible del entrenamiento.

La segunda versión añade 84 fotos verificadas al dataset original y amplía los buckets de resolución por aspecto, de modo que el modelo rinde mejor en 768 px y en 16:9 sin recortes cuadrados. Está pensado como generador del Space `MagmaStudios/VERO-3.0-Models` y se publica bajo Apache-2.0, con la salvedad de la licencia de la base y de una restricción de uso declarada por el autor en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente sobre SDXL-Turbo (UNet + VAE + codificadores de texto), con LoRA fusionado en el UNet |
| Parámetros totales | 2,57B (pipeline completo en fp16, 6,46 GB); LoRA de atención: 46,42 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un prompt de texto; no se documenta límite de tokens) |
| Tipos de cuantización | No disponible (el repositorio distribuye pesos en fp16; no se documentan cuantizaciones GGUF o int8) |
| Idiomas soportados | Inglés (etiqueta `en`); el autor indica que también responde a descripciones en español |
| Licencia | Apache-2.0 (con licencia de la base `stabilityai/sdxl-turbo` y restricción de uso declarada en la model card) |
| Formato de pesos | Safetensors, fp16, pipeline Diffusers completo con nombres estándar (no requiere `variant="fp16"`) |
| Disparador | `veroflare` |
| Resoluciones | 512 px nativo; 768 px, 1024×576 (16:9), buckets de 0,59 a 0,92 MP durante el entrenamiento |
| Pasos de inferencia | 1 a 8 (4 recomendados), `guidance_scale=0` |

## Arquitectura y entrenamiento
El modelo parte de `stabilityai/sdxl-turbo` con el UNet en fp16 y los módulos VAE y de texto congelados durante el ajuste. El LoRA entrenado tiene rango 32 y alpha 32 sobre los módulos `to_q`, `to_k`, `to_v` y `to_out.0` de la atención (46,42 M de parámetros, aproximadamente el 1,8 % del UNet). Posteriormente se fusiona con `merge_and_unload()` dentro del UNet, de modo que el pipeline resultante no necesita cargar adaptadores. El entrenamiento también incluyó capas de feed-forward (`ff.net.0.proj`, `ff.net.2`, 83,72 M), pero una comparación antes/después con 12 prompts y semillas fijas mostró que esas capas producían imágenes demasiado suaves; por eso el adaptador publicado en `lora/` es solo la parte de atención.

El dataset es `MagmaStudios/VERO-Flare-Dataset`, con 114 fotografías reales de Wikimedia Commons (las 30 de la v1 más 84 nuevas verificadas: 80 horizontales, 29 verticales y 5 cuadradas, con lado menor de al menos 663 px). Las captions combinan la descripción real de cada foto con el disparador `veroflare` y anotaciones de luz, lente, grano y color. El entrenamiento usó 2600 pasos con `batch_size=1` y `gradient_accumulation_steps=4` (650 actualizaciones), buckets de aspecto de 0,59 a 0,92 MP con `time_ids` propios, precisión fp16 con gradient checkpointing, AdamW8bit con lr 0,0001 (cosine y 5 % de warmup), noise offset 0,1 y min-SNR con γ=5. Se aplicó un muestreo ponderado ×1,8 a fotos verticales y cuadradas para equilibrar retratos y paisajes. La pérdida pasó de 0,1672 (paso 25) a 0,1867 (paso 2600), con un mínimo de 0,0641 en el paso 500, a 1,92 s por paso. El tiempo total fue de 83,0 minutos en una Tesla T4 de Google Colab (plan gratuito, VRAM máxima 6,3 GB). Los scripts reproducibles están en `scripts/` dentro del dataset y la versión anterior se conserva en la etiqueta `v1`.

## Capacidades
- Generación de texto a imagen fotorrealista con estética cinematográfica: retratos con luz dramática, escenas urbanas de neón, paisajes con niebla y hora dorada.
- Inferencia en muy pocos pasos (1 a 8, con 4 como valor recomendado) y `guidance_scale=0`, lo que reduce el coste por imagen frente a modelos de difusión convencionales.
- Resolución nativa de 512 px, con buen funcionamiento a 768 px y en formato 16:9 (1024×576) gracias a los buckets de aspecto del entrenamiento.
- Acepta prompts en inglés y, según el autor, también descripciones en español.
- Funciona sin adaptadores externos: el LoRA está fusionado en los pesos del pipeline.
- API del Space asociado: `POST /api/image` con `{"prompt": "...", "steps": 4, "size": 512}`.
- No dispone de tool calling, modo de razonamiento, visión de entrada ni generación de audio.

## Casos de uso
- Generación de retratos editoriales: con la etiqueta `veroflare` y prompts que describan luz lateral y profundidad de campo, se obtienen retratos con un grado de color cinematográfico en 4 pasos, adecuados para prototipar portadas, avatares o conceptos de personaje.
- Creación de fondos para producción audiovisual y presentaciones: los buckets 16:9 (1024×576) permiten generar planos horizontales coherentes sin recortes cuadrados, útiles para storyboards, fondos de diapositivas o cabeceras web.
- Ambientación urbana y escenarios nocturnos: el modelo está ajustado para calles de neón con asfalto mojado y reflejos, un caso de uso frecuente en prototipado de videojuegos, arte conceptual y material promocional.
- Paisajismo con niebla y hora dorada: la ponderación ×1,8 sobre fotos verticales y cuadradas equilibra retratos y paisajes, de modo que ambos tipos de prompt mantienen calidad con el mismo modelo.
- Generación rápida en cuadernos de Colab y entornos con poca VRAM: con 4 pasos y fp16, el pipeline cabe en una Tesla T4 (el entrenamiento usó hasta 6,3 GB), lo que lo hace viable para prototipado y demostraciones en entornos gratuitos.
- Integración en el Space de la familia VERO: el modelo es el generador que usa `MagmaStudios/VERO-3.0-Models`, por lo que sirve para construir demos de generación de imagen mediante la API HTTP documentada.
- Generación de variantes controladas: con semilla fija y 12 prompts comparativos (como hizo el autor en la evaluación), se pueden crear conjuntos de imágenes consistentes en estilo para pruebas A/B de prompts y validación de estética.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida en el paso 25 | 0,1672 |
| Pérdida en el paso 2600 | 0,1867 |
| Pérdida mínima (paso 500) | 0,0641 |
| Tiempo por paso | 1,92 s |
| Tiempo total de entrenamiento | 83,0 min (Tesla T4, VRAM máx. 6,3 GB) |
| Parámetros del LoRA de atención | 46,42 M (1,8 % del UNet) |
| Parámetros de capas FF descartadas en la publicación | 83,72 M |

## Requisitos de hardware
- VRAM estimada para inferencia: el pipeline completo en fp16 ocupa 6,46 GB, por lo que se necesita aproximadamente 7-8 GB de VRAM para cargarlo y ejecutar la inferencia con holgura; el autor reporta un máximo de 6,3 GB durante el entrenamiento en T4.
- GPU recomendadas: Tesla T4 (entorno de entrenamiento y validación del autor), NVIDIA RTX 3090/4090, A100 o H100 para despliegues de mayor volumen. El modelo cabe en GPU de consumo con 8 GB o más de VRAM.
- Opciones de despliegue: Diffusers (`AutoPipelineForText2Image`), el Space de Magma Studios con API `/api/image`, y cualquier motor que cargue pipelines Diffusers (vLLM, TGI o llama.cpp no aplican a este modelo de difusión; no se documentan alternativas como ComfyUI u ONNX).
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput por imagen. El único dato de temporización disponible es el coste de entrenamiento (1,92 s por paso) y la recomendación de usar 4 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagmaStudios/VERO-Flare | 2,57B (pipeline fp16, 6,46 GB) | 512 px nativo; 768 px y 16:9; 1-8 pasos | Fotorrealismo cinematográfico con LoRA fusionado sobre SDXL-Turbo | Apache-2.0 (con licencia de la base y restricción de uso declarada) | Hugging Face (95 descargas, 1 like) |
| stabilityai/sdxl-turbo | No disponible en la información proporcionada | No disponible en la información proporcionada | Texto a imagen rápido sobre SDXL | Apache-2.0 / Stability AI Community License según caso de uso | Hugging Face (modelo base de VERO-Flare) |
| MagmaStudios/VERO-Flare v1 | No disponible en la información proporcionada | No disponible en la información proporcionada | Versión anterior con 30 fotos de dataset | Apache-2.0 | Guardada en la etiqueta `v1` del mismo repositorio |

## Limitaciones y advertencias
- El ajuste está orientado al aspecto fotográfico cinematográfico: para ilustración, anime o cualquier texto dentro de la imagen no es la opción adecuada; el texto renderizado sale mal, igual que en SDXL-Turbo.
- Resolución nativa de 512 px; aunque el autor indica buen comportamiento a 768 px y 16:9, los tamaños intermedios no están documentados.
- Entrenado con solo 114 fotos: el estilo es amplio y no encarna a un personaje concreto; no reproduce caras reales de las fotos del dataset.
- Hereda los sesgos de la base SDXL-Turbo y de las fotos de Wikimedia Commons usadas en el dataset; no se documentan medidas de mitigación.
- Riesgo de alucinación visual inherente a los modelos de difusión: detalles anatómicos, rótulos y objetos pequeños pueden ser incoherentes, especialmente con prompts no explorados durante el ajuste.
- Restricción de licencia declarada por el autor: el LoRA y los pesos fusionados se publican "solo para uso con la familia VERO", pese a la etiqueta Apache-2.0; además, la licencia final depende del uso de la base, `stabilityai/sdxl-turbo` (Apache-2.0 o Stability AI Community License según el caso). Conviene revisar ambos términos antes de un uso comercial.
- La precisión se distribuye en fp16, sin cuantizaciones documentadas, lo que limita el despliegue en dispositivos muy restringidos.
- La insignia de la ficha redondea los parámetros a 3B, mientras que el recuento exacto de los `.safetensors` es 2,57B; hay que tenerlo en cuenta al hacer estimaciones de recursos.
- La licencia de la familia VERO y el alcance de la restricción de uso no están detallados en la información proporcionada; se recomienda contactar con el autor antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Flare
- Dataset de entrenamiento: https://huggingface.co/datasets/MagmaStudios/VERO-Flare-Dataset
- Space de la familia VERO: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Modelo base: https://huggingface.co/stabilityai/sdxl-turbo
- Muestras y scripts de entrenamiento: carpetas `samples/` y `scripts/` del repositorio y del dataset en Hugging Face

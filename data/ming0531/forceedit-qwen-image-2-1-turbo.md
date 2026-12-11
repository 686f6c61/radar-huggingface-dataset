# ming0531/ForceEdit-Qwen-Image-2.1-Turbo

## Resumen

ForceEdit-Qwen-Image-2.1-Turbo es un adaptador LoRA de rango 16 (32 MB) que se aplica sobre el modelo base Qwen/Qwen-Image-2.1-Turbo, un DiT de doble codificador (dual-encoder DiT) de 7B parámetros orientado a edición de imágenes. Lo desarrolla ming0531 (Chia-Ming Lee y colaboradores) y su objetivo es resolver la degradación acumulativa que sufre la edición de imágenes multi-turno: cuando se encadenan decenas o cientos de ediciones sobre una misma imagen, los métodos convencionales pierden fidelidad, acumulan deriva de color y acaban destruyendo el contenido original.

La innovación central es la técnica Debiased Self-Forcing (DSF), que estabiliza el proceso iterativo de edición y permite mantener la coherencia visual hasta 200 turnos (el paper lo plantea hasta 1.000 turnos). Según la model card, reduce el LPIPS de LME-15 en un 81% (de 0,0988 a 0,0186) y mejora el PSNR en +13,9 dB (de 25,27 a 39,17 dB) respecto al modelo base sin adaptador.

Es relevante ahora porque la edición iterativa de imágenes es un caso de uso creciente en flujos de trabajo creativos y de producción, y hasta la fecha los modelos de difusión no ofrecían estabilidad a largo plazo. El adaptador es ligero (32 MB), se distribuye con licencia Apache 2.0 y se integra en el ecosistema diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de doble codificador (dual-encoder DiT) sobre Qwen-Image-2.1-Turbo; adaptador LoRA de rango 16 con Debiased Self-Forcing |
| Parametros totales | 7B (modelo base); adaptador LoRA de 32 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |
| Pasos de inferencia | 8 |
| Escala LoRA recomendada | 1,00 |

## Arquitectura y entrenamiento

El modelo base es un DiT (Diffusion Transformer) con doble codificador que combina flujos de condicionamiento VAE y VLM, y un scheduler de rectified flow. Sobre él se aplica un adaptador LoRA de rango 16 entrenado con la técnica Debiased Self-Forcing (DSF), que corrige el sesgo acumulado en la edición iterativa. El adaptador se sincroniza con el esquema PAB (dual-encoder PAB) mediante la función `update_dual_encoder_anchors` del módulo `forceedit/pab.py`, que mantiene anclados ambos flujos de condicionamiento.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de difusión). La innovación técnica principal es el mecanismo DSF, que reduce la deriva acumulativa en cadenas largas de edición, y el esquema PAB, que en su variante train-free ya aporta mejoras parciales pero que combinado con DSF alcanza los mejores resultados.

## Capacidades

- Edición de imágenes guiada por instrucciones en lenguaje natural (image-to-image).
- Edición multi-turno estable: mantiene coherencia visual hasta 200 turnos en las pruebas publicadas.
- Preservación de fidelidad de píxeles en cadenas largas (PSNR de 39,17 dB en LME-15).
- Conservación de identidad y contenido semántico (CLIP-I de 0,8854 en T200).
- Integración con el ecosistema diffusers.
- Compatible con el pipeline image-to-image.
- No se documentan capacidades de generación de texto, código, tool calling ni agentes (es un modelo de imagen).

## Casos de uso

- Edición iterativa de producto en comercio electrónico: aplicar decenas de ajustes sucesivos (color, fondo, iluminación) sobre una foto de producto sin degradar la imagen original, gracias a la estabilidad a 200 turnos.
- Postproducción fotográfica por pasos: un fotógrafo aplica correcciones incrementales y el modelo conserva la fidelidad de píxeles (PSNR alto) sin acumular artefactos.
- Flujos creativos conversacionales: un usuario refina una imagen mediante instrucciones sucesivas en una interfaz de chat, aprovechando la coherencia semántica (CLIP-I) entre turnos.
- Generación de variaciones controladas en publicidad: partiendo de una imagen base, producir versiones con cambios acumulativos manteniendo la identidad de marca.
- Restauración y retoque por etapas: corregir color, ruido y detalles en pasos separados sin que la imagen derive hacia tonos o texturas incorrectas.
- Investigación en edición de imágenes: servir como referencia reproducible para estudiar la degradación multi-turno, dado que el paper y el código están publicados.
- Prototipado en demos interactivas: el Space de Hugging Face permite probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Qwen-Image-2.1-Turbo con 8 pasos y re-codificación de píxeles:

| Metodo | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 25,27 | 0,0988 | 9,61 | 0,7428 | 0,4428 | 0,9965 | — | 1.801 ms |
| Emu Edit (CVPR24) | 26,07 | 0,1031 | 6,80 | 0,3914 | 0,4624 | — | 3,00 / — | 1.515 ms |
| VAE-LFA (2026-05-07) | 23,90 | 0,1449 | 10,74 | 0,7654 | 0,4830 | — | 1,75 / — | 1.630 ms |
| FreqEdit (CVPR26) | 25,19 | 0,0994 | 9,59 | 0,7802 | 0,4188 | — | 1,75 / — | 1.741 ms |
| DSF only | 36,31 | 0,0214 | 1,87 | — | — | — | — | 1.794 ms |
| PAB only (train-free) | 26,46 | 0,1020 | 7,24 | — | — | — | — | 1.922 ms |
| **ForceEdit (Ours)** | **39,17** | **0,0186** | **1,17** | **0,0956** | **0,8854** | **0,1875** | **4,75 / 3,75** | **1.920 ms** |

## Requisitos de hardware

- VRAM estimada: 32,2 GiB según la model card (medición con el modelo base a 8 pasos).
- GPU recomendadas: A100 40 GB, H100, o cualquier GPU con al menos 40 GB de VRAM para evitar offloading.
- No cabe en GPU de consumo convencional (RTX 4090 de 24 GB) sin técnicas de offloading o cuantización, no documentadas en la model card.
- Opciones de despliegue: diffusers (librería declarada), con el módulo `forceedit/pab.py` para la sincronización dual-encoder; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a difusión).
- Latencia: 1.920 ms por turno en las pruebas publicadas; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | LME-15 PSNR | T200 CLIP-I | Licencia |
|---|---|---:|---:|---:|---|
| ForceEdit (este) | 7B base + LoRA 32 MB | DSF + PAB dual-encoder | 39,17 | 0,8854 | Apache 2.0 |
| Emu Edit | no disponible | Edición por instrucciones | 26,07 | 0,4624 | no disponible |
| FreqEdit | no disponible | Edición en frecuencia | 25,19 | 0,4188 | no disponible |
| VAE-LFA | no disponible | Edición latente | 23,90 | 0,4830 | no disponible |

ForceEdit supera a los métodos comparables en todas las métricas publicadas de fidelidad y coherencia multi-turno, con una latencia comparable (1.920 ms frente a 1.515-1.741 ms de los competidores).

## Limitaciones y advertencias

- Los benchmarks publicados son los de la propia model card; no hay validación independiente disponible.
- El adaptador depende del modelo base Qwen/Qwen-Image-2.1-Turbo; no funciona de forma autónoma.
- Requiere sincronizar los flujos VAE y VLM mediante `update_dual_encoder_anchors`; una integración incorrecta puede degradar los resultados.
- VRAM elevada (32,2 GiB): no apto para GPU de consumo sin offloading.
- No se documentan sesgos conocidos ni evaluación de sesgos.
- Riesgo de alucinación visual (introducción de elementos no solicitados) no cuantificado en la información disponible.
- Idiomas soportados no especificados; las instrucciones de edición se asumen en inglés por el ecosistema del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen-Image-2.1-Turbo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de la comunidad aún no demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-Qwen-Image-2.1-Turbo
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Demo (Space): https://huggingface.co/spaces/ming0531/ForceEdit
- Colección HF: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model Zoo (11 backbones): https://huggingface.co/ming0531/ForceEdit
- Código (GitHub): https://github.com/ming053l/ForceEdit

# DALabCommunity/Haidass-Image-Instruct

## Resumen

Haidass-Image-Instruct 0.1.0 es un modelo de generación de imágenes texto-a-imagen de 0,6B parámetros desarrollado por DALabCommunity, ajustado a partir del checkpoint `60463` de Haidass-Image-Base-v1_0.6B_512px sobre NPUs Huawei Ascend 910B. Genera imágenes de 512 × 512 píxeles y combina un backbone DiT con flow-matching, una LoRA de escritura para texto visible en inglés y una cabeza de conteo para seleccionar el número de objetos, todo ello emparejado con un codificador de texto congelado Qwen/Qwen3-0.6B.

El modelo resuelve dos problemas clásicos de los generadores pequeños: la fidelidad composicional y la representación de texto legible dentro de la imagen. Su innovación principal es el enrutamiento automático por prompt: en inferencia detecta si la petición requiere la ruta de escritura, la de conteo o la estándar, sin intervención del usuario. Además, incorpora una estrategia de automejora recursiva (recursive-self-improvement) durante el post-entrenamiento.

Es relevante ahora porque demuestra que un generador de menos de 1B parámetros puede competir con modelos de 900M en GenEval y DPG-Bench, y porque su entrenamiento se realizó íntegramente en hardware Ascend, una alternativa a las GPUs NVIDIA. La licencia es qwen-research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT con flow-matching (backbone) + LoRA de escritura + cabeza de conteo; codificador de texto Qwen3-0.6B congelado |
| Parametros totales | 0,6B (generador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | inglés (en), chino (zh); el texto renderizado en imagen solo admite inglés |
| Licencia | qwen-research (licencia "other", con restricciones) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo parte de Haidass-Image-Base-v1_0.6B_512px (checkpoint `60463`) y se post-entrena en NPUs Huawei Ascend 910B. El generador es un transformer de difusión (DiT) entrenado con flow-matching a resolución fija de 512 × 512. Sobre esa base se añaden dos componentes especializados: una LoRA de escritura que mejora el renderizado de texto en inglés y una cabeza de conteo que, en prompts de recuento, lee las características del paso 5 de difusión para elegir entre 8 ruidos iniciales candidatos y completar el elegido hasta el paso 50.

El codificador de texto es Qwen/Qwen3-0.6B, congelado durante el entrenamiento. La model card menciona una estrategia de recursive-self-improvement en el post-entrenamiento, aunque no se detalla el número de tokens ni la composición exacta del dataset. El conjunto de entrenamiento excluyó 7.190 captions de BLIP3o-60K casi idénticos a los prompts de GenEval, para evitar contaminación en la evaluación.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 × 512 píxeles con backbone DiT de flow-matching.
- Renderizado de texto visible en inglés sobre soportes estándar (letreros, pósters, etiquetas, portadas), mediante la LoRA de escritura.
- Conteo de objetos: selección del número correcto de objetos en la escena mediante la cabeza de conteo y la estrategia de 8 candidatos.
- Enrutamiento automático por prompt: detecta si aplica la ruta de escritura, la de conteo o la estándar.
- Composición espacial y escenas complejas: paisajes, arquitectura, interiores, retratos, animales, ilustración, productos y comida.
- Soporte de prompts en inglés y chino (el texto dentro de la imagen solo en inglés).
- API de Python (`Generator`) y CLI con modo individual y por lotes (`cases.json`).
- Ejecución en CUDA, Ascend NPU o CPU mediante `--device auto`.
- Modo offline con codificador de texto local (`HF_HUB_OFFLINE=1`).

## Casos de uso

- Generación de imágenes para blogs y medios: el modelo produce escenas de paisaje, arquitectura e interiores a 512 × 512 con buena fidelidad composicional (87,94 en composición held-out), adecuado para ilustrar artículos con prompts descriptivos en inglés.
- Creación de carteles y letreros con texto legible: la LoRA de escritura permite generar imágenes con texto en inglés sobre soportes como `sign`, `poster` o `cover`, útil para maquetas de señalética y pruebas de concepto de diseño.
- Prototipado de producto y packaging: la ruta estándar genera imágenes de productos y comida con composición controlada, útil para bocetos rápidos antes de un render de alta calidad.
- Ilustración con recuento de objetos: la cabeza de conteo selecciona el número correcto de objetos (67,00% de acierto exacto en clases no vistas), apropiado para material educativo o infografías donde el número de elementos importa.
- Generación por lotes en pipelines automatizados: la CLI con `cases.json` permite procesar listas de captions con semillas fijas, integrable en flujos de generación de datasets sintéticos o pruebas de regresión visual.
- Despliegue en infraestructura Ascend: al haberse entrenado y probado en Huawei Ascend 910B, encaja en entornos con NPUs Ascend donde no hay GPUs NVIDIA.
- Investigación en generadores pequeños: con 0,6B parámetros y licencia de investigación, sirve como base para estudiar enrutamiento por prompt, LoRA especializadas y conteo en difusión.

## Benchmarks y rendimiento

| Benchmark | Base (checkpoint `60463`) | Haidass-Image-Instruct 0.1.0 |
|---|---:|---:|
| PixelGen-rephrased GenEval (0–100) | 67,05 | 86,34 |
| Composición held-out (8 clases COCO no vistas, 0–100) | 59,00 | 87,94 |
| Conteo held-out (8 clases no vistas, recuento exacto) | — | 67,00% |
| GenEval original (seed 42, 0–1) | 0,600 | 0,859 |
| DPG-Bench (0–100) | 83,98 | 84,28 |
| OneIG-Bench (EN) Overall (0–100) | 33,18 | 38,71 |
| OneIG-Bench (EN) Text (0–100) | 0,68 | 34,75 |
| MJHQ-30K FID ↓ (protocolo Sana) | 13,38 | 10,33 |
| CVTG-2K word accuracy | 0,22% | 45,08% |

Medido con inferencia por defecto: 512 × 512, Euler 50 pasos, CFG 8,0, sin reescritura de prompt por LLM. En prompts de conteo se ejecutan 8 ruidos iniciales durante 5 de los 50 pasos y la cabeza de conteo elige un candidato; el resto de prompts usan una sola tirada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 5,7 GB y el generador es de 0,6B, por lo que cabe holgadamente en GPUs de consumo, aunque el codificador de texto Qwen3-0.6B añade carga adicional.
- GPUs recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo se ejecuta en CUDA, Ascend NPU o CPU según `--device auto`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del generador; no se publican cifras exactas de VRAM.
- Opciones de despliegue: script `inference.py` con API de Python (`Generator`), CLI individual y por lotes; librería diffusers; soporte de `torch_npu` para Ascend.
- Latencia y throughput: no disponibles. La ruta de conteo es más costosa porque ejecuta 8 ruidos iniciales parciales (5 pasos) más una tirada completa de 50 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Modo de inferencia | GenEval ↑ | DPG-Bench ↑ |
|---|---:|---:|---|---:|---:|
| RG-T2I-L/16 (2026-10) | 912M | 512 × 512 | tirada única | 0,89 | 87,1 |
| MiniT2I-L/16 (2026-06) | 912M | 512 × 512 | tirada única | 0,883 | 85,9 |
| AMD Nitro-P (2026-11) | 679M | 512 × 512 | tirada única | 0,88 | 86,33 |
| UNIFIED-L (2026-11) | 554M | 256 × 256 | tirada única | 0,878 | 84,8 |
| HiRAE-24 (2026-09) | 875M | 256 × 256 | tirada única | 0,877 | 86,35 |
| JuZhou 1.0 (2026-06) | 385M | 1024 × 1024 | tirada única | 0,70 | — |
| NanoGen (FLUX.2-VAE, 2026-06) | 612M | 256 × 256 | tirada única | — | 84,1 |
| Haidass-Image-Instruct 0.1.0 (2026-11) | 0,6B | 512 × 512 | conteo 8-pick; resto tirada única | 0,859 | 84,28 |

Comparación restringida a modelos de ≤1B publicados desde el 30-05-2026; los modelos externos usan generación de tirada única sin reescritura de prompt. Los cinco primeros (0,877–0,89) se ajustaron con BLIP3o-60K, del que se eliminaron 7.190 captions casi idénticos a prompts de GenEval antes de entrenar Haidass.

## Limitaciones y advertencias

- El texto renderizado en imagen solo admite inglés; los prompts en chino no producen texto legible en esa lengua.
- El enrutamiento de escritura requiere que el texto entrecomillado aparezca en la misma frase que la palabra soporte (`sign`, `poster`, `reads`, `says`, `labeled`, `cover`); los prompts de documentos sin comillas no activan la ruta de escritura.
- La precisión de palabras con dígitos o puntuación en CVTG-2K es de 7,69%, muy inferior a la media global de 45,08%.
- Riesgo de alucinación visual y de composición incorrecta en escenas complejas con texto.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia qwen-research: restringe el uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue en producción.
- El conteo exacto solo acierta el 67,00% en clases no vistas, por lo que no es fiable para aplicaciones donde el número de objetos sea crítico sin verificación posterior.
- Resolución fija de 512 × 512; no se documenta soporte de otras resoluciones.
- No se publican cifras de latencia, throughput ni VRAM exacta, lo que dificulta el dimensionamiento de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-Image-Base-v1_0.6B_512px
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-0.6B
- Detalles técnicos (DETAILS.md): incluido en el repositorio del modelo
- README en chino (README_zh.md): incluido en el repositorio del modelo

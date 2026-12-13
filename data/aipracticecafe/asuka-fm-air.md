# aipracticecafe/asuka-fm-air

## Resumen

Asuka-FM Air es un modelo de difusión texto-a-imagen de 206 millones de parámetros desarrollado por aipracticecafe (con vinculación a UC3M y DTU) y publicado bajo licencia OpenRAIL++. Se trata de un Diffusion Transformer (DiT) de doble flujo entrenado desde cero sobre una única GPU de consumo (una NVIDIA RTX 4090 de 24 GB) en 149 horas de GPU, lo que supone un coste aproximado de 49 dólares. El modelo emplea flow matching rectificado, token dropping estructurado (SPRINT) y RoPE continuo normalizado por aspecto, y se distribuye como pesos completos junto con todos los checkpoints de entrenamiento (256 px, 512 px, 1 MP experimental y adaptación a píxeles).

Su relevancia radica en que demuestra que es posible entrenar un modelo fundacional de generación de imágenes de dominio abierto con recursos de consumo, sin fine-tuning específico por benchmark, y superar a SDXL en GenEval y DPG-Bench. El repositorio ocupa 59,6 GB e incluye la adaptación Latent-to-Pixel (DiP), lo que permite también inferencia en espacio de píxeles. Está pensado para desarrolladores e investigadores que quieran reproducir o adaptar un pipeline completo de texto-a-imagen sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de doble flujo (AdaLN-Free Dual-Stream DiT) con SPRINT, SwiGLU y Sandwich RMSNorm |
| Parametros totales | ~206,12 M (200,03 M backbone + 6,09 M adaptador de texto); +10,09 M PDH en modo píxel |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 227 tokens de texto (tres niveles: 77, 152, 227) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (librería diffusers) |
| Objetivo de entrenamiento | Conditional Flow Matching (predicción de v, muestreo logit-normal) |
| Resoluciones | 256 px, 512 px, 1 MP experimental, modo píxel |
| Codificador de texto | LiquidAI/LFM2.5-230M con adaptador Transformer de 2 capas |
| Autoencoder | kaiyuyue/FLUX.2-dev-vae (C=32, f=8, patch p=2, token efectivo 16x16) |

## Arquitectura y entrenamiento

El backbone es un DiT de doble flujo sin modulación AdaLN por bloque: la condicion temporal se inyecta mediante tokens de tiempo antepuestos, lo que reduce el sobrecoste de parámetros. La normalización Sandwich RMSNorm (antes y después de atención y FFN) junto con SwiGLU aporta estabilidad en bfloat16. La aceleración SPRINT aplica un token dropping estructurado por grupos de parches 2x2 con una tasa del 75 % durante el pretraining temprano, lo que recorta el coste computacional a la mitad manteniendo el contexto semántico global. El posicionamiento usa RoPE continuo normalizado por aspecto (HDM), con coordenadas $r_H = \sqrt{H/W}$ y $r_W = \sqrt{W/H}$, que permite control de cámara en inferencia mediante desplazamientos en X/Y y zoom.

El entrenamiento parte de un corpus de dominio abierto de 625 000 muestras, con exactamente 125 000 extraídas de cinco fuentes (FLUX-Reason-6M, GPT-Edit-Simpler, Midjourney-v6-Recap, Pexels y TextAtlas5M), todas con lado mínimo de 512 px. Cada imagen dispone de cinco captions sintéticos generados con Qwen3-VL-30B-A3B, y en cada época se muestrea uno de forma dinámica para regularizar semánticamente y evitar memorización de texto. La progresión es multi-etapa: pretraining latente de 256² a 512², seguido de un SFT en píxeles con 396 635 muestras de alta estética y lado mínimo de 1024 px. El coste total es de 149,0 horas de GPU (161,2 incluyendo la pre-codificación VAE offline).

## Capacidades

- Generación de imágenes texto-a-imagen en dominio abierto, sin fine-tuning específico por benchmark.
- Composición espacial compleja y seguimiento de instrucciones detalladas, gracias a la mezcla de FLUX-Reason-6M y GPT-Edit-Simpler.
- Renderizado de escenas con texto legible, apoyado en el subconjunto TextAtlas5M.
- Estética fotográfica y anatomía humana realista, procedente de Pexels.
- Estilos artísticos, iluminación y texturas, procedente de Midjourney-v6-Recap.
- Control de cámara en inferencia: desplazamiento horizontal y vertical y zoom mediante manipulación de coordenadas RoPE.
- Inferencia en espacio latente y en espacio de píxeles (adaptación DiP con 10,09 M de parámetros adicionales).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el codificador de texto es un LM causal, pero no se documenta cobertura de idiomas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: el modelo produce imágenes de 256 px y 512 px en una sola GPU de consumo, lo que permite iterar sobre conceptos visuales sin coste de nube.
- Creación de material gráfico para blogs y documentación técnica: con 625 000 muestras de dominio abierto y captions variados, genera escenas genéricas y fotografías de stock sin depender de servicios externos.
- Investigación en eficiencia de entrenamiento: al publicar todos los checkpoints y el recetario completo, sirve como banco de pruebas para estudiar SPRINT, RoPE continuo y flow matching en hardware limitado.
- Control de encuadre en pipelines de composición: la manipulación de coordenadas RoPE permite desplazar y hacer zoom sobre la escena generada, útil para generar variantes de un mismo plano sin reentrenar.
- Generación de imágenes con texto integrado: el uso de TextAtlas5M lo hace adecuado para carteles, banners y mockups donde el texto forma parte de la composición.
- Fine-tuning de dominio específico: con 206 M de parámetros y licencia OpenRAIL++, es viable adaptarlo a un estilo o producto concreto en una sola RTX 4090, partiendo de los checkpoints publicados.
- Evaluación comparativa de modelos pequeños: sirve como línea base reproducible para medir GenEval y DPG-Bench en el rango de los 200 M de parámetros.

## Benchmarks y rendimiento

| Benchmark | Asuka-FM 256 px | Asuka-FM 512 px | SDXL (referencia citada) |
|---|---|---|---|
| GenEval | 0,588 | 0,609 | inferior según la model card (sin cifra) |
| DPG-Bench | 78,96 | 78,51 | inferior según la model card (sin cifra) |

Los resultados corresponden a evaluación estricta como modelo fundacional de dominio abierto, sin fine-tuning específico por benchmark y evitando el sobreajuste a BLIP3o-60K. La model card no proporciona las cifras concretas de SDXL ni de otros comparadores, por lo que no se pueden reproducir aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 206 M de parámetros en bfloat16 el peso del modelo ronda los 0,4 GB, pero hay que sumar el VAE (FLUX.2-dev-vae) y el codificador de texto LFM2.5-230M.
- GPU recomendadas: RTX 4090 de 24 GB es el hardware de referencia usado para el entrenamiento; para inferencia debería ser suficiente con GPUs consumer de gama media-alta, aunque no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, el entrenamiento completo se realizó en una única RTX 4090.
- Opciones de despliegue: diffusers (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asuka-FM Air | ~206 M | 227 tokens | 256 px, 512 px, 1 MP experimental | OpenRAIL++ | Pesos en Hugging Face, diffusers |
| SDXL | no disponible en la informacion | no disponible | 1024 px (estandar) | no disponible en la informacion | Pesos publicos |
| Modelos DiT de referencia (i1) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Receta abierta citada |

La model card solo compara cualitativamente con SDXL, indicando que Asuka-FM lo supera en GenEval y DPG-Bench con una fracción del cómputo, pero sin aportar cifras de SDXL ni de otros modelos. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el corpus mezcla fuentes sintéticas y fotografía de stock, lo que puede arrastrar sesgos de representación de Pexels y de los captions generados por Qwen3-VL.
- Riesgo de alucinación: propio de los modelos de difusión; puede generar texto ilegible o anatomías incorrectas pese al entrenamiento con TextAtlas5M y Pexels.
- Limitaciones de contexto: la ventana de texto es de solo 227 tokens, insuficiente para prompts muy largos o instrucciones encadenadas.
- Idiomas: no se documenta cobertura multilingüe; el comportamiento en castellano no está verificado.
- Licencia OpenRAIL++: permite uso comercial con restricciones de uso responsable; conviene revisar las cláusulas de uso prohibido antes de desplegar en producción.
- El modo de 1 MP es experimental y la adaptación a píxeles añade parámetros y complejidad; no hay datos de rendimiento publicados para esas variantes.
- Al ser un modelo de 206 M entrenado con 625 000 muestras, su fidelidad en dominios muy específicos será inferior a la de modelos de mayor escala.
- No hay información sobre cuantizaciones ni sobre latencia en producción, lo que dificulta planificar despliegues con requisitos estrictos.

## Enlaces

- Hugging Face: https://huggingface.co/aipracticecafe/asuka-fm-air
- Repositorio GitHub: https://github.com/deeplearningcafe/asuka-fm
- Paper principal (arXiv:2611.26437): https://arxiv.org/abs/2611.26437
- Paper i1 (arXiv:2606.11289): https://arxiv.org/abs/2606.11289
- Paper Patch Diffusion (arXiv:2304.12526): https://arxiv.org/abs/2304.12526
- Paper HDM (arXiv:2509.06068): https://arxiv.org/abs/2509.06068
- Paper arXiv:2510.21986: https://arxiv.org/abs/2510.21986
- Paper arXiv:2511.18822: https://arxiv.org/abs/2511.18822
- Paper arXiv:2310.11513: https://arxiv.org/abs/2310.11513
- Paper arXiv:2403.05135: https://arxiv.org/abs/2403.05135
- Deep-dive técnico en Zenn (japonés): https://zenn.dev/fuwamoekissaten/articles/1de44fe779b78f
- Codificador de texto LFM2.5-230M: https://huggingface.co/LiquidAI/LFM2.5-230M
- Autoencoder FLUX.2-dev-vae: https://huggingface.co/kaiyuyue/FLUX.2-dev-vae

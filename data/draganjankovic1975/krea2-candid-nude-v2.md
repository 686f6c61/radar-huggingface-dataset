# draganjankovic1975/Krea2-Candid-Nude-v2

## Resumen

Krea2-Candid-Nude-v2 es un checkpoint de generación de imágenes texto-a-imagen derivado de Krea-2-Turbo, publicado por el usuario draganjankovic1975 en Hugging Face. Se trata de un ajuste fino (fine-tune) orientado a fotografía amateur realista, con textura de piel natural y anatomía cuidada, que cubre tanto contenido SFW como NSFW. El modelo se distribuye principalmente para ComfyUI y está pensado para su uso con el codificador de texto Qwen3-VL-4B y el VAE de Qwen-Image.

El modelo parte de Krea-2-Turbo, un modelo de difusión de tipo transformer (DiT) con aproximadamente 12.820 millones de parámetros según los pesos en safetensors del repositorio. La versión v2.1 incorpora un LoRA de poses propio fusionado al 0,8, mejorando escenas sexuales y posiciones corporales, así como la apariencia amateur parcialmente vestida. El repositorio ocupa 136,6 GB e incluye múltiples formatos de pesos (bf16, fp8 y GGUF en varias cuantizaciones).

La relevancia del modelo reside en su enfoque en realismo fotográfico de tipo amateur con pasos de muestreo muy bajos (8 pasos, CFG 1), lo que lo hace atractivo para flujos de trabajo de generación rápida en ComfyUI. Su licencia es la Krea 2 Community License, heredada del modelo base, con restricciones específicas de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (DiT, base Krea-2-Turbo) |
| Parámetros totales | 12.820.073.036 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusión) |
| Tipos de cuantización | bf16, fp8, GGUF Q8_0, Q5_1, Q4_0 |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Krea 2 Community License (krea-2-community-license) |
| Formato de pesos | safetensors (bf16, fp8), GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Krea-2-Turbo, un modelo de difusión de tipo transformer (DiT) para generación de imágenes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card no proporciona esos datos. Lo que sí se documenta es que la versión v2.1 fusiona un LoRA de poses propio del autor al 0,8, lo que mejora posiciones corporales y escenas concretas (doggy, cowgirl, reverse cowgirl, standing sex, spooning, car sex, dogging, blowjob y POV).

El flujo de inferencia recomendado emplea 8 pasos de muestreo con CFG 1, sampler euler y scheduler simple, resoluciones de 1024x1536 (retrato), 1536x1024 (paisaje) y 1024x1024. Con CFG 1 el prompt negativo se ignora, por lo que toda la descripción debe incluirse en el prompt positivo. La model card recomienda prompts de detalle medio (80-140 palabras) y finalizar con una coletilla de textura de piel natural. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes fotorrealistas texto-a-imagen con estética amateur y natural.
- Textura de piel realista: poros visibles, imperfecciones sutiles, tono de piel claro natural, sin brillo aceitoso.
- Representación anatómica mejorada en v2 respecto a v1.
- Contenido SFW y NSFW, incluyendo escenas sexuales explícitas y desnudos.
- Mejora específica de poses y posiciones corporales en v2.1 mediante LoRA fusionado.
- Apariencia amateur parcialmente vestida y escenas POV.
- Soporte de múltiples resoluciones (retrato, paisaje, cuadrada).
- Compatibilidad con ComfyUI mediante nodos Load Diffusion Model (safetensors) o Unet Loader (GGUF).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Generación de fotografía amateur realista para proyectos creativos: el modelo produce imágenes con estética de cámara doméstica y piel natural, adecuado para ilustración editorial o conceptual con contenido adulto.
- Creación de personajes ficticios consistentes: con prompts detallados de 80-140 palabras y la coletilla de textura de piel, se pueden generar retratos y escenas de adultos ficticios para narrativa visual.
- Prototipado rápido en ComfyUI: con 8 pasos y CFG 1, la generación es rápida y encaja en flujos de trabajo iterativos de diseño de personajes.
- Producción de contenido NSFW para plataformas que lo permitan: el modelo está entrenado explícitamente para escenas sexuales y desnudos, con poses variadas gracias al LoRA fusionado.
- Pruebas de concepto de estética fotorrealista: útil para evaluar la calidad de textura de piel y anatomía en pipelines de difusión basados en Krea-2-Turbo.
- Despliegue en hardware de gama media: las cuantizaciones GGUF Q4_0 (~7,7 GB) y Q5_1 (~10 GB) permiten ejecución en GPUs de 8-12 GB de VRAM para experimentación.
- Investigación sobre fine-tuning de modelos de difusión: sirve como ejemplo de fusión de LoRA de poses y de adaptación de un checkpoint Turbo a un dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según formato:
  - bf16 (~25-26 GB): requiere 24-32 GB o más de VRAM.
  - fp8 (~13 GB): adecuado para 16-24 GB de VRAM.
  - GGUF Q8_0 (~13-14 GB): calidad cercana a bf16, para Mac o VRAM limitada.
  - GGUF Q5_1 (~10 GB): VRAM baja.
  - GGUF Q4_0 (~7-7,7 GB): para 8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encajan A100, H100, RTX 4090 (24 GB) para bf16/fp8 y RTX 3060/4060 Ti (8-16 GB) para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, con fp8 en 16-24 GB y con GGUF Q4_0 en 8 GB.
- Opciones de despliegue: ComfyUI (nodo Load Diffusion Model para safetensors; Unet Loader (GGUF) del fork molbal/ComfyUI-GGUF para GGUF). El ComfyUI-GGUF original de city96 no carga Krea 2.
- Codificador de texto: Qwen3-VL-4B (tipo krea2); VAE: qwen_image_vae.safetensors.
- Latencia y throughput: no disponibles; la model card solo indica 8 pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea2-Candid-Nude-v2 | 12.820 M | no aplica | sin benchmarks publicados | Krea 2 Community License | Hugging Face, ComfyUI |
| Krea-2-Turbo (base) | no disponible | no aplica | no disponible | Krea 2 Community License | Hugging Face |
| Alternativas de difusión fotorrealista NSFW | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Contenido NSFW explícito: el modelo está diseñado para generar desnudos y escenas sexuales; no es apto para entornos laborales ni para audiencias no advertidas.
- Riesgo de alucinación visual y errores anatómicos: como todo modelo de difusión, puede producir manos, extremidades o proporciones incorrectas, aunque v2 mejora la anatomía.
- Sesgos de representación: el modelo enfatiza tono de piel claro ("fair skin tone") en su coletilla recomendada, lo que puede sesgar la diversidad de resultados.
- Restricciones legales y éticas: prohibido generar contenido de personas reales sin consentimiento, de menores o cualquier contenido ilegal; el usuario es responsable del cumplimiento legal y de las normas de las plataformas.
- Licencia Krea 2 Community License: uso comercial sujeto a los términos del acuerdo; es necesario revisar LICENSE y NOTICE del repositorio.
- Dependencia de ComfyUI y de un fork específico para GGUF; el ComfyUI-GGUF estándar no carga Krea 2.
- CFG 1 ignora el prompt negativo, lo que limita el control fino sobre lo que se quiere evitar.
- Idiomas soportados no documentados; los ejemplos usan prompts en inglés.
- No se documentan capacidades de texto, razonamiento, tool calling ni agentes; es exclusivamente un modelo de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/draganjankovic1975/Krea2-Candid-Nude-v2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Fork ComfyUI-GGUF con soporte Krea 2: https://github.com/molbal/ComfyUI-GGUF

# lk3-5opb48xb/Chroma1-HD

## Resumen

Chroma1-HD es un modelo fundacional de generación de imágenes a partir de texto (text-to-image) de 8.900 millones de parámetros, construido sobre la arquitectura de FLUX.1-schnell. Lo publica el usuario lk3-5opb48xb en Hugging Face, si bien la model card original hace referencia al repositorio `lodestones/Chroma1-HD` como origen del proyecto. Su característica principal es que se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, modificación y redistribución sin las restricciones de licencia que arrastran otros modelos de la familia FLUX.

El modelo está concebido como un checkpoint base ("base model"), es decir, un punto de partida neutro y deliberadamente entrenado para ser reajustado (finetuning). No busca ser el modelo más "afinado" para un estilo concreto, sino ofrecer una base sólida sobre la que desarrolladores, investigadores y artistas puedan construir modelos especializados. La model card menciona un dataset de entrenamiento de aproximadamente 5 millones de muestras.

La relevancia actual de Chroma1-HD radica en la combinación de tres factores: un tamaño considerable (8,9B parámetros), una arquitectura probada (FLUX.1) y una licencia permisiva. Para equipos que necesitan un modelo de difusión de alta calidad sin ataduras legales, este checkpoint representa una alternativa directa a los modelos FLUX originales, cuyo uso comercial está restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion basado en FLUX.1-schnell |
| Parametros totales | 8.899.983.424 (8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | bfloat16, float16, int8 dinamico (A8W8), fp8 dinamico, MXFP4 (A16W4) via gemlite |
| Idiomas soportados | no disponible (prompts en lenguaje natural, principalmente ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers); checkpoint compatible con ComfyUI |

## Arquitectura y entrenamiento

Chroma1-HD se basa en la arquitectura de FLUX.1-schnell, un transformer de difusion de 8,9B parámetros. El pipeline se expone a través de `ChromaPipeline` en la libreria diffusers, e incluye un text encoder T5 XXL y un VAE (FLUX VAE) como componentes separados. La model card indica que el modelo fue entrenado sobre un dataset de aproximadamente 5 millones de muestras, aunque no detalla la composición del dataset, el número de tokens de texto ni si se aplicaron etapas de RLHF o DPO (en modelos de difusion no aplica del mismo modo, pero no se especifica ningún proceso de alineación posterior).

La innovación principal no es arquitectónica sino de licencia y propósito: se trata de un checkpoint base entrenado explícitamente para finetuning, con historial de entrenamiento transparente. La model card menciona una variante "Flash" con CFG "baked" (guidance integrada) para inferencia más rápida, publicada en `lodestones/Chroma1-Flash`. No se detallan innovaciones como decodificación especulativa ni atención lineal; el modelo sigue el esquema estándar de difusion con CFG (classifier-free guidance), con `guidance_scale` configurable (3.0 en el ejemplo) y 40 pasos de inferencia en la configuración de referencia.

## Capacidades

- Generación de imágenes a partir de prompts de texto en lenguaje natural.
- Soporte de prompts negativos (negative prompt) para control fino del resultado.
- Control de semilla (seed) para reproducibilidad.
- Control del número de pasos de inferencia y de la escala de guidance.
- Generación de múltiples imágenes por prompt (`num_images_per_prompt`).
- Compatible con cuantización int8/fp8/MXFP4 mediante gemlite para reducir VRAM y acelerar inferencia.
- Integración con ComfyUI mediante workflow JSON oficial, incluyendo nodos de text encoder T5 XXL y VAE.
- Diseñado como base para finetuning: admite reentrenamiento y especialización.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada (solo texto a imagen).

## Casos de uso

- Generación de imágenes para prototipado de producto: equipos de diseño pueden generar variaciones de conceptos visuales a partir de descripciones textuales, usando el modelo como base y ajustando `guidance_scale` y pasos para iterar rápido.
- Creación de modelos especializados por finetuning: al ser un checkpoint base con licencia Apache 2.0, un estudio puede reentrenarlo con su propio dataset de estilo (por ejemplo, ilustración corporativa) y distribuirlo sin restricciones legales.
- Pipelines de generación por lotes en producción: con cuantización int8/fp8 vía gemlite y `torch.compile`, se puede desplegar en GPUs de consumo para generar imágenes a escala con latencia controlada.
- Integración en ComfyUI para flujos de trabajo creativos: artistas y técnicos pueden cargar el workflow oficial y encadenar el modelo con otros nodos (upscaling, inpainting) para tareas complejas.
- Investigación en difusión: al ser un modelo abierto con historial de entrenamiento transparente, sirve como banco de pruebas para estudiar el efecto de distintos datasets y estrategias de finetuning.
- Generación de material visual para marketing: creación de imágenes de campaña con prompts negativos para evitar artefactos (baja calidad, deformaciones), reduciendo la dependencia de bancos de imágenes.
- Educación y divulgación: demostraciones de generación text-to-image en entornos docentes sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: el modelo tiene 8,9B parámetros, lo que supone aproximadamente 17-18 GB solo para los pesos del transformer, más el text encoder T5 XXL y el VAE. En la práctica se recomienda `enable_model_cpu_offload()` para GPUs con menos de 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) para inferencia en fp16 con offload parcial; GPUs de 16 GB (RTX 4080, 4070 Ti) posibles con cuantización int8/fp8 y offload.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 con fp16 y offload; en GPUs de 12-16 GB requiere cuantización (gemlite A8W8 o A16W4_MXFP) y offload de CPU.
- Opciones de despliegue: diffusers (`ChromaPipeline`), ComfyUI (workflow oficial), gemlite para cuantización y `torch.compile` para acelerar. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a difusión en este formato).
- Latencia estimada: la model card reporta una mejora de 66,12 s a 27,72 s por imagen (40 pasos, guidance 3.0) al aplicar cuantización gemlite int8 dinámica y `torch.compile` en el ejemplo de referencia. No se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chroma1-HD | 8,9B | text-to-image (FLUX.1-schnell) | Apache 2.0 | Hugging Face (diffusers, ComfyUI) |
| FLUX.1-schnell | ~12B | text-to-image | Apache 2.0 (schnell) | Hugging Face (Black Forest Labs) |
| FLUX.1-dev | ~12B | text-to-image | no comercial | Hugging Face (Black Forest Labs) |
| Stable Diffusion 3.5 Large | ~8B | text-to-image | Stability Community License | Hugging Face |

Nota: los datos de FLUX.1 y SD 3.5 se incluyen como referencia de categoría; no se dispone de comparaciones de rendimiento publicadas para Chroma1-HD en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un modelo afinado: los resultados pueden ser menos pulidos que los de variantes especializadas; requiere prompts bien construidos y, a menudo, finetuning para producción.
- Riesgo de sesgos: al entrenarse sobre un dataset no detallado (5M muestras), puede reproducir sesgos de representación demográficos y culturales presentes en los datos; no se documentan mitigaciones.
- Alucinación visual: como todo modelo generativo, puede producir artefactos, anatomías incorrectas o texto ilegible en las imágenes; el uso de prompts negativos ayuda pero no lo elimina.
- Idiomas: la model card no especifica idiomas soportados; los ejemplos están en inglés, por lo que el rendimiento con prompts en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el usuario debe verificar el cumplimiento de las licencias de los componentes auxiliares (T5 XXL, VAE) que se descargan por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una copia o espejo de un modelo original (`lodestones/Chroma1-HD`); conviene verificar la integridad de los pesos y la procedencia antes de usarlo en producción.
- No se documentan limitaciones de resolución, pasos máximos ni comportamiento con prompts largos; el ejemplo usa 40 pasos y guidance 3.0.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/lk3-5opb48xb/Chroma1-HD
- Repositorio original referenciado en la model card: https://huggingface.co/lodestones/Chroma1-HD
- Variante Flash (CFG integrada): https://huggingface.co/lodestones/Chroma1-Flash
- Checkpoint Chroma (ComfyUI): https://huggingface.co/lodestones/Chroma
- Text encoder T5 XXL (ComfyUI): https://huggingface.co/comfyanonymous/flux_text_encoders/resolve/main/t5xxl_fp16.safetensors
- VAE FLUX: https://huggingface.co/lodestones/Chroma/resolve/main/ae.safetensors
- Workflow ComfyUI: https://huggingface.co/lodestones/Chroma1-HD/resolve/main/ComfyUI_Chroma1-HD_T2I-workflow.json
- Plataforma de demostración: https://fictional.ai/?ref=chroma_hf

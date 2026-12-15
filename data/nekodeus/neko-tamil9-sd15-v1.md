# Nekodeus/neko-tamil9-sd15-v1

## Resumen

`neko-tamil9-sd15-v1` es un LoRA de personaje (character LoRA) para Stable Diffusion 1.5, publicado por el usuario Nekodeus en Hugging Face. Su objetivo es reproducir el rostro de la actriz india Keerthy Suresh en generacion texto-a-imagen, activandose mediante el token disparador `tamil9`. Forma parte del conjunto "Tamil Top-10", una coleccion de LoRAs de personajes del cine tamil entrenados de forma estandarizada.

El adaptador se entrena sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` a 512 px durante 1500 pasos, con dimension de red 8, learning rate 1e-4 y optimizador AdamW de 8 bits. El repositorio ocupa 0.0 GB segun los metadatos, lo que indica que solo contiene el fichero de pesos del LoRA (`tamil9.safetensors`) y las imagenes de muestra. La licencia declarada es Apache 2.0.

Es relevante como ejemplo de adaptacion ligera y de bajo coste (entrenada en GPU de Kaggle, sin conexion y sin tokens de API) para personalizacion de modelos de difusion, aunque su alcance es muy acotado: un unico personaje y un unico estilo fotografico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5 (UNet + text encoder) |
| Parametros totales | no disponible (LoRA con network dim 8; no se indica el numero exacto de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen; ventana de texto limitada por el tokenizador CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | no disponible (los LoRA se aplican sobre el checkpoint base en fp16/fp32; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible (prompts en ingles segun el ejemplo de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil9.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se inyecta en las capas de atencion del UNet y del text encoder de Stable Diffusion 1.5. La configuracion de red es dimension 8 y alpha 8, lo que produce un adaptador muy pequeno y rapido de aplicar. El entrenamiento se realizo con `kohya-ss train_network.py` en una GPU de Kaggle, en modo completamente offline y sin tokens de API.

Los hiperparametros documentados son: resolucion 512 px, 1500 pasos, learning rate 1e-4, batch 2, optimizador AdamW de 8 bits, precision fp16, gradient checkpointing y atencion sdpa. El dataset consta de 85 imagenes curadas de Keerthy Suresh, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil9 person`). El dataset publico asociado es `nekodeus/tamil-top10-v2` (subcarpeta `tamil9/`). No se documenta uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un LoRA de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos del personaje Keerthy Suresh mediante el token `tamil9`.
- Personalizacion de identidad facial: el LoRA modifica el UNet y el text encoder para asociar el token con los rasgos del personaje.
- Compatibilidad con el ecosistema Stable Diffusion 1.5: funciona con `diffusers`, ComfyUI y cualquier pipeline que cargue LoRAs de SD 1.5.
- Composicion con otros LoRAs y con prompts de estilo (por ejemplo, iluminacion de estudio, fotografia de retrato).
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- No dispone de capacidades de vision, audio ni comprension de texto libre; solo interpreta prompts de texto en ingles segun el ejemplo documentado.

## Casos de uso

- Generacion de retratos de fan art: usar el prompt `tamil9 Keerthy Suresh, portrait photo, studio lighting` para producir imagenes de la actriz en distintos estilos fotograficos, aprovechando que el LoRA fija la identidad facial.
- Prototipado de avatares para proyectos personales: el adaptador es ligero y se aplica sobre SD 1.5, por lo que se puede integrar en un pipeline de `diffusers` para generar variantes de avatar en 512x512 en pocos segundos en una GPU consumer.
- Estudio de tecnicas de personalizacion: sirve como caso de referencia reproducible (hiperparametros completos, dataset publico y captions uniformes) para investigar el efecto de network dim 8 y 1500 pasos en la fidelidad de identidad.
- Integracion en ComfyUI para flujos de trabajo de generacion por lotes: basta con colocar `tamil9.safetensors` en `models/loras/` y anadir un nodo LoRA loader con el token `tamil9`.
- Composicion con LoRAs de estilo: al ser un adaptador de bajo rango, se puede combinar con LoRAs de iluminacion, cinematografia o ilustracion para variar la estetica manteniendo el rostro.
- Generacion de material editorial no comercial: la licencia Apache 2.0 permite uso comercial del adaptador, aunque la identidad representada (una persona real) plantea consideraciones legales aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un LoRA sobre SD 1.5 a 512 px, el checkpoint base en fp16 ocupa aproximadamente 2-3 GB de VRAM; el adaptador anade una cantidad despreciable. En la practica, SD 1.5 a 512 px funciona con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Para lotes grandes o resoluciones superiores, se recomienda una RTX 3060 12 GB, RTX 4090 o A100/H100 en entornos de servidor.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se use fp16 y resolucion 512.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline con `load_lora_weights`), ComfyUI, Automatic1111/Forge y cualquier frontend compatible con LoRAs de SD 1.5. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. En una GPU consumer moderna, SD 1.5 a 512 px con 20-30 pasos suele generar una imagen en pocos segundos, pero no hay datos medidos para este LoRA concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros / rango | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-tamil9-sd15-v1 | LoRA de personaje | SD 1.5 | network dim 8 / alpha 8 | 77 tokens (CLIP) | Apache 2.0 | Hugging Face |
| Otros LoRAs del set Tamil Top-10 (`nekodeus/tamil-top10-v2`) | LoRA de personaje | SD 1.5 | no disponible | 77 tokens (CLIP) | no disponible | Hugging Face |
| DreamBooth de personaje sobre SD 1.5 | Fine-tuning completo o LoRA | SD 1.5 | no disponible | 77 tokens (CLIP) | depende del autor | Comunidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 85 imagenes de una persona concreta, el LoRA puede reproducir sesgos de iluminacion, angulos y expresiones presentes en el dataset, y degradar la diversidad de poses.
- Riesgo de alucinacion: en modelos de difusion, el equivalente es la generacion de rasgos faciales inexactos o artefactos cuando el prompt se aleja de las condiciones de entrenamiento (resolucion distinta de 512, estilos muy marcados).
- Limitaciones de contexto o idioma: los prompts estan documentados en ingles; no se garantiza el comportamiento con prompts en otros idiomas. El tokenizador CLIP de SD 1.5 limita el prompt a 77 tokens.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero representa a una persona real (Keerthy Suresh), por lo que su uso comercial o la generacion de contenido sensible puede vulnerar derechos de imagen y normativas aplicables.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa; el tamano del repo es 0.0 GB segun metadatos, por lo que conviene verificar que el fichero `tamil9.safetensors` este efectivamente presente. No se documentan evaluaciones de calidad ni de estabilidad.
- El caption uniforme (`a photo of tamil9 person`) puede limitar la capacidad del LoRA para responder a variaciones de estilo o vestuario no vistas en el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil9-sd15-v1
- Dataset asociado: `nekodeus/tamil-top10-v2` (subcarpeta `tamil9/`), referenciado en la model card; no se proporciona URL directa en la informacion disponible.
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

# cody-li/gemma4-31b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`cody-li/gemma4-31b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 de 31B en su variante instruct, realizado por el usuario cody-li (identificado como xl-24 en la model card) sobre la versión cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`). El resultado se ha fusionado y exportado en precisión de 16 bits, lo que produce un checkpoint de aproximadamente 31.273 millones de parámetros y un repositorio de 62,6 GB en formato safetensors.

El modelo conserva la modalidad original de Gemma 4: pipeline `image-text-to-text`, es decir, entrada multimodal de imagen y texto con salida de texto, además de capacidades conversacionales. La model card no documenta el dataset de ajuste, el objetivo concreto del finetune (el sufijo "atc" sugiere un dominio específico, pero no se detalla) ni hiperparámetros. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que permite un ajuste aproximadamente 2 veces más rápido que el flujo estándar.

Su relevancia es limitada pero útil como ejemplo de flujo de trabajo: muestra cómo adaptar un modelo multimodal grande con QLoRA/Unsloth y publicar el resultado fusionado en 16 bits listo para servir con `transformers` y TGI. Al estar bajo licencia Apache 2.0 y con 0 descargas, debe tratarse como un experimento personal y no como un modelo de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parámetros totales | 31.273.088.876 (~31,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El checkpoint publicado está en 16 bits (merged-16bit); el modelo base de partida era una cuantización bnb de 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 62,6 GB |
| Modelo base | unsloth/gemma-4-31B-it-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante instruct de 31B, un transformer multimodal que acepta imágenes y texto como entrada y genera texto. No se dispone de detalles adicionales sobre el número de capas, dimensiones ocultas, mecanismo de atención o si incorpora innovaciones como atención lineal o decodificación especulativa, ya que la model card no las documenta.

El proceso de entrenamiento consistió en un ajuste fino supervisado sobre la versión de 4 bits del modelo base usando Unsloth y TRL, seguido de la fusión de los adaptadores y la exportación a 16 bits. La model card indica únicamente que el entrenamiento fue "2x faster" con Unsloth. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni la naturaleza del dominio "atc" del finetune. Tampoco se indica la técnica exacta de adaptación (LoRA, QLoRA u otra), aunque el uso de Unsloth sobre un base bnb-4bit es consistente con QLoRA.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): el modelo puede recibir imágenes junto con instrucciones textuales.
- Razonamiento y respuesta a instrucciones en formato de chat, dado el tag `conversational`.
- Compatibilidad con `transformers` y con Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales en inglés: el modelo puede recibir una imagen y una pregunta en texto para describir, clasificar o responder sobre el contenido visual, aprovechando el pipeline `image-text-to-text` heredado de Gemma 4.
- Experimentación con flujos de ajuste fino con Unsloth: sirve como referencia reproducible de cómo adaptar un modelo de 31B en 4 bits y fusionarlo a 16 bits para su publicación.
- Evaluación de dominio específico: si el finetune "atc" está orientado a un dominio concreto (por ejemplo, atención al cliente o control de tráfico aéreo, aunque no se confirma), puede emplearse para probar respuestas especializadas frente al modelo base.
- Servicio con Text Generation Inference: el tag `endpoints_compatible` y el formato safetensors permiten desplegarlo en infraestructuras TGI para pruebas internas de inferencia multimodal.
- Generación de descripciones de imágenes en inglés: útil como componente en pipelines de etiquetado automático o accesibilidad, siempre que se valide su calidad frente al modelo base.
- Investigación sobre degradación por cuantización: comparar este checkpoint fusionado en 16 bits con el base bnb-4bit permite estudiar el impacto de la cuantización y del finetune en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 62-70 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para una ejecución cómoda.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x A6000 48GB o 2x RTX 4090 24GB con tensor parallelism).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en 16 bits; sería necesario cuantizar a 8 bits (~31 GB, aún insuficiente en una sola 4090) o a 4 bits (~16-18 GB, posible en RTX 4090 o RTX 3090 con margen ajustado).
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, según los tags), y potencialmente vLLM o llama.cpp si se generan cuantizaciones GGUF/AWQ/GPTQ a partir del checkpoint safetensors (no se proporcionan versiones cuantizadas en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-31b-atc-finetune-32-64-v4-merged-16bit | ~31,3B | no disponible | imagen-texto-a-texto | apache-2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (base) | ~31B | no disponible | imagen-texto-a-texto | no disponible en la información | Hugging Face |
| Gemma 4 31B instruct (original) | ~31B | no disponible | imagen-texto-a-texto | no disponible en la información | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad ni de uso en producción.
- La model card no documenta el dataset de finetune, el objetivo del ajuste ni los hiperparámetros, lo que dificulta evaluar su comportamiento y reproducibilidad.
- Idioma limitado al inglés (`language: en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B, agravado por la falta de benchmarks publicados.
- El checkpoint está en 16 bits y ocupa 62,6 GB, lo que exige hardware de gama alta (80 GB de VRAM o multi-GPU) para inferencia directa.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma 4; conviene verificar las condiciones de la licencia del modelo base antes de un uso comercial.
- El sufijo "atc" sugiere un dominio específico no documentado; el modelo podría degradarse en tareas generales respecto al base instruct.
- No se proporcionan versiones cuantizadas (GGUF, AWQ, GPTQ) en el repositorio, por lo que el despliegue en hardware de consumo requiere cuantización adicional por parte del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-31b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl

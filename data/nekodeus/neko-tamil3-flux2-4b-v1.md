# Nekodeus/neko-tamil3-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil3-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generación de imagen texto-a-imagen, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario Nekodeus y su propósito es fijar la identidad visual del actor indio Ajith Kumar mediante el token disparador `tamil3`, de modo que aparezca de forma consistente en las imágenes generadas.

El adaptador se entrenó con 64 imágenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme (`a photo of tamil3 person`). Forma parte del conjunto "Tamil Top-10" del autor, cuyo dataset público es `nekodeus/tamil-top10-v2` (subcarpeta `tamil3/`). El repositorio ocupa 0,1 GB e incluye las muestras de entrenamiento en la carpeta `samples/`.

Es relevante ahora porque FLUX.2-klein-base-4B es un modelo de difusión de 4B parámetros con encoder de texto Qwen3-4B, lo que permite entrenar y ejecutar adaptadores de personaje en GPUs de gama media (el propio LoRA se entrenó en una T4 de Kaggle). La licencia Apache 2.0 facilita su reutilización, aunque el uso comercial queda sujeto además a los términos del modelo base y a los derechos de imagen de la persona representada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión FLUX.2-klein-base-4B |
| Parametros totales | No disponible (el LoRA tiene rango dim 16 / alpha 16; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; el encoder de texto es Qwen3-4B) |
| Tipos de cuantizacion | No disponible (el entrenamiento usó base cuantizado a 8 bits y fp16) |
| Idiomas soportados | No disponible (los prompts se documentan en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para diffusers / ComfyUI (formato exacto de fichero no disponible) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Token disparador | `tamil3` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim/alpha 16) acoplado a las capas del modelo de difusión FLUX.2-klein-base-4B, que emplea un encoder de texto Qwen3-4B. El entrenamiento se realizó con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, con 2000 pasos, resolución en buckets de 512/768, learning rate 1e-4, optimizador AdamW8bit con batch 1, precisión fp16, gradient checkpointing y el modelo base cuantizado a 8 bits.

El dataset consta de 64 imágenes de Ajith Kumar verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil3 person`). No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; el objetivo es el ajuste de identidad de personaje mediante el token `tamil3`. No hay innovaciones técnicas declaradas más allá del propio procedimiento estándar de LoRA para difusión.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por el token `tamil3` para reproducir la identidad de Ajith Kumar.
- Control de estilo y composición mediante prompt en inglés (por ejemplo, iluminación de estudio, tipo de plano, vestuario).
- Integración en pipelines de diffusers y ComfyUI sobre FLUX.2-klein-base-4B.
- Compatibilidad con resolución de entrenamiento en buckets de 512 y 768 píxeles.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de imagen).
- Capacidades multilingües: no disponibles; los ejemplos de prompt están en inglés.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Generación de retratos de personaje consistentes: usar el token `tamil3` junto con descripciones de plano e iluminación para producir retratos de Ajith Kumar con identidad estable entre generaciones.
- Creación de material promocional de fans: ilustraciones y pósters temáticos para comunidades de cine tamil, aprovechando la consistencia facial del LoRA.
- Prototipado de storyboards: generar viñetas con el personaje en distintas escenas para previsualizar secuencias antes de producción.
- Pruebas de pipelines de difusión: validar la carga de LoRA en diffusers o ComfyUI sobre FLUX.2-klein-base-4B en GPUs de gama media.
- Investigación sobre LoRA de personaje: servir como referencia reproducible (dataset público `nekodeus/tamil-top10-v2`, hiperparámetros documentados) para estudiar el ajuste de identidad con pocas imágenes.
- Composición de imágenes para redes sociales: generar variaciones de estilo (fotografía de estudio, exterior, blanco y negro) a partir de un mismo prompt base con `tamil3`.
- Evaluación de calidad de adaptadores: comparar el resultado del LoRA frente al modelo base sin adaptador para medir la fidelidad de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros y el entrenamiento se realizó con base cuantizado a 8 bits en una T4 (16 GB), lo que sugiere que la inferencia cabe en GPUs de 16 GB o superiores con cuantización.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 4090, A100, H100; no se documentan pruebas en otras GPUs.
- Cabe en consumer GPU: probablemente en RTX 3090/4090 (24 GB) y en GPUs de 16 GB con cuantización; no confirmado en la información disponible.
- Opciones de despliegue: diffusers y ComfyUI (documentados); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican o no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-tamil3-flux2-4b-v1 | LoRA de personaje | FLUX.2-klein-base-4B | LoRA rango 16 sobre base 4B | No disponible | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo de difusión base | — | 4B | No disponible | No disponible en la información | Hugging Face |
| Otros LoRA del set "Tamil Top-10" (nekodeus/tamil-top10-v2) | LoRA de personaje | FLUX.2-klein-base-4B | LoRA rango 16 (según el autor) | No disponible | No disponible | Hugging Face (dataset público) |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas de rendimiento cuantitativas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA de una persona concreta, el sesgo de identidad y de representación depende del dataset de 64 imágenes.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar rasgos faciales inconsistentes o artefactos fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no se documenta el comportamiento con prompts en otros idiomas.
- Restricciones de licencia: el LoRA es Apache 2.0, pero el uso comercial está sujeto a los términos del modelo base FLUX.2-klein-base-4B y a los derechos de imagen de Ajith Kumar; no se documenta autorización de uso comercial de la identidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- Entrenado con un único caption uniforme, lo que puede limitar la variabilidad de poses y expresiones controlables por prompt.
- Entrenado en una T4 con base cuantizado a 8 bits; la fidelidad final puede diferir según la precisión usada en inferencia.
- No se documentan pesos en formatos alternativos (GGUF, safetensors explícito) ni compatibilidad con pipelines distintos de diffusers/ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil3-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset público de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Muestras de entrenamiento: https://huggingface.co/Nekodeus/neko-tamil3-flux2-4b-v1/tree/main/samples
- Herramienta de entrenamiento (ostris ai-toolkit): no disponible como enlace en la información proporcionada

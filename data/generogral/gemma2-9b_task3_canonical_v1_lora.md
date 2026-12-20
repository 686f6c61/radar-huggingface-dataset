# GeneroGral/gemma2-9b_task3_canonical_v1_lora

## Resumen

`GeneroGral/gemma2-9b_task3_canonical_v1_lora` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `unsloth/gemma-2-9b-it`, publicado por el usuario GeneroGral. No se trata de un modelo completo, sino de un conjunto de pesos delta que debe combinarse con el modelo base para poder ejecutarse. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo contiene los tensores del adaptador y no los pesos completos del modelo de 9.000 millones de parámetros.

El modelo base subyacente, Gemma 2 9B IT de Google, es un transformer denso de 9.000 millones de parámetros con una ventana de contexto de 8.192 tokens, orientado a generación de texto conversacional. Este adaptador hereda esas capacidades y añade un ajuste específico de la tarea denominada "task3_canonical_v1", cuyo contenido y dominio no se detallan en la model card.

La relevancia práctica de esta ficha es limitada: la model card está prácticamente vacía (plantilla sin rellenar), no hay métricas publicadas, no se especifica licencia ni idiomas, y el repositorio no registra descargas ni "likes". Cualquier evaluación seria requiere consultar la documentación del modelo base y reproducir el entrenamiento o inspeccionar los datos de SFT, que no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 2 9B IT |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base tiene 9.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el modelo base Gemma 2 9B IT soporta 8.192 tokens |
| Tipos de cuantizacion | No disponible (el adaptador es PEFT/safetensors; el modelo base admite cuantizaciones estándar como 4-bit y 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/gemma-2-9b-it`, una versión optimizada del Gemma 2 9B Instruct de Google. Gemma 2 9B es un transformer denso de 9.000 millones de parámetros que emplea atención con ventana deslizante alternada y atención completa, normalización RMSNorm, activaciones GeGLU y atención multi-cabezal con query sharing (GQA). El modelo base fue entrenado con datos web, código y matemáticas, y posteriormente ajustado con instrucciones y preferencias.

El adaptador en sí es un LoRA (Low-Rank Adaptation) entrenado con SFT (Supervised Fine-Tuning) mediante las librerías `trl`, `transformers` y `unsloth`, según las etiquetas del repositorio. No se especifican el rango, el alpha, las capas objetivo, la tasa de aprendizaje, el número de épocas, el tamaño del dataset ni la composición de los datos de entrenamiento. Tampoco se indica si se usó RLHF, DPO u otra técnica posterior al SFT. La única referencia técnica adicional es la cita al paper de Lacoste et al. (2019) sobre impacto ambiental, que aparece en la plantilla de la model card y no aporta información sobre el entrenamiento real.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Gemma 2 9B IT.
- Razonamiento y respuesta a instrucciones en formato chat, siempre que el adaptador no haya degradado estas capacidades (no verificable con la información disponible).
- Generación de código y matemáticas, capacidades presentes en Gemma 2 9B IT, aunque el ajuste específico de "task3" podría haberlas especializado o desplazado.
- Soporte multilingüe: no disponible en la ficha; el modelo base Gemma 2 cubre principalmente inglés y tiene soporte limitado de otros idiomas.
- Tool calling / function calling: no disponible en la ficha del adaptador; el modelo base no está específicamente entrenado para ello.
- Modo "thinking" o razonamiento extendido: no disponible.
- Capacidades de visión o audio: no disponibles (Gemma 2 9B es solo texto).

## Casos de uso

- Ajuste de un asistente conversacional de dominio específico: el adaptador puede combinarse con Gemma 2 9B IT para especializar las respuestas en la tarea "task3" sin reentrenar el modelo completo, lo que reduce el coste de cómputo y almacenamiento.
- Experimentación académica con LoRA y SFT: el repositorio sirve como ejemplo reproducible de un pipeline Unsloth + TRL + PEFT, útil para investigadores que quieran replicar el flujo de entrenamiento.
- Despliegue ligero en producción con múltiples adaptadores: al ser un adaptador de 0,1 GB, puede cargarse dinámicamente sobre una única instancia del modelo base para servir distintas tareas sin duplicar los 9.000 millones de parámetros.
- Evaluación comparativa de adaptadores: permite medir el impacto de un SFT concreto frente al modelo base en benchmarks de la tarea objetivo, siempre que se disponga de un conjunto de evaluación propio.
- Generación de texto en entornos con recursos limitados: combinado con cuantización 4-bit del modelo base, el conjunto puede ejecutarse en GPUs de consumo, aunque el adaptador en sí no reduce los requisitos de VRAM del modelo base.
- Prototipado rápido de chatbots internos: para equipos que ya usan Gemma 2 9B IT, el adaptador permite probar una especialización concreta sin cambiar la infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha del adaptador. Como referencia, el modelo base Gemma 2 9B IT requiere aproximadamente 18-20 GB en FP16/BF16, unos 10-12 GB en cuantización 8-bit y unos 6-8 GB en 4-bit.
- GPU recomendadas: no disponibles en la ficha. Para el modelo base en precisión completa se recomiendan A100 40GB, H100 o L40S; en cuantización 4-bit puede ejecutarse en RTX 4090 (24 GB) y, con margen ajustado, en RTX 3090.
- Cabe en GPU de consumo: sí, en cuantización 4-bit del modelo base (RTX 4090, RTX 3090, RTX 4080 con 16 GB en configuraciones muy ajustadas).
- Opciones de despliegue: el adaptador es compatible con `transformers` + PEFT; para el modelo base se puede usar vLLM, llama.cpp, Ollama o TGI, aunque la carga de adaptadores LoRA dinámicos está mejor soportada en vLLM y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneroGral/gemma2-9b_task3_canonical_v1_lora | Adaptador LoRA sobre 9B | No disponible (base: 8.192) | No disponible | No disponible | Hugging Face, 0 descargas |
| unsloth/gemma-2-9b-it (modelo base) | 9B | 8.192 | Benchmarks públicos de Gemma 2 9B IT | Gemma Terms of Use | Hugging Face, ampliamente usado |
| google/gemma-2-9b-it (modelo base oficial) | 9B | 8.192 | Benchmarks públicos de Gemma 2 9B IT | Gemma Terms of Use | Hugging Face, muy usado |
| Adaptadores LoRA comunitarios sobre Gemma 2 9B | Variable | 8.192 | No disponible | Variable | Hugging Face, uso variable |

La comparativa se limita a señalar que el adaptador no aporta datos propios de rendimiento y que su valor depende enteramente del modelo base y de la calidad del SFT, no verificable con la información disponible.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- No se especifica la licencia del adaptador; el modelo base Gemma 2 está sujeto a los Gemma Terms of Use, que imponen restricciones de uso comercial y obligaciones de atribución.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto y probablemente limitado al inglés.
- Riesgo de alucinación inherente a los modelos de 9B, no mitigado por información alguna sobre el SFT.
- El adaptador puede degradar capacidades generales del modelo base si el SFT se ha realizado con un dataset pequeño o sesgado; no hay evaluación que lo descarte.
- No hay evidencia de soporte de tool calling, agentes o razonamiento multi-paso.
- El repositorio no registra descargas ni "likes", lo que sugiere que no ha sido validado por la comunidad.
- Para producción, es imprescindible auditar los datos de SFT y ejecutar evaluaciones propias antes de desplegar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/GeneroGral/gemma2-9b_task3_canonical_v1_lora
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- Modelo base oficial: https://huggingface.co/google/gemma-2-9b-it
- Paper de impacto ambiental citado en la plantilla: https://arxiv.org/abs/1910.09700

# AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-dpo-step8

## Resumen

El modelo `gemma4-26b-a4b-mopd-turningpoint-dpo-step8` es un ajuste fino (fine-tuning) publicado por el usuario AlexHung29629 en Hugging Face, construido sobre un checkpoint intermedio de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE). Concretamente, parte de `gemma4-26b-a4b-mopd-turningpoint-sft-step8`, un modelo ya sometido a un ajuste supervisado (SFT) sobre un dataset denominado "turningpoint", y sobre él aplica una etapa adicional de optimización por preferencias (DPO) en el paso 8. El nombre codifica los elementos clave: 26B de parámetros totales, 4B activos por token (MoE), pipeline MOPD y entrenamiento DPO.

El problema que aborda es el de alinear un modelo base de gran tamaño con preferencias humanas o de tarea específica mediante DPO, una técnica que evita la complejidad de RLHF con modelo de recompensa separado. Es relevante porque demuestra un flujo de trabajo reproducible de ajuste por preferencias sobre arquitecturas MoE de la familia Gemma, aunque su publicación es de carácter experimental y con escasa documentación asociada.

El repositorio tiene un tamaño de 51,6 GB, lo que es coherente con pesos en precisión completa o bf16 para 25,8 mil millones de parámetros, y el acceso está restringido (gated), requiriendo aceptar las condiciones de la licencia Gemma en Hugging Face. No se dispone de información sobre el dataset de preferencias, la composición del entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (≈25,8 B) |
| Parametros activos | ≈4 B (según nomenclatura "a4b") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) de la familia Gemma 4, con aproximadamente 25,8 mil millones de parámetros totales y alrededor de 4 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El modelo parte de un checkpoint SFT (`gemma4-26b-a4b-mopd-turningpoint-sft-step8`) y aplica una etapa de DPO (Direct Preference Optimization) hasta el paso 8, técnica que optimiza directamente la política frente a pares de respuestas preferidas y rechazadas sin entrenar un modelo de recompensa explícito.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preferencias, la metodología de anotación ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal. La etiqueta "mopd" sugiere un pipeline de optimización multi-objetivo o multi-etapa, pero su significado exacto no está documentado en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Gemma 4.
- Ajuste por preferencias (DPO) orientado a mejorar la alineación con respuestas preferidas, presumiblemente en el dominio del dataset "turningpoint".
- Capacidades multilingües: no disponibles de forma explícita, aunque la familia Gemma suele cubrir múltiples idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Evaluación específica en PinchBench: la etiqueta `pinchbench` sugiere que el modelo fue evaluado o entrenado con este benchmark, pero no se aportan resultados.

## Casos de uso

- Investigación en alineación: el modelo sirve como punto de partida para estudiar el efecto de DPO sobre un checkpoint SFT en arquitecturas MoE, comparando el comportamiento antes y después del paso 8.
- Reproducción de pipelines de ajuste por preferencias: útil para equipos que quieran replicar un flujo SFT → DPO sobre Gemma 4 y validar la metodología.
- Experimentación con modelos MoE de tamaño medio: con 4B activos, permite probar técnicas de inferencia eficiente en entornos con recursos limitados frente a modelos densos de 26B.
- Evaluación comparativa en benchmarks de alineación: al estar etiquetado con PinchBench, puede emplearse como candidato en estudios comparativos de modelos ajustados por preferencias.
- Fine-tuning posterior específico de dominio: al ser un checkpoint intermedio, puede servir de base para nuevos ajustes supervisados en tareas concretas.
- Docencia y formación: ejemplo práctico de cómo se nombra y estructura un repositorio de fine-tuning con etapas SFT y DPO sobre una familia de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 52 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~26 GB, viable en una RTX 4090 (24 GB) solo con cuantización más agresiva o con offloading.
- VRAM estimada en cuantización de 4 bits: ~13-15 GB, cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; RTX 4090/3090 con cuantización para uso local.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo); al ser MoE, el soporte en llama.cpp puede requerir versiones recientes.
- Latencia y throughput: no disponibles; al tener 4B activos, el throughput esperado es superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma4-26b-a4b-mopd-turningpoint-dpo-step8 | ≈25,8 B | ≈4 B | no disponible | Gemma | Gated en HF |
| Gemma 4 26B A4B (base, referencia) | ≈26 B | ≈4 B | no disponible | Gemma | Público/gated según checkpoint |
| Modelos MoE abiertos de tamaño similar (p. ej. Mixtral 8x7B) | ≈46,7 B | ≈12,9 B | 32k (típico) | Apache 2.0 | Público |

La comparación con alternativas concretas queda limitada por la ausencia de datos de benchmark y de especificaciones de contexto del modelo evaluado. No se dispone de información suficiente para comparar rendimiento.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia Gemma en Hugging Face antes de descargar los pesos.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de desplegar en producción.
- Documentación mínima: no hay model card detallada, dataset de preferencias ni resultados de evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación publicada no puede cuantificarse.
- Sesgos: no documentados; al derivar de Gemma 4, hereda los sesgos del modelo base y del dataset de preferencias.
- Contexto e idiomas: no especificados; no debe asumirse un soporte multilingüe o de contexto largo sin verificación empírica.
- Checkpoint intermedio (step 8): puede no representar el punto óptimo de la etapa DPO; es un artefacto de investigación más que un modelo listo para producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; usar con cautela y validar en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-dpo-step8
- Modelo base (SFT): https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Documentación de Gemma: https://ai.google.dev/gemma/docs

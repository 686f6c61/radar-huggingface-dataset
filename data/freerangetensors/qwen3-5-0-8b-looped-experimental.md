# FreeRangeTensors/Qwen3.5-0.8B-Looped-Experimental

## Resumen

Qwen3.5-0.8B-Looped-Experimental es un experimento de investigación publicado por FreeRangeTensors que aplica la receta de "looped transformer" sobre un modelo preentrenado de la familia Qwen3.5 de 0,8 mil millones de parámetros. En concreto, toma como punto de partida el checkpoint JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit (un ajuste fino del Qwen3.5-0.8B base) y hace que las capas 8 a 15 de las 24 originales se ejecuten dos veces, con una compuerta aprendida por canal que modula la contribución de cada pasada repetida. La motivación, según el autor, es la receta descrita para GLM-5.4: reciclar capas intermedias de un modelo ya entrenado en lugar de entrenar un transformer con bucles desde cero.

El modelo se ha continuado entrenando como LoRA (fusionado en los pesos publicados) más las compuertas, partiendo del modelo base, sobre unos pocos millones de tokens. El resultado es un checkpoint "desenrollado" de 32 capas físicas (8 copias adicionales de las capas repetidas), con 918.438.656 parámetros reales en safetensors y un coste de cómputo por token de 32/24 respecto al base. Es, por tanto, un artefacto de investigación a pequeña escala, no un modelo listo para producción.

Su relevancia es doble: por un lado, explora si el aumento de profundidad efectiva vía repetición de capas mejora el razonamiento sin escalar parámetros; por otro, documenta honestamente los resultados, que no muestran una mejora clara frente al modelo original ni frente al control sin bucle. La licencia Apache 2.0 y el formato transformers con código personalizado facilitan su reproducción, aunque requiere versiones recientes de la librería y no es compatible con los motores de inferencia habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle en capas 8-15 (looped transformer), basado en Qwen3.5; incluye atención lineal tipo DeltaNet según referencias del autor |
| Parametros totales | 918.438.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo documenta bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 24 capas (Qwen3.5-0.8B, con soporte de atención lineal DeltaNet según la recomendación del autor de instalar `flash-linear-attention`). La modificación consiste en ejecutar dos veces las capas 8 a 15, aplicando en cada pasada repetida la fórmula `out = x + gate * (layer(x) - x)`, donde `gate` es una compuerta aprendida por canal. El checkpoint publicado es un grafo desenrollado de 32 capas: las capas repetidas se almacenan como copias físicas de los mismos pesos, lo que añade 8 capas en disco y en memoria y eleva el coste de cómputo a 32/24 del base por token. Cada pasada mantiene su propia caché KV y de estado DeltaNet, sin compartir caché entre bucles (a diferencia de lo descrito para GLM-5.4).

El entrenamiento consistió en un ajuste LoRA continuado (fusionado en los pesos publicados) más el aprendizaje de las compuertas, partiendo del modelo base y sobre unos pocos millones de tokens. No se documentan la composición del dataset, el número exacto de tokens ni si hubo RLHF o DPO. La innovación principal es metodológica: reciclar capas intermedias de un modelo preentrenado en lugar de entrenar un modelo con bucles desde cero, siguiendo la receta atribuida a GLM-5.4.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento aritmético básico evaluado en GSM (el autor reporta precisión de 0,27 en su ejecución propia).
- Capacidad de código y matemáticas: no documentada explícitamente para este checkpoint.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el campo de idiomas está vacío).
- Visión: no incluida; el autor indica explícitamente que es text-only y que la torre de visión del modelo base no se ha incorporado.
- Modo de razonamiento o thinking: no documentado.

## Casos de uso

- Investigación sobre looped transformers: reproducir y extender el experimento comparando el modelo con el base y con el control sin bucle, usando las métricas de GSM y perplejidad que publica el autor.
- Estudio de compuertas por canal: analizar el comportamiento de los valores aprendidos de `gate` para entender qué capas intermedias se benefician de la repetición.
- Experimentos de destilación o compresión: usar el checkpoint desenrollado como referencia para investigar si un modelo con bucles reales (sin copias físicas) puede igualar su rendimiento con menor memoria.
- Docencia y divulgación: ejemplo práctico de cómo modificar un transformer preentrenado con código personalizado en transformers y de las diferencias entre profundidad efectiva y parámetros.
- Evaluación comparativa de recetas de entrenamiento: contrastar la receta de GLM-5.4 con alternativas como el aumento de capas o el ajuste fino convencional sobre el mismo modelo base.
- Pruebas de integración con transformers v5 y `flash-linear-attention`: validar pipelines de inferencia con código remoto y atención lineal en entornos de investigación.

## Benchmarks y rendimiento

El autor publica una evaluación propia a pequeña escala (no son cifras oficiales ni comparables con benchmarks estándar):

| Ejecución | gsm_acc | gsm_avg_new_tokens | ppl |
|---|---|---|---|
| original | 0,31 | 110 | 13,38 |
| naive_loop_zero_shot | - | - | 15,9 |
| looped_trained | 0,27 | 124,8 | 11,05 |
| control_trained | 0,29 | 125,6 | 10,99 |

El modelo con bucle entrenado mejora la perplejidad frente al original (11,05 frente a 13,38) pero empeora ligeramente la precisión en GSM (0,27 frente a 0,31) y genera más tokens. El control entrenado sin bucle obtiene resultados prácticamente idénticos (0,29 y 10,99), lo que sugiere que la mejora de perplejidad proviene del entrenamiento continuado y no del bucle en sí. El autor advierte explícitamente de que no debe asumirse que supere al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,8 GB solo para pesos (918 M de parámetros), más cachés KV y de estado DeltaNet; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 para pruebas con lotes mayores.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se use transformers con `trust_remote_code`.
- Opciones de despliegue: únicamente `transformers` (v5 con soporte Qwen3.5) y código personalizado; el autor indica que vLLM y SGLang no lo soportan por las capas con compuertas. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste de cómputo es 32/24 del modelo base por token y se recomienda `flash-linear-attention` para acelerar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Looped-Experimental | 918 M (32 capas desenrolladas) | No disponible | gsm_acc 0,27; ppl 11,05 (evaluación propia) | Apache 2.0 | Hugging Face, transformers con código remoto |
| JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit (base) | No disponible | No disponible | gsm_acc 0,31; ppl 13,38 (según el autor) | No disponible | Hugging Face |
| Control entrenado sin bucle (mismo experimento) | No disponible | No disponible | gsm_acc 0,29; ppl 10,99 | Apache 2.0 | No publicado como checkpoint independiente |

No se dispone de datos suficientes para comparar con otros modelos de 0,8 B fuera de la familia Qwen3.5.

## Limitaciones y advertencias

- Experimento a pequeña escala: entrenado sobre unos pocos millones de tokens; el autor advierte de que no debe asumirse que supere al modelo base.
- Los resultados publicados no muestran ventaja del bucle frente al control entrenado sin bucle; la mejora de perplejidad parece atribuible al entrenamiento continuado.
- Checkpoint desenrollado: ocupa 8 capas más en disco y memoria y consume 32/24 de cómputo por token respecto al base.
- Sin compartición de caché entre bucles: cada pasada mantiene su propia caché KV y de estado DeltaNet, lo que aumenta el uso de memoria en contextos largos.
- Solo texto: no incluye la torre de visión del modelo base.
- No compatible con vLLM ni SGLang; requiere transformers con `trust_remote_code`, lo que implica revisar `modeling_looped_qwen3_5.py` antes de ejecutarlo.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe adecuado.
- Riesgo de alucinación y sesgos heredados del modelo base y del ajuste fino intermedio, no evaluados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación de seguridad no se recomienda su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FreeRangeTensors/Qwen3.5-0.8B-Looped-Experimental
- Modelo base: https://huggingface.co/JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit
- Repositorio de flash-linear-attention (recomendado por el autor): no disponible en la información proporcionada
- Paper o blog de la receta GLM-5.4 citada por el autor: no disponible en la información proporcionada

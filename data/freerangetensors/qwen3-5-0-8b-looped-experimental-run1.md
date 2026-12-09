# FreeRangeTensors/Qwen3.5-0.8B-Looped-Experimental-Run1

## Resumen

Qwen3.5-0.8B-Looped-Experimental-Run1 es un experimento de investigación publicado por FreeRangeTensors que aplica la receta de "looped transformer" sobre un modelo base ya existente: JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit, una variante afinada de Qwen3.5 de 0,8 mil millones de parámetros. La idea central es reutilizar las capas intermedias de un modelo preentrenado ejecutándolas dos veces, en lugar de entrenar una arquitectura recurrente desde cero, siguiendo el enfoque descrito para GLM-5.4.

El checkpoint resultante tiene 918.438.656 parámetros reales según los safetensors, pero se almacena como una red "desenrollada" de 32 capas físicas: las capas del rango [8, 16) del modelo original de 24 capas se duplican en disco y en memoria, con una compuerta aprendida por canal en cada pasada repetida. El coste de cómputo por token es, por tanto, de 32/24 respecto al base.

Es relevante ahora porque explora una vía barata de aumentar la profundidad efectiva de un modelo pequeño sin escalar el número de parámetros del preentrenamiento, y porque publica una comparación honesta contra un control sin bucle. Aun así, se trata de un experimento a pequeña escala, entrenado con unos pocos millones de tokens, sin torre de visión y no soportado por vLLM ni SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle parcial (looped transformer) sobre Qwen3.5; capas [8, 16) ejecutadas 2x con compuerta por canal |
| Parametros totales | 918.438.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only Qwen3.5 de 24 capas y aplica un bucle sobre las capas 8 a 15 (rango [8, 16)). Cada pasada repetida aplica la formula `out = x + gate * (layer(x) - x)`, donde `gate` es una compuerta aprendida por canal que modula la contribución de la capa repetida sobre la identidad. El checkpoint se guarda desenrollado: las capas repetidas son copias físicas de los mismos pesos, de modo que en disco y en memoria hay 32 capas en lugar de 24, y el coste de cómputo por token sube a 32/24 del base.

El entrenamiento consistió en un ajuste continuado mediante LoRA (fusionado en los pesos publicados) más las compuertas, partiendo del modelo base Astra-WeightEdit. El volumen de datos es reducido: unos pocos millones de tokens. No se especifica la composición del dataset ni si hubo RLHF o DPO. Una limitación técnica destacada por el autor es que cada pasada mantiene su propia caché KV / DeltaNet-state, sin compartir caché entre bucles como se describe en la receta de GLM-5.4, lo que incrementa el uso de memoria en inferencia.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-0.8B-Astra-WeightEdit.
- Razonamiento aritmético básico evaluado en GSM (accuracy de 0,27 en la variante entrenada con bucle).
- Modelo solo texto: la torre de visión del modelo base no está incluida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Modo thinking o etiquetas think: no disponible.
- Audio, visión u otras modalidades: no soportadas.

## Casos de uso

- Investigación sobre arquitecturas recurrentes: sirve como banco de pruebas reproducible para estudiar si repetir capas intermedias de un modelo preentrenado mejora la perplexity sin reentrenar desde cero, comparando contra el control sin bucle incluido en la model card.
- Experimentos de destilación de profundidad: permite analizar cómo afecta la compuerta por canal al comportamiento de las capas repetidas, midiendo la contribución efectiva de cada pasada.
- Prototipado de bajo coste en una sola GPU: con 918 millones de parámetros y pesos en bfloat16 (repo de 1,9 GB), cabe en GPUs de consumo para pruebas de generación de texto en local con transformers.
- Evaluación de perplexity en dominios concretos: útil para comparar curvas de perplexity (11,05 en el modelo con bucle frente a 13,38 del original en la evaluación del autor) sobre corpus propios.
- Estudio de caché y memoria en inferencia: al mantener cachés KV separadas por pasada, es un caso práctico para medir el impacto en memoria de arquitecturas con estado recurrente.
- Base para futuros ajustes: al estar licenciado bajo Apache 2.0 y partir de un modelo pequeño, puede servir como punto de partida para fine-tuning experimental en tareas de texto acotadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (ejecuciones propias, a pequeña escala):

| Run | GSM accuracy | GSM avg new tokens | Perplexity |
|---|---|---|---|
| Original | 0,31 | 110 | 13,38 |
| Naive loop zero-shot | no disponible | no disponible | 15,9 |
| Looped trained | 0,27 | 124,8 | 11,05 |
| Control trained | 0,29 | 125,6 | 10,99 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,8-2 GB solo para pesos, más las cachés KV/DeltaNet de las 32 capas desenrolladas y el estado de activaciones; el repo ocupa 1,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con margen; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con 8 GB o más.
- Opciones de despliegue: únicamente `transformers` (v5, con soporte Qwen3.5) y `trust_remote_code=True`; se recomienda instalar `flash-linear-attention` para acelerar. No soportado por vLLM ni SGLang debido a las capas con compuerta personalizadas. llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles; el autor indica que el coste de cómputo es 32/24 del modelo base por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM accuracy | Perplexity | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-Looped-Experimental-Run1 | 918 M (32 capas fisicas) | no disponible | 0,27 | 11,05 | Apache 2.0 | Solo transformers |
| Qwen3.5-0.8B-Astra-WeightEdit (base) | ~0,8 B (24 capas) | no disponible | 0,31 | 13,38 | no disponible en la informacion | transformers |
| Control trained (mismo autor, sin bucle) | no disponible | no disponible | 0,29 | 10,99 | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, Qwen3 pequeños o Llama 3.2 1B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio experimento.

## Limitaciones y advertencias

- Experimento a pequeña escala: entrenado con unos pocos millones de tokens; el autor advierte explícitamente de que no debe asumirse que supere al modelo base.
- El modelo con bucle obtiene peor accuracy en GSM (0,27) que el original (0,31) y que el control entrenado (0,29), aunque mejora la perplexity.
- Checkpoint desenrollado: ocupa más disco y memoria que el base (32 capas frente a 24) y consume un 33 % más de cómputo por token.
- Cachés KV / DeltaNet-state separadas por pasada, sin compartición entre bucles, lo que aumenta el uso de memoria en contextos largos.
- Solo texto: no incluye la torre de visión del modelo base.
- No compatible con vLLM ni SGLang por las capas con compuerta personalizadas; requiere `trust_remote_code=True`, lo que implica revisar `modeling_looped_qwen3_5.py` antes de ejecutarlo.
- Idioma y cobertura multilingüe no documentados; no hay garantías fuera del inglés.
- Riesgo de alucinación y sesgos: no evaluados en la model card; al ser un modelo de 0,8 B, la fiabilidad factual es limitada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- No apto para producción sin validación previa: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/FreeRangeTensors/Qwen3.5-0.8B-Looped-Experimental-Run1
- Modelo base: https://huggingface.co/JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit

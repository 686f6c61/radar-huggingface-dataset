# FreeRangeTensors/Qwen3.5-4B-Looped-Wukong-Experimental

## Resumen

Qwen3.5-4B-Looped-Wukong-Experimental es un experimento de investigación publicado por FreeRangeTensors que aplica la técnica de "looped transformer" sobre un modelo base ya fusionado: xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic. La idea consiste en reutilizar las capas intermedias [8, 20) del modelo original de 32 capas ejecutándolas dos veces, con una compuerta aprendida por canal en cada pasada repetida. El checkpoint exportado queda "desenrollado" en disco con 44 capas de decodificador, de modo que el coste de cómputo por token es aproximadamente 44/32 respecto al base.

El modelo se obtiene mediante entrenamiento continuado con LoRA (fusionado en los pesos exportados) más las compuertas por canal, partiendo del modelo base. La inspiración declarada es la receta del GLM-5.4 Loop Transformer: reciclar capas medias de un modelo preentrenado en lugar de entrenar desde cero. El resultado es un modelo de 5.665.150.144 parámetros (unos 5,66 mil millones) en formato safetensors, con licencia Apache 2.0 y un repositorio de 11,4 GB.

Es relevante ahora porque explora una vía barata de aumentar la profundidad efectiva de un transformer sin escalar el número de parámetros del modelo base, y porque publica una comparación honesta contra el modelo original y contra un control sin bucle. Se trata, sin embargo, de un experimento a pequeña escala, solo texto, con código personalizado y sin soporte en motores de inferencia habituales como vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle sobre capas medias (looped transformer), variante `looped_qwen3_5` con código personalizado |
| Parametros totales | 5.665.150.144 (aprox. 5,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 32 capas (el base Wukong-4B-Qwen3.5, a su vez un merge de varios modelos). Sobre esa estructura se aplica un bucle: las capas del rango [8, 20) se ejecutan dos veces, y en cada pasada repetida la salida se combina con la entrada mediante una compuerta aprendida por canal según la fórmula `out = x + gate * (layer(x) - x)`. Al exportar, el grafo se desenrolla y el checkpoint en disco contiene 44 capas de decodificador (12 adicionales respecto al base), con un coste de cómputo por token de aproximadamente 44/32 veces el del modelo original.

El entrenamiento es un ajuste continuado con LoRA (posteriormente fusionado en los pesos exportados) junto con las compuertas por canal, partiendo del modelo base ya entrenado. La receta se inspira en el GLM-5.4 Loop Transformer, que propone reciclar capas medias de un modelo preentrenado en lugar de entrenar una arquitectura nueva desde cero. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Cada pasada repetida que no comparte KV asigna su propia ranura de caché KV o de estado recurrente, lo que incrementa el consumo de memoria en inferencia.

## Capacidades

- Generación de texto conversacional, al heredar el pipeline `text-generation` y los tags `conversational` del modelo base.
- Razonamiento aritmético de varios pasos, evaluado con GSM (precisión de 0,745 en la variante entrenada).
- Capacidad de "pensamiento" extendido vía bucle: la profundidad efectiva aumenta al repetir capas medias, aunque no se documenta un modo thinking explícito con etiquetas think.
- Solo texto: los codificadores de visión o audio del modelo base, si los hubiera, no están incluidos.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el bucle puede favorecer el razonamiento iterativo, pero no se documenta.
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso

- Investigación sobre arquitecturas looped: servir como punto de partida reproducible para estudiar si repetir capas medias mejora la perplejidad sin aumentar parámetros, comparando contra el control sin bucle que el autor publica.
- Experimentos de eficiencia parámetro/cómputo: evaluar el compromiso entre 44 capas desenrolladas y 32 originales en tareas de razonamiento aritmético como GSM, con la métrica de tokens generados ya reportada.
- Prototipado de asistentes conversacionales en texto: al ser un modelo de ~5,7 mil millones de parámetros, cabe en una GPU de 24 GB en bfloat16 y permite iterar rápido en entornos de investigación sin infraestructura dedicada.
- Evaluación de técnicas de ajuste continuado: el uso de LoRA fusionado más compuertas por canal es un caso de estudio para quienes diseñan pipelines de fine-tuning sobre modelos ya fusionados.
- Benchmarking de motores de inferencia: al no estar soportado por vLLM ni SGLang, es útil para probar el soporte de `trust_remote_code` y código personalizado en transformers v5 y en flash-linear-attention.
- Docencia y divulgación: ilustra de forma concreta cómo se desenrolla un bucle en un grafo de transformer y cómo afecta al número de capas en disco y al coste por token.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (ejecuciones a pequeña escala, con las advertencias indicadas):

| Ejecución | gsm_acc | gsm_avg_new_tokens | ppl |
|---|---|---|---|
| original | 0,79 | 121 | 8,412 |
| naive_loop_zero_shot | no disponible | no disponible | 9,194 |
| looped_trained | 0,745 | 122,1 | 7,395 |

Lectura: el bucle entrenado mejora la perplejidad frente al original (7,395 frente a 8,412) pero empeora ligeramente la precisión en GSM (0,745 frente a 0,79). El control con bucle sin entrenar (zero-shot) empeora la perplejidad hasta 9,194, lo que sugiere que el ajuste de las compuertas es necesario para que el bucle aporte valor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 5,66 mil millones de parámetros ocupan aproximadamente 11,3 GB de pesos, más caché KV y estados recurrentes; se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 para experimentos con lotes grandes; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bfloat16 con `device_map="auto"`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 en bfloat16, siempre que se gestione bien la caché KV de las pasadas repetidas.
- Opciones de despliegue: únicamente transformers (v5, con soporte de Qwen3.5) y `trust_remote_code=True`; se recomienda instalar `flash-linear-attention` para acelerar. No soportado por vLLM ni SGLang debido a las capas con compuerta personalizadas.
- Latencia y throughput: no disponibles de forma medida; el autor advierte de un coste de cómputo por token de aproximadamente 44/32 veces el del modelo base, y de que cada pasada repetida sin compartición de KV asigna su propia ranura de caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM (acc) | Perplejidad | Licencia | Motores soportados |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Looped-Wukong-Experimental | 5,66 mil millones (44 capas desenrolladas) | no disponible | 0,745 | 7,395 | Apache 2.0 | solo transformers |
| Base: Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic | no disponible (32 capas) | no disponible | 0,79 | 8,412 | no disponible | transformers |
| Variante naive_loop_zero_shot (control del propio autor) | 5,66 mil millones | no disponible | no disponible | 9,194 | Apache 2.0 | solo transformers |

No se dispone de datos de otros modelos comparables de la misma categoría (transformers looped o merges de Qwen3.5 de ~4-6 mil millones) en la información proporcionada.

## Limitaciones y advertencias

- Experimento de investigación a pequeña escala: el propio autor lo califica así y pide comparar contra el baseline y el control sin bucle antes de extraer conclusiones.
- El bucle entrenado mejora la perplejidad pero reduce la precisión en GSM respecto al original (0,745 frente a 0,79), por lo que no hay una mejora uniforme.
- Solo texto: no incluye codificadores de visión ni audio del modelo base.
- No soportado por vLLM ni SGLang; el despliegue en producción queda limitado a transformers con código personalizado.
- Requiere `trust_remote_code=True`; el autor recomienda revisar `modeling_looped_qwen3_5.py` antes de habilitarlo, lo que implica un riesgo de seguridad si no se audita.
- Mayor coste de cómputo por token (aprox. 44/32) y mayor consumo de memoria por las ranuras de caché KV de las pasadas repetidas.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados por el autor; al derivar de un merge de varios modelos, puede heredar los sesgos de sus componentes.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks amplios y de soporte en motores de producción desaconseja su uso directo en sistemas críticos sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FreeRangeTensors/Qwen3.5-4B-Looped-Wukong-Experimental
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Receta GLM-5.4 Loop Transformer: no disponible enlace directo en la información proporcionada
- Repositorio de flash-linear-attention: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

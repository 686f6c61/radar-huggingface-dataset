# Danmel02/TEAL

## Resumen

TEAL (*Tokenized Evidence Alignment*) es un conjunto de adaptadores LoRA y cabezales de regresión publicados por Danmel02 (autores del artículo: Yidan Huang, Fei Wang, Yuwen Bu y Ge Yang) para estimar el sentimiento a nivel de enunciado sobre el corpus CMU-MOSEI. El modelo no es un backbone independiente: se apoya en el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct (un transformer MoE multimodal de Qwen) y aprende a leer tres vectores de características fijas —texto (300 dimensiones), acústico (74) y visual (35)— proyectados a una secuencia de tokens que el lector procesa para producir una puntuación continua entre −3 y +3.

La relevancia del trabajo es metodológica: evalúa si un backbone basado en tokens puede leer características afectivas precomputadas en lugar de medios crudos, y lo hace con una comparación controlada de adaptadores variando el número de slots por modalidad (K = 1, 3 y 5, es decir, 3, 9 y 15 tokens de entrada). Se publican nueve checkpoints (tres semillas por configuración) con MAE de test entre 0,6300 y 0,6406, lo que permite reproducir el experimento del artículo AAAI 2027.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del proyector, los LoRA de query/value y el cabezal de regresión; el backbone Qwen3-Omni debe descargarse por separado. La licencia de los parámetros liberados es Apache-2.0, mientras que el modelo base y los datos conservan sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=8, alpha=16, dropout=0,05, target_modules q_proj y v_proj) sobre el lector de texto de Qwen3-Omni-30B-A3B-Instruct, más proyector de expansión de tokens y cabezal de regresión |
| Parametros totales | No disponible (el repo de 0,2 GB contiene proyector, LoRA y cabezal; el backbone de 30B se descarga aparte) |
| Parametros activos | No disponible para el adaptador; el backbone Qwen3-Omni-30B-A3B es MoE con 3B activos según su denominación |
| Longitud de contexto | No disponible (la entrada es una secuencia de 3, 9 o 15 tokens según K) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el ejemplo de uso carga el backbone en bfloat16) |
| Idiomas soportados | Inglés (`en` en los tags de la model card) |
| Licencia | Apache-2.0 para los parámetros TEAL; el modelo base y CMU-MOSEI mantienen sus propios términos |
| Formato de pesos | safetensors (`teal.safetensors` por checkpoint) |

## Arquitectura y entrenamiento

TEAL toma tres vectores de características fijas por enunciado —texto de 300 dimensiones, acústico de 74 y visual de 35— y los pasa por un `TokenExpansionProjector` que los escribe en K slots por modalidad, generando 3 × K tokens de entrada al lector. El lector es el módulo de texto de Qwen3-Omni-30B-A3B-Instruct adaptado con LoRA en las proyecciones de query y value (r=8, alpha=16, dropout=0,05), y sobre su última capa oculta se aplica un `EmotionHead` de regresión que produce un logit escalado con `3 * tanh(logits / 3)` para acotar la salida en [−3, +3].

El entrenamiento se realiza sobre CMU-MOSEI con las características precomputadas del repositorio TEAL, no con medios crudos. Cada modalidad requiere un `StandardScaler` de scikit-learn ajustado en el split de entrenamiento y aplicado de forma idéntica en inferencia. Se publican nueve checkpoints correspondientes a la comparativa de adaptadores emparejados del artículo: K = 1, 3 y 5 slots por modalidad, con tres semillas independientes (42, 43, 44) por configuración. Los autores indican que también disponen de código y ajustes para experimentos de clasificación de emoción en IEMOCAP, pero no liberan esos checkpoints porque el acuerdo de datos de IEMOCAP no aborda explícitamente la compartición de pesos entrenados.

## Capacidades

- Regresión de sentimiento a nivel de enunciado en una escala continua de −3 a +3 a partir de características textuales, acústicas y visuales precomputadas.
- Fusión multimodal mediante proyección a tokens: el lector consume 3, 9 o 15 tokens según la configuración K elegida.
- Lectura con backbone Qwen3-Omni-30B-A3B-Instruct adaptado con LoRA, cargable con `peft` y `transformers`.
- Inferencia por lotes sobre tensores `float32` en CPU como entrada (las características), con el backbone en GPU en bfloat16.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso: el cabezal devuelve una única puntuación escalar.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.
- No incluye modo thinking, visión ni audio de extremo a extremo: consume vectores de características, no medios crudos.

## Casos de uso

- Análisis de sentimiento en investigación afectiva: reproducir la comparativa del artículo AAAI 2027 sobre CMU-MOSEI cargando los checkpoints K = 1, 3 y 5 con las semillas 42, 43 y 44 y comparando MAE de test.
- Evaluación de métodos de fusión multimodal: usar TEAL como línea base tokenizada frente a arquitecturas que consumen audio y vídeo crudos, gracias a que la entrada está fijada a 3 × K tokens.
- Estudios de eficiencia de adaptadores: comparar el coste y la precisión de K = 1 (3 tokens, MAE 0,6300) frente a K = 5 (15 tokens, MAE 0,6391) para analizar el compromiso entre número de tokens y error.
- Reproducción de experimentos académicos: el código de entrenamiento y los ajustes están publicados en el repositorio GitHub, y los pesos permiten validar los resultados sin reentrenar.
- Integración en pipelines de análisis de opinión sobre transcripciones con características acústicas y visuales ya extraídas, donde no se quiere volver a procesar el medio original.
- Docencia y prototipado de lectura de características afectivas: el ejemplo de la model card muestra cómo cargar el LoRA, el proyector y el cabezal en unas pocas decenas de líneas de Python.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los MAE de test en CMU-MOSEI para las nueve configuraciones (media ± desviación estándar poblacional sobre tres semillas; menor es mejor):

| Slots por modalidad (K) | Tokens totales | Test MAE | Semillas |
| ---: | ---: | :--- | :--- |
| 1 | 3 | 0,6300 ± 0,0011 | 42, 43, 44 |
| 3 | 9 | 0,6406 ± 0,0056 | 42, 43, 44 |
| 5 | 15 | 0,6391 ± 0,0044 | 42, 43, 44 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo carga el backbone Qwen3-Omni-30B-A3B-Instruct en bfloat16 con `device_map="auto"`, lo que implica del orden de decenas de GB de VRAM para el backbone completo, más el proyector, el LoRA y el cabezal (el repo de adaptadores ocupa 0,2 GB).
- GPU recomendadas: no disponibles en la información proporcionada. El backbone de 30B en bfloat16 requiere GPUs de centro de datos (A100, H100) o configuraciones multigpu; no se documenta soporte para GPU de consumo.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna cuantización del backbone.
- Opciones de despliegue: carga mediante `transformers` (`Qwen3OmniMoeThinkerForConditionalGeneration`), `peft` (`LoraConfig`, `get_peft_model`) y `safetensors`, con `attn_implementation="sdpa"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La entrada al lector es muy corta (3 a 15 tokens), pero el coste dominante es el backbone de 30B.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de análisis de sentimiento multimodal. Como referencia estructural, el único punto de comparación documentado es el propio backbone:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEAL (K=1, seed 42) | No disponible (adaptador sobre Qwen3-Omni-30B-A3B) | No disponible (3 tokens de entrada) | Regresión de sentimiento CMU-MOSEI, MAE 0,6300 | Apache-2.0 (adaptadores) | Hugging Face, 9 checkpoints |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales, 3B activos (según denominación) | No disponible en la información | Modelo multimodal instructivo general | Términos propios del modelo base | Hugging Face |

No se dispone de datos para comparar con otros sistemas de análisis de sentimiento multimodal.

## Limitaciones y advertencias

- El modelo solo acepta las características precomputadas de CMU-MOSEI (texto 300, acústico 74, visual 35); no funciona con audio, vídeo o texto crudos.
- Es obligatorio ajustar un `StandardScaler` por modalidad en el split de entrenamiento y aplicar exactamente los mismos escaladores en inferencia; omitirlo invalida las puntuaciones.
- La salida es una puntuación escalar de sentimiento; no genera texto ni admite instrucciones, tool calling ni razonamiento multi-paso.
- Idioma: únicamente inglés según los tags; no hay evidencia de generalización a otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre CMU-MOSEI hereda los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido habitual al ser un regresor, pero la puntuación puede ser poco fiable fuera de la distribución de CMU-MOSEI.
- Licencia: los adaptadores TEAL son Apache-2.0, pero el backbone Qwen3-Omni y el corpus CMU-MOSEI conservan sus propios términos, que deben respetarse en uso comercial.
- Los checkpoints de IEMOCAP no se han liberado por restricciones del acuerdo de datos; no se pueden reproducir esos experimentos con pesos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artículo está fechado en AAAI 2027: se trata de un trabajo muy reciente y sin validación independiente conocida.
- El código de ejemplo asume una correspondencia exacta entre las claves de los parámetros LoRA y las del adaptador (`assert parameters.keys() == adapter.keys()`), por lo que cambios en la versión de `transformers` o `peft` pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/Danmel02/TEAL
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio de código: https://github.com/YidanHAI/TEAL
- Documentación de datos (CMU-MOSEI): https://github.com/YidanHAI/TEAL/blob/main/docs/data.md#cmu-mosei
- Documentación de experimentos (IEMOCAP): https://github.com/YidanHAI/TEAL/blob/main/docs/experiments.md#iemocap-bandwidth-and-reader-adaptation
- Acuerdo de datos de IEMOCAP: https://sail.usc.edu/iemocap/Data_Release_Form_IEMOCAP.pdf
- Checkpoints K=1: https://huggingface.co/Danmel02/TEAL/tree/main/cmu-mosei/k1/seed-42
- Checkpoints K=3: https://huggingface.co/Danmel02/TEAL/tree/main/cmu-mosei/k3/seed-42
- Checkpoints K=5: https://huggingface.co/Danmel02/TEAL/tree/main/cmu-mosei/k5/seed-42

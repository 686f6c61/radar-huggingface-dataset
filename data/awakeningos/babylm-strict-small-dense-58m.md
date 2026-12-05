# AwakeningOS/BabyLM-Strict-Small-Dense-58M

## Resumen

BabyLM Strict-Small Dense 58M es un modelo de lenguaje base en inglés desarrollado por AwakeningOS y entrenado desde cero sobre el corpus BabyLM 2026 Strict-Small, limitado a 10 millones de palabras. El objetivo del proyecto BabyLM es estudiar cómo se puede aprender lenguaje con una exposición a datos comparable a la de un niño, y este checkpoint concreto (run 526) completó diez pasadas sobre el corpus, lo que equivale a 100 millones de exposiciones de palabra.

Arquitectónicamente es un transformer decoder denso de 12 bloques, anchura 512, 8 cabezas de atención, SwiGLU con anchura intermedia 1.536, RoPE y pre-RMSNorm, con 57.684.480 parámetros y un vocabulario de 32.768 tokens Unigram con pesos de entrada y salida atados. Su rasgo distintivo es que combina predicción causal y masked next-token prediction (MNTP) durante el entrenamiento, alternando actualizaciones de objetivo único con actualizaciones mixtas.

Es relevante ahora porque ofrece un punto de referencia reproducible y de coste mínimo (0,51 GPU-horas de preentrenamiento final en una única RTX 3090) para investigar eficiencia de datos y arquitecturas de modelos pequeños, y porque se publica bajo CC0 1.0, lo que elimina cualquier fricción legal para uso comercial o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (12 bloques, anchura 512, 8 cabezas, SwiGLU 1.536, RoPE, pre-RMSNorm) |
| Parametros totales | 57.684.480 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entrenado con longitudes de 128, 256 y 512 tokens; contexto máximo no especificado en la model card |
| Tipos de cuantizacion | no disponible (solo se documentan pesos FP32 y entrenamiento en BF16 con maestros FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | CC0 1.0 Universal |
| Formato de pesos | safetensors (carga con la implementación Llama de Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de 12 bloques con anchura 512, 8 cabezas de atención, MLP SwiGLU de anchura intermedia 1.536, rotary position embeddings y pre-RMSNorm. Emplea un vocabulario de 32.768 tokens Unigram con pesos de entrada y salida atados. Se entrenó con longitudes de secuencia de 128, 256 y 512 tokens y un tamaño de lote de 16.384 posiciones de token por actualización completa, con semilla 20260907.

El corpus de entrenamiento es el BabyLM 2026 Strict-Small (10 millones de palabras), sobre el que se dieron diez pasadas. Durante el empaquetado, el modelo podía usar contexto de líneas de la misma fuente, pero los objetivos de siguiente token permanecían dentro de su línea original. Tras 60 millones de exposiciones de palabra, el ciclo alternó cuatro actualizaciones de objetivo único con cuatro actualizaciones que combinaban ejemplos causales y enmascarados. El optimizador fue híbrido: AdaMuon para las matrices de los bloques y AdamW para embeddings y pesos de normalización, con tasas de aprendizaje que alcanzaron 0,0045 y 0,0015 respectivamente a 1,6 millones de exposiciones, se mantuvieron hasta 35 millones y decayaron con coseno hasta cero a los 100 millones. El entrenamiento se ejecutó en una única NVIDIA GeForce RTX 3090 con límite de potencia de 260 W, precisión mixta BF16 y maestros FP32, con un coste de preentrenamiento final de 30 min 49 s (0,5135 GPU-horas) y un cómputo estimado de 65,16 PFLOPs.

## Capacidades

- Generación de texto en inglés mediante continuación causal (ejemplo oficial con `AutoModelForCausalLM` y atención eager).
- Puntuación mediante masked next-token prediction (MNTP), enmascarando la posición de entrada del token objetivo y permitiendo atención bidireccional.
- Modelo base sin ajuste de instrucciones: no se documenta seguimiento de instrucciones ni formato de chat.
- Razonamiento lingüístico limitado evaluado en suites de conocimiento gramatical y semántico (BLiMP, BLiMP Supplement, EWoK, Entity Tracking, COMPS, GlobalPIQA).
- Capacidad de ajuste fino por tarea: se documenta fine-tuning independiente en las siete tareas de (Super)GLUE.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no disponible; solo inglés.

## Casos de uso

- Investigación en eficiencia de datos: reproducir el régimen de 100 millones de exposiciones de palabra para estudiar qué capacidades lingüísticas emergen con presupuestos de datos tipo "infantil", usando el checkpoint como línea base.
- Experimentos de objetivos de entrenamiento híbridos: comparar predicción causal pura frente a la mezcla causal + MNTP que usa este modelo, midiendo el efecto en BLiMP y en tareas de (Super)GLUE.
- Ajuste fino académico en tareas GLUE: el modelo se ha fine-tuneado con tasa 4e-5 en las siete tareas, por lo que sirve como punto de partida de bajo coste para estudios de transferencia en modelos de ~58M.
- Evaluación de técnicas de cuantización y despliegue: al ser un modelo diminuto (0,2 GB de repo en FP32), es útil para validar pipelines de exportación, verificación de logits y comparación de kernels sin consumir recursos de GPU significativos.
- Prototipado educativo: docencia sobre arquitecturas transformer, RoPE, pre-RMSNorm y SwiGLU con un modelo que se entrena en menos de una GPU-hora en una RTX 3090.
- Pruebas de infraestructura de inferencia: banco de pruebas para TGI, vLLM o llama.cpp en entornos con recursos muy limitados, verificando corrección de exportación (la model card reporta diferencias máximas de logit inferiores a 0,000014).
- Generación de continuaciones controladas en inglés para experimentos de lingüística computacional, dado el soporte nativo de decodificación greedy verificada token a token.

## Benchmarks y rendimiento

Resultados publicados en la model card para BabyLM 2026 English Strict-Small (checkpoint de 100M exposiciones de palabra, FP32, MNTP):

| Componente NLP | Puntuacion local |
|---|---:|
| BLiMP | 71,82 |
| BLiMP Supplement | 65,10 |
| EWoK | 52,15 |
| Entity Tracking | 23,99 |
| COMPS | 53,94 |
| GlobalPIQA (media de los dos splits en inglés) | 40,09 |
| (Super)GLUE (media de siete tareas) | 68,63 |
| Media NLP (peso igual sobre las siete filas) | 53,6746 |

La media de las seis suites zero-shot fue 51,1817. El leaderboard público de BabyLM 2026 English Strict-Small reporta un NLP Average de 53,68 a partir de las predicciones a nivel de ítem enviadas (evaluación posterior al reto). Reading y Age of Acquisition no se midieron. No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,23 GB solo para pesos (57,68M × 4 bytes), más activaciones y caché KV; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En BF16/FP16: alrededor de 0,12 GB de pesos; en cuantización de 8 bits o 4 bits sería aún menor, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna; el propio autor entrenó en una RTX 3090 con límite de 260 W. También viable en CPU para pruebas.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: Transformers con la implementación Llama (`attn_implementation="eager"`), y por compatibilidad de arquitectura potencialmente TGI, vLLM o llama.cpp tras conversión, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles; el coste de entrenamiento reportado (0,5135 GPU-horas para el preentrenamiento final) sugiere inferencia en milisegundos por secuencia corta, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BabyLM Strict-Small Dense 58M | 57,68M | entrenado a 128/256/512 | CC0 1.0 | Base, solo inglés, objetivo causal + MNTP |
| Modelos de la serie BabyLM de otros participantes | no disponible | no disponible | variable | No se dispone de datos concretos en la información proporcionada |
| GPT-2 small (referencia de tamaño similar) | 124M | 1.024 | MIT | Referencia habitual, pero con más parámetros y corpus mayor |
| Pythia-70M (referencia de tamaño similar) | 70M | 2.048 | Apache 2.0 | Entrenado con The Pile, no con corpus tipo BabyLM |

La comparación cuantitativa con alternativas BabyLM no está disponible en la información proporcionada; las filas GPT-2 small y Pythia-70M se incluyen solo como referencias de categoría por tamaño, no como comparación de rendimiento medida.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene diálogos de forma fiable; requiere fine-tuning para tareas conversacionales.
- Entrenado exclusivamente en inglés y sobre un corpus de 10 millones de palabras, muy inferior al de modelos de producción; el conocimiento del mundo y la cobertura léxica son limitados.
- Riesgo elevado de alucinación y de continuaciones incoherentes fuera de dominios similares al corpus de entrenamiento.
- Contexto efectivo corto: aunque el transformer soporta posiciones arbitrarias con RoPE, el entrenamiento se hizo a 128, 256 y 512 tokens, por lo que el rendimiento más allá de 512 tokens no está validado.
- Puntuaciones débiles en Entity Tracking (23,99) y GlobalPIQA (40,09), lo que indica limitaciones en seguimiento de entidades y razonamiento de sentido común.
- Licencia CC0 1.0 para el modelo, pero los textos fuente de BabyLM y el software de terceros tienen sus propias condiciones; el uso comercial del modelo está permitido sin atribución.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; al entrenarse con corpus tipo BabyLM, puede reflejar sesgos de esas fuentes.
- Sin datos publicados de cuantización oficial ni de rendimiento en producción (latencia, throughput); cualquier despliegue real requiere validación propia.
- El identificador incluye "Strict-Small", lo que implica que no debe compararse con modelos de escala general; su valor es experimental y académico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AwakeningOS/BabyLM-Strict-Small-Dense-58M
- Corpus de entrenamiento: https://huggingface.co/datasets/BabyLM-community/BabyLM-2026-Strict-Small
- Leaderboard oficial BabyLM 2026: https://huggingface.co/spaces/BabyLM-community/BabyLM-Leaderboard-2026
- Repositorio de la herramienta de desbloqueo de Tensor Cores: https://github.com/Zagitta/gpu-unlock
- Resultados completos de evaluación: `evaluation.json` (referenciado en la model card)
- Resultados de verificación y hashes de pesos: `verification.json` (referenciado en la model card)
- Licencia: `LICENSE` (referenciado en la model card)

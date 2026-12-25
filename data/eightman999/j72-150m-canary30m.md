# eightman999/j72-150m-canary30m

## Resumen

J72-150M Canary 30M es un checkpoint de investigación de un modelo de lenguaje japonés de 150 millones de parámetros desarrollado por el usuario eightman999, publicado el 25 de diciembre de 2026 en Hugging Face. Se trata de un modelo de pretraining puro (sin ajuste por instrucciones ni RLHF) entrenado sobre 30 millones de caracteres de texto en japonés, con el objetivo de validar una corrección arquitectónica concreta: el escalado de los embeddings posicionales sinusoidales mediante `sqrt_d_model` (27,7128) para evitar el colapso por dominancia de la codificación posicional observado en versiones iniciales del modelo.

El checkpoint forma parte de la familia J72-150M, una línea de experimentos de pretraining en japonés con vocabulario propio de 72.000 tokens (`j-llm/j72-tokenizer` v1). Su relevancia es fundamentalmente metodológica: documenta de forma reproducible cómo un cambio en el escalado de los embeddings posicionales transforma una métrica de diagnóstico clave (shuffle delta) de +0,01–0,02 a +1,611, lo que el autor califica como "STRONG PASS". No es un modelo pensado para producción, sino un artefacto de investigación con métricas de entrenamiento verificables (NLL, checksums SHA-256) y licencia Apache 2.0.

La arquitectura es un transformer denso de 12 capas con 150.001.152 parámetros, embeddings posicionales sinusoidales, contexto de entrenamiento de 3.060 tokens y un vocabulario de 72.000 tokens. El modelo solo soporta japonés y su calidad generativa está limitada por la escala reducida del entrenamiento (11,8 millones de tokens vistos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 12 capas, embeddings posicionales sinusoidales con escala `sqrt_d_model` (27,7128) |
| Parametros totales | 150.001.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.060 tokens (secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`), precisión bf16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa convencional con 12 capas, 150.001.152 parámetros y embeddings posicionales sinusoidales. La innovación técnica concreta respecto a iteraciones previas de la misma familia J72-150M es la introducción de `embedding_scale = sqrt_d_model` (27,7128) sobre los embeddings posicionales. El autor reporta que las versiones anteriores sufrían un "colapso por dominancia de los embeddings posicionales" detectado mediante la métrica shuffle delta, que se situaba entre +0,01 y +0,02, y que con esta corrección el valor ascendió a +1,611. El vocabulario de 72.000 tokens corresponde al tokenizador `j-llm/j72-tokenizer` v1, con hash SHA-256 `73f58a92…8f03f`.

El entrenamiento se realizó con precisión bf16, secuencia de 3.060 tokens, batch size 2, learning rate 1e-4 con decaimiento coseno, y consumió 30.000.000 de caracteres fuente que equivalen a 11.845.922 tokens en 4.228 pasos. No se aplicó ajuste por instrucciones, RLHF ni DPO: es exclusivamente un modelo de pretraining. El conjunto de datos de entrenamiento y evaluación (`dataset_1500m/train.jsonl`, `eval.jsonl`) no se distribuye por motivos de derechos de autor; solo se incluye `dataset.sha256`. Como métrica de validación, se reporta una NLL en full-eval de 8.907 (comparada con 9.784 de la línea base unigram, una diferencia de −0,88), una NLL de subconjunto de 8.562 y cero valores numéricos no finitos (nonfinite = 0).

## Capacidades

- Generación de texto en japonés en modalidad de continuación de secuencia (completion), no de chat ni de instrucciones.
- Pretraining de base: no dispone de ajuste por instrucciones, por lo que no se debe esperar comportamiento de asistente.
- Capacidad de modelado de la probabilidad del idioma: NLL de 8.907 en el conjunto de evaluación, con una mejora de 0,88 puntos sobre un modelo unigram.
- Ventana de contexto de 3.060 tokens, suficiente para procesar documentos breves o fragmentos de texto en japonés.
- No se reportan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado al japonés, según el campo `language: ja` de la model card.
- No se reporta conocimiento de código, matemáticas avanzadas ni capacidades multimodales.

## Casos de uso

- Investigación sobre embeddings posicionales: el checkpoint sirve como referencia reproducible para estudiar el efecto del escalado `sqrt_d_model` en transformers pequeños entrenados desde cero, gracias a las métricas de diagnóstico publicadas (shuffle delta, NLL) y a los checksums SHA-256.
- Validación de pipelines de entrenamiento en japonés: al incluir `dataset.sha256` y los hiperparámetros completos, permite reproducir el flujo de tokenización con el vocabulario de 72.000 tokens y verificar que los pasos de preprocesamiento son deterministas.
- Evaluación comparativa de tokenizadores: el uso del tokenizador `j-llm/j72-tokenizer` v1 permite medir la relación caracteres-tokens (30M caracteres → 11,85M tokens, ~2,53 caracteres por token) frente a otros tokenizadores japoneses en tareas de modelado de lenguaje.
- Experimentos de scaling law de baja escala: con 150M parámetros y 30M caracteres, es un punto de datos útil para ajustar curvas de escalado en corpus japonés de tamaño reducido.
- Generación de texto japonés con fines de investigación lingüística: completar fragmentos con el modelo permite analizar la distribución de probabilidad aprendida y comparar su comportamiento con la línea base unigram.
- Docencia y reproducción de resultados: la disponibilidad de la licencia Apache 2.0 y del checkpoint en bf16 facilita su uso en aulas o laboratorios para demostrar cómo la inicialización de embeddings posicionales afecta al entrenamiento.
- Banco de pruebas para infraestructura de inferencia: al ser un modelo de 150M parámetros centrado en japonés, es adecuado para probar despliegues de baja VRAM y medir throughput en `llama.cpp` o vLLM tras convertir el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JLPT, JGLUE, etc.) en la información disponible. El autor solo reporta métricas internas de entrenamiento y evaluación:

| Métrica | Valor | Notas |
|---|---|---|
| Parámetros totales | 150.001.152 | 12 capas |
| Tokens de entrenamiento | 11.845.922 | 30.000.000 caracteres fuente |
| Pasos de entrenamiento | 4.228 | bf16, seq 3.060, batch 2 |
| Full-eval NLL | 8,907 | línea base unigram: 9,784; delta −0,88 |
| Subset NLL | 8,562 | no disponible la definición del subconjunto |
| Shuffle delta | +1,611 | objetivo del experimento; versiones previas +0,01 a +0,02 |
| Nonfinite | 0 | estabilidad numérica confirmada |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 300 MB para los pesos (150M × 2 bytes) más ~300 MB para pesos en fp32; con 4 bits (si se cuantiza manualmente) bajaría a ~75-80 MB para los pesos. No se publican versiones GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM. Un modelo de 150M parámetros cabe cómodamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPUs de consumo como GTX 1060, RTX 3050 o incluso en inferencia por CPU con 4-8 GB de RAM.
- Opciones de despliegue: al ser un checkpoint en `checkpoint.pt` (PyTorch), requiere cargarlo con el código de la familia J72; para usar `llama.cpp`, Ollama o vLLM sería necesario convertir el formato de pesos, algo no documentado en la información disponible.
- Latencia y throughput estimados: no disponibles, pues no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos del modelo para establecer comparativas con alternativas de la misma categoría. A continuación se indican modelos pequeños de pretraining en japonés con los que podría compararse conceptualmente, señalando los campos no disponibles:

| Modelo | Parámetros | Contexto | Licencia | Datos de benchmarks |
|---|---|---|---|---|
| J72-150M Canary 30M | 150M | 3.060 | Apache 2.0 | solo NLL interno (8,907) |
| Modelos de 100-200M en japonés (p. ej. líneas experimentales de pretraining japonés de autores independientes) | ~100-200M | variable | variable | no disponible |
| Modelo unigram de referencia (línea base interna) | no aplica | no aplica | no disponible | NLL 9,784 |

La comparativa rigurosa queda bloqueada por la ausencia de resultados en benchmarks públicos y por el carácter experimental del checkpoint. Para comparaciones serias habría que ejecutar una evaluación común (JGLUE, Japanese WikiText, JLPT) sobre el mismo conjunto.

## Limitaciones y advertencias

- Modelo de pretraining puro: no ha sido ajustado con instrucciones, RLHF ni DPO, por lo que su salida no seguirá instrucciones ni mantendrá conversaciones; se comporta como un modelo de continuación de texto.
- Escala muy pequeña (150M parámetros) y presupuesto de entrenamiento reducido (11,85M tokens): la calidad generativa y el conocimiento de mundo serán muy limitados, con alto riesgo de alucinación y de generación incoherente.
- Ventana de contexto corta (3.060 tokens): no apto para documentos largos ni para conversaciones multi-turno extensas.
- Un solo idioma (japonés): no se garantiza comportamiento correcto en castellano ni en inglés; la generación en otros idiomas no está soportada.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con un corpus no publicado y de tamaño reducido es probable que reproduzca sesgos del corpus fuente; sin acceso al dataset no es posible auditar su composición.
- Riesgo de alucinación elevado en preguntas factuales, derivado de la escala y del bajo número de tokens vistos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el checkpoint se ofrece "tal cual", sin garantías, y el dataset no se redistribuye, lo que impide reproducir por completo el entrenamiento.
- Advertencia de nombre: el sufijo "canary" indica uso de vigilancia/experimental; el autor no declara intención de uso en producción ni resultados validados más allá de las métricas internas.
- El formato de pesos (`checkpoint.pt`) puede no ser directamente compatible con cargadores estándar de vLLM, llama.cpp u Ollama sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j72-150m-canary30m
- Informe técnico del autor: https://eightman999.com/jtok-v5-report-20261226/models.html
- Tokenizador asociado (`j-llm/j72-tokenizer` v1): no disponible como enlace directo en la información proporcionada; aparece referenciado en la model card por su identificador y sha256 `73f58a92…8f03f`.

# hsilvosa/hsc-wuxia-mt5-small

## Resumen

El modelo `hsilvosa/hsc-wuxia-mt5-small` es un modelo de traducción automática secuencia-a-secuencia especializado en la traducción de chino a inglés de literatura wuxia y xianxia. Se obtiene mediante ajuste fino completo del modelo base `google/mt5-small` (300 millones de parámetros) y fue desarrollado por el autor hsilvosa como parte de su Trabajo de Fin de Grado en Ingeniería de Datos en la Universidade da Coruña, titulado "Enfoques de traducción automática con modelos de lenguaje en obras wuxia".

El modelo resuelve un problema de nicho: la traducción de novelas web chinas de género wuxia/xianxia, un dominio con vocabulario especializado (términos de artes marciales, cultivación, jerarquías sectarias) que los modelos generalistas traducen con baja fidelidad. Su relevancia radica en que demuestra que un ajuste fino específico sobre un modelo multilingüe pequeño puede mejorar drásticamente las métricas en un dominio literario concreto, pasando de un SacreBLEU de 0,00 en el modelo base a 16,98 en el modelo ajustado.

La arquitectura es un transformer encoder-decoder mT5 con 300 millones de parámetros, ventana de contexto de 128 tokens durante el entrenamiento y licencia Apache 2.0. El repositorio ocupa 1,2 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante de T5 multilingüe) |
| Parametros totales | 300.176.768 (aproximadamente 300 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el pipeline es traducción chino a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/mt5-small`, un transformer encoder-decoder de 300 millones de parámetros con tokenización multilingüe SentencePiece. El ajuste fino fue completo (full architectural fine-tuning), no mediante adaptadores ni LoRA. Los hiperparámetros de entrenamiento documentados son: optimizador AdamW, tasa de aprendizaje 2e-5, weight decay 0,01, máximo de 10 épocas con parada temprana basada en la pérdida de validación, tamaño de lote de 16 por dispositivo, longitud máxima de secuencia de 128 tokens y semilla 42.

El conjunto de datos de entrenamiento es un corpus paralelo chino-inglés de wuxia/xianxia desarrollado para la tesis, que no se distribuye públicamente por restricciones de derechos de autor literarios. No se especifica el número de tokens ni la composición exacta del dataset. No hay evidencia de entrenamiento con RLHF o DPO: se trata de un ajuste fino supervisado de traducción. La innovación técnica principal es el propio dominio de especialización: el modelo aprende a traducir terminología literaria específica del género wuxia, algo que el modelo base no resuelve (SacreBLEU de 0,00).

## Capacidades

- Traducción de chino a inglés de texto literario del dominio wuxia/xianxia.
- Generación de texto secuencia-a-secuencia mediante el pipeline `translation`.
- Traducción de frases cortas o párrafos de hasta 128 tokens de entrada.
- Manejo de vocabulario especializado del género (artes marciales, cultivación, sectas, jerarquías).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking mode).
- Capacidades multilingües: no disponibles; el modelo está orientado a la dirección chino-inglés.

## Casos de uso

- Traducción de novelas web wuxia/xianxia: el modelo está entrenado específicamente para este dominio, por lo que puede traducir capítulos completos divididos en segmentos de hasta 128 tokens, manteniendo la terminología del género mejor que un modelo generalista.
- Localización de contenido literario de nicho: editoriales o plataformas de novelas web pueden usar el modelo como primera pasada de traducción antes de la revisión humana, reduciendo el coste de traducción manual de términos especializados.
- Generación de subtítulos o resúmenes en inglés a partir de textos chinos de wuxia: el modelo puede traducir fragmentos cortos de descripciones de escenas o diálogos para su uso en fichas de producto o catálogos.
- Investigación académica en traducción automática de dominio: el modelo sirve como referencia reproducible para estudiar el efecto del ajuste fino de dominio en modelos mT5 pequeños, dado que la tesis documenta los hiperparámetros y las métricas.
- Prototipado de sistemas de traducción literaria: desarrolladores que quieran construir un pipeline de traducción de novelas chinas pueden integrar este modelo vía `transformers` y combinarlo con segmentación de texto y postprocesado.
- Evaluación comparativa de modelos de traducción: el modelo puede usarse como baseline especializado frente a modelos generalistas (NLLB, mT5 sin ajustar) en tareas de traducción chino-inglés de literatura de género.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre el conjunto de test paralelo de wuxia de la tesis, comparando el modelo base `mt5-small` con el modelo ajustado:

| Metrica | Modelo base (`mt5-small`) | Modelo ajustado (`hsc-wuxia-mt5-small`) | Delta |
|---|---|---|---|
| SacreBLEU | 0.00 | 16.98 | +16.98 |
| chrF | 1.25 | 39.41 | +38.16 |
| ROUGE-L | 0.00 | 46.33 | +46.33 |
| METEOR | 0.00 | 43.93 | +43.93 |
| COMET | 0.00 | 68.92 | +68.92 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es de traducción y no de razonamiento o generación de código.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precisión completa (fp32) para 300 millones de parámetros; alrededor de 600 MB en fp16/bf16; menos de 400 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: `transformers` (PyTorch), y potencialmente `llama.cpp` o `Ollama` si se convierte a GGUF, aunque no está documentado por el autor; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 300 millones de parámetros en GPU de consumo se espera una latencia de decenas de milisegundos por segmento de 128 tokens, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en wuxia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hsilvosa/hsc-wuxia-mt5-small` | 300 M | 128 tokens | SacreBLEU 16,98 en test de tesis | Apache 2.0 | Hugging Face |
| `google/mt5-small` (base) | 300 M | 512 tokens (estándar mT5) | SacreBLEU 0,00 en test de tesis | Apache 2.0 | Hugging Face |
| NLLB-200 (variantes pequeñas) | 600 M o más | 512 tokens | no disponible | CC-BY-NC 4.0 (restricción comercial) | Hugging Face |
| Helsinki-NLP opus-mt-zh-en | aproximadamente 75 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de traducción chino-inglés de tamaño pequeño o medio. El modelo ajustado supera claramente a su base en el dominio wuxia, pero no hay datos comparativos directos con NLLB u opus-mt en el mismo conjunto de test.

## Limitaciones y advertencias

- El conjunto de entrenamiento es privado y no se distribuye por derechos de autor, lo que impide reproducir el entrenamiento y auditar la composición de los datos.
- La ventana de contexto es de 128 tokens, insuficiente para traducir párrafos largos o capítulos completos sin segmentación previa.
- El modelo está especializado exclusivamente en chino-inglés y en el dominio wuxia/xianxia; su rendimiento fuera de ese dominio no está evaluado y probablemente sea pobre.
- Riesgo de alucinación en términos inventados o traducciones inconsistentes de nombres propios y terminología sectaria, dado el tamaño reducido del modelo.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con un corpus literario privado, puede heredar sesgos de las obras originales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el corpus de entrenamiento privado podría tener implicaciones legales no detalladas por el autor.
- El modelo tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay documentación sobre cuantización, despliegue en producción ni latencia, por lo que su uso en sistemas de alta concurrencia requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-mt5-small
- Modelo base: https://huggingface.co/google/mt5-small
- Repositorio del proyecto en GitHub: https://github.com/hsilvosa/hsc-mtl-wuxia

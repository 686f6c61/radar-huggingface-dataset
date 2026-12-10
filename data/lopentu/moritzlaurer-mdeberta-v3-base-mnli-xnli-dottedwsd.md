# lopentu/MoritzLaurer-mDeBERTa-v3-base-mnli-xnli-DottedWSD

## Resumen

MoritzLaurer-mDeBERTa-v3-base-mnli-xnli-DottedWSD es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) del checkpoint multilingüe MoritzLaurer/mDeBERTa-v3-base-mnli-xnli, publicado por el usuario lopentu en Hugging Face. El modelo resultante se integra en la herramienta CwnSenseTagger, cuyo propósito es la desambiguación de sentidos (word sense disambiguation) sobre texto en mandarín de Taiwán, asignando identificadores de sentido de Chinese Wordnet (CWN) a las palabras y tipos de polisemia regular (dot types) a los nombres propios.

El modelo se apoya en la arquitectura DeBERTa-v2 (según la etiqueta del repositorio), con 278.810.882 parámetros totales y un peso en disco de aproximadamente 1,7 GB en formato safetensors. Su relevancia es acotada pero específica: cubre una tarea lingüística de nicho (anotación de sentidos en chino tradicional de Taiwán) con un accuracy declarado de 0,9491 en el conjunto de evaluación, y se distribuye bajo licencia MIT, lo que facilita su reutilización en investigación y en pipelines de procesamiento de lenguaje natural.

No es un modelo generativo ni un LLM conversacional: es un clasificador encoder-only pensado para ser consumido a través de la librería CwnSenseTagger o de transformers, no para generar texto. Por tanto, su evaluación debe hacerse en términos de precisión de clasificación de sentidos, no de benchmarks generativos como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer, clasificación de texto) |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según el checkpoint base; el tagger permite ejecución en bfloat16 o float32) |
| Idiomas soportados | no disponibles (el modelo base es multilingüe; el uso previsto es mandarín de Taiwán) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de MoritzLaurer/mDeBERTa-v3-base-mnli-xnli, un encoder DeBERTa-v3-base entrenado originalmente para inferencia de lenguaje natural (NLI) multilingüe. La arquitectura subyacente es un transformer bidireccional estilo DeBERTa-v2, con 278,8 millones de parámetros, adaptado aquí como clasificador para la tarea de desambiguación de sentidos. El checkpoint se ha generado con la librería transformers (versión 4.46.2) y PyTorch 2.5.0.

El entrenamiento se realizó durante 3 épocas con un learning rate de 5e-05, batch size total de 512 (batch de 32 con 16 pasos de acumulación de gradiente), optimizador adamw_8bit con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 % y semilla 42. La model card no detalla la composición del dataset de entrenamiento (aparece como "None dataset"), ni el número de tokens, ni si hubo RLHF/DPO (no procede en un clasificador). La evolución del entrenamiento muestra una pérdida de validación que baja de 0,1496 a 0,1333 y un accuracy que sube de 0,9379 a 0,9491 entre la primera y la tercera época.

## Capacidades

- Clasificación de texto para desambiguación de sentidos (word sense disambiguation) sobre texto en mandarín de Taiwán.
- Asignación de identificadores de sentido de Chinese Wordnet (CWN) a palabras segmentadas y etiquetadas morfológicamente.
- Asignación de tipos de polisemia regular (dot types, prefijo `RP:`) a nombres propios.
- Integración con la herramienta CwnSenseTagger, que incluye segmentación y etiquetado POS mediante CKIP para texto sin procesar.
- Ejecución en GPU con bfloat16 por defecto (si la GPU lo soporta) o en float32 para reproducir la evaluación del artículo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni visión; es un clasificador encoder-only.
- Capacidades multilingües heredadas del modelo base, aunque el uso previsto y evaluado es el chino de Taiwán.

## Casos de uso

- Anotación lingüística de corpus en chino de Taiwán: el modelo asigna sentidos CWN a cada palabra de un corpus segmentado, lo que permite construir recursos léxicos anotados de forma semiautomática y reducir el coste de anotación manual.
- Investigación en semántica léxica: sirve para estudiar la polisemia regular en nombres propios (dot types) y comparar hipótesis teóricas con datos a escala, tal como se documenta en Chen, Lian & Hsieh (2026).
- Preprocesamiento para sistemas de PLN en mandarín: la salida de sentidos puede alimentar tareas posteriores como resolución de anáfora, traducción automática o extracción de información, donde la ambigüedad léxica degrada el rendimiento.
- Enriquecimiento de diccionarios y bases de datos léxicas: permite etiquetar automáticamente entradas nuevas de Chinese Wordnet y verificar la coherencia de sentidos existentes.
- Docencia y evaluación de herramientas de PLN: al ser un modelo pequeño (278 M de parámetros) y con licencia MIT, es adecuado para prácticas y demostraciones en cursos de procesamiento de lenguaje natural en chino.
- Pipelines de etiquetado por lotes en servidores con GPU modesta: al ejecutarse en bfloat16 y con un tamaño de 1,7 GB, puede desplegarse en una sola GPU de consumo para procesar grandes volúmenes de texto segmentado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Loss (evaluación, época 3) | 0,1333 |
| Accuracy (evaluación, época 3) | 0,9491 |
| Loss (validación, época 1) | 0,1496 |
| Accuracy (validación, época 1) | 0,9379 |
| Loss (validación, época 2) | 0,1295 |
| Accuracy (validación, época 2) | 0,9477 |

El model-index del autor no declara resultados adicionales (lista `results` vacía). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,1 GB solo para pesos (278,8 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en bfloat16, alrededor de 0,56 GB para pesos. En la práctica, menos de 2 GB de VRAM en cualquier configuración.
- GPU recomendadas: cualquier GPU con soporte CUDA y bfloat16 (por ejemplo, A100, H100, RTX 3090, RTX 4090) para aprovechar la precisión por defecto del tagger; también funciona en GPUs más modestas en fp32.
- Cabe holgadamente en GPU de consumo: GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: librería CwnSenseTagger (con o sin segmentación CKIP), transformers con `AutoModelForSequenceClassification`, y Text Embeddings Inference (el repositorio incluye el tag `text-embeddings-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 278 M de parámetros, el throughput por lote es alto en GPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lopentu/MoritzLaurer-mDeBERTa-v3-base-mnli-xnli-DottedWSD | 278,8 M | no disponible | Desambiguación de sentidos CWN (chino de Taiwán) | MIT | Hugging Face |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (modelo base) | ~278 M | no disponible | NLI multilingüe (zero-shot classification) | MIT | Hugging Face |
| Cualquier modelo de desambiguación de sentidos en chino de Taiwán | no disponible | no disponible | WSD | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables específicos para la misma tarea (desambiguación de sentidos CWN con dot types), por lo que la comparativa se limita al modelo base y a una categoría genérica.

## Limitaciones y advertencias

- La model card está generada automáticamente y deja sin documentar secciones clave: dataset de entrenamiento, composición, número de tokens y limitaciones de uso previstas ("More information needed").
- El accuracy declarado (0,9491) corresponde al conjunto de evaluación del autor; no hay garantía de que se generalice a otros dominios o registros del chino.
- El uso previsto es específico del mandarín de Taiwán y de Chinese Wordnet; su aplicación a otros idiomas o variedades del chino no está validada, aunque el modelo base sea multilingüe.
- La precisión por defecto en bfloat16 puede alterar predicciones entre sentidos casi empatados; para reproducir la evaluación del artículo debe usarse `precision="fp32"`.
- Riesgo de sesgos y alucinación: al ser un clasificador, no "alucina" texto, pero puede asignar sentidos incorrectos en palabras ambiguas, nombres propios poco frecuentes o texto con errores de segmentación.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las condiciones del modelo base (también MIT) y de los recursos CWN/CKIP utilizados.
- Solo 5 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigación con poca validación comunitaria.
- Dependencia de la herramienta CwnSenseTagger y de la segmentación CKIP para texto sin procesar; sin ellas, el modelo requiere entrada ya segmentada y etiquetada POS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/MoritzLaurer-mDeBERTa-v3-base-mnli-xnli-DottedWSD
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Repositorio CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentación de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Código para reproducir experimentos (dotted-wsd-public): https://github.com/lopentu/dotted-wsd-public
- Artículo: Chen, Lian & Hsieh (2026), https://doi.org/10.1017/nlp.2026.10033

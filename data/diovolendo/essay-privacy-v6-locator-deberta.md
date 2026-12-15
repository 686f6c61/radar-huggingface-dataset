# DIOVOLENDO/essay-privacy-v6-locator-deberta

## Resumen

El modelo `DIOVOLENDO/essay-privacy-v6-locator-deberta` es un clasificador de tokens (token classification) basado en DeBERTa-v2, afinado por el usuario DIOVOLENDO a partir del checkpoint `pvv5385/pii-detector`. Su tarea es localizar siete categorías de información personal identificable (PII) en ensayos académicos en inglés antes de someterlos a revisión por pares: `NAME_STUDENT`, `EMAIL`, `PHONE_NUM`, `ID_NUM`, `USERNAME`, `URL_PERSONAL` y `STREET_ADDRESS`.

El modelo forma parte de un pipeline de privacidad llamado Essay Privacy Check V6, donde actúa como "Model B (7-Label PII Locator)" y tiene un modelo acompañante "Model A (Reviewer)" basado en MiniLM. Con 183,8 millones de parámetros y un tamaño de repositorio de 0,7 GB, está pensado para un caso de uso acotado: detectar y señalar datos personales en textos estudiantiles en inglés antes de compartirlos con revisores.

Es relevante porque aborda un problema práctico de privacidad en flujos educativos (peer review de ensayos) con un modelo pequeño, desplegable en hardware modesto, y con métricas publicadas en varios conjuntos de evaluación, incluyendo conjuntos ciegos y de estrés adversarial. El modelo es de tipo encoder-only, no generativo, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer, token classification) |
| Parametros totales | 183.843.087 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; DeBERTa-v2 base suele soportar hasta 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `101cec31336d60c85228d9d1b387f37e9cb37a51d4c6b18d31e7ee78255182f0`) |
| Pipeline | token-classification |
| Modelo base | `pvv5385/pii-detector` |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en DeBERTa-v2, con 183,8 millones de parámetros, obtenido mediante afinado continuado (continued fine-tuning) desde el checkpoint Stage-2 de PIILO/structured del autor. Se entrenaron las 8 capas superiores del encoder (de 12) más el clasificador, dejando congeladas las embeddings y las 4 capas inferiores. El optimizador fue AdamW con `lr=5e-6`, `positive_weight=2.0`, 2 épocas y autocast en BF16.

El entrenamiento usó supervisión desacoplada de etiquetas (`--mask-r6-names`), combinando: `compact_boundary_r4/train` (960 documentos con pares público/privado de `NAME_STUDENT` e `ID_NUM`), `compact_r6/train` (300 documentos con los tokens de `NAME_STUDENT` enmascarados a `-100` para que solo las 6 categorías estructuradas contribuyan al gradiente), replay de entrenamiento de PIILO v2 (660 positivos + 1.980 ensayos limpios estratificados por longitud) y una muestra aislada de entrenamiento de CRAPII 0.6 (400 positivos + 800 ensayos limpios, sin solapamiento de texto, ID ni grupo de autor con los conjuntos de evaluación y ciegos). No se menciona RLHF ni DPO; es un entrenamiento supervisado clásico de clasificación de tokens.

## Capacidades

- Detección y localización de PII en inglés con 7 etiquetas: `NAME_STUDENT`, `EMAIL`, `PHONE_NUM`, `ID_NUM`, `USERNAME`, `URL_PERSONAL` y `STREET_ADDRESS`.
- Clasificación de tokens a nivel de entidad (NER) con agregación de subpalabras (`aggregation_strategy="simple"` en el pipeline de Hugging Face).
- Manejo de anomalías de pegado de texto: caracteres de ancho completo, ZWSP (zero-width space) y NBSP (non-breaking space), según el conjunto de evaluación `paste_48`.
- Diseñado para textos de ensayos académicos en inglés, no para conversación multi-turno ni generación de texto.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Revisión previa a peer review de ensayos estudiantiles: el modelo localiza nombres, correos, teléfonos, IDs, usuarios, URLs personales y direcciones en el texto antes de compartirlo con revisores, permitiendo anonimizar o señalar los fragmentos detectados. Es adecuado porque está entrenado específicamente sobre ensayos académicos en inglés y etiquetas PII relevantes para ese contexto.
- Pipeline de anonimización automatizada en plataformas educativas: integrar el clasificador como paso previo a la publicación de trabajos, marcando entidades para sustitución o redacción por parte de un sistema posterior.
- Filtrado de datos en conjuntos de evaluación educativa: detectar PII residual en corpus de ensayos antes de usarlos en investigación o benchmarking, reduciendo el riesgo de exponer datos personales.
- Auditoría de privacidad en flujos de calificación entre pares: el modelo puede ejecutarse sobre lotes de ensayos para generar informes de fugas de PII (la model card reporta métricas de "Readable Leaks" por conjunto).
- Detección de PII en textos con anomalías de formato: gracias a su evaluación en `paste_48`, es útil cuando los ensayos provienen de copiar y pegar desde procesadores de texto o navegadores con caracteres de ancho completo o invisibles.
- Preprocesado en pipelines de NLP educativo: usar las etiquetas detectadas para enmascarar entidades antes de alimentar otros modelos (por ejemplo, clasificadores de calidad de ensayos) sin exponer datos personales.
- Evaluación comparativa de detectores de PII: el modelo sirve como referencia con métricas publicadas en varios conjuntos (PIILO, CRAPII, conjuntos ciegos y adversariales) para comparar con otros detectores.

## Benchmarks y rendimiento

La model card publica resultados de evaluación del pipeline V6 final frente al modelo base preentrenado `pvv5385/pii-detector`. Las métricas son Exact Match y F1, más el número de fugas legibles ("Readable Leaks") en el pipeline final.

| Conjunto de evaluación | Base HF (Exact / F1) | V6 Final (Exact / F1 / Readable Leaks) |
|---|---|---|
| PIILO Fixed Test (1.021 ensayos) | 77,57% / 38,94% | 95,30% / 82,97% / 10 |
| Blind `crapii_blind_200` (200 ensayos reales) | 75,00% / 67,83% | 95,50% / 93,98% / 2 |
| Blind `boundary_7label_60` (60 pares de 7 etiquetas) | 36,67% / 45,24% | 91,67% / 92,54% / 0 |
| CRAPII Challenge (240 ensayos positivos reales) | 53,33% / 68,43% | 81,67% / 88,70% / 19 |
| External Multi-Source Stress (556 ensayos) | 24,64% / 63,33% | 72,30% / 88,24% / 66 |
| Boundary Adversarial (192 ensayos) | 28,12% / 40,13% | 86,46% / 80,33% / 7 |
| Paste Anomalies `paste_48` (fullwidth / ZWSP / NBSP) | 37,50% / 18,52% | 83,33% / 85,71% / 0 |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es un clasificador de tokens y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 183,8 millones de parámetros y el repositorio pesa 0,7 GB en safetensors. En FP32 se estiman aproximadamente 0,7 GB de pesos; en BF16/FP16 alrededor de 0,37 GB, más overhead de activaciones y tokenizador. Cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precisión reducida; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (incluso integradas con suficiente memoria compartida) y también en CPU.
- Opciones de despliegue: pipeline de Hugging Face (`transformers`) con `AutoModelForTokenClassification` y `AutoTokenizer`; también es compatible con servidores de inferencia estándar de `transformers` (TGI, aunque no está confirmado en la model card). No se mencionan versiones GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con otros detectores de PII en la información proporcionada. La única comparación publicada es frente a su modelo base `pvv5385/pii-detector`, cuyos resultados se recogen en la tabla de benchmarks anterior. No se han encontrado datos de modelos alternativos de la misma categoría (detección de PII en ensayos en inglés) en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no está validado para otros idiomas.
- Está diseñado para ensayos académicos en inglés, no para textos generales, conversaciones ni otros dominios.
- La model card incluye un descargo explícito: el modelo asiste a la revisión humana de privacidad previa a la entrega y no garantiza una anonimización completa.
- Riesgo de alucinación/falsos positivos y falsos negativos: al ser un clasificador de tokens, puede marcar fragmentos que no son PII o dejar pasar entidades no reconocidas; las métricas de Exact Match en conjuntos de estrés externo bajan hasta el 72,30%, lo que indica degradación fuera de distribución.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento con corpus académicos (PIILO v2, CRAPII 0.6) puede introducir sesgos propios de esos conjuntos.
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, pero los corpus de entrenamiento incluyen PIILO v2 (CC BY 4.0) y splits locales de CRAPII 0.6 (CC BY-NC 4.0). La componente no comercial de CRAPII 0.6 puede afectar al uso comercial del modelo derivado; conviene revisar los términos antes de un despliegue comercial.
- El modelo base `pvv5385/pii-detector` es Apache-2.0, con ficheros `LICENSE.apache-2.0` y `NOTICE.pvv.txt` en el repositorio.
- En producción, debe combinarse con revisión humana y no usarse como única barrera de anonimización.
- No se documenta la longitud máxima de contexto soportada; para ensayos largos puede requerir troceado previo.

## Enlaces

- Hugging Face: https://huggingface.co/DIOVOLENDO/essay-privacy-v6-locator-deberta
- Repositorio GitHub: https://github.com/DiovolendoQwQ/essay-privacy-check
- Modelo acompañante (Model A, Reviewer): https://huggingface.co/DIOVOLENDO/essay-privacy-v6-reviewer-minilm2
- Modelo base: https://huggingface.co/pvv5385/pii-detector

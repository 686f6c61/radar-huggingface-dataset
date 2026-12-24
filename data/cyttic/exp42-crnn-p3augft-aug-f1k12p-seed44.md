# cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44

## Resumen

`exp42-crnn-p3augft-aug-f1k12p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) con arquitectura CRNN y decodificación CTC, desarrollado por el usuario `cyttic` como parte de la serie experimental "Pinkas pilot (exp42)". Resuelve la transcripción de líneas de texto manuscrito hebreo del corpus Pinkas (Ramí/rabínicos), un dominio con escritura cursiva histórica difícil de abordar con OCR convencional. El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con semilla 44.

El run emplea 374 líneas reales del corpus Pinkas distribuidas en 12 páginas de adaptación, con aumento de datos activado en entrenamiento (rotación A1, pliegue 1) y páginas retenidas para validación. En el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) alcanza un CER de 0,1020 y un WER de 0,3423, lo que lo hace relevante como referencia interna del *pipeline* experimental de HTR de `cyttic`.

El modelo cuenta con aproximadamente 5,33 millones de parámetros en pesos completos y se distribuye en formato `safetensors` bajo licencia CC-BY-NC-SA-4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; datos de entrenamiento en hebreo manuscrito (corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Pipeline | No disponible |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |
| Creado / actualizado | 2026-12-05 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC orientada a transcripción de líneas de texto manuscrito, típica de los sistemas HTR. El checkpoint se obtiene por ajuste fino del modelo base `exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` sobre 374 líneas reales del corpus Pinkas procedentes de 12 páginas de adaptación, con semilla 44.

Durante el entrenamiento se aplica aumento de datos mediante el módulo `exp42_pinkas/pinkas_augment.py`, concretamente rotación A1 (pliegue 1). Las páginas retenidas del conjunto de validación son `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1`. El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se documenta en la model card el número de épocas, la composición detallada del conjunto de entrenamiento ni si se emplearon técnicas de refuerzo como RLHF o DPO (no aplicables en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en línea de documento (HTR) sobre el dominio Pinkas (hebreo cursivo histórico).
- Decodificación CTC greedy de secuencias de caracteres a partir de la salida de la red.
- Transcripción de líneas de documento con preprocesado de contraste estirado (según el protocolo evaluado).
- Manejo de imágenes con variaciones mediante aumento de datos de rotación (A1, pliegue 1) en entrenamiento.
- No incluye tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No incorpora modalidad de audio ni salida generativa en lenguaje natural: es un modelo de transcripción.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalización de manuscritos rabínicos del corpus Pinkas: el modelo transcribe líneas de documentos históricos del corpus de Rabaev, Kurar Barakat y El-Sana, adecuado por su especialización mediante ajuste fino sobre ese dominio concreto.
- Investigación en HTR hebreo: sirve como punto de comparación reproducible (semilla 44, augmentación A1, pliegue 1) en estudios sobre detección y reconocimiento de escritura manuscrita histórica.
- Generación de transcripciones linea a linea en centros de archivo: con el protocolo evaluado (contraste estirado y decodificación greedy) obtiene CER 0,1020 en el conjunto de desarrollo, lo que permite asistir a revisores humanos que corrigen la salida.
- Evaluación por lotes en *pipeline* de entrenamiento: el repositorio incluye `dev_predictions.tsv` y `results.json`, útiles para auditar el comportamiento del modelo frente a particiones retenidas.
- Base para experimentos de ajuste fino adicionales: al partir de un checkpoint preentrenado de la misma familia (`exp42-crnn-p3pre-...`), puede adaptarse a nuevos lotes de páginas de 12 líneas o formatos de folio.
- Investigación académica no comercial: la licencia CC-BY-NC-SA-4.0 permite uso académico de distribución y derivados, encajando en proyectos de humanidades digitales.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Protocolo |
|---|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0,1020 | Contraste estirado, decodificacion greedy |
| Dev (3 paginas, 108 lineas) | WER | 0,3423 | Contraste estirado, decodificacion greedy |

No se han publicado en la informacion disponible resultados de benchmarks contra conjuntos externos (por ejemplo IAM, Bentham o genéricos de MMLU/HumanEval/GSM8K, no aplicables a este tipo de modelo).

## Requisitos de hardware

- Con 5,33 millones de parámetros, la huella de pesos en `safetensors` es de aproximadamente 21 MB en fp32, por lo que cabe ampliamente en GPU de consumo.
- VRAM estimada para inferencia: no disponible (no se documenta el tamaño de la imagen de entrada ni la arquitectura detallada).
- GPU recomendadas: no disponibles; por tamaño de pesos no se requieren A100 ni H100, y caben en tarjetas como RTX 4090 o incluso GPU integradas/CPU.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp ni Ollama; el formato `safetensors` no está soportado por llama.cpp de forma estándar para CRNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44 | 5,33 M | No disponible | CC-BY-NC-SA-4.0 | Hub (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k (modelo base citado) | No disponible | No disponible | No disponible | Citado en la model card |
| Otros modelos HTR genéricos (IAM, Bentham) | No disponible | No disponible | No disponible | No disponible |

No se han encontrado modelos comparables de HTR hebreo con los datos proporcionados. La única comparación posible es frente al checkpoint base del que deriva; no se han publicado métricas de ese modelo base en la información disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido, distribución de derivados con la misma licencia; restringido a contextos académicos o no comerciales.
- Dominio muy restringido: entrenado exclusivamente sobre el corpus Pinkas (hebreo manuscrito histórico), por lo que no debe esperarse un comportamiento fiable fuera de ese dominio ni en otros idiomas.
- Riesgo de alucinación en transcripción: como todo modelo CTC con WER 0,3423 en dev, puede producir sustituciones, omisiones y sustituciones de caracteres en líneas de baja calidad visual.
- Dependencia del preprocesado: las métricas (CER 0,1020, WER 0,3423) se obtienen con contraste estirado y decodificación greedy; otros preprocesados o decodificación con lenguaje pueden alterar significativamente los resultados.
- Validación limitada: solo se ha reportado evaluación sobre 3 páginas (108 líneas) de desarrollo, lo que limita la fiabilidad estadística de las métricas.
- Metadatos incompletos: no se documentan pipeline, idiomas soportados, cuantizaciones ni tamaño real del repositorio (0.0 GB), lo que dificulta su integración en *pipelines* estándar.
- Sin soporte de tool calling, agentes ni generación libre; no debe emplearse como modelo conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44 (URL corregida: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44)
- Modelo base citado: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` (sin URL en la información disponible)
- Corpus de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0 (sin URL directa en la información disponible)
- Ficheros incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (no se proporcionan URLs individuales)
- Código de aumento de datos referenciado: `exp42_pinkas/pinkas_augment.py` (sin URL en la información disponible)

# forJoi/Joi-Retrieve-0.5B

## Resumen

Joi-Retrieve-0.5B es un modelo de extracción de spans (span extraction) desarrollado por forJoi, construido sobre el modelo base Qwen/Qwen3-0.6B. Su particularidad es que no genera texto token a token: realiza una única pasada forward y devuelve offsets de caracteres exactos `[char_start, char_end)` sobre el texto de entrada, junto con una probabilidad calibrada de presencia (`found_prob`) y una puntuación de confianza. Cuando la respuesta no aparece en el documento, el modelo se abstiene y devuelve `status: "not_found"`.

El modelo está diseñado para escenarios de recuperación verbatim en documentos largos, con soporte bilingüe chino-inglés y capacidad de resolver anulaciones o enmiendas entre páginas (por ejemplo, cláusulas de un contrato sustituidas por adendas posteriores). Incorpora un mecanismo de pointer network sobre la arquitectura Qwen3, lo que elimina el riesgo de parafraseo o fabricación de valores típico de los modelos generativos.

Con 530 millones de parámetros (0,53B), el modelo se distribuye en BF16 (1,0 GB) para GPU y Apple Silicon, y en un paquete ONNX INT8 (511 MB) que funciona solo con `onnxruntime`, `tokenizers` y `numpy`. Su licencia Apache 2.0 y su huella reducida lo hacen relevante para despliegues en CPU y para pipelines de extracción de información donde la fidelidad al texto fuente es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con cabeza de pointer network para extracción de spans |
| Parametros totales | 530.834.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Documentos de 20.000+ caracteres en GPU; ventana de 2 etapas con detección de enmiendas en CPU |
| Tipos de cuantizacion | BF16 (GPU/Apple Silicon), INT8 ONNX (CPU) |
| Idiomas soportados | Chino (zh) e inglés (en), con extracción cruzada entre ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y sustituye la generación autoregresiva por una cabeza de pointer network que predice directamente los límites del span de respuesta sobre el texto de entrada. La salida son coordenadas de caracteres, no tokens generados, lo que garantiza que el texto devuelto sea siempre un fragmento literal del documento original. El modelo está etiquetado con `custom_code` en transformers, lo que implica que requiere cargar código propio del repositorio.

La model card menciona resolución de anulaciones entre páginas mediante ventanas de dos etapas en CPU y procesamiento continuo de documentos largos en GPU. También se destaca la calibración de la probabilidad de presencia (ECE = 0,0106) y el uso de prefix caching para acelerar consultas múltiples sobre un mismo documento. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción verbatim de spans con offsets de caracteres exactos `[char_start, char_end)`, sin generación de texto.
- Abstención calibrada: devuelve `status: "not_found"` cuando la respuesta no está en el documento.
- Procesamiento de documentos largos (20.000+ caracteres) con resolución de anulaciones y enmiendas entre páginas.
- Extracción bilingüe chino-inglés y cruzada entre ambos idiomas.
- Prefix caching para múltiples consultas sobre un mismo documento (20 consultas en 56,5 ms en A100, 2,83 ms por consulta).
- Puntuación de confianza calibrada para umbralización directa.
- Despliegue en CPU sin PyTorch mediante el paquete ONNX INT8.

## Casos de uso

- Extracción de campos en contratos largos: el modelo localiza cláusulas y valores concretos devolviendo el fragmento literal, lo que permite resolver enmiendas entre páginas sin perder contexto.
- Recuperación verbatim en RAG: en lugar de generar respuestas, devuelve el span exacto del documento que responde a la consulta, reduciendo el riesgo de alucinación en sistemas de preguntas y respuestas sobre documentación.
- Procesamiento de documentación financiera bilingüe: extracción de importes, fechas y condiciones en documentos en chino e inglés con confianza calibrada para filtrar resultados dudosos.
- Atención al cliente sobre bases documentales: recuperación de fragmentos exactos de políticas o manuales para mostrarlos al usuario sin parafraseo.
- Extracción de información en pipelines de CPU: el paquete ONNX INT8 (511 MB) permite desplegar el modelo en servidores sin GPU usando solo `onnxruntime`, `tokenizers` y `numpy`.
- Filtrado y verificación de respuestas: dado un documento y una consulta, el modelo sirve para comprobar si la respuesta está presente y con qué confianza, como paso de validación previo a un LLM generativo.
- Análisis de expedientes legales o administrativos: localización de campos concretos en documentos extensos con abstención cuando el dato no aparece.

## Benchmarks y rendimiento

La model card proporciona métricas operativas y de calibración, pero no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| ECE (calibración de probabilidad de presencia) | 0,0106 |
| Precisión de abstención con conf ≥ 0,95 | 99,18% |
| Cobertura de consultas de evaluación con conf ≥ 0,95 | 81,2% |
| Codificación de documento de 20.000 caracteres (A100) | 337 ms |
| 20 consultas en paralelo con prefix cache (A100) | 56,5 ms (2,83 ms/consulta) |
| Paridad de probabilidad ONNX INT8 vs BF16 | ±0,0002 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0 GB en BF16 para GPU o Apple Silicon.
- Paquete ONNX INT8 de 511 MB para CPU, sin necesidad de PyTorch.
- GPU recomendadas: A100 para las cifras de rendimiento publicadas (337 ms de codificación y 2,83 ms por consulta con prefix cache).
- Cabe en GPU de consumo: sí, el tamaño BF16 de 1,0 GB es compatible con GPUs consumer con suficiente VRAM libre.
- Despliegue: transformers con `custom_code` para BF16; `onnxruntime` + `tokenizers` + `numpy` para el paquete ONNX INT8 en CPU (funciona con 2 o más núcleos).
- Latencia y throughput: 337 ms para codificar un documento de 20.000 caracteres en A100; 2,83 ms por consulta con prefix caching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Joi-Retrieve-0.5B | 0,53B | 20.000+ caracteres | Pointer network, offsets verbatim | Apache 2.0 | Bilingüe zh/en, abstención calibrada, ONNX CPU |
| GLiNER 2.5 | 74M–340M | ≤ 4K | Boundary pointers (mDeBERTa) | No disponible | Rápido en CPU, ecosistema maduro; débil en chino coloquial |
| Verbatim-RAG Extractor | ~149M | 8K | Extracción verbatim (ModernBERT) | No disponible | Diseño verbatim; soporte de chino débil |
| SiameseUIE / RexUIE | No disponible | 512–1.024 tokens | Pointer UIE clásico chino | No disponible | Extracción china probada; ventanas cortas |
| NuExtract 2.0 | 2B–8B | No disponible | Generativo multimodal | No disponible | Lee imágenes de documentos; más lento y pesado |
| Provence / OpenProvence | 30M–310M | No disponible | Pruning de contexto RAG | No disponible | Filtro de frases, no devuelve offsets exactos |

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay soporte declarado para otros idiomas.
- El modelo requiere `custom_code` en transformers, lo que añade complejidad de carga y despliegue frente a modelos estándar.
- La ventana de contexto no se expresa en tokens en la información disponible; el procesamiento de documentos largos depende de estrategias de ventana y prefix caching.
- La abstención calibrada cubre el 81,2% de las consultas de evaluación con conf ≥ 0,95; el resto requiere umbrales más bajos o revisión manual.
- No se han publicado benchmarks estándar de rendimiento, lo que dificulta la comparación objetiva con alternativas.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-0.6B para uso comercial.
- El modelo no genera texto: no sirve para tareas de resumen, normalización de fechas ni cálculo de campos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/forJoi/Joi-Retrieve-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

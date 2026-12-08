# alemariasiu/gate5-qwen2.5-3b-v1-GGUF

## Resumen

Gate5 Qwen2.5-3B V1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario alemariasiu en el marco del proyecto Gate5 Travel Agent para la asignatura Large Language Models Systems de la Universidad Babeș-Bolyai. El modelo está diseñado específicamente para un asistente conversacional de planificación de viajes, con dos tareas principales: extracción estructurada de peticiones de viaje (destino, duración, fechas, intereses, ritmo y presupuesto) y respuesta a preguntas con contexto recuperado (retrieval-grounded QA).

Técnicamente se trata de un ajuste mediante QLoRA sobre el modelo base Qwen2.5-3B-Instruct, con adaptadores LoRA fusionados y exportados a formato GGUF con cuantización Q4_K_M. El resultado es un archivo de aproximadamente 1,93 GB, lo que lo hace desplegable en hardware de consumo. El entrenamiento se realizó en una única GPU NVIDIA Tesla T4 en Kaggle, con un conjunto de datos muy reducido de 56 ejemplos supervisados.

La relevancia del modelo es acotada y muy específica: demuestra que un ajuste fino con pocos ejemplos y recursos limitados puede mejorar drásticamente la fiabilidad de la salida estructurada (100% de validez de esquema y exact match en el benchmark de desarrollo) frente al modelo base. No obstante, se trata de un artefacto académico con un benchmark de desarrollo no independiente, orientado exclusivamente al inglés y a un dominio muy concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con QLoRA |
| Parámetros totales | 3.085.938.688 (3,09 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó secuencia máxima de 1024 tokens; el modelo base Qwen2.5-3B soporta 32 768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantización | Q4_K_M (única versión publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (etiquetada como "other" en el repositorio) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 1,9 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Método de ajuste | QLoRA con Unsloth |
| Parámetros entrenables | 29 933 568 (0,96% del total) |
| Rango LoRA / alpha | 16 / 16 |
| Módulos con LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09 mil millones de parámetros. Sobre él se aplicó un ajuste QLoRA: el modelo base se cargó en precisión de 4 bits y se entrenaron adaptadores LoRA de rango 16 y alpha 16 sobre los siete módulos de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Los adaptadores se fusionaron posteriormente con el modelo base y se exportaron a GGUF con cuantización Q4_K_M.

El entrenamiento se realizó con el framework Unsloth en una NVIDIA Tesla T4 (Kaggle), en precisión FP16, con batch size 1, acumulación de gradiente de 4 pasos (batch efectivo 4), learning rate 2e-4, optimizador AdamW de 8 bits, scheduler lineal, weight decay 0,01, 3 pasos de warmup y 3 épocas (42 pasos totales, 70,30 segundos de ejecución). Se aplicó enmascaramiento de pérdida solo sobre las respuestas del asistente (assistant-only loss masking), verificado antes del entrenamiento. El conjunto de datos consta de 56 ejemplos supervisados: 32 de extracción de peticiones de viaje y 24 de QA con contexto recuperado. La pérdida media de entrenamiento fue de 0,2516.

## Capacidades

- Extracción de peticiones de viaje estructuradas en JSON: destino (ciudad), duración del viaje, fecha de inicio, intereses, ritmo de viaje y presupuesto.
- Generación de salida estructurada con alta fiabilidad de esquema (100% de validez en el benchmark de desarrollo).
- Respuesta a preguntas fundamentadas en pasajes de viaje recuperados (retrieval-grounded QA).
- Rechazo de peticiones no soportadas por el contexto recuperado (capacidad de abstención entrenada explícitamente).
- Manejo de peticiones incompletas o con preferencias de viaje parciales.
- Conversación multi-turno en el contexto de un asistente de planificación de viajes.
- Generación de texto general heredada del modelo base Qwen2.5-3B-Instruct.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Extracción estructurada de peticiones de viaje: el modelo convierte lenguaje natural ("Plan a two-day trip to Rome focused on museums, at a relaxed pace") en un JSON con campos normalizados (city, days, start_date, interests, pace, budget), lo que permite alimentar directamente un backend de reservas o planificación.
- Asistente conversacional de planificación de viajes: integrado en la aplicación Gate5, gestiona diálogos multi-turno para refinar preferencias del usuario y completar peticiones incompletas.
- QA fundamentado en documentación turística: responde preguntas usando únicamente pasajes recuperados (por ejemplo, de guías o catálogos), lo que reduce alucinaciones en dominios con fuentes verificables.
- Módulo de abstención en pipelines RAG: al estar entrenado para rechazar peticiones no soportadas por el contexto, puede actuar como filtro de seguridad en sistemas de recuperación aumentada.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 1,93 GB, se puede ejecutar en LM Studio sobre un Apple M3 Pro con latencias de 0,76-0,81 s (mediana/media) según el benchmark del autor.
- Prototipado académico y educativo: sirve como ejemplo reproducible de ajuste QLoRA con Unsloth sobre hardware gratuito (Tesla T4 en Kaggle) para tareas de salida estructurada.
- Normalización de formularios de viaje: extracción de campos desde texto libre para prellenar formularios de reserva con validación de esquema.

## Benchmarks y rendimiento

Evaluación preliminar sobre 15 casos de extracción de peticiones de viaje, ejecutada localmente en LM Studio sobre Apple M3 Pro, temperatura 0, sin correcciones de fecha ni normalización de campos a nivel de aplicación. Cada modelo recibió una petición de calentamiento previa.

| Métrica | Qwen2.5-3B | Llama-3.2-3B | Gate5 V1 |
|---|---:|---:|---:|
| Casos evaluados | 15 | 15 | 15 |
| Validez de esquema | 80% | 33% | 100% |
| Exact match | 60% | 13% | 100% |
| Precisión de campo | 74% | 26% | 100% |
| Precisión de ciudad | 80% | 33% | 100% |
| Precisión de duración | 73% | 27% | 100% |
| Precisión de fecha de inicio | 80% | 20% | 100% |
| Precisión de intereses | 60% | 20% | 100% |
| Precisión de ritmo | 73% | 27% | 100% |
| Precisión de presupuesto | 80% | 27% | 100% |
| Campos ausentes | 1 | 2 | 0 |
| Campos alucinados | 2 | 3 | 0 |
| F1 de intereses | 82% | 73% | 100% |
| Latencia media | 0,99 s | 1,02 s | 0,81 s |
| Latencia mediana | 0,93 s | 1,04 s | 0,76 s |

El autor advierte que estos resultados deben interpretarse como benchmark de desarrollo, no como evaluación independiente en held-out: se compararon 480 pares de prompts (32 de entrenamiento × 15 de evaluación) con `SequenceMatcher`, con una similitud textual máxima del 56,9% y ningún prompt idéntico, pero el conjunto de entrenamiento se diseñó en parte para corregir fallos previos del modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantización Q4_K_M (el archivo pesa 1,93 GB; hay que sumar overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor evaluó en Apple M3 Pro (memoria unificada) y entrenó en NVIDIA Tesla T4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en equipos Apple Silicon.
- Opciones de despliegue: LM Studio (documentado por el autor, con servidor API en el puerto 1234), llama.cpp, Ollama y otros runtimes compatibles con GGUF. No se documenta soporte verificado en vLLM ni TGI para este artefacto GGUF.
- Latencia y throughput estimados: latencia media de 0,81 s y mediana de 0,76 s por petición en Apple M3 Pro con LM Studio, según el benchmark del autor. No se dispone de datos de throughput (tokens/s) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento en extracción de viajes (benchmark del autor) |
|---|---|---|---|---|---|
| Gate5 Qwen2.5-3B V1 | 3,09 B | No disponible (entrenado a 1024) | GGUF Q4_K_M | qwen-research | 100% validez de esquema, 100% exact match |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 tokens (modelo base) | safetensors, GGUF | qwen-research | 80% validez de esquema, 60% exact match |
| Llama-3.2-3B-Instruct | 3,21 B | 128 000 tokens | safetensors, GGUF | Llama 3.2 Community License | 33% validez de esquema, 13% exact match |

La comparativa se limita al benchmark de desarrollo del propio autor sobre 15 casos de extracción de viajes; no hay datos de benchmarks estándar que permitan una comparación más amplia. Gate5 V1 está especializado en un dominio muy concreto y no es directamente sustituible por los modelos generalistas en tareas fuera de ese dominio.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (56 ejemplos), lo que limita la generalización fuera de los patrones cubiertos.
- Benchmark de desarrollo no independiente: el conjunto de evaluación comparte diseño con el de entrenamiento (similitud textual máxima del 56,9%), por lo que los resultados del 100% no deben extrapolarse a producción.
- Idioma: solo inglés; no se documenta soporte multilingüe, aunque el modelo base Qwen2.5 sí es multilingüe.
- Dominio restringido: extracción de viajes y QA fundamentado; el rendimiento en otras tareas no está evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinación en campos no presentes en la petición del usuario, aunque el entrenamiento incluyó ejemplos de abstención y en el benchmark no se registraron campos alucinados.
- Licencia qwen-research: restricciones para uso comercial; es necesario revisar los términos del modelo base Qwen2.5-3B-Instruct antes de cualquier despliegue productivo.
- Sin datos publicados sobre sesgos, seguridad o robustez frente a entradas adversarias.
- El modelo base se cargó en 4 bits durante el entrenamiento y se exportó a Q4_K_M; no se ofrecen otras cuantizaciones (Q5, Q8, FP16) en el repositorio.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento extendido; no debe asumirse su disponibilidad.
- Fecha de creación del repositorio (2026-12-08) y ausencia de descargas o likes: proyecto académico reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alemariasiu/gate5-qwen2.5-3b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Framework de ajuste (Unsloth): https://github.com/unslothai/unsloth
- Runtime de inferencia (LM Studio): https://lmstudio.ai/
- Universidad Babeș-Bolyai: https://www.ubbcluj.ro/

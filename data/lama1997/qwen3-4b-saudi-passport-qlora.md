# lama1997/qwen3-4b-saudi-passport-qlora

## Resumen

Qwen3-4B Saudi Passport Assistant es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3-4B, desarrollado por lama1997 (proyecto de cuatro estudiantes: Lama Alaskar, Dalal Al-mugit, Rahaf Al-ossaimi y Baneen Albahrani) para responder consultas sobre servicios de pasaporte saudí en árabe, tanto en árabe estándar moderno como en dialecto saudí. El modelo resuelve un problema acotado de atención al cliente: cada respuesta comienza con una etiqueta de intención (13 intenciones posibles) seguida de una respuesta breve que cita los pasajes recuperados con el formato `[Pxx]`, lo que lo hace adecuado para pipelines de generación aumentada por recuperación (RAG).

Arquitectónicamente es un transformer denso de 4.022 millones de parámetros (4B), heredado íntegramente de Qwen3-4B, sobre el que se aplica un adaptador LoRA de rango 16 en las 36 capas (33,0M de parámetros entrenables). El adaptador se fusiona con el modelo base en bf16 y se cuantiza a GGUF Q4_K_M (2,5 GB), que es la variante evaluada. El contexto de entrenamiento es de 2048 tokens y el despliegue de referencia usa 4096 tokens de ventana con llama.cpp.

Su relevancia es doble: por un lado, demuestra un flujo completo de ajuste fino eficiente (QLoRA con MLX sobre un Apple M4 Pro en unas 3 horas) para un dominio vertical y un idioma de bajos recursos como el árabe saudí; por otro, publica una evaluación honesta que revela que la mayor parte de la mejora en calidad de respuesta proviene de la recuperación, no del ajuste fino, cuyos efectos principales son la precisión de intención y el formato de salida. Es un proyecto docente, no un servicio oficial, y así lo declara el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en entrenamiento; 4096 tokens en el ejemplo de despliegue con llama.cpp |
| Tipos de cuantizacion | GGUF Q4_K_M (2,5 GB); adaptador LoRA en safetensors (MLX); base bf16 |
| Idiomas soportados | Árabe (árabe estándar moderno y dialecto saudí) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado y cuantizado), safetensors (adaptador LoRA en formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4B parámetros, y se ajusta con QLoRA: la base se congela en 4 bits (MLX affine, tamaño de grupo 64) y se entrena un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down de las 36 capas, lo que suma 33,0M de parámetros entrenables. El entrenamiento consistió en 1 época, 125 pasos de optimizador con AdamW, tasa de aprendizaje 2e-4 con 13 pasos de calentamiento y decaimiento coseno, batch efectivo de 16, longitud máxima de 2048 y pérdida calculada solo en el turno final del asistente (semilla 42). Se ejecutó en un Apple M4 Pro con MLX en unas 3 horas; la pérdida de validación pasó de 2,196 a 0,043. Posteriormente el adaptador se fusionó con la base bf16 y se cuantizó a GGUF Q4_K_M con llama.cpp.

Los datos de entrenamiento son aproximadamente 2.000 muestras de chat construidas a partir de unidades de intención escritas a mano, con hechos extraídos de 25 pasajes parafraseados de 9 fuentes oficiales: guías de usuario de Absher (V7 y V13), catálogo y FAQ de servicios de pasaporte de Absher, y comunicados de la Agencia de Prensa Saudí de la Dirección General de Pasaportes (2016-2026). Alrededor del 70% de las muestras incluyen pasajes recuperados; hay ejemplos de un solo turno y multi-turno. Los ejemplos fuera de alcance se muestrearon de NIYYAH, un conjunto de intenciones en árabe saudí cuya licencia no está declarada, por lo que se usó solo para investigación y no se redistribuye. La partición es 70/15/15 por paráfrasis, con un conjunto de test dorado de 70 conversaciones escrito por separado y verificado contra solapamiento con el entrenamiento. El repositorio incluye además un cuaderno de Colab con la misma receta en PyTorch y bitsandbytes (NF4), aunque el adaptador publicado es el de MLX.

## Capacidades

- Generación de texto en árabe (estándar moderno y dialecto saudí) sobre servicios de pasaporte saudí.
- Clasificación de intención integrada en la salida: cada respuesta abre con una etiqueta de intención entre 13 posibles.
- Respuestas fundamentadas en fuentes: cita los pasajes recibidos con el formato `[Pxx]`.
- Conversación multi-turno con seguimiento de contexto (evaluado con el 74,2% de seguimiento correcto en el test dorado).
- Manejo de consultas fuera de alcance mediante rechazo o redirección a Absher.
- Funcionamiento con y sin recuperación: sin pasajes recuperados mantiene un 73,1% de puntuación de respuesta, aunque con mayor riesgo de afirmar hechos no presentes en las fuentes.
- Modo de pensamiento desactivable: el autor recomienda `enable_thinking=False` para el uso previsto.
- No soporta visión, audio ni tool calling de forma nativa según la información disponible; su integración con recuperación se hace externamente en el sistema del repositorio.

## Casos de uso

- Atención al cliente de primer nivel sobre trámites de pasaporte: el modelo gestiona conversaciones multi-turno con una ventana de 4096 tokens en el despliegue de referencia, clasifica la intención del usuario y responde citando los pasajes oficiales que se le inyectan.
- Enrutado y triaje de consultas: la etiqueta de intención de 13 clases permite derivar automáticamente cada consulta al departamento o flujo correcto antes de generar la respuesta.
- Asistente RAG para portales públicos: integrado en el sistema del repositorio (retriever, guardrail de entrada y verificación de salida), sirve respuestas fundamentadas y verificables para ciudadanos que consultan requisitos y procedimientos.
- Investigación sobre diálogo en árabe saudí: sirve como base reproducible para estudiar detección de intención, respuestas fundamentadas y seguimiento multi-turno en un dialecto de bajos recursos.
- Prototipado de bajo coste en hardware de consumo: al ocupar 2,5 GB en Q4_K_M, permite desplegar un asistente vertical en un portátil o una GPU de gama media con llama.cpp.
- Evaluación de pipelines RAG: la comparativa publicada (con y sin recuperación, con y sin ajuste fino) permite medir el impacto real de cada componente en un dominio concreto.
- Filtrado de consultas fuera de alcance: el modelo está entrenado para rechazar solicitudes de residencia, visados, estado de cuenta o envío de solicitudes, lo que lo hace útil como capa de contención en un chatbot.

## Benchmarks y rendimiento

Evaluación sobre el test dorado: 70 conversaciones, 158 turnos de usuario, puntuación por turno con rúbrica 0/1/2.

| Sistema | Puntuación respuesta % | Precisión intención % | Alucinación % | Seguimiento % | Finalización objetivo % | Adversarial % |
|---|---|---|---|---|---|---|
| Qwen3-4B sin ajustar | 41,8 | 60,8 | 11,4 | 29,8 | 5,7 | 50 |
| Qwen3-4B sin ajustar + recuperación | 76,6 | 61,4 | 0,0 | 75,0 | 45,7 | 80 |
| Este modelo, sin recuperación | 73,1 | 75,9 | 2,5 | 71,8 | 44,3 | 80 |
| Este modelo + recuperación | 77,5 | 75,9 | 0,6 | 74,2 | 51,4 | 90 |
| Sistema completo | 77,5 | 77,2 | 0,6 | 74,2 | 52,9 | 85 |

El autor concluye que la recuperación aporta la mayor parte de la mejora en calidad de respuesta y que, una vez usada, el ajuste fino apenas mueve esa métrica; sus efectos principales están en precisión de intención, finalización de objetivo y formato de respuesta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo GGUF Q4_K_M; el adaptador LoRA en safetensors requiere cargar la base bf16 (unos 8 GB en bf16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; para la base bf16 con el adaptador se recomienda 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más para la variante cuantizada, y en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp (`llama-server -m qwen3-4b-passport-Q4_K_M.gguf -c 4096 --jinja`), MLX para el adaptador, y cualquier runtime compatible con GGUF (Ollama, entre otros). El autor menciona endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en unas 3 horas en un Apple M4 Pro con MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Saudi Passport (este) | 4B denso | 2048 (entrenamiento) / 4096 (despliegue) | Apache 2.0 | Ajuste QLoRA vertical en árabe saudí con etiquetas de intención | GGUF y adaptador MLX en Hugging Face |
| Qwen/Qwen3-4B (base) | 4B denso | Contexto nativo de Qwen3 (no disponible en esta ficha) | Apache 2.0 | Modelo generalista multilingüe | Hugging Face |
| Qwen3-4B sin ajustar + recuperación | 4B denso | Igual que la base | Apache 2.0 | RAG genérico sin ajuste de dominio | Hugging Face |

La comparación directa con la base sin ajustar está documentada en la tabla de evaluación: el ajuste fino eleva la precisión de intención del 60,8% al 75,9% y reduce la alucinación sin recuperación del 11,4% al 2,5%, pero la puntuación de respuesta con recuperación es prácticamente idéntica (76,6% frente a 77,5%). No se dispone de comparaciones con otros modelos ajustados al mismo dominio.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño y parcialmente sintético (unas 2.000 muestras): el modelo a veces repite una respuesta memorizada en lugar de leer los pasajes, por ejemplo al responder sobre un pasaporte perdido en casa con la respuesta para uno perdido en el extranjero.
- Tiende a rechazar solicitudes que deberían remitirse a Absher (por ejemplo, "renuévamelo").
- Los hechos están fijados a las fechas de las fuentes; las tarifas de reposición y los tiempos de tramitación no estaban en las fuentes consultadas, por lo que el modelo deriva al usuario a Absher.
- Cobertura limitada de dialectos; la puntuación automática solo aproxima la evaluación humana.
- No es un servicio oficial de Absher ni de Jawazat, no puede ver cuentas de usuario y las tarifas y normas pueden haber cambiado.
- Sin pasajes recuperados, puede afirmar hechos que no están en las fuentes; el uso previsto es dentro del sistema completo con retriever y verificación de salida.
- El conjunto NIYYAH usado para ejemplos fuera de alcance no tiene licencia declarada y no se redistribuye; su uso fue solo de investigación.
- Uso previsto limitado a docencia e investigación; fuera de alcance: residencia (Iqama), visados, estado de cuenta, verificación de identidad, envío de solicitudes y asesoramiento legal.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero las limitaciones de exactitud y el carácter no oficial del contenido desaconsejan su uso en producción sin verificación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lama1997/qwen3-4b-saudi-passport-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, datos e informe: el autor indica un marcador `<GITHUB_URL>` en la model card; no se proporciona la URL concreta en la información disponible.

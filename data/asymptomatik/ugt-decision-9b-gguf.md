# ASymptOmatik/ugt-decision-9B-GGUF

## Resumen

ugt-decision-9B-GGUF es un modelo de clasificación zero-shot especializado, desarrollado por ASymptOmatik como componente del proyecto UnityGameTranslator (UGT), una herramienta libre y de código abierto para traducir juegos de Unity mediante IA ejecutada en local. El modelo deriva mediante fine-tuning de vllm-sr/d3-flash (9B), a su vez basado en Qwen3.5, y se distribuye en formato GGUF cuantizado Q8_0.

Su función es muy acotada: responde preguntas cerradas (sí/no) que UGT Manager formula durante la fase Smart, en la que se analizan los archivos de un juego para localizar el texto visible por el jugador y traducirlo antes de jugar. No es un asistente general ni un traductor: el autor indica explícitamente que está hecho para UGT y para nada más, y que no puede mantener conversación ni traducir.

La relevancia del modelo radica en su enfoque de especialización extrema: en lugar de usar un LLM general para decidir qué cadenas de texto son relevantes para el jugador, un modelo afinado específicamente para esas preguntas cerradas reduce los falsos negativos (texto de jugador omitido) frente a alternativas de mayor tamaño como d3:27b, según las métricas publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de vllm-sr/d3-flash, basado en Qwen3.5); detalles internos no disponibles |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | no disponibles (los datos de entrenamiento mezclan muchos idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de vllm-sr/d3-flash, un modelo de 9B parámetros que a su vez deriva de Qwen3.5. La model card no detalla la arquitectura interna (número de capas, atención, etc.) ni el número de tokens de entrenamiento. El pipeline declarado en el Hub es `zero-shot-classification`, coherente con su uso como clasificador de preguntas cerradas.

El entrenamiento se realizó exclusivamente con texto inventado: el autor indica que no se usó texto de ningún juego ni traducciones de usuarios, y que los ejemplos mezclan muchos idiomas para no favorecer ningún par de lenguas. El fine-tuning y la cuantización se llevaron a cabo en una única RTX 4090 con Llemurazol, una aplicación del propio autor para gestionar, cuantizar y afinar modelos locales. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación zero-shot mediante preguntas cerradas (sí/no), como "¿este texto está escrito para que lo lea una persona?".
- Respuesta a través del endpoint `/v1/systemone`, orientado a modelos de decisión.
- Diseñado para integrarse con UGT Manager como "Decision model" en la fase Smart.
- No puede mantener conversaciones ni traducir texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: los datos de entrenamiento mezclan idiomas, pero no se especifica la lista de idiomas soportados.

## Casos de uso

- Filtrado de texto traducible en juegos de Unity: durante la fase Smart, UGT Manager extrae miles de cadenas de los archivos del juego y este modelo responde si cada una es texto visible para el jugador, permitiendo descartar cadenas internas (nombres de variables, rutas, identificadores) antes de traducir.
- Detección de texto de interfaz frente a metadatos: el modelo decide si una cadena corresponde a menús, diálogos o HUD del jugador, lo que reduce el volumen de texto enviado al modelo traductor y ahorra tiempo de proceso.
- Clasificación masiva por lotes en local: al ser un GGUF Q8_0 de 9B, puede ejecutarse en LM Studio, llama.cpp, Ollama o Bionic y procesar miles de preguntas cortas con el `--batch-size 8192` recomendado, sin depender de servicios en la nube.
- Integración en el pipeline de UGT con `ugt-smart-split`: este modelo actúa como la mitad de decisión del flujo dividido, mientras que `ugt-smart-split` responde las preguntas abiertas y realiza la traducción.
- Evaluación de calidad de extracción de texto: los desarrolladores de UGT pueden usar las respuestas del modelo para auditar qué porcentaje de cadenas se clasifican correctamente y detectar falsos negativos (texto de jugador omitido).
- Despliegue en máquinas de usuarios finales: al requerir solo una GPU de consumo (el autor lo afinó en una RTX 4090) y distribuirse en GGUF, encaja en el objetivo de UGT de traducir juegos sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con Ollama, sobre ordenación de texto extraído de juegos reales (los juegos se usaron solo para prueba, nunca para entrenamiento):

| Modelo | Ordenados correctamente | Texto de jugador omitido | Conservados sin necesidad |
|---|---|---|---|
| ugt-decision:9b | 109 | 1 | 17 |
| ugt-decision:4b | 108 | 1 | 18 |
| d3:27b | 109 | 8 | 10 |

El dato clave es la reducción de texto de jugador omitido (1 frente a 8 en d3:27b), a costa de conservar más cadenas innecesarias (17 frente a 10). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para la cuantización Q8_0 (9B parámetros a 8 bits más overhead de contexto).
- GPU recomendadas: el autor realizó el fine-tuning y la cuantización en una RTX 4090; para inferencia son adecuadas GPU de consumo con 12 GB o más de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090) y GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server -m ugt-decision-9B-Q8_0.gguf --batch-size 8192 --ubatch-size 8192`), LM Studio, Bionic, Ollama (versión específica `ASymptOmatik/ugt-decision:9b`). Requiere una aplicación que soporte modelos de decisión mediante `/v1/systemone`.
- Latencia y throughput: no disponibles.
- Configuración crítica: el tamaño de batch físico debe fijarse en 8192 (512 en muchas aplicaciones); en caso contrario, las preguntas más largas se rechazan.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Texto de jugador omitido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-decision:9b | 9B | Decisión (preguntas cerradas) para UGT | 1 | Apache 2.0 | GGUF en Hugging Face y Ollama |
| ugt-decision:4b | no disponible | Decisión para UGT | 1 | no disponible | Ollama (`ASymptOmatik/ugt-decision:4b`) |
| d3:27b | 27B | Modelo general base | 8 | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de clasificación zero-shot comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido por diseño: el autor advierte que el modelo está hecho para UnityGameTranslator y nada más; para cualquier otro uso recomienda otro modelo.
- No puede conversar ni traducir; solo responde preguntas cerradas.
- Requiere un servidor compatible con el endpoint `/v1/systemone`; no funciona en aplicaciones de chat estándar.
- Riesgo de alucinación en clasificación: como cualquier modelo de lenguaje, puede responder de forma incorrecta a preguntas ambiguas; las métricas del autor muestran 17 cadenas conservadas sin necesidad sobre 109 correctas.
- Sesgos: no se documentan sesgos específicos, pero los datos de entrenamiento son texto inventado, lo que puede no representar la distribución real del texto de juegos comerciales.
- Idiomas: no se publica la lista de idiomas soportados; aunque el entrenamiento mezcla idiomas, no hay garantía de cobertura para todos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una versión modificada de d3 (vLLM Semantic Router) y Qwen3.5, no un paquete oficial de esos proyectos.
- Configuración de batch obligatoria (8192) para evitar rechazos en preguntas largas.
- Madurez: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y forma parte de una función en beta (Smart) de UGT.

## Enlaces

- Hugging Face: https://huggingface.co/ASymptOmatik/ugt-decision-9B-GGUF
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Qwen (base original): https://huggingface.co/Qwen
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Búsqueda de modelos ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Búsqueda de modelos ugt-smart: https://huggingface.co/models?search=ugt-smart
- Búsqueda de modelos ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Búsqueda de modelos ugt-decision: https://huggingface.co/models?search=ugt-decision

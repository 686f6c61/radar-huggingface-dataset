# Kaggieboy/qwen3.5-4b-sob-sft

## Resumen

qwen3.5-4b-sob-sft es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario Kaggieboy en Hugging Face. El modelo está especializado en extracción de información estructurada en formato JSON: recibe un contexto y una pregunta, y devuelve una respuesta con la estructura de datos solicitada, evaluada mediante el Structured Output Benchmark (SOB). Se distribuye con licencia Apache 2.0 y pesos en safetensors, con un total de 4.659.865.088 parámetros.

El ajuste se realizó mediante LoRA (r=64, alpha=128) posteriormente fusionado en los pesos base, en dos pasadas de entrenamiento sobre una GPU H100: 561 pasos a una tasa de aprendizaje de 1e-4 y después 268 pasos a 5e-5, con acumulación de gradiente de 16. Los datos de entrenamiento combinan una parte del split de texto de SOB, parte de los registros de imagen y audio del mismo benchmark, y ejemplos sintéticos. El split de test de texto de SOB no se utilizó para entrenar.

Su relevancia es acotada pero concreta: es un modelo pequeño (4B) orientado a una tarea de producción muy específica, como es convertir texto libre en JSON validable, con resultados publicados en el propio benchmark de referencia. El autor advierte explícitamente de que parte de los registros de imagen y audio del benchmark estaban presentes en el conjunto de entrenamiento, por lo que esas puntuaciones están infladas y deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de evaluación (`max_model_len=65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada en los pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,66 mil millones de parámetros, y aplica un ajuste fino supervisado con LoRA de rango 64 y alpha 128, cuyos adaptadores se fusionan en los pesos finales. El entrenamiento se ejecutó en una sola H100 en dos fases: 561 pasos a learning rate 1e-4 y 268 pasos adicionales a 5e-5, con acumulación de gradiente de 16. No se menciona uso de RLHF ni DPO; es SFT puro sobre datos de extracción estructurada.

El conjunto de datos combina una parte del split de entrenamiento de texto de SOB, una parte de los registros de imagen y audio del mismo benchmark, y ejemplos sintéticos. El split de test de texto de SOB quedó excluido del entrenamiento. La evaluación se realizó con vLLM 0.24.0 y dos ajustes respecto al runner original de SOB: `max_model_len=65536` para acomodar prompts de audio largos y `language_model_only=True`. La decodificación es greedy y el modo de razonamiento (thinking) está desactivado por defecto; la plantilla de chat añade una instrucción breve de extracción al mensaje de sistema.

## Capacidades

- Extracción de información estructurada: genera JSON a partir de contexto y pregunta, con validación de esquema (JSON Pass del 0.992 en el benchmark completo).
- Relleno de rutas y cobertura de estructura: Path Recall de 0.985 y Structural Coverage de 0.984 en el benchmark completo.
- Seguridad de tipos: Type Safety de 0.992, es decir, los valores generados respetan los tipos declarados en el esquema.
- Fidelidad al contexto: Faithfulness de 0.891, midiendo si los valores extraídos provienen realmente del texto de entrada.
- Procesamiento de entradas multimodales: el benchmark incluye registros de imagen y audio, aunque el rendimiento en audio es claramente inferior (ver limitaciones).
- Modo de razonamiento desactivado por defecto, con decodificación greedy para salidas deterministas.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de extracción.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción de campos en pipelines de datos: dado un documento y un esquema JSON, el modelo devuelve el objeto poblado con Type Safety de 0.992, lo que permite validar la salida contra el esquema antes de insertarla en una base de datos.
- Procesamiento de formularios y documentos administrativos: con contexto de hasta 65.536 tokens, puede ingerir documentos largos y extraer los campos requeridos en una sola pasada, reduciendo la necesidad de trocear el texto.
- Enriquecimiento de registros en ETL: integrado como paso de transformación, convierte texto libre en JSON estructurado con alta tasa de JSON válido (0.992), lo que minimiza reintentos y errores en el pipeline.
- Extracción sobre capturas o documentos escaneados: el benchmark incluye registros de imagen, y en el conjunto retenido de imagen el modelo obtiene un Val. Acc. de 0.659, adecuado para tareas de extracción visual no críticas con revisión humana.
- Generación de datasets estructurados a partir de corpus: al ser un modelo de 4B con licencia Apache 2.0, puede desplegarse en infraestructura propia para etiquetar grandes volúmenes de texto a bajo coste por token.
- Normalización de salidas para APIs: sirve como capa de conversión entre texto de usuario y payloads JSON de una API interna, con decodificación greedy que garantiza reproducibilidad entre ejecuciones.
- Evaluación y prototipado de esquemas: permite probar rápidamente distintos esquemas JSON sobre un mismo corpus para decidir qué campos son extraíbles de forma fiable antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor en el Structured Output Benchmark (SOB), runner y `evaluate.py` en el commit `da785a8`, ponderados por complejidad como en el leaderboard.

| Métrica | Benchmark completo (5.000 texto / 209 imagen / 115 audio) | Solo registros retenidos de imagen y audio, todo el texto |
|---|---|---|
| Overall | 0.891 | 0.881 |
| Validation Accuracy | 0.842 | 0.825 |
| Faithfulness | 0.891 | 0.879 |
| JSON Pass | 0.992 | 0.989 |
| Path Recall | 0.985 | 0.980 |
| Structural Coverage | 0.984 | 0.979 |
| Type Safety | 0.992 | 0.989 |
| Perfect | 0.553 | 0.530 |

Desglose de Validation Accuracy por modalidad:

| Modalidad | Benchmark completo | Registros retenidos |
|---|---|---|
| Texto | 0.849 | 0.849 |
| Imagen | 0.863 | 0.659 |
| Audio | 0.533 | 0.230 |

Advertencias del autor sobre estos números: 131 de los 209 registros de imagen y 76 de los 115 de audio del benchmark estaban en el conjunto de entrenamiento, por lo que las puntuaciones completas de imagen y audio están infladas; la columna de registros retenidos usa solo los 78 de imagen y 39 de audio nunca vistos. Además, 340 de los 5.000 registros de test de texto comparten contexto y pregunta con un registro del split de entrenamiento de SOB; sin ellos, la Validation Accuracy de texto baja a 0.847.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,66 mil millones de parámetros, en FP16/BF16 se sitúa en torno a 9,3 GB de pesos, y en cuantizaciones de 8 o 4 bits bajaría sustancialmente, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: el autor entrenó en una H100; para inferencia con vLLM en precisión completa se recomienda una GPU con al menos 16-24 GB de VRAM (A100, H100, L40S, RTX 4090).
- GPU de consumo: previsiblemente cabe en RTX 4090 y en tarjetas de 16 GB en cuantización, aunque no hay datos publicados que lo confirmen.
- Despliegue: el autor documenta vLLM 0.24.0 con el comando `vllm serve Kaggieboy/qwen3.5-4b-sob-sft --language-model-only`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-4B (mismo tamaño y licencia, sin especialización en JSON) y comparte categoría con otros ajustes SFT de extracción estructurada sobre modelos de 4B, pero no hay datos que permitan una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| qwen3.5-4b-sob-sft | 4,66 B | 65.536 (config. de evaluación) | Extracción JSON (SOB) | Apache 2.0 |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Modelo base generalista | no disponible |
| Alternativas de extracción estructurada de 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones de imagen y audio del benchmark completo están infladas: 131 de 209 registros de imagen y 76 de 115 de audio estaban en el conjunto de entrenamiento. En registros retenidos, la Validation Accuracy cae a 0.659 en imagen y 0.230 en audio.
- Punto débil declarado por el autor: transcripciones largas de reuniones (audio), con un rendimiento muy bajo en el conjunto retenido.
- Contaminación parcial en texto: 340 de los 5.000 registros de test comparten contexto y pregunta con el split de entrenamiento de SOB; sin ellos la precisión de texto es 0.847.
- Tasa de acierto perfecto limitada: solo el 53-55 % de los registros producen una salida perfecta, lo que implica que en producción conviene validar y reintentar.
- Riesgo de alucinación: la Faithfulness de 0.891 indica que en torno a un 11 % de los casos los valores extraídos pueden no estar respaldados por el contexto.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento fuera del inglés sin evaluación propia.
- Modo de razonamiento desactivado por defecto y decodificación greedy: no se ha evaluado el comportamiento con sampling ni con thinking activado.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado en cuanto a sus propios términos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kaggieboy/qwen3.5-4b-sob-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob

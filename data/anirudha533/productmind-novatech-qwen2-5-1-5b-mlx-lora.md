# anirudha533/ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA

## Resumen

ProductMind NovaTech es un adaptador LoRA en formato MLX-LM entrenado sobre el modelo base `mlx-community/Qwen2.5-1.5B-Instruct-4bit`, publicado por el usuario `anirudha533`. No es un modelo independiente ni un adaptador PEFT: requiere obligatoriamente los pesos cuantizados a 4 bits del modelo base y hardware Apple Silicon para funcionar. Su propósito es un caso de demostración de atención al cliente en inglés, orientado a responder consultas sobre un escenario ficticio llamado NovaTech.

El adaptador se entrenó con 1.526 respuestas de asistente preparadas a partir de 1.200 conversaciones, combinando ejemplos manuales y escenarios sintéticos informados por el *Customer Support Ticket Dataset* de Kaggle. La versión "Expanded v3" continuó el entrenamiento desde "Clean v2" durante 144 actualizaciones adicionales (batch size 2), incorporando 240 respuestas de 40 diálogos sintéticos nuevos en inglés y 48 ejemplos de replay.

Su relevancia es limitada y experimental: se trata de un artefacto de demostración con 0 descargas en el momento de redactar esta ficha, sin licencia declarada y con un modelo base de solo 1,5B parámetros cuantizado a 4 bits. Resulta útil como ejemplo reproducible de fine-tuning LoRA con MLX y como componente de una aplicación mayor (ProductMind AI) que añade recuperación de información, memoria conversacional y herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) en formato MLX; adaptador de rango 8 aplicado en 4 capas |
| Parametros totales | 1.500 millones en el modelo base (Qwen2.5-1.5B-Instruct); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | El adaptador se distribuye para el base cuantizado a 4 bits; no se especifican otros formatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Adaptador MLX-LM (no safetensors ni GGUF); requiere el base `mlx-community/Qwen2.5-1.5B-Instruct-4bit` revisión `8b403126fc14f14cfc99bb4cfa72ecbc129ea677` |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 8 sobre cuatro capas del transformer Qwen2.5-1.5B-Instruct, cargado en MLX con cuantización a 4 bits del modelo base. El entrenamiento se realizó con `mlx-lm==0.32.2` en Apple Silicon. Se generaron 1.526 respuestas de asistente a partir de 1.200 conversaciones, mezclando ejemplos preparados manualmente con escenarios sintéticos derivados del *Customer Support Ticket Dataset*.

La validación seleccionó la continuación en el paso 32 con una tasa de aprendizaje de 0,00002 y batch size de 2. La variante "Expanded v3" partió de "Clean v2" y realizó 144 actualizaciones adicionales con batch size 2, usando 240 respuestas procedentes de 40 diálogos sintéticos en inglés y 48 ejemplos de replay. No se documenta uso de RLHF o DPO, ni datos sobre el número exacto de tokens vistos durante el entrenamiento.

## Capacidades

- Generación de texto en inglés para consultas de atención al cliente sobre el escenario ficticio NovaTech.
- Respuesta condicionada a una referencia explícita en el mensaje de sistema (patrón RAG ligero en el *prompt*).
- Formato de chat conversacional mediante la plantilla del modelo base Qwen2.5-Instruct.
- Soporte implícito de razonamiento básico y seguimiento de instrucciones heredado del modelo base Qwen2.5-1.5B-Instruct.
- La evaluación reportada en la model card corresponde a la aplicación ProductMind AI en su conjunto (con recuperación, memoria, cálculos, comprobación de respuestas y seis herramientas), no al adaptador de forma aislada.

## Casos de uso

- Demostración reproducible de fine-tuning LoRA con MLX en Apple Silicon: el repositorio sirve como referencia práctica para entrenar y desplegar adaptadores LoRA sobre Qwen2.5-1.5B en un Mac, con hiperparámetros documentados (rango 8, 4 capas, LR 2e-5, batch 2).
- Atención al cliente interna en inglés sobre información cerrada: el patrón de sistema "Answer in English using only the reference" permite construir bots que responden consultas sobre una base de conocimiento fija (ubicaciones, procedimientos, políticas), siempre que se les inyecte la información relevante en el *prompt*.
- Base de evaluación de sistemas RAG en entornos de desarrollo: la aplicación asociada ProductMind AI añade recuperación, memoria y comprobación de respuestas, lo que permite medir la contribución del adaptador frente a un pipeline completo.
- Prototipado de asistentes conversacionales de bajo coste en equipos con Mac: el modelo base 4-bit cabe en memoria unificada de un portátil Apple, con un tiempo medio local caliente de 0,515 segundos por turno en la aplicación evaluada.
- Conversaciones multi-turno en inglés con memoria gestionada por la aplicación: el adaptador se apoya en la plantilla de chat Qwen2.5 y en la memoria conversacional implementada fuera del modelo.
- Generación de respuestas con verificación en pipelines de demo: la aplicación reporta "0 replies containing unsupported claims" en el conjunto de 48 turnos evaluados, gracias a capas de comprobación externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) para el adaptador en la información disponible. La única evaluación documentada es la de la aplicación ProductMind AI con Qwen2.5 1.5B (Expanded v3):

| Metrica | Valor | Contexto |
|---|---|---|
| Turnos respondidos correctamente | 46 de 48 (95,8%) | Medido sobre la aplicación completa con recuperación, memoria, cálculos y seis herramientas |
| Respuestas con afirmaciones no respaldadas | 0 | Revisión manual sobre el conjunto de 48 turnos |
| Tiempo medio local caliente por turno | 0,515 segundos | Medición local en Apple Silicon con la aplicación |
| Tamaño del conjunto de evaluación | 48 turnos en inglés | Los primeros 36 se usaron para ajustar; los últimos 12 para selección |

La model card advierte explícitamente de que estas cifras incluyen el sistema de recuperación, la memoria conversacional, los cálculos, las comprobaciones de respuesta y las seis herramientas externas, y que una muestra tan pequeña no permite establecer la precisión aislada del modelo ni su rendimiento en producción.

## Requisitos de hardware

- Hardware mínimo: Apple Silicon (M1 o superior) con suficiente memoria unificada para cargar el base cuantizado a 4 bits más el adaptador. El modelo 1.5B a 4 bits ocupa aproximadamente 1 GB de pesos, más el overhead de contexto y del runtime MLX.
- No es ejecutable en GPU NVIDIA ni AMD: MLX solo funciona en Apple Silicon.
- Cabe en Mac con 8 GB de memoria unificada como referencia práctica; se recomiendan 16 GB o más para conversaciones largas con recuperación y memoria.
- Librería y dependencias: `mlx-lm==0.32.2` y `huggingface_hub`, según el ejemplo de la model card.
- No se ofrecen alternativas de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador, al estar en formato MLX.
- Latencia reportada: 0,515 segundos por turno en caliente en la aplicación ProductMind AI. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| ProductMind NovaTech (adaptador MLX LoRA sobre Qwen2.5-1.5B-Instruct-4bit) | 1,5B base + adaptador | No disponible | No disponible | Hugging Face, solo base+adaptador en Apple Silicon | 46/48 turnos en la app completa; 0,515 s/turno |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32K en versión oficial, no confirmado en la información | Apache 2.0 en la versión oficial, no confirmado aquí | Hugging Face, múltiples formatos | No disponible en esta ficha |
| `mlx-community/Qwen2.5-1.5B-Instruct-4bit` (base cuantizado) | 1,5B (4-bit) | Heredado del base | Heredada del base | Hugging Face | No disponible |
| Otro LoRA específico para customer support en inglés sobre base 1.5B | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables adicionales de la misma categoría (LoRA de atención al cliente sobre modelos pequeños). La comparación con versiones oficiales de Qwen2.5-1.5B-Instruct queda limitada por la ausencia de datos de benchmarks y de licencia en la ficha.

## Limitaciones y advertencias

- No es un modelo independiente ni un adaptador PEFT: requiere los pesos base `mlx-community/Qwen2.5-1.5B-Instruct-4bit` en la revisión `8b403126fc14f14cfc99bb4cfa72ecbc129ea677` y obligatoriamente Apple Silicon.
- Licencia no declarada: no se puede confirmar su uso comercial. La ficha no especifica la licencia ni del adaptador ni la del modelo base en el contenido disponible.
- Idiomas: solo inglés. No se documenta soporte multilingüe.
- Escenario ficticio: el adaptador está entrenado sobre datos de un caso de "customer support demo" ficticio (NovaTech). Su utilidad fuera de ese dominio es dudosa.
- Las métricas de rendimiento (95,8% en 46 de 48 turnos) corresponden a la aplicación completa con recuperación, memoria y herramientas, no al modelo aislado.
- Tamaño de conjunto de evaluación muy reducido (48 turnos) y con riesgo de sobreajuste: los primeros 36 turnos se usaron para ajustar antes de medir, y solo los últimos 12 quedaron reservados para selección.
- Riesgo elevado de alucinación del modelo base 1.5B a 4 bits en ausencia de referencia explícita en el *prompt*; la model card sugiere un patrón de "Answer in English using only the reference".
- Trazabilidad limitada: 0 descargas y una única interacción ("like") en el momento de redactar esta ficha. Es un artefacto experimental no adoptado.
- El adaptador se entrenó con datos sintéticos y ejemplos manuales del autor; no se han publicado detalles sobre sesgos, composición demográfica del dataset ni auditorías externas.
- SHA-256 del adaptador: `85e29dbe145d4e42f1c0e960d5c0ccfc051f2205f1a42a0619ce51aebb91a299`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anirudha533/ProductMind-NovaTech-Qwen2.5-1.5B-MLX-LoRA
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Aplicación ProductMind AI (código, herramientas y datos de recuperación): https://github.com/anirudha533/Product-Mind-AI
- Dataset de referencia: https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset

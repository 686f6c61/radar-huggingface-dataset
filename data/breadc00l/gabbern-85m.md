# BreadC00l/Gabbern-85M

## Resumen

Gabbern-85M es un modelo de lenguaje de tipo decoder-only autoregresivo desarrollado por ShittyLLM's y publicado por el usuario BreadC00l en Hugging Face. Se trata de una versión con fine-tuning de instrucciones del modelo base original Gabbern-85M, orientada a interacción conversacional, seguimiento de instrucciones, recuperación de contexto y generación de texto general. El proyecto se presenta explícitamente como una iniciativa de investigación y experimentación independiente, no como un competidor de modelos comerciales de gran escala.

Con aproximadamente 87,8 millones de parámetros, 12 capas de transformer, dimensión oculta de 768 y una ventana de contexto de solo 512 tokens, el modelo es lo bastante pequeño para ejecutarse en hardware de consumo y para ser reentrenado o ajustado con recursos limitados. Su relevancia radica en servir como banco de pruebas para metodologías de preentrenamiento y SFT a pequeña escala, así como para estudiar los límites prácticos de los modelos de lenguaje de tamaño reducido en tareas conversacionales.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; no se dispone de benchmarks, paper ni demo oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo |
| Parámetros totales | ~87,8 millones |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (checkpoint en FP32 según la model card; no se especifican formatos cuantizados publicados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propio de ShittyLLM's; compatibilidad con Transformers no garantizada; no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 12 capas, dimensión oculta de 768, 12 cabezas de consulta (query) y 4 cabezas clave/valor (KV), lo que implica atención con grouped-query attention (GQA) en proporción 3:1, y una dimensión de feed-forward de 2.048. La longitud de contexto es de 512 tokens y el objetivo de entrenamiento es la predicción causal del siguiente token.

El desarrollo consta de una fase de preentrenamiento seguida de fine-tuning supervisado (SFT) de parámetros completos. La etapa de SFT emplea un formato conversacional con límites explícitos entre usuario y asistente y marcadores de fin de secuencia, con una tasa de aprendizaje inicial aproximada de 8e-5 y 7.983 pasos planificados. El dataset de SFT combina ejemplos de instrucciones y conversaciones escritos por humanos y generados sintéticamente, orientados a consistencia conversacional, seguimiento de instrucciones, diálogo multi-turno y recuperación de información contextual. La composición exacta del dataset y el número total de tokens no se han publicado. La model card indica precisión FP32 para esta versión y no especifica optimizador ni configuración de lote.

## Capacidades

- Generación de texto conversacional básico en inglés.
- Respuesta a preguntas simples.
- Seguimiento de instrucciones cortas en lenguaje natural.
- Experimentos de conversación multi-turno dentro de una ventana de contexto muy limitada (512 tokens).
- Recuperación de información contextual dentro de ese contexto reducido.
- Generación de texto general con decodificación autoregresiva.
- Fine-tuning posterior para tareas conversacionales o de dominio específico.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa con modelos de lenguaje pequeños: el modelo permite estudiar de principio a fin el ciclo de preentrenamiento, SFT y evaluación en un entorno controlado, con un coste de cómputo bajo y en hardware de consumo.
- Investigación sobre metodologías de SFT: al ser un checkpoint abierto con hiperparámetros parcialmente documentados (LR ~8e-5, 7.983 pasos, contexto de 512), sirve como punto de partida reproducible para comparar estrategias de ajuste supervisado.
- Prototipado de chatbots de dominio acotado: su formato conversacional con límites usuario/asistente permite integrarlo en demos de diálogo de pocos turnos, siempre que las conversaciones se mantengan dentro de los 512 tokens de contexto.
- Evaluación de límites de contexto: útil para medir empíricamente cómo degrada la coherencia y la recuperación de información al acercarse al límite de 512 tokens, un dato relevante para decidir arquitecturas en proyectos mayores.
- Fine-tuning para tareas específicas de formato: al ser un modelo pequeño y con licencia Apache 2.0, se puede ajustar para generar respuestas estructuradas o clasificaciones simples en pipelines internos de bajo riesgo.
- Banco de pruebas de cuantización y despliegue en CPU: con ~87,8 M de parámetros, es candidato para validar flujos de conversión, cuantización y serving en entornos sin GPU, aunque la model card advierte que la compatibilidad con Transformers no está garantizada.
- Generación de texto creativo o de relleno en aplicaciones de bajo riesgo: puede emplearse para borradores, ideas o texto auxiliar donde la exactitud factual no sea crítica y se verifique la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~87,8 M de parámetros en FP32, el peso del modelo ocupa aproximadamente 350 MB; en FP16/BF16 rondaría 175 MB; en cuantizaciones de 8 bits o 4 bits sería inferior a 100 MB, aunque no se publican checkpoints cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente en la práctica; el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, siempre que se disponga de una implementación compatible.
- Opciones de despliegue: la model card indica que debe usarse la implementación de arquitectura y el tokenizer propios de ShittyLLM's y que la compatibilidad con pipelines estándar de Hugging Face Transformers no está garantizada; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card menciona un throughput de entrenamiento de aproximadamente 4.300 (unidades no especificadas en el texto disponible) y no ofrece cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gabbern-85M (SFT) | ~87,8 M | 512 tokens | Apache 2.0 | Hugging Face, checkpoint propio | Compatibilidad con Transformers no garantizada; sin benchmarks publicados |
| GPT-2 small | 124 M | 1.024 tokens | MIT (según publicación original) | Ampliamente disponible en Transformers | Modelo de referencia de tamaño similar; ecosistema maduro |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face, Transformers | Modelo pequeño moderno con benchmarks publicados |
| Qwen2.5-0.5B | ~500 M | 32.768 tokens | Apache 2.0 (según versión) | Hugging Face, Transformers | Mayor tamaño y contexto; orientado a instrucciones |

La comparación se ofrece a título orientativo: no se dispone de benchmarks de Gabbern-85M que permitan contrastar rendimiento numérico con estas alternativas. La principal diferencia de Gabbern frente a modelos pequeños establecidos es su contexto de 512 tokens, su compatibilidad limitada con el ecosistema estándar y la ausencia de evaluaciones publicadas.

## Limitaciones y advertencias

- Exactitud factual inconsistente y tendencia a la alucinación de información ausente en la entrada.
- Debilidades en razonamiento multi-paso y reconocimiento de patrones.
- Pérdida ocasional de relevancia conversacional y recuperación inconsistente de información tras múltiples cambios de tema.
- Dificultad para manejar correcciones sobre información establecida previamente.
- Escasa capacidad para reconocer cuándo no dispone de la información solicitada.
- Sensibilidad al formato del prompt y a los parámetros de muestreo; el rendimiento varía notablemente entre generaciones cuando se activa el sampling.
- Ventana de contexto muy limitada (512 tokens), lo que restringe conversaciones multi-turno y documentos largos.
- Solo inglés; no se documenta soporte multilingüe.
- La model card desaconseja explícitamente su uso en ámbitos médico, legal, financiero, decisiones de alto impacto, investigación factual sin verificación, razonamiento matemático o científico complejo y aplicaciones críticas de seguridad.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo se distribuye sin garantías y con compatibilidad no garantizada con herramientas estándar, lo que añade coste de integración en producción.
- No hay paper, demo ni benchmarks públicos que permitan validar las afirmaciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BreadC00l/Gabbern-85M
- Modelo base: https://huggingface.co/BreadC00l/Gabbern-85M
- Paper: no disponible
- Demo: no disponible
- Repositorio adicional: no disponible

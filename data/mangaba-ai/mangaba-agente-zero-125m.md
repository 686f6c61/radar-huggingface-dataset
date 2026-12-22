# mangaba-ai/Mangaba-Agente-Zero-125M

## Resumen

Mangaba-Agente-Zero-125M es un modelo de lenguaje de 125 millones de parámetros desarrollado por Mangaba AI, entrenado desde cero (pesos aleatorios, sin modelo base de terceros) con el objetivo específico de decidir cuándo invocar una herramienta y construir la llamada correspondiente en formato JSON. Está orientado a portugués (con énfasis en portugués de Brasil) e inglés, y emplea una arquitectura de decodificador estilo Qwen3 de 30 capas, dimensión 576 y ventana de contexto de 2.048 tokens.

Su relevancia reside en que demuestra que un modelo muy pequeño, entrenado en una única GPU NVIDIA L40S de 48 GB en aproximadamente 6 horas y 20 minutos, puede alcanzar un 95,1% de JSON válido y un 97,0% de precisión en la decisión de llamar o no llamar a una herramienta sobre un conjunto de evaluación de 1.855 ejemplos nunca vistos. Esto lo convierte en una opción interesante para despliegues de agentes con requisitos mínimos de hardware, en particular en entornos donde el coste de inferencia o la latencia son críticos.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y tokenizer BPE propio de 32.768 tokens que incluye tokens especiales dedicados a herramientas (`<tools>`, `<tool_call>`, `<tool_response>`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer estilo Qwen3 (30 capas, dimensión 576, 9 cabezas de atención con 3 cabezas de clave/valor, FFN de 1.536) |
| Parametros totales | 125.081.664 (125,1 M; 18,9 M en el embedding, compartido con la salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se especifican cuantizaciones oficiales) |
| Idiomas soportados | Portugués (pt, con énfasis en pt-BR) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decodificador transformer densa de 30 capas con dimensión oculta de 576, 9 cabezas de atención (3 de ellas de clave/valor), dimensión de FFN de 1.536 y una ventana de contexto de 2.048 tokens. El embedding está compartido entre la entrada y la proyección de salida, lo que reduce el número total de parámetros a 125,1 millones, de los cuales 18,9 millones corresponden a la tabla de embeddings. El tokenizer es un BPE a nivel de bytes, entrenado específicamente para este modelo, con un vocabulario de 32.768 tokens que incluye `<tools>`, `<tool_call>` y `<tool_response>` como tokens únicos para facilitar la generación estructurada de llamadas.

El preentrenamiento consumió 1.130 millones de tokens durante 5 horas y 10 minutos, con una composición de datos del 45% en portugués (GigaVerbo-v2, porción educativa), 25% en inglés (FineWeb-Edu), 15% en código (CodeParrot) y 15% en conversaciones con herramientas. Posteriormente se aplicó un ajuste supervisado (SFT) sobre 283.597 conversaciones con herramientas procedentes de xLAM/APIGen, Glaive, Hermes y versiones en portugués de function-calling-pt-pt, durante 3 épocas en 70 minutos, calculando la pérdida únicamente en los turnos del asistente. El optimizador empleado fue Muon en las matrices y AdamW en el resto, con un cronograma WSD y un decaimiento de tipo 1−√. Todo el entrenamiento se realizó en una única NVIDIA L40S de 48 GB en bfloat16.

## Capacidades

- Generación de llamadas a herramientas (function calling / tool calling) en formato JSON, con los delimitadores `<tool_call>` y `</tool_call>`.
- Decisión binaria de invocar o no una herramienta cuando ninguna de las disponibles resulta adecuada (evaluado específicamente con When2Call).
- Soporte de múltiples herramientas definidas en el prompt mediante el formato OpenAI, ensambladas por el template de chat del tokenizer.
- Generación estructurada de argumentos con tipos y campos requeridos según el esquema JSON de cada herramienta.
- Capacidad conversacional básica multilingüe (portugués e inglés), aunque no es su foco principal.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades multimodales.
- No se documenta soporte nativo de agentes multi-paso; el modelo está diseñado para el primer turno del asistente.

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el modelo decide si la consulta del usuario requiere llamar a una herramienta o responder en texto, con un 97,0% de precisión en esta decisión, lo que permite integrarlo como primer filtro en un pipeline de agentes.
- Extracción de parámetros estructurados: a partir de una petición en lenguaje natural en portugués o inglés, genera el JSON con los argumentos de la herramienta (por ejemplo, ciudad y número de días para una API meteorológica), con un 95,1% de JSON válido.
- Despliegue en el borde o en entornos con recursos limitados: con 125 M de parámetros, el modelo cabe en GPUs de consumo (por ejemplo, una RTX 3060 o superior en bf16/fp16), lo que lo hace viable para asistentes locales en dispositivos o servidores pequeños.
- Automatización de flujos internos con pocas herramientas: en escenarios con un conjunto reducido de funciones (menos de 10), el modelo obtiene nombres de herramienta correctos por encima del 94% en los conjuntos xLAM y Glaive, suficiente para tareas repetitivas de integración con APIs internas.
- Traducción de intenciones a llamadas de API en portugués de Brasil: al haber sido entrenado con datos específicos en portugués, puede servir como capa de normalización entre usuarios brasileños y APIs con esquemas en inglés.
- Filtro de seguridad y control de invocaciones: la capacidad de When2Call (100% de acierto en el conjunto de evaluación) permite usarlo como guardián que evita llamadas innecesarias a herramientas costosas o con efectos secundarios.
- Prototipado rápido de agentes en investigación: al ser entrenado desde cero y con licencia Apache 2.0, es un punto de partida reproducible para estudiar el efecto de arquitecturas pequeñas y optimizadores como Muon en tareas de tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.855 ejemplos separados antes del entrenamiento (nunca vistos), en el primer turno del asistente y con generación greedy. Una llamada solo cuenta como correcta si el nombre y los argumentos coinciden exactamente con la referencia.

| Base de prueba | Ejemplos | JSON válido | Decisión correcta | Nombre correcto | Llamada idéntica |
|---|---:|---:|---:|---:|---:|
| xLAM (inglés) | 325 | 99,4% | 99,7% | 95,7% | 73,2% |
| xLAM traducido (portugués) | 321 | 98,8% | 99,1% | 94,4% | 70,7% |
| Glaive | 175 | 100% | 93,7% | 94,6% | 86,5% |
| ToolACE (inglés) | 201 | 89,3% | 92,0% | 61,0% | 42,4% |
| ToolACE (portugués) | 201 | 89,3% | 90,0% | 63,4% | 37,2% |
| When2Call (saber cuándo no llamar), EN y PT | 568 | — | 100% | — | — |
| **General** | **1.855** | **95,1%** | **97,0%** | **83,0%** | **60,6%** |

La métrica "decisión correcta" indica que el modelo llamó a una herramienta cuando debía y respondió en texto cuando ninguna era adecuada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB en bfloat16 para los pesos (125 M de parámetros × 2 bytes) más el overhead del runtime y la caché KV para 2.048 tokens; en la práctica, menos de 1 GB en configuraciones estándar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo se entrenó en una NVIDIA L40S de 48 GB, pero para inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, siempre que se use bf16 o fp16.
- Opciones de despliegue: transformers (librería de referencia), text-generation-inference (el modelo está marcado como endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan conversiones a GGUF, aunque no se documentan oficialmente en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (125 M) y el contexto corto (2.048 tokens), se espera una latencia muy baja en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparativas oficiales publicadas por el autor frente a otros modelos de la misma categoría (modelos pequeños especializados en tool calling). Como referencia cualitativa, se pueden considerar alternativas como Qwen2.5-0.5B-Instruct o SmolLM2-135M-Instruct, pero no se han encontrado datos de benchmarks comparativos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mangaba-Agente-Zero-125M | 125 M | 2.048 | Apache 2.0 | Tool calling en pt/en, entrenado desde cero |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 | Apache 2.0 | Instrucciones generales, multilingüe |
| SmolLM2-135M-Instruct | 135 M | 8.192 | Apache 2.0 | Instrucciones generales en inglés |

La comparación de rendimiento en tareas de tool calling no está disponible para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en decidir y construir llamadas a herramientas; la conversación libre y el conocimiento general son débiles.
- Los nombres propios en portugués (ciudades, personas) pueden salir incorrectos en los argumentos generados.
- Los argumentos que requieren copiar o transformar texto largo tienen mayor tasa de error (60,6% de llamadas idénticas en el conjunto general).
- En conjuntos con muchas herramientas parecidas (ToolACE), la precisión en el nombre de la herramienta cae a aproximadamente el 62%; en producción se recomienda usar pocas herramientas por petición.
- Los ejemplos en portugués son traducciones al portugués europeo de bases en inglés, lo que puede introducir diferencias léxicas respecto al portugués de Brasil.
- Riesgo de alucinación en nombres de herramientas o argumentos cuando el esquema no está bien especificado; se recomienda validar los argumentos antes de ejecutar la herramienta.
- La ventana de contexto es de solo 2.048 tokens, insuficiente para conversaciones largas o esquemas de herramientas extensos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo se distribuye sin garantías y el autor no declara verificación independiente de los benchmarks (marcados como `verified: false` en el model-index).
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (GigaVerbo-v2, FineWeb-Edu, CodeParrot y datasets de function calling).

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Artículo del autor: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
- Colección de modelos base desde cero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Dataset GigaVerbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CodeParrot: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset APIGen/xLAM: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset Glaive Function Calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset Hermes Function Calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset function-calling-pt-pt: https://huggingface.co/datasets/jgalego/function-calling-pt-pt

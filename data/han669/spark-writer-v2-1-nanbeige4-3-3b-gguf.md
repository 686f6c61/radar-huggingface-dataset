# han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF

## Resumen

Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF es un ajuste fino (LoRA) del modelo Nanbeige4.3-3B, publicado por el usuario han669, especializado en convertir notas en bruto en inglés en un único post para X (Twitter). Se distribuye como archivo GGUF cuantizado Q4_K_M de 2,57 GB, pensado para ejecutarse en local con llama.cpp y con soporte para CPU.

El modelo resuelve un problema muy concreto: la redacción de posts y de respuestas a citas (quote posts) a partir de apuntes desordenados, con instrucciones separadas para cada caso. La versión 2.1 mantiene los mismos pesos que la v2 pero corrige el principal defecto de esta: la repetición literal de fragmentos del post citado y la atribución errónea de ideas ajenas.

Su relevancia radica en que es un modelo pequeño (3B), con licencia Apache 2.0, que cabe en cualquier portátil y que el autor evalúa con un protocolo de comparación ciega frente a Qwen e Inkling sobre 431 prompts. No obstante, el modelo es de nicho: solo inglés y una única tarea de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Nanbeige4.3-3B; detalles no disponibles) |
| Parametros totales | 3B (según el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens recomendados por el autor para la inferencia |
| Tipos de cuantizacion | GGUF Q4_K_M (2,57 GB); también safetensors en el repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Nanbeige/Nanbeige4.3-3B, un modelo de 3.000 millones de parámetros. El autor no publica detalles sobre la arquitectura interna del modelo base (número de capas, atención, dimensiones) ni sobre el proceso de entrenamiento del ajuste: no se indica el número de tokens, la composición del dataset de ajuste ni si hubo RLHF o DPO.

El dataset declarado es `poseljacob/tweet-human-vs-ai-v5`, orientado a distinguir tweets humanos de generados por IA. La innovación técnica destacable no está en la arquitectura sino en el diseño de la inferencia: el autor proporciona dos system prompts separados (`system_prompt.txt` para posts ordinarios y `quote_prompt.txt` para quote posts) y una regla de enrutamiento estricta que no deben combinarse. Esta separación es la que corrige el problema de copia literal de la versión 2. También se recomienda desactivar el modo de razonamiento (etiquetas think) y usar temperatura 0,28, top-p 0,9, top-k 25, min-p 0 y repeat penalty 1,04, con un máximo de 256 tokens de salida.

## Capacidades

- Generación de texto en inglés orientada a un único formato: posts para X a partir de notas en bruto.
- Redacción de quote posts con instrucciones específicas que separan la cita de la reacción del usuario.
- Control de errores de atribución: la v2.1 reduce las copias de fragmentos de 8 o más palabras del post citado de 38 a 7 casos sobre 93 pruebas.
- Integración con llama.cpp mediante `llama-server` y un script de referencia (`post.py`) que enruta automáticamente el prompt adecuado.
- Compatibilidad con aplicaciones de chat GGUF mediante la plantilla de chat embebida.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni razonamiento multi-paso documentadas.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Redacción de posts para X desde notas: el usuario introduce apuntes desordenados y el modelo produce un post único y coherente; es el caso de uso principal y para el que fue entrenado.
- Quote posts con reacción propia: el script `post.py` recibe el texto citado con `--quote` y la reacción del usuario como argumento, y enruta al prompt de cita, evitando que el modelo repita las palabras del citado.
- Automatización de publicación en local: al ejecutarse en CPU con llama.cpp, puede integrarse en un script que genere borradores antes de publicar, sin depender de APIs externas.
- Herramienta de escritura para creadores de contenido: un asistente que convierte ideas sueltas en borradores editables, con control de longitud aproximado a los límites de X.
- Filtrado y reescritura de borradores: dado un texto propio y notas de mejora, el modelo genera una versión más concisa con el tono de post de X.
- Pruebas de integración en pipelines de agentes: el autor proporciona `INTEGRATION.md` e `integration.json` con el payload exacto, los ajustes de generación y las comprobaciones de salida, pensados para que agentes de IA lo integren de forma reproducible.
- Evaluación comparativa de modelos pequeños: sirve como caso de estudio de fine-tuning LoRA sobre un modelo de 3B con protocolo de evaluación ciega documentado.

## Benchmarks y rendimiento

El autor publica resultados de comparación ciega sobre 431 prompts (200 notas ficticias nuevas, 160 notas más difíciles y 71 prompts públicos del dataset v5). Los jueces fueron Gemma 4 31B y Mistral Small 3.2 24B, con orden invertido y nombres ocultos. Una puntuación superior al 50 % indica preferencia por la v2.1.

| Comparación | Prompts | Puntos v2.1 | Intervalo 95 % | Errores de significado, v2.1 / otro | Posts rotos, v2.1 / otro |
|---|---:|---:|---:|---:|---:|
| Nuevas vs Qwen | 200 | 72,6 % | 68,8 %–76,5 % | 13 / 56 | 1 / 9 |
| Difíciles vs Qwen | 160 | 66,6 % | 62,0 %–70,8 % | 19 / 39 | 0 / 0 |
| Públicas v5 vs Qwen | 71 | 55,6 % | 48,6 %–62,7 % | 9 / 19 | 1 / 9 |
| Públicas v5 vs Inkling | 71 | 56,7 % | 50,0 %–63,8 % | 9 / 21 | 1 / 8 |
| Nuevas vs v2 antigua | 200 | 51,6 % | 49,1 %–54,0 % | 13 / 22 | 1 / 1 |
| Difíciles vs v2 antigua | 160 | 48,1 % | 45,3 %–50,9 % | 19 / 22 | 0 / 0 |
| Públicas v5 vs v2 antigua | 71 | 51,8 % | 47,5 %–56,0 % | 9 / 13 | 1 / 5 |

Mejora en quote posts sobre 93 pruebas: errores de significado de 41 a 19, posts inválidos de 6 a 2 y copias de fragmentos de 8 o más palabras de 38 a 7. Los jueces prefirieron la v2.1 sobre la v2 en citas con un 58,8 % (40 citas nuevas), 53,8 % (40 citas difíciles) y 53,8 % (13 citas públicas). En los 58 posts públicos ordinarios, la v2.1 obtuvo un 58,2 % frente a Inkling (intervalo 50,4 %–65,5 %), con 5 errores de significado frente a 18 y ningún post roto frente a 6.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2,57 GB; en cuantización Q4_K_M puede ejecutarse en CPU sin GPU y con 4 GB de RAM o menos.
- GPU recomendadas: no se especifican; al ser un modelo de 3B cuantizado a 4 bits, cabe en cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: llama.cpp (con soporte para Nanbeige), `llama-server`, aplicaciones de chat GGUF con plantilla embebida y el script de referencia `post.py`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que una ejecución en CPU produjo un resultado correcto con el ejemplo documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-Writer v2.1 (Nanbeige4.3-3B) | 3B | 1.024 tokens recomendados | 72,6 % vs Qwen (nuevas); 56,7 % vs Inkling (públicas) | Apache 2.0 | GGUF y safetensors en HF |
| Qwen (versión no especificada) | No disponible | No disponible | Preferido en 27,4 % de las nuevas y 44,4 % de las públicas frente a v2.1 | No disponible | No disponible |
| Inkling | No disponible | No disponible | Preferido en 43,3 % de las públicas frente a v2.1; 18 errores de significado frente a 5 | No disponible | No disponible |
| Nanbeige4.3-3B (base) | 3B | No disponible | No evaluado en la información disponible | No disponible | HF |

La comparación con Qwen e Inkling proviene únicamente del protocolo de evaluación del autor; no se dispone de especificaciones ni de resultados independientes para esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo genera posts y quote posts para X en inglés; no es un asistente general.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Riesgo de alucinación y de atribución errónea: aunque la v2.1 reduce las copias literales, siguen apareciendo 7 casos de copia y 19 errores de significado sobre 93 pruebas de quote posts.
- El recuento de caracteres de `post.py` es aproximado y puede discrepar del editor de X.
- La evaluación se basa en 431 prompts juzgados por dos modelos (Gemma 4 31B y Mistral Small 3.2 24B); el propio autor advierte que 71 prompts públicos no bastan para una prueba absoluta.
- Los resultados pueden variar según hardware, versión de llama.cpp y semilla; se recomienda fijar `--seed 42` para reproducibilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B tiene su propia licencia, no detallada en la información disponible; conviene verificarla antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación de la comunidad.
- No se recomienda combinar `system_prompt.txt` y `quote_prompt.txt`; hacerlo degrada la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF/resolve/main/Spark-Writer-v2.1-Nanbeige4.3-3B.Q4_K_M.gguf
- Evidencias de la evaluación v2.1: https://huggingface.co/han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF/tree/main/study-v21
- Guía de integración: https://huggingface.co/han669/Spark-Writer-v2.1-Nanbeige4.3-3B-GGUF/blob/main/INTEGRATION.md
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli

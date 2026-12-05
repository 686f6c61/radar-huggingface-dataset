# Beko2210/statim-decide-en-large

## Resumen

Statim Decide EN Large es un modelo encoder de clasificación y toma de decisiones estructuradas, desarrollado por Beko2210 dentro del proyecto Statim, un motor nativo en C++ para "decisiones tipadas". Se construye mediante fine-tuning de convaiinnovations/laya, un encoder ModernBERT-large, y su propósito no es la generación de texto libre, sino responder a preguntas cerradas sobre un texto de entrada: una elección entre categorías, una puntuación ordinal o una pregunta de sí/no, todo ello en un único forward pass.

El modelo resuelve el problema de convertir texto no estructurado (tickets de soporte, reseñas, correos) en decisiones tipadas y calibradas sin necesidad de un LLM generativo, lo que reduce latencia y coste de inferencia. Con 421.293.827 parámetros, se distribuye en formato GGUF (f32 y q8_0) y como checkpoint en formato Laya para fine-tuning, con un tamaño de repositorio de 2,9 GB.

La versión publicada es la 0.5.0 y su relevancia actual viene marcada por dos factores: por un lado, su enfoque de "system one" (una pasada, sin decodificación autoregresiva) para tareas de decisión; por otro, una restricción de licencia anunciada el 2026-10-03, que limita los pesos actuales a uso no comercial por haber sido entrenados parcialmente con datos sin licencia conocida (SDOH-NLI, LEDGAR). Está disponible únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large, fine-tune de convaiinnovations/laya) |
| Parametros totales | 421.293.827 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (referencia) y q8_0 (recomendada para CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | statim-weights; pesos actuales restringidos a PolyForm Noncommercial 1.0.0 desde 2026-10-03 |
| Formato de pesos | GGUF (f32, q8_0) y checkpoint en formato Laya (safetensors en el repo) |
| Pipeline | zero-shot-classification / text-classification |
| Tarea | Decisiones tipadas: choice, score, noul (sí/no) |
| Version | 0.5.0 |
| Tamano del repo | 2,9 GB |
| Descargas / likes | 116 / 1 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large afinado, heredado de convaiinnovations/laya, con 421 millones de parámetros. Su salida no es texto generado, sino logits sobre un conjunto de criterios definidos en tiempo de inferencia: el usuario proporciona un estado (subject y body) y una serie de preguntas tipadas, cada una con sus criterios, y el modelo devuelve una respuesta calibrada para cada pregunta en un solo forward pass. El motor Statim (C++ nativo) ejecuta la inferencia en CPU o GPU sin Python en tiempo de ejecución.

El entrenamiento se realizó sobre una mezcla de datasets declarada en la model card: PolyAI/banking77, AmazonScience/massive, LocalLLaMA/typed-decisions (cuyo split de entrenamiento es "replay data"), tasksource/tasksource-jev-typed-decisions, nvidia/Nemotron-Safety-Guard-Dataset-v3, l3cube-pune/IndicGuard, PolyAI/minds14 y benayas/snips. La model card advierte que la versión 0.5.0 se entrenó parcialmente con datos sin licencia conocida (SDOH-NLI y LEDGAR), lo que motivó el cambio de licencia. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al tratarse de un encoder de clasificación, estos mecanismos no son de aplicación habitual. La evaluación se realizó con el "no-harm gate" del propio proyecto (tools/finetune/gate.py) sobre datos de test no vistos durante la selección del modelo.

## Capacidades

- Clasificación zero-shot y few-shot mediante criterios definidos en la petición, sin reentrenamiento.
- Decisiones de tipo choice: elegir una categoría entre un conjunto de opciones con descripción.
- Decisiones de tipo score: asignar una puntuación ordinal sobre una escala descrita (por ejemplo, urgencia: no urgente, pronto, crítica).
- Decisiones de tipo noul (sí/no): responder preguntas booleanas sobre el texto.
- Clasificación de intenciones en dominios de atención al cliente (banking77, MASSIVE, HWU64, SNIPS, MINDS14).
- Clasificación de tópicos y sentimiento en modo zero-shot.
- Detección de contenido dañino (HateCheck) y moderación de seguridad (entrenado con Nemotron-Safety-Guard).
- Procesamiento de texto en inglés; no soporta otros idiomas.
- Inferencia en CPU o GPU mediante el motor Statim, con API HTTP compatible con el endpoint /v1/systemone.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el asunto y el cuerpo del ticket y devuelve el departamento adecuado (billing, technical, sales) en una sola pasada, con la ventaja de que las categorías se definen en la propia petición sin reentrenar.
- Priorización de incidencias: mediante una decisión de tipo score se asigna urgencia (no urgente, pronto, crítica) a cada solicitud, lo que permite ordenar colas de atención con latencia de milisegundos en CPU.
- Detección de solicitudes de reembolso: con una decisión noul se determina si el usuario pide explícitamente un reembolso, útil para automatizar la primera fase de gestión de disputas.
- Moderación de contenido: clasificación zero-shot de textos dañinos o inseguros, apoyada en el entrenamiento con Nemotron-Safety-Guard y evaluada en HateCheck.
- Clasificación de intenciones en asistentes de voz o chatbots: el modelo cubre intenciones de dominios como banca (banking77), comandos domésticos (SNIPS) y conversaciones telefónicas (MINDS14), lo que permite sustituir clasificadores específicos por un único modelo configurable.
- Análisis de sentimiento y tópicos en reseñas: decisiones zero-shot sobre sentimiento y categoría temática para pipelines de analítica de opiniones, sin necesidad de un LLM generativo.
- Filtrado y etiquetado en pipelines de datos: clasificación masiva de documentos con el GGUF q8_0 en CPU, adecuado para procesar lotes grandes donde el coste por inferencia es crítico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Dataset | Tipo | Accuracy |
|---|---|---|
| Banking77 (test, primeras 2.000 filas, 77 intenciones en una pregunta) | text-classification | 0,928 |
| AG News (zero-shot, primeras 2.000 filas de test) | text-classification | 0,939 |
| MASSIVE intents inglés (150 filas estratificadas) | text-classification | 0,8667 |
| HWU64 intents inglés (150 filas, solapamiento con MASSIVE eliminado) | text-classification | 0,8333 |
| HateCheck inglés (150 filas, zero-shot) | text-classification | 0,78 |
| typed-decisions (test, primeras 2.000 decisiones) | text-classification | 0,768 |
| SIB-200 topics inglés (150 filas, zero-shot) | text-classification | 0,7133 |
| Sentiment inglés (150 filas, zero-shot) | text-classification | 0,6733 |
| DAIR Emotion (zero-shot, primeras 2.000 filas de test) | text-classification | 0,588 |
| Belebele reading inglés (150 filas, zero-shot) | text-classification | 0,4533 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF f32 ocupa 1,58 GB y el q8_0 0,45 GB; la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para f32; para q8_0 basta con CPU. En servidor, A100 o H100 no son necesarias para este tamaño, pero pueden usarse para alto throughput por lotes.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU sin GPU.
- Opciones de despliegue: motor Statim nativo (binario de release, comando `statim serve`), con API HTTP en el puerto configurado; el checkpoint en formato Laya permite fine-tuning y la implementación de referencia en Python. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card destaca que la decisión se obtiene en un único forward pass y que q8_0 es más rápido en CPU que f32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Statim Decide EN Large | 421 M | No disponible | Decisiones tipadas (choice, score, noul) | PolyForm Noncommercial 1.0.0 (pesos 0.5.0) | Hugging Face, GGUF y checkpoint |
| convaiinnovations/laya (modelo base) | ~421 M (ModernBERT-large) | No disponible | Encoder general | No disponible | Hugging Face |
| Clasificadores específicos por tarea (por ejemplo, fine-tunes de BERT en banking77) | 100-400 M | 512 tokens típicamente | Clasificación supervisada de una sola tarea | Variable | Hugging Face |

La comparación con LLMs generativos no es directa: Statim no genera texto y su coste de inferencia es mucho menor. Frente a clasificadores BERT específicos, la ventaja es la configurabilidad de criterios en la petición sin reentrenamiento; la desventaja es que no se dispone de datos de comparación directa con esos clasificadores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas, a pesar de que el proyecto mantiene un modelo multilingüe separado.
- Licencia restrictiva: desde el 2026-10-03, los pesos de la versión 0.5.0 se ofrecen únicamente bajo PolyForm Noncommercial 1.0.0; las licencias comerciales y de pequeña empresa no se aplican a estos pesos. El uso comercial requiere esperar a la versión de reemplazo entrenada solo con datos con licencia.
- Riesgo de alucinación: al ser un clasificador, no "alucina" texto, pero puede asignar categorías incorrectas con alta confianza; los benchmarks declarados no están verificados de forma independiente.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; los ejemplos de evaluación usan fragmentos cortos, por lo que el comportamiento con textos largos es desconocido.
- Rendimiento desigual: los resultados zero-shot en tareas alejadas del dominio de entrenamiento son bajos (Belebele 0,4533, DAIR Emotion 0,588), lo que desaconseja su uso como clasificador universal sin validación previa.
- Datos de entrenamiento con licencia dudosa: SDOH-NLI y LEDGAR no tienen licencia conocida, lo que afecta a la trazabilidad legal de los pesos actuales.
- Dependencia del motor Statim: el despliegue recomendado usa un binario propio y una API no estándar (/v1/systemone); la integración con ecosistemas habituales (vLLM, TGI, Ollama) no está documentada.
- Adopción muy baja (116 descargas, 1 like) y versión 0.5.0, lo que implica madurez limitada y posible inestabilidad de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beko2210/statim-decide-en-large
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto Statim: https://github.com/BEKO2210/statim
- Documentación de licencias de datos: https://github.com/BEKO2210/statim/blob/main/DATA_LICENSES.md
- Licencia del modelo: https://huggingface.co/Beko2210/statim-decide-en-large/blob/main/LICENSE-MODEL.md
- Referencia de la API: https://github.com/BEKO2210/statim/blob/main/docs/API.md
- Script de evaluación (gate): https://github.com/BEKO2210/statim/blob/main/tools/finetune/gate.py
- Demo en Spaces: https://huggingface.co/spaces/Beko2210/statim
- Vídeo de presentación: https://beko2210.github.io/statim/#film
- Binarios de release: https://github.com/BEKO2210/statim/releases

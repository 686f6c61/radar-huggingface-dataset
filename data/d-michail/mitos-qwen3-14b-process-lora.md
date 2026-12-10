# d-michail/Mitos-Qwen3-14B-Process-LoRA

## Resumen

Mitos-Qwen3-14B-Process-LoRA es un adaptador LoRA sobre Qwen3-14B desarrollado por d-michail para responder preguntas sobre procedimientos administrativos del Registro Nacional de Procedimientos Administrativos de Grecia (ΕΜΔΔ / Mitos). El modelo resuelve el problema de consultar información estructurada de la administración pública griega en lenguaje natural: transforma las fichas de los 4.407 procedimientos del registro en un corpus de 90.145 registros de pregunta-respuesta generados con plantillas (sin intervención de un LLM generador en la fase de datos) y ajusta el modelo base para que reproduzca el registro y el formato propios del dominio.

El adaptador se publica en dos variantes dentro del mismo repositorio: la raíz, entrenada con todos los procedimientos (configuración `json-all` del dataset `d-michail/mitos-qa`) y pensada como adaptador final, y la subcarpeta `holdout/`, entrenada con 4.187 procedimientos excluyendo los 220 reservados para evaluación, que es la que respalda las métricas del artículo asociado. Esta distinción es crítica: evaluar la raíz sobre el split `unseen` produce resultados inflados porque el modelo ha visto esos procedimientos durante el entrenamiento.

La relevancia del modelo es doble. Por un lado, es un caso práctico de adaptación de un LLM de 14.000 millones de parámetros a un dominio vertical con recursos limitados mediante LoRA (rank 16), sin reentrenar el modelo completo. Por otro, publica una evaluación sin juez automático sobre 1.933 preguntas que compara respuesta cerrada (closed-book) y tres estrategias de recuperación aumentada (RAG), lo que permite cuantificar cuánto aporta el ajuste fino frente a la recuperación de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA |
| Parametros totales | 14.000 millones (modelo base Qwen3-14B; el adaptador LoRA añade un conjunto reducido de pesos de bajo rango, no cuantificado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens de longitud máxima de secuencia en entrenamiento (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | griego (el) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer decoder-only, mediante LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP. El entrenamiento usa learning rate 2e-4 con schedule coseno, 2 épocas, batch efectivo de 32 y precisión bfloat16, con longitud máxima de secuencia de 16.384 tokens. La pérdida se calcula únicamente sobre los tokens del asistente, empleando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (`enable_thinking=False`) y entropía cruzada lineal fusionada.

Los datos provienen del snapshot del registro descargado el 1-2 de octubre de 2026 (registros actualizados entre el 26 de junio y el 1 de octubre de 2026). Los textos se dividieron por temas y se convirtieron en diálogos o pares pregunta-respuesta mediante plantillas, sin usar un LLM para generar las respuestas: 90.145 registros que cubren los 4.407 procedimientos. El adaptador `holdout/` se entrena con la configuración `json-train` (4.187 procedimientos) y excluye los 220 procedimientos del split de evaluación. No se documenta en la información disponible el uso de RLHF o DPO; el ajuste es supervisado sobre tokens del asistente.

## Capacidades

- Generación de texto conversacional en griego orientada a pregunta-respuesta sobre procedimientos administrativos.
- Respuesta cerrada (closed-book) sobre el dominio: reproduce el registro y el formato de las fichas del registro Mitos.
- Respuesta aumentada con recuperación (RAG): acepta un bloque de contextos en el mensaje de usuario y responde usando solo esa información, con instrucción explícita de admitir cuando los datos no bastan.
- Reproducción de la estructura de las entradas del registro (documentos requeridos, plazos, importes, pasos), con respuestas más largas que las de un RAG genérico.
- Manejo de conversaciones multi-turno mediante la plantilla de chat de Qwen3.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al griego para el dominio adaptado (el modelo base Qwen3 es multilingüe, pero el ajuste está especializado en griego).

## Casos de uso

- Atención al ciudadano sobre trámites: el modelo responde en griego a preguntas sobre procedimientos concretos del registro Mitos, con la estructura de la ficha oficial (documentos, plazos, pasos), adecuado para un asistente de primera línea que derive al ciudadano a la fuente oficial.
- Búsqueda aumentada en portales de administración: integrado en un pipeline RAG que recupere fragmentos de las fichas y los inserte en el prompt de recuperación documentado, el adaptador mejora la recall de hechos clave respecto al modelo base (0,502 frente a 0,405 en la configuración RAG por campos).
- Generación de borradores de respuestas para funcionarios: el modelo produce respuestas con el registro y formato del dominio que un empleado público puede revisar y corregir antes de enviarlas, reduciendo el tiempo de redacción.
- Investigación sobre QA en administración pública: la pareja de adaptadores (raíz y `holdout/`) permite reproducir la evaluación del artículo sobre 1.933 preguntas con métricas sin juez automático.
- Evaluación comparativa de estrategias RAG: el modelo sirve como componente fijo para medir el efecto de distintas granularidades de recuperación (campos, ventanas, procedimientos completos) sobre la calidad de la respuesta.
- Prototipado de asistentes verticales con LoRA: el repositorio documenta la receta completa (rank, alpha, learning rate, épocas, plantilla de chat) para replicar el ajuste en otros registros administrativos o dominios con datos estructurados.
- Normalización de consultas ciudadanas: dado que el modelo aprende el vocabulario y la estructura del registro, puede usarse para reescribir preguntas libres en términos alineados con las fichas antes de pasarlas a un recuperador.

## Benchmarks y rendimiento

Evaluación del adaptador `holdout/` sobre 1.933 preguntas, con métricas sin juez automático (recall de hechos clave y F1 de tokens):

| Sistema | Recall de hechos clave (base) | Recall de hechos clave (este modelo) | F1 de tokens (este modelo) | Palabras (este modelo) |
|---|---|---|---|---|
| Closed-book | 0,051 | 0,136 | 0,179 | 112 |
| RAG (fragmentos por campo) | 0,405 | 0,502 | 0,401 | 61 |
| RAG-split (ventanas) | 0,239 | 0,334 | 0,319 | 67 |
| RAG-process (procedimientos completos) | 0,240 | 0,321 | 0,270 | 98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en el repositorio; la inferencia requiere cargar el modelo base Qwen3-14B completo en bfloat16, aproximadamente 28 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S o varias RTX 4090 con paralelismo de tensor. Una sola RTX 4090 (24 GB) no basta en bfloat16.
- En GPU de consumo: cabe en una RTX 4090 o RTX 3090 si se cuantiza el modelo base a 8 bits (unos 14-16 GB) o a 4 bits (unos 8-10 GB), aunque la información disponible no documenta cuantizaciones probadas para este adaptador.
- Despliegue: la model card solo documenta el uso con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; vLLM soporta adaptadores LoRA, pero su compatibilidad con este adaptador no está verificada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mitos-Qwen3-14B-Process-LoRA | 14.000 M (base) + LoRA | 16.384 tokens de entrenamiento | QA sobre registro administrativo griego | CC BY-SA 4.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-14B (base) | 14.000 M | contexto nativo de Qwen3 (no disponible aquí) | LLM generalista multilingüe | Apache 2.0 | Hugging Face |
| Mitos-Qwen3-14B-Process (modelo fusionado) | 14.000 M | 16.384 tokens de entrenamiento | QA sobre registro administrativo griego, pesos fusionados | CC BY-SA 4.0 | Hugging Face |

No se dispone en la información proporcionada de otros adaptadores o modelos comparables específicos para QA sobre el registro Mitos ni de métricas de modelos de la misma categoría (QA administrativo en griego) que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no tienen autoridad jurídica y el registro cambia; un sistema desplegado debe mostrar la fuente, la fecha de recuperación y el enlace al procedimiento oficial.
- En modo cerrado (closed-book) el modelo aprende el registro y el formato del dominio pero apenas los hechos: la recall de hechos clave se queda en 0,136. La recuperación aporta la mayor parte de la precisión.
- Puede afirmar datos concretos erróneos (importes, plazos, documentos requeridos) con apariencia de corrección.
- Los modelos pequeños a veces degeneran en bucles de repetición que llegan al límite de tokens; en producción conviene usar penalización de repetición o una regla de parada.
- Los datos de entrenamiento son sintéticos o generados con plantillas a partir de un único snapshot del registro y pueden reproducir errores y frases del generador.
- El propio registro no garantiza la exhaustividad ni la corrección de su contenido (términos de uso de mitos.gov.gr, A.6), por lo que el modelo tampoco puede hacerlo. Hay que verificar cada respuesta contra el procedimiento en vivo en `https://id.mitos.gov.gr/<Mitos ID>`.
- Los datos son un snapshot (descargado el 1-2 de octubre de 2026) y los procedimientos cambian: el modelo queda desactualizado con el tiempo.
- No evaluar el adaptador de la raíz sobre el split `unseen` del benchmark: ha visto esos procedimientos. Para evaluación y reproducción debe usarse `holdout/`.
- El modelo se entrenó sin system prompt y con el razonamiento desactivado; hay que usar la plantilla de chat de Qwen3 y colocar la pregunta o el prompt de recuperación en el mensaje de usuario.
- Licencia CC BY-SA 4.0: impone condiciones de atribución y compartir igual para obras derivadas; conviene revisar su compatibilidad con el uso comercial previsto. El modelo base Qwen3 es Apache 2.0.
- El ajuste está especializado en griego; el rendimiento en otros idiomas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-14B-Process-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-14B-Process
- Dataset de entrenamiento: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Registro Nacional de Procedimientos Administrativos (Mitos): https://mitos.gov.gr
- API de datos abiertos del registro: https://api.mitos.gov.gr/info
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Consulta de procedimientos por ID: https://id.mitos.gov.gr/

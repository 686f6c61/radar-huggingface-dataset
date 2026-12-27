# GMAX-MINI/gmax-mini-2b

## Resumen

GMAX-Mini 2B es un modelo de generacion de texto conversacional especializado en arabe egipcio coloquial, desarrollado por el usuario GMAX-MINI (Abdo) mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B-Base. El modelo esta orientado a conversaciones tecnicas en arabe dialectal egipcio, con especial enfasis en preguntas y respuestas de programacion en seis lenguajes (Python, JavaScript, PHP, Java, C++ y SQL) ademas de desarrollo web y backend.

El modelo resuelve un nicho concreto: la falta de asistentes de codigo que respondan de forma natural en arabe egipcio coloquial en lugar de arabe estandar moderno (MSA) o ingles. Incluye en su entrenamiento datos de identidad, conversaciones multi-turno con correcciones y rechazos, y respuestas factuales breves. Con aproximadamente 2.270 millones de parametros en el modelo base y una ventana de contexto efectiva limitada segun el propio autor, se distribuye en formatos bf16 safetensors y GGUF cuantizado (Q8_0 y Q4_K_M), lo que permite su ejecucion en CPU o en GPU de consumo.

Su relevancia actual radica en que demuestra un flujo completo de ajuste fino de bajo coste (35 minutos en 2x Tesla T4) para adaptar un modelo base pequeno a un dialecto y dominio especificos, con licencia Apache-2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.5-2B-Base (con proyecciones de atencion hibrida segun la model card); ajuste fino con LoRA |
| Parametros totales | 2,27B en el modelo base (1.898.644.288 segun la model card); 16.819.200 parametros entrenables en el adaptador LoRA (0,886 %) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | No especificada de forma explicita; el entrenamiento uso max sequence length 1024 y el autor recomienda mantener los prompts por debajo de unos pocos miles de tokens; ~6 GB de VRAM a 4k de contexto segun la model card |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q8_0 (8 bits), GGUF Q4_K_M (4 bits K-quant) |
| Idiomas soportados | arabe (egipcio coloquial; arabe estandar moderno limitado) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, adaptador LoRA separado en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base (2,27B de parametros, licencia Apache-2.0) y se ajusta mediante LoRA SFT con rango 16, alpha 32 y dropout 0,05, aplicado a todas las proyecciones lineales (q/k/v/o, gate/up/down y las proyecciones de atencion hibrida del modelo base). Los parametros entrenables ascienden a 16.819.200 de 1.898.644.288 (0,886 %). El entrenamiento se realizo en 2x Tesla T4 de 16 GB en Kaggle, en fp16 con autocast y GradScaler, gradient checkpointing y longitud maxima de secuencia de 1024 tokens.

El conjunto de datos consta de 9.243 filas (804 reservadas para validacion, separadas por pregunta y dialogo para evitar fugas por parafrasis), todas en arabe egipcio coloquial sin MSA, e incluye: conversaciones coloquiales egipcias, preguntas y respuestas de programacion (Python, JavaScript, PHP, Java, C++, SQL), desarrollo web (HTML/CSS/JS), backend (FastAPI, Flask, Express, REST, auth, JWT, CORS), conversaciones multi-turno con seguimientos, correcciones y rechazos, filas de identidad y respuestas factuales breves. Se entrenaron 2 epocas con 578 pasos globales (289 por epoca) en 2.112,9 segundos (35 minutos 13 segundos). La perdida final de entrenamiento fue 0,1676, y las perdidas de validacion fueron 0,4707 en la epoca 1 y 0,3139 en la epoca 2 (mejor checkpoint, el distribuido). La caida de la perdida de validacion en la segunda epoca indica ausencia de sobreajuste. Los informes detallados se encuentran en `eval/train_report.json` y `eval/test_v2.json`.

## Capacidades

- Generacion de texto conversacional en arabe egipcio coloquial, con respuestas breves y naturales.
- Escritura y explicacion de codigo en Python, JavaScript, PHP, Java, C++, SQL, HTML/CSS, FastAPI, Flask y Express.
- Explicaciones breves en arabe egipcio acompanando el codigo escrito en ingles.
- Conversaciones multi-turno tecnicas con seguimientos, correcciones y rechazos.
- Respuestas factuales breves.
- Coherencia de identidad: se identifica como GMAX-Mini y sabe que fue entrenado por Abdo.
- Soporte de plantilla de chat mediante `apply_chat_template` de Transformers.
- No dispone de tool calling, function calling, navegacion web ni memoria entre conversaciones (segun el autor).
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Asistencia a desarrolladores araboparlantes en programacion: el modelo responde dudas de Python, JavaScript, PHP, Java, C++ o SQL en arabe egipcio coloquial, lo que reduce la barrera idiomatica para desarrolladores que trabajan en dialecto egipcio. Es adecuado por su entrenamiento especifico en Q&A de programacion en esos seis lenguajes.
- Soporte tecnico de backend en dialecto local: puede ayudar con dudas sobre FastAPI, Flask, Express, REST, autenticacion, JWT y CORS en conversaciones multi-turno, gracias a los datos de backend incluidos en el entrenamiento.
- Chatbot de atencion al cliente en arabe egipcio: al estar entrenado exclusivamente en arabe egipcio coloquial, produce respuestas naturales para usuarios de Egipto; es adecuado para despliegues en CPU o GPU de 4-6 GB usando el GGUF Q4_K_M (1,3 GB de archivo, ~2 GB de RAM).
- Prototipado rapido de asistentes conversacionales: la disponibilidad de GGUF Q4_K_M y Q8_0 permite ejecutarlo con llama.cpp, Ollama o LM Studio en portatiles, util para validar la experiencia de usuario antes de invertir en modelos mayores.
- Generacion de snippets web (HTML/CSS/JS): util para tareas sencillas de maquetacion o scripting en un contexto conversacional en arabe egipcio.
- Educacion y tutoria tecnica en dialecto egipcio: puede explicar conceptos basicos de programacion con un tono coloquial, aprovechando su entrenamiento en conversaciones con correcciones y seguimientos.
- Ajuste fino adicional: el repositorio incluye `lora_adapter/` con el adaptador LoRA independiente, lo que permite continuar el entrenamiento o adaptarlo a un dominio concreto sin partir del modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento y validacion: perdida final de entrenamiento 0,1676, perdida de validacion 0,4707 (epoca 1) y 0,3139 (epoca 2, mejor checkpoint).

## Requisitos de hardware

- VRAM/RAM en bf16 (safetensors): ~4,6 GB de pesos; ~6 GB de VRAM a 4k de contexto segun la model card.
- VRAM/RAM en GGUF Q8_0: archivo de 2,0 GB; ~3 GB de RAM para ejecucion.
- VRAM/RAM en GGUF Q4_K_M: archivo de 1,3 GB; ~2 GB de RAM para ejecucion.
- GPU recomendadas: el autor verifico el entrenamiento en 2x Tesla T4 de 16 GB; para inferencia en bf16 se recomienda una GPU con al menos 6 GB de VRAM (por ejemplo RTX 3060 6 GB o superior). En GGUF Q4_K_M cabe en cualquier GPU de consumo con 2-4 GB de VRAM o incluso en CPU.
- Cabe en GPU de consumo: si, en GPUs de 4-6 GB usando la cuantizacion Q4_K_M o Q8_0.
- Opciones de despliegue: Transformers, vLLM, TGI (para el bf16 safetensors); llama.cpp, Ollama y LM Studio (para los GGUF). El autor sugiere bf16 para vLLM o reentrenamiento y Q4_K_M para CPU o GPU de 4-6 GB.
- Latencia y throughput estimados: no disponible. El entrenamiento completo (2 epocas, 578 pasos) tardo 2.112,9 s en 2x T4, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GMAX-Mini 2B | ~2,27B (base) | No especificado; entrenado a 1024 tokens | Arabe egipcio coloquial, ingles | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.5-2B-Base | 2,27B | No disponible en la informacion proporcionada | Multilingue (segun modelo base) | Apache-2.0 | Hugging Face |
| Alternativas 2B especializadas en arabe egipcio | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3.5-2B-Base es el punto de comparacion directo, pero no se dispone en la informacion proporcionada de otros modelos comparables en el nicho de arabe egipcio coloquial ni de sus metricas.

## Limitaciones y advertencias

- Con 2B de parametros es mas debil que modelos grandes en razonamiento largo, matematicas y hechos poco conocidos.
- Entrenado con datos de una sola persona; el estilo y vocabulario son deliberadamente estrechos.
- Las respuestas factuales breves pueden estar desactualizadas o ser incorrectas; hay que verificar cualquier informacion critica.
- No tiene herramientas (tool calling), no navega por web y no tiene memoria entre conversaciones.
- El arabe es egipcio coloquial; la salida en arabe estandar moderno (MSA) es limitada.
- El contexto largo no es su punto fuerte; el autor recomienda mantener los prompts por debajo de unos pocos miles de tokens.
- La licencia Apache-2.0 permite uso comercial, pero esta heredada del modelo base y no hay restricciones adicionales indicadas en la model card.
- El modelo reporta solo 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que la comunidad de usuarios y la validacion externa son practicamente inexistentes.
- Los resultados de evaluacion provienen solo de perdida de validacion y generaciones de prueba del propio autor; no hay benchmarks estandar que permitan comparar con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/GMAX-MINI/gmax-mini-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Informes de evaluacion en el repositorio: `eval/train_report.json` y `eval/test_v2.json`
- Adaptador LoRA separado: `lora_adapter/` dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.

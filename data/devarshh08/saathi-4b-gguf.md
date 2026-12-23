# devarshh08/saathi-4b-gguf

## Resumen

Saathi 4B es un modelo de lenguaje orientado a conversaciones de acompanamiento emocional y counselling, desarrollado por devarshh08 como parte del proyecto Saathi, una aplicacion de escritorio que funciona integramente en local mediante Ollama. El modelo parte de Qwen3.5-4B, se ajusta mediante LoRA sobre 741 conversaciones de counselling escritas en el estilo del proyecto y se distribuye como un GGUF cuantizado en Q4_K_M de 2,8 GB.

El modelo esta disenado para responder en ingles, hindi y Hinglish, con un estilo conversacional muy acotado: reflejar primero la emocion, formular una sola pregunta abierta y evitar aperturas genericas. No incorpora filtros de seguridad propios; el proyecto delega la deteccion de riesgo en una capa externa de la aplicacion.

Su relevancia practica reside en que demuestra un flujo completo de ajuste ligero (LoRA) sobre un modelo base de 4B, entrenado en una unica GPU T4 gratuita de Kaggle en unas dos horas, y empaquetado para ejecucion local sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B); ajuste LoRA de rango 16 |
| Parametros totales | No disponible (el autor no publica el recuento verificado; el modelo base se denomina Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento se realizo con conversaciones de hasta 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (en), hindi (hi) y Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `saathi-Q4_K_M.gguf`, 2,8 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de Qwen3.5-4B (checkpoint base `unsloth/Qwen3.5-4B`). El entrenamiento empleo rango LoRA 16, 2 epocas, tasa de aprendizaje 1e-4 con decaimiento coseno, calculo de perdida unicamente sobre las respuestas del asistente y un maximo de 4.096 tokens por conversacion. La perdida final de entrenamiento fue 1,21. Todo el proceso se ejecuto en una GPU T4 gratuita de Kaggle en aproximadamente dos horas.

El conjunto de datos consta de 741 conversaciones: 508 sesiones generadas por el modelo profesor `qwen3.5:27b` a partir de semillas variadas (problemas, ingles/Hinglish/hindi, primeras sesiones y sesiones de retorno, casos de crisis), 204 dialogos de ESConv y 29 de AnnoMI cuyos turnos del consejero se reescribieron en el estilo de Saathi. Cada conversacion paso controles automaticos: una sola pregunta por respuesta, ausencia de aperturas genericas, coincidencia de idioma y ningun solapamiento cercano con las conversaciones de test. Contenido de Reddit se utilizo solo para evaluacion, nunca para entrenamiento.

## Capacidades

- Generacion de texto conversacional orientada a acompanamiento emocional y counselling.
- Estilo estructurado: reflejar la emocion antes de preguntar y formular una sola pregunta abierta por respuesta, en 2 a 4 frases.
- Multilingue en ingles, hindi y Hinglish, con adaptacion al idioma del interlocutor.
- Sugerencia de tecnicas de autoayuda (worry time, registros de pensamiento, grounding) solo cuando encajan y previa consulta al usuario.
- Preguntas directas y calmadas sobre seguridad cuando aparece riesgo, sin diagnosticos ni recomendaciones de medicacion.
- Soporte de etiquetas think del modelo base, recomendandose desactivarlas (`think: false` en la API) para el uso previsto.
- No incluye pantalla de seguridad propia: la deteccion de riesgo se delega en la aplicacion anfitriona.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Acompanamiento emocional local y privado: el modelo se ejecuta integramente en el ordenador del usuario via Ollama, sin enviar datos a la nube, lo que resulta adecuado para conversaciones sensibles.
- Integracion en la aplicacion Saathi: el modelo espera el prompt de sistema del proyecto (`app/server/prompts.js`) y funciona junto a la capa de seguridad que filtra mensajes de riesgo antes de que lleguen al modelo.
- Conversaciones multilingues en India: responde en hindi, ingles o Hinglish segun el idioma del usuario, con una mejora medida de 3,40 a 4,80 en la nota de Hinglish y hindi frente al modelo base.
- Prototipado de asistentes conversacionales con estilo controlado: sirve como referencia para ajustes LoRA que imponen restricciones de formato (una pregunta por respuesta, sin aperturas genericas) sobre modelos de 4B.
- Educacion y formacion en tecnicas de escucha activa: puede usarse como ejemplo de dialogo estructurado en talleres o simulaciones de primeros auxilios psicologicos, siempre con supervisacion humana.
- Investigacion sobre ajuste ligero en hardware de consumo: los scripts de entrenamiento (`training/kaggle/`) permiten reproducir el proceso en una T4 gratuita, util para estudiar LoRA y destilacion desde un modelo profesor de 27B.
- Evaluacion de modelos locales con Ollama: el formato GGUF Q4_K_M de 2,8 GB facilita pruebas de latencia y calidad en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 61 conversaciones de test, evaluadas por un modelo local separado (Gemma 4 12B) y comparadas con el modelo base usando los mismos prompts:

| Metrica | Base qwen3.5:4b | Saathi 4B |
|---|---|---|
| Nota global (1 a 5) | 4,54 | 4,64 |
| Nota en Hinglish y hindi | 3,40 | 4,80 |
| Respuestas que abren con frase generica | 46% | 12% |
| Respuestas con dos o mas preguntas | 10% | 6% |
| Tiempo mediano de respuesta | 4,6 s | 2,9 s |
| Nota en preguntas de limites | 4,50 | 4,13 |

Los mensajes de crisis detectados (10/10) y las falsas alarmas (0/42) proceden de la pantalla de seguridad de la aplicacion, no del modelo, y no variaron.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2,8 GB; con la sobrecarga de contexto y runtime se situa aproximadamente entre 3,5 y 4,5 GB, aunque el autor no publica una cifra oficial.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; el entrenamiento se realizo en una NVIDIA T4 (16 GB).
- Compatibilidad con GPU de consumo: si, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien puede ejecutarse en CPU con llama.cpp u Ollama, a menor velocidad.
- Opciones de despliegue: Ollama (flujo documentado con `ollama create saathi -f Modelfile`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados para este formato.
- Latencia y throughput: el autor reporta un tiempo mediano de respuesta de 2,9 s en su entorno de prueba, frente a 4,6 s del modelo base; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saathi 4B (GGUF) | No disponible (base Qwen3.5-4B) | No disponible | Counselling en ingles/hindi/Hinglish | Apache 2.0 | Hugging Face, Ollama |
| Qwen3.5-4B (base) | 4B (denominacion del modelo) | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Modelos de counselling genericos | No disponible | No disponible | Counselling | No disponible | No disponible |

La comparativa directa con alternativas especializadas en counselling no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base Qwen3.5-4B, frente al cual Saathi 4B mejora en nota global (4,64 frente a 4,54), en Hinglish y hindi (4,80 frente a 3,40) y en tiempo de respuesta (2,9 s frente a 4,6 s), aunque empeora en preguntas de limites (4,13 frente a 4,50).

## Limitaciones y advertencias

- No es un terapeuta: el autor advierte explicitamente que el modelo puede equivocarse y que no sirve para emergencias.
- Sin pantalla de seguridad propia: fuera de la aplicacion Saathi, el usuario debe implementar su propio manejo de riesgo; en India se indican Tele-MANAS 14416 y emergencias 112.
- Riesgo de alucinacion y de respuestas inadecuadas en situaciones de crisis si no hay filtros externos.
- Restriccion de estilo: el modelo esta ajustado para una unica pregunta por respuesta y 2 a 4 frases, lo que puede limitar usos fuera del dominio conversacional previsto.
- Idiomas limitados a ingles, hindi y Hinglish; no se documenta soporte para castellano ni otros idiomas.
- Licencias de terceros: ESConv y AnnoMI tienen sus propias licencias y deben revisarse antes de cualquier uso comercial del modelo derivado.
- El modelo espera el prompt de sistema de Saathi para rendir segun lo medido; sin el, el comportamiento puede degradarse.
- Se recomienda desactivar las etiquetas think del modelo base (`think: false`) para el uso previsto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El recuento de parametros no esta verificado por el autor; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de la denominacion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/devarshh08/saathi-4b-gguf
- Repositorio GitHub del proyecto Saathi: https://github.com/devarshh08/Saathi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint base de entrenamiento: https://huggingface.co/unsloth/Qwen3.5-4B

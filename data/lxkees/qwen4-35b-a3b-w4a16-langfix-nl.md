# lxkees/Qwen4-35B-A3B-W4A16-langfix-nl

## Resumen

Qwen4-35B-A3B-W4A16-langfix-nl es un fine-tune en neerlandes del checkpoint cuantizado W4A16 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo publica el usuario lxkees sobre el modelo base ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound, que a su vez deriva del Qwen4-35B-A3B oficial de Qwen. El objetivo concreto es corregir la fuga de texto en alfabetos no latinos (chino, cirilico, arabe) y de palabras en ingles dentro de respuestas en neerlandes, un problema documentado en el issue QwenLM/Qwen4#15 del repositorio oficial.

El ajuste se hizo con LoRA fusionado sobre la cabeza de salida (lm_head) y sobre los MLPs de expertos compartidos de todas las capas, manteniendo intacto el resto del modelo: expertos enrutados en INT4, atencion y DeltaNet en INT4, tabla PLE en FP8 y capa MTP. Segun la evaluacion del autor, los errores graves en neerlandes bajan de 10,14 a 6,75 por cada 1.000 palabras, las palabras en ingles innecesarias caen de 3,49 a 0,52 y las respuestas con fuga de alfabeto extranjero pasan de 68 a 7 sobre 180. La relevancia practica es clara: permite desplegar un MoE de 35B en una sola GPU de 24 GB con calidad linguistica aceptable en neerlandes sin perder las capacidades de agente y razonamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion) y capa MTP |
| Parametros totales | 35B (segun nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun nombre del modelo; no disponible como dato verificado) |
| Longitud de contexto | No disponible (el autor indica que es la misma que el modelo base) |
| Tipos de cuantizacion | INT4 W4A16 en expertos enrutados y atencion, FP8 en tabla PLE, BF16 en expertos compartidos |
| Idiomas soportados | nl, en, de, fr, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, formato compressed-tensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: expertos enrutados cuantizados a INT4 con activaciones en 16 bits (W4A16), atencion hibrida que combina DeltaNet con atencion clasica, una tabla de embeddings n-gram PLE en FP8 y una capa de prediccion multi-token (MTP) para decodificacion especulativa. El checkpoint base de ultimaterex aplica AutoRound para la cuantizacion W4A16, lo que permite cargar el modelo en una GPU de 24 GB.

El fine-tune de lxkees fusiona dos LoRA: uno de rango 37 sobre lm_head procedente de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3, y otro de rango 64 sobre los MLPs de expertos compartidos (gate, up, down) de todas las capas en BF16. El entrenamiento se hizo en una Intel Arc Pro B60 de 24 GB en varias rondas: autodestilacion con filtro de tokens que penaliza alfabetos extranjeros y palabras funcionales en ingles fuera de codigo; correcciones generadas por Gemma 4 12B filtradas por un juez; prompts sinteticos de asistente de codigo para forzar el seguimiento del idioma de la pregunta; trayectorias de agente sobre 40 tareas de programacion sinteticas en Java, C, C++ y Python; y anclas de divergencia KL frente al modelo sin modificar para evitar regresiones en uso de herramientas y razonamiento. Todos los datos de entrenamiento son sinteticos o generados por modelos Apache 2.0, y no se publican.

## Capacidades

- Generacion de texto en neerlandes, ingles, aleman, frances, espanol e italiano.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) heredado del modelo base.
- Generacion de codigo en Java, C, C++ y Python, con soporte para tareas de agente multi-archivo.
- Tool calling y function calling, con trayectorias de agente verificadas sobre repositorios publicos (provectus/kafka-ui) y proyectos sinteticos.
- Seguimiento del idioma de la pregunta: responde en el idioma del usuario aunque el contexto del proyecto este en otro idioma.
- Reduccion de fuga de alfabetos no latinos y de palabras en ingles dentro de prosa en neerlandes.
- Capacidades multilingues secundarias en aleman, frances, italiano, espanol e ingles, con mejoras menores respecto al base.
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint.

## Casos de uso

- Atencion al cliente en neerlandes: el modelo mantiene conversaciones multi-turno en neerlandes limpio, sin mezclar terminos en ingles ni caracteres de otros alfabetos, lo que reduce quejas de usuarios y revisiones manuales.
- Generacion de codigo en produccion: soporta tool calling y trayectorias de agente multi-archivo, por lo que puede integrarse en pipelines de CI/CD para resolver tareas de programacion con tests ocultos (11,6 de media sobre 13 en la evaluacion del autor).
- Documentacion tecnica en neerlandes: redaccion de guias y manuales con terminologia tecnica consistente, aprovechando la reduccion de calcos y palabras inventadas (1,76 por 1.000 palabras frente a 2,06 del base).
- Asistente de programacion bilingue: responde en el idioma de la pregunta aunque el contexto del proyecto este en otro idioma, util en equipos neerlandeses que trabajan con repositorios en ingles.
- Despliegue en una sola GPU de 24 GB: al estar cuantizado a W4A16, cabe en tarjetas consumer de gama alta o en GPUs de centro de datos de un solo slot, con vLLM y cache KV en NVFP4.
- Razonamiento con modo de pensamiento: tareas de analisis y resolucion de problemas en neerlandes con trazas de razonamiento, manteniendo el rendimiento del base (142 de 144 en el conjunto de razonamiento dificil).
- Traduccion y localizacion tecnica: generacion de contenido en aleman, frances e italiano con menos caracteres extranjeros que el modelo original, aunque la mejora en espanol e ingles es menor o nula.

## Benchmarks y rendimiento

Evaluacion del autor con el mismo servidor y configuracion (vLLM, MTP 1, cache KV NVFP4) para ambas columnas. "Original" es el checkpoint de ultimaterex.

| Metrica | Original | Este modelo |
|---|---|---|
| Errores graves en neerlandes por 1k palabras (↓) | 10,14 | 6,75 |
| Ingles innecesario por 1k palabras (↓) | 3,49 | 0,52 |
| Palabras inventadas por 1k palabras (↓) | 2,06 | 1,76 |
| Respuestas sin ningun error (de 30) | 3 | 7 |
| Revision ciega: victorias en neerlandes (de 60) | 12 | 48 |
| Revision ciega: victorias en contenido tecnico (de 60) | 24 | 19 |
| Fuga de alfabeto extranjero en 180 respuestas (↓) | 68 | 7 |
| Palabras filtradas por 1k palabras (↓) | 22,4 | 1,49 |
| Tarea de agente Python multi-archivo (de 13) | 9,7 | 11,6 |
| Tareas de agente en neerlandes no vistas (de 126) | 118 | 126 |
| Razonamiento dificil (de 144) | 143 | 142 |

Revision ciega por idioma (este modelo – original – empate, 40 pares, 8 por idioma):

| Idioma | Global | Solo idioma |
|---|---|---|
| Aleman | 7–1–0 | 5–1–2 |
| Frances | 5–3–0 | 4–4–0 |
| Italiano | 5–3–0 | 6–1–1 |
| Espanol | 3–5–0 | 3–3–2 |
| Ingles | 2–6–0 | 0–0–8 |

## Requisitos de hardware

- VRAM estimada: el modelo esta disenado para caber en una sola GPU de 24 GB (W4A16), segun el autor; el tamano del repo es de 42,3 GB, por lo que la carga completa requiere mas memoria que la inferencia cuantizada.
- GPU recomendadas: Intel Arc Pro B60 de 24 GB (usada en el entrenamiento), NVIDIA RTX 4090 de 24 GB, A100 40/80 GB, H100.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con la cuantizacion W4A16 y cache KV en NVFP4.
- Opciones de despliegue: vLLM (soporte explicito en los tags y en la evaluacion), compatible con compressed-tensors; no se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que la velocidad y el uso de memoria son identicos al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |
| lxkees/Qwen4-35B-A3B-W4A16-langfix-nl | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |

Frente al modelo oficial y al checkpoint de ultimaterex, este fine-tune mantiene parametros, contexto y licencia, y mejora la calidad en neerlandes y la ausencia de fuga de alfabetos extranjeros, con un ligero retroceso en contenido tecnico en revision ciega (19 frente a 24) y en espanol e ingles. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base presenta fuga de alfabetos no latinos y palabras en ingles en respuestas no inglesas; este checkpoint la reduce pero no la elimina (7 de 180 respuestas con fuga).
- La revision ciega muestra un retroceso en contenido tecnico frente al original (19 frente a 24 victorias) y en espanol (3–5–0) e ingles (2–6–0).
- La evaluacion se hizo con un juez LLM (Claude) y muestras pequenas (30-60 respuestas por metrica), por lo que los resultados tienen margen de error.
- Los datos de entrenamiento no se publican, lo que dificulta la reproducibilidad.
- El autor advierte de que las respuestas en ingles son mas debiles en contenido que en el modelo original.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni longitud de contexto verificada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint de ultimaterex deben cumplir tambien sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lxkees/Qwen4-35B-A3B-W4A16-langfix-nl
- Modelo base: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue fusionado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Issue sobre fuga de idioma: https://github.com/QwenLM/Qwen4/issues/15
- Repositorio QwenLM/Qwen4: https://github.com/QwenLM/Qwen4

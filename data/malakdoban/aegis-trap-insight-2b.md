# MalakDoban/aegis-trap-insight-2b

## Resumen

Aegis-Trap insight 2B es un modelo derivado de Qwen/Qwen3.5-2B mediante ajuste fino con LoRA, publicado por el usuario MalakDoban como parte del proyecto de graduacion Aegis-Trap. Su proposito es acotado y muy especifico: dada una linea de comando de shell, devuelve un objeto JSON con cuatro campos (intent, effect, stage y danger) que describen la intencion del comando, su efecto, la tactica MITRE ATT&CK asociada y un nivel de peligro.

El modelo se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (fichero `model-Q4_K_M.gguf`, 1,3 GB de repositorio) y esta pensado para ejecutarse con `llama-server` de llama.cpp con una ventana de contexto de 2048 tokens. Por su tamano (1.942.653.248 parametros) y su enfoque, encaja en el nicho de modelos pequenos especializados en analisis de comandos para honeypots y entornos de laboratorio de ciberseguridad.

Su relevancia es limitada pero clara: demuestra un caso de uso de modelos de ~2B ajustados para una tarea estructurada de seguridad, ejecutables en CPU o GPU de consumo. No obstante, el propio autor advierte de que se entreno con datos de laboratorio etiquetados por Claude y sin registros reales de atacantes, y que esta destinado exclusivamente a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (configuracion de ejemplo con `llama-server -c 2048`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`model-Q4_K_M.gguf`) |

Metadatos adicionales del Hub: SHA-256 del fichero `41AD93F1EB9D68BF53BA464637BC2F913CFA0029F312154C14EB817E340B4123`, tamano del repo 1,3 GB, 196 descargas, 0 likes, creado el 2026-12-20 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (licencia Apache-2.0) y se ajusta con LoRA para el proyecto Aegis-Trap. La model card no detalla hiperparametros del ajuste, numero de tokens de entrenamiento ni composicion del dataset; unicamente indica que los datos de entrenamiento son datos de laboratorio etiquetados por Claude, sin registros reales de atacantes.

La tarea de salida es estructurada: para cada linea de comando de shell, el modelo genera un objeto JSON con los campos `intent`, `effect`, `stage` (tactica MITRE ATT&CK) y `danger`. Segun la propia model card, el campo `danger` se eleva posteriormente mediante reglas de codigo despues de la respuesta del modelo, es decir, existe una capa determinista de post-procesado que complementa la salida del LLM. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO, etc.).

## Capacidades

- Analisis de lineas de comando de shell con salida JSON estructurada (intent, effect, stage, danger).
- Clasificacion de comandos segun tacticas MITRE ATT&CK.
- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Integracion con `llama-server` de llama.cpp mediante endpoint compatible con API de chat (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes multi-paso, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de comandos en honeypots: el modelo recibe la linea de shell capturada por un honeypot y devuelve un JSON con la intencion, el efecto y la tactica MITRE ATT&CK, lo que permite etiquetar y priorizar eventos sin intervencion humana.
- Enriquecimiento de alertas en un SIEM: integrar el endpoint de `llama-server` en un pipeline que enriquezca eventos de shell con los campos `intent`, `effect`, `stage` y `danger` antes de aplicar reglas de correlacion.
- Clasificacion de tacticas ATT&CK para formacion: usar el modelo en laboratorios docentes para que los estudiantes comparen el etiquetado automatico con el analisis manual de comandos.
- Filtrado previo de comandos sospechosos: desplegar el modelo en un entorno de analisis aislado para triaje rapido de comandos antes de enviarlos a analisis humano o a sandbox.
- Deteccion de comandos de reconocimiento y exfiltracion en entornos controlados: el campo `stage` permite agrupar comandos por tactica y construir reglas de deteccion sobre esa clasificacion.
- Prototipado de asistentes de analisis de seguridad: como base para un asistente conversacional que explique al analista que hace un comando y por que es peligroso, siempre con revision humana.
- Evaluacion de tecnicas de ajuste fino con LoRA sobre modelos de ~2B: el repositorio sirve como ejemplo reproducible de fine-tuning orientado a una tarea estructurada de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion Q4_K_M publicada (fichero de 1,3 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien cabe en CPU con llama.cpp.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 4 GB o mas.
- Opciones de despliegue: `llama-server` de llama.cpp (commit `63e22e63b` indicado por el autor, comando `llama-server -m model-Q4_K_M.gguf -c 2048 -np 1 --host 127.0.0.1 --port 8080`); al ser GGUF, tambien es compatible con otros runners de llama.cpp y con Ollama si se importa el fichero.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Aegis-Trap insight 2B | 1.942.653.248 | 2048 (configuracion de ejemplo) | Analisis de comandos shell con salida JSON y tacticas ATT&CK | Apache-2.0 | GGUF (Q4_K_M) |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | Modelo generalista conversacional | Apache-2.0 | safetensors (y derivados) |
| Modelos generalistas de ~2B (por ejemplo, Qwen, Llama, Gemma en ese rango) | ~2B | variable | Proposito general | variable | safetensors, GGUF |

La comparativa se limita al modelo base y a la categoria general de modelos de ~2B, ya que no se dispone de datos de benchmarks ni de otros modelos especializados en la misma tarea en la informacion proporcionada. La diferencia clave frente al modelo base es la especializacion en salida JSON estructurada para analisis de comandos y la cuantizacion Q4_K_M lista para usar.

## Limitaciones y advertencias

- Entrenado con datos de laboratorio etiquetados por Claude, sin registros reales de atacantes: el rendimiento en trafico real no esta validado.
- Los campos `intent` y `effect` pueden contener hechos incorrectos, segun advierte el propio autor.
- El campo `danger` se eleva mediante reglas de codigo despues de la respuesta del modelo, por lo que la clasificacion de peligro no es puramente del LLM.
- Destinado exclusivamente a investigacion y educacion segun la model card; no se recomienda su uso en produccion sin validacion adicional.
- Contexto de ejemplo limitado a 2048 tokens; no se especifica el contexto nativo del modelo base.
- Idiomas soportados no disponibles; no hay garantia de comportamiento multilingue.
- Licencia Apache-2.0: permite uso comercial, pero las limitaciones tecnicas y la falta de validacion con datos reales desaconsejan ese uso.
- Riesgo de alucinacion en la descripcion de comandos desconocidos o poco frecuentes.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en safetensors ni otras precisiones.
- Proyecto de graduacion con 196 descargas y 0 likes: ecosistema y soporte muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MalakDoban/aegis-trap-insight-2b
- Repositorio del proyecto Aegis_Trap: https://github.com/malakdoban25/Aegis_Trap
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

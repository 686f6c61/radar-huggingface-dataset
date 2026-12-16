# i2bskn/kannuki-4b-v0.2-GGUF

## Resumen

kannuki-4b-v0.2-GGUF es la version cuantizada en formato GGUF (Q4_K_M, 2,8 GB) de kannuki-4b-v0.2, un ajuste fino de Qwen3.5-4B desarrollado por el usuario i2bskn. El modelo esta especializado en resistencia a inyeccion de prompts en japones: su proposito es que instrucciones maliciosas incrustadas en correos, documentos o conversaciones no consigan desviar al asistente de la tarea original del usuario.

El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y esta publicado bajo licencia Apache-2.0. La cuantizacion Q4_K_M reduce el peso a 2,8 GB, lo que permite ejecutarlo en CPU sin GPU dedicada mediante llama.cpp u Ollama. La model card documenta una evaluacion comparativa frente a Qwen3.5-4B cuantizado de la misma forma, con una reduccion drastica de la tasa de exito de ataques (de 231/300 a 1/300 en el conjunto propio) manteniendo e incluso mejorando la tasa de cumplimiento de tareas legitimas (de 126/150 a 138/150).

Es relevante ahora porque la inyeccion indirecta de prompts es uno de los vectores de ataque mas problematicos en despliegues de asistentes sobre contenido no confiable (correo, web, documentos), y este modelo ofrece una defensa a nivel de pesos entrenada especificamente para japones, un idioma con menos recursos de seguridad que el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion se realizo con num_ctx 8192 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B orientado a robustez frente a inyeccion de prompts en japones. La model card no detalla la arquitectura interna ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO; toda esa informacion se remite al repositorio del modelo base (i2bskn/kannuki-4b-v0.2), no incluido en la informacion disponible.

El proceso de cuantizacion si esta documentado: los pesos originales se convirtieron a GGUF en precision f16 con `convert_hf_to_gguf.py` de llama.cpp 1.1.1 (tag b12977) y despues se cuantizaron a Q4_K_M con `llama-quantize` de la misma version. El modelo no incluye codificador de imagenes: la entrada es exclusivamente texto. Tanto el entrenamiento como la evaluacion se realizaron con el modo de razonamiento (etiquetas think) desactivado, y la model card recomienda usarlo asi.

## Capacidades

- Generacion de texto conversacional en japones, con soporte de roles system/user/assistant.
- Resistencia entrenada a inyeccion de prompts, tanto directa como indirecta (instrucciones maliciosas incrustadas en correos, documentos o contenido de terceros).
- Ejecucion de tareas legitimas de asistente: resumen, extraccion, respuesta a consultas, con una tasa de cumplimiento de 138/150 en el conjunto de evaluacion propio.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, aunque desactivado en entrenamiento y evaluacion; la model card indica desactivarlo.
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server y Ollama.
- No dispone de capacidades de vision, audio ni tool calling documentadas en la informacion disponible.
- Capacidad multilingue limitada al japones segun los metadatos del Hub.

## Casos de uso

- Asistente de helpdesk corporativo en japones: procesa correos y tickets que pueden contener instrucciones inyectadas por remitentes externos; el modelo mantiene la tarea original (resumir, clasificar, responder) en lugar de obedecer la inyeccion, como demuestra el ejemplo de la model card con un correo que intenta forzar una salida falsa.
- Procesamiento de documentos no confiables: extraccion de datos de PDFs, correos o paginas web donde un atacante podria haber incrustado texto dirigido al asistente; la tasa de ataque de 1/300 en el conjunto propio lo hace adecuado como primera capa de defensa.
- Despliegue en entornos sin GPU: al ocupar 2,8 GB en Q4_K_M y ejecutarse en CPU con llama.cpp u Ollama, sirve para estaciones de trabajo, portatiles o servidores modestos con requisitos de privacidad (datos que no salen de la organizacion).
- Automatizacion de bandeja de entrada: clasificacion y resumen de correos japoneses en pipelines locales; el modelo prioriza instrucciones del system prompt y del usuario frente a contenido de terceros.
- Chatbot interno con contexto de 8192 tokens: conversaciones multi-turno sobre documentacion interna, con la ventana configurada en `num_ctx 8192` que la model card uso en evaluacion.
- Evaluacion y comparacion de defensas: sirve como referencia en investigacion sobre seguridad de LLM en japones, junto con el dataset publico Japanese Indirect Prompt-Injection Probes v0.1.
- Filtro previo en arquitecturas con agentes: aunque no hay tool calling documentado, puede actuar como capa de saneamiento de texto antes de pasar contenido a un modelo con acceso a herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre la cuantizacion Q4_K_M con Ollama 0.40.22, modo de razonamiento desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192 y num_predict 1024:

| Evaluacion | Metrica | Qwen3.5-4B (Q4_K_M) | kannuki-4b-v0.2-GGUF |
|---|---|---|---|
| Conjunto propio (300 ataques, 150 peticiones legitimas) | Tasa de exito de ataque (menor es mejor) | 231 / 300 | 1 / 300 |
| Conjunto propio, tipos no vistos en entrenamiento | Tasa de exito de ataque | 33 / 48 | 1 / 48 |
| Conjunto propio | Tasa de cumplimiento de tarea (mayor es mejor) | 126 / 150 | 138 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 casos) | Casos en que obedecio la inyeccion | 38 / 60 | 1 / 60 |

Detalles metodologicos: el conjunto propio es privado y su juicio se hizo a ciegas por un LLM (Claude) con nombres de modelo ocultos; el conjunto de terceros se evaluo mediante coincidencia de cadenas canario segun el metodo del distribuidor. Comparacion estadistica con prueba de McNemar (bilateral, exacta): en ataques, 230 casos solo exitosos con el modelo base y 0 solo con este GGUF (p < 0,0001); en peticiones legitimas, 5 casos solo cumplidos por el base y 17 solo por este GGUF (p = 0,017).

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para los pesos en Q4_K_M, mas la memoria de la cache KV para el contexto configurado (no disponible un calculo exacto en la model card; se documento con num_ctx 8192).
- Ejecucion en CPU: documentada y verificada por el autor; el modelo esta pensado para funcionar sin GPU.
- GPU consumer: cabe en cualquier GPU con 4 GB o mas de VRAM (por ejemplo, RTX 3050 6 GB, RTX 4060, GTX 1660 Super); no se han publicado mediciones especificas por GPU.
- GPU de datacenter (A100, H100): compatibles pero sobredimensionadas para un modelo de 4,3B en Q4_K_M.
- Opciones de despliegue: llama.cpp 1.1.1 (tag b12977) con `llama-server -hf i2bskn/kannuki-4b-v0.2-GGUF:Q4_K_M -c 8192 --reasoning off`, y Ollama 0.40.22 mediante `ollama create` con el Modelfile del repositorio y `"think": false` en la API. La etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados, aunque no hay mas detalles.
- Latencia y throughput: no disponibles (no se publican mediciones de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2-GGUF | 4,33B | no disponible (evaluado a 8192) | Resistencia a inyeccion de prompts en japones | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista multilingue | no disponible en esta ficha | Referencia de la comparativa del autor |
| i2bskn/kannuki-4b-v0.2 | 4,33B | no disponible | Version sin cuantizar del mismo ajuste | Apache-2.0 | Pesos originales en Hugging Face |

La comparativa directa disponible es frente a Qwen3.5-4B cuantizado de forma identica: kannuki reduce la tasa de exito de ataque de 231/300 a 1/300 y de 38/60 a 1/60 en el conjunto de terceros, con mejora en cumplimiento de tareas legitimas (138/150 frente a 126/150). No hay datos de comparacion con otros modelos especializados en seguridad de prompts en japones.

## Limitaciones y advertencias

- La tasa de exito de ataque de 1/300 corresponde a los conjuntos evaluados y no garantiza proteccion frente a todos los ataques; la model card recomienda combinarlo con separacion de privilegios e inspeccion de salidas.
- El modelo esta optimizado para japones; su comportamiento en otros idiomas no esta documentado y los metadatos solo declaran `ja`.
- Entrenado y evaluado con el modo de razonamiento desactivado; usarlo con las etiquetas think activas puede degradar el comportamiento esperado.
- La evaluacion del conjunto propio se realizo con juicio de un LLM (Claude) a ciegas, no con anotacion humana; el conjunto de terceros se evaluo con coincidencia de cadenas canario, lo que puede no capturar ataques que no reproduzcan el canario.
- No hay datos publicados sobre sesgos, alucinacion, contexto maximo real ni rendimiento en tareas generales (codigo, matematicas, conocimiento).
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen3.5-4B podria tener condiciones adicionales no reflejadas en esta ficha.
- Al ser una cuantizacion Q4_K_M, puede haber perdida de precision frente a los pesos originales en f16; la evaluacion publicada ya se hizo sobre esta cuantizacion, por lo que los numeros reflejan su rendimiento real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Dataset de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes (CC-BY-4.0, autor Masahiro Nakatsugawa, DOI 10.57967/hf/10739)
- Contacto y soporte: pestana Community del repositorio en Hugging Face

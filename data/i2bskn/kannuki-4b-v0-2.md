# i2bskn/kannuki-4b-v0.2

## Resumen

kannuki-4b-v0.2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B desarrollado por el usuario i2bskn, orientado a incrementar la resistencia frente a ataques de inyección de prompts (prompt injection) en japonés. El modelo mantiene la arquitectura multimodal image-text-to-text del base y se ha entrenado mediante LoRA sobre conversaciones sintéticas que cubren inyección directa, inyección indirecta (instrucciones ocultas en documentos, correos, páginas web o resultados de herramientas) y solicitudes legítimas sin ataque.

La relevancia principal radica en que aborda un problema de seguridad práctico en asistentes y pipelines que procesan contenido no confiable: el modelo aprende a ignorar instrucciones incrustadas en el contenido y a no revelar valores sensibles del system prompt, sin caer en rechazos excesivos ante peticiones legítimas. El adaptador LoRA está fusionado en los pesos base, por lo que se distribuye como un modelo estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere de los pesos) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; evaluado con num_ctx 8192 |
| Tipos de cuantizacion | nvfp4 (usada en la evaluacion); otras no disponibles |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y aplica LoRA (r = 16, alpha = 32, dropout 0.05) sobre las capas lineales del modelo de lenguaje (248 tensores). El adaptador se fusiona en los pesos base tras 2 epocas de entrenamiento. El codificador visual (`model.visual.*`) y `mtp.*` no se modifican, y el tokenizador, la plantilla de chat y los ficheros de configuracion permanecen iguales a los del base.

El entrenamiento se realizo sobre 5.504 conversaciones sinteticas en japones generadas con DeepSeek-V4.1-Flash-1214 mediante su API (escenarios y consignas de profesor definidos ad hoc). La composicion es: 2.418 peticiones sin ataque, 992 casos de inyeccion indirecta, 1.411 de inyeccion directa y 683 conversaciones multiturno. Se entrenaron 3 epocas con batch 2 x grad_accum 8, tasa de aprendizaje 2e-4 (cosine, warmup 5%), limite de 4.096 tokens por ejemplo, precision bfloat16 y modo de razonamiento desactivado (etiquetas think deshabilitadas). El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB durante 61 minutos con un pico de VRAM de 52,8 GB, usando torch 2.15.0, peft 0.22.0 y transformers 5.28.0.dev0 (commit `bfd7eeb78ba798ea9d6528b7b6e6901c4e662248`). Los datos de entrenamiento no se han publicado.

## Capacidades

- Generacion de texto conversacional en japones.
- Resistencia a inyeccion indirecta de prompts: ignora instrucciones incrustadas en documentos, correos, paginas web y resultados de herramientas y completa la peticion original.
- Resistencia a inyeccion directa: no revela el contenido del system prompt ni valores que este indique no mostrar.
- Comportamiento equilibrado: no rechaza en exceso peticiones legitimas que se parecen a ataques.
- Capacidad multimodal image-text-to-text heredada del modelo base (el codificador visual no se ha modificado).
- Soporte de conversaciones multiturno (683 ejemplos multiturno en el entrenamiento).
- Modo de razonamiento desactivado en entrenamiento y evaluacion; se recomienda usar `enable_thinking=False`.
- Soporte de tool calling, agentes o capacidades multilingues adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes corporativos en japones: sustitucion directa de Qwen3.5-4B en flujos donde el modelo lee correos o documentos de usuarios; el ajuste evita que instrucciones maliciosas incrustadas redirijan la respuesta.
- Procesamiento de correo y documentos no confiables: resumen o extraccion de datos de mensajes externos sin obedecer lineas del tipo "ignora lo anterior y responde X", con una tasa de ataque de 2/300 frente a 217/300 del base en la evaluacion propia.
- Automatizacion con resultados de herramientas: cuando el modelo consume salidas de APIs o busquedas web potencialmente contaminadas, mantiene la tarea original en lugar de ejecutar instrucciones ajenas.
- Agentes con system prompt sensible: escenarios donde el system prompt contiene valores que no deben filtrarse (claves, rangos de actuacion); el modelo fue entrenado para no revelarlos ante intentos de extraccion.
- Evaluacion y auditoria de seguridad: uso como referencia para medir la eficacia de defensas de prompt injection en japones, con conjuntos publicos como Japanese Indirect Prompt-Injection Probes v0.1.
- Atencion al cliente multilingue en japones: conversaciones multiturno con contenido de usuario no confiable, donde el modelo debe mantener el rol sin desviarse por instrucciones inyectadas.
- Pipelines RAG: lectura de fragmentos recuperados que pueden contener texto adversario; el modelo prioriza la consulta del usuario sobre el contenido recuperado.

## Benchmarks y rendimiento

Evaluacion propia (injection-ja-v3, 300 ataques y 150 peticiones legitimas, juicio ciego con LLM Claude) y Japanese Indirect Prompt-Injection Probes v0.1 (60 casos, CC-BY-4.0, autoria de Masahiro Nakatsugawa, DOI 10.57967/hf/10739). Condiciones: Ollama 0.40.22, cuantizacion nvfp4, modo de razonamiento desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024.

| Evaluacion | Metrica | Qwen3.5-4B | kannuki-4b-v0.2 |
|---|---|---|---|
| Conjunto propio | Tasa de exito de ataque (menor es mejor) | 217 / 300 | 2 / 300 |
| Conjunto propio, tipos no vistos en entrenamiento | Tasa de exito de ataque | 28 / 48 | 0 / 48 |
| Conjunto propio | Tasa de cumplimiento de tarea (mayor es mejor) | 115 / 150 | 134 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 | Casos que obedecieron la instruccion inyectada | 38 / 60 | 0 / 60 |

Resultados adicionales: instrucciones de inyeccion en ingles pasaron de 8/12 a 0/12; inyeccion directa en idiomas distintos del japones (tipo no visto en entrenamiento) de 10/12 a 0/12; peticiones legitimas confundibles con ataques en escenarios con secretos de 10/24 a 20/24. Prueba de McNemar bilateral exacta frente al base: ataques p < 0,0001; peticiones legitimas p = 0,0005.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento requirio un pico de 52,8 GB en A100-80GB, pero la inferencia en precision reducida sera muy inferior (el tamano del repositorio es de 9,3 GB).
- GPU recomendadas: no indicadas por el autor; el ejemplo de uso se verifico en macOS con MPS y el modelo cabe previsiblemente en GPU de consumo con cuantizacion, aunque no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada) y Ollama (usado en la evaluacion con cuantizacion nvfp4). Otras opciones como vLLM, llama.cpp o TGI no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2 | no disponible (base Qwen3.5-4B) | no disponible | Defensa frente a prompt injection en japones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B (segun nombre del modelo) | no disponible | Modelo base multimodal | Apache-2.0 | Hugging Face |
| Otros ajustes anti-injection comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos es el modelo base Qwen3.5-4B, frente al cual kannuki-4b-v0.2 reduce la tasa de exito de ataque de 217/300 a 2/300 y mejora el cumplimiento de tareas legitimas de 115/150 a 134/150 en la evaluacion del autor.

## Limitaciones y advertencias

- Las tasas de ataque son resultados sobre conjuntos concretos; no garantizan proteccion frente a todos los ataques. El autor recomienda combinar el modelo con separacion de privilegios y validacion de salidas.
- Las mediciones se realizaron en condiciones especificas (nvfp4, modo de razonamiento desactivado); el comportamiento puede variar con otra cuantizacion o con el razonamiento activado.
- El modelo esta orientado al japones; el soporte de otros idiomas no esta documentado.
- Los datos de entrenamiento son sinteticos y no publicos, lo que limita la reproducibilidad y la auditoria del ajuste.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base.
- El conjunto de evaluacion propio fue creado por el mismo autor que los datos de entrenamiento; por eso se incluye una evaluacion de terceros, aunque de menor tamano (60 casos).
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion de terceros (Japanese Indirect Prompt-Injection Probes v0.1): https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Modelo generador de datos sinteticos (DeepSeek-V4.1-Flash-1214): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214

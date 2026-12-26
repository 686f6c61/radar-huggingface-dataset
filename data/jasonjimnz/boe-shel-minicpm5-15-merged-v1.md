# jasonjimnz/BOE-SHEL-minicpm5-15-merged-v1

## Resumen

BOE-SHEL-minicpm5-15-merged-v1 es un ajuste fino del modelo MiniCPM5-2B publicado por el usuario jasonjimnz, orientado a generacion de texto en el ambito legal en espanol. Se trata de la iteracion 2 de la linea de entrenamiento "BOE-SHEL" de tematica 15, en la que un adaptador LoRA entrenado sobre el modelo base se ha fusionado con el usando `merge_and_unload` de PEFT para producir pesos completos en safetensors. El resultado conserva la arquitectura Llama declarada en los metadatos y un total de 2.516.756.480 parametros.

El modelo resuelve el problema de disponer de un checkpoint instructivo especializado en texto legal en castellano listo para desplegar con Transformers o TGI, sin necesidad de gestionar adaptadores LoRA por separado. Es relevante por su caracter de eslabon dentro de una cadena de iteraciones acumulativas (cada iteracion entrena sobre el merged anterior), aunque el autor no ha publicado evals ni los datos de entrenamiento, por lo que su calidad real no esta verificada.

La informacion disponible es escasa: la model card no detalla contexto, idiomas efectivos, cuantizacion ni resultados de evaluacion. Todo lo que sigue distingue explicitamente los datos confirmados de los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (tag `llama` en el Hub), Transformer causal decoder-only; arquitectura interna del base MiniCPM5-2B no detallada |
| Parametros totales | 2.516.756.480 (~2,52 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se mencionan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | espanol declarado en tags (`es`); el campo `language` del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 5,0 GB) |
| Modelo base | jasonjimnz/MiniCPM5-2B |
| Metodo de ajuste | LoRA fusionado con `merge_and_unload` (PEFT) |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-2B (`jasonjimnz/MiniCPM5-2B`) como base original y como base de esta iteracion, ya que la cadena entrena sobre el peso acumulado de la iteracion previa. Sobre ese base se entreno un adaptador LoRA identificado como `ckpt-minicpm5-15-it1` en GPU dedicadas (Nan), con un dataset en formato JSONL de `messages`. Posteriormente se aplica `merge_and_unload` de PEFT en CPU para generar safetensors completos, evitando consumir VRAM de la GPU donde corre vLLM. La model card etiqueta el modelo como `instruct`, `legal`, `es`, `lora-merged` y `boe-shel`.

No hay informacion publica sobre volumen de tokens, composicion del dataset (descrito como privado, sub-dataset generado de la tematica almacenado en RustFS), numero de pasos, hiperparametros de LoRA, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta la arquitectura interna del base MiniCPM5-2B (tipo de atencion, posicional, normalizacion). Todos estos datos figuran como no disponibles.

## Capacidades

- Generacion de texto instructivo en el dominio legal declarado (terminologia de BOE, normativa espanola) segun los tags `legal` e `instruct`.
- Conversacion multi-turno en formato `messages`, por el tipo de dataset JSONL empleado.
- Generacion de texto general en espanol heredada del modelo base.
- Compatible con `text-generation-inference` y `endpoints_compatible`, lo que facilita despliegue gestionado.
- Razonamiento, matematicas, codigo, tool calling, function calling, agentes, vision, audio y modo thinking: no disponible (no se documenta soporte).
- Capacidades multilingues: solo se declara espanol en tags; el resto no disponible.

## Casos de uso

- Asistencia en consulta de normativa espanola: el modelo puede responder preguntas sobre articulados y conceptos del BOE en castellano. Es adecuado como base especializada legal, siempre que se valide la fidelidad de las respuestas porque no hay evals publicados.
- Generacion de borradores de textos administrativos: redaccion de recursos, reclamaciones o escritos con lenguaje juridico en castellano, utiles como primer borrador revisable por un profesional.
- Clasificacion y etiquetado de documentos legales: tareas de resumen o extraccion sobre sumarios y documentos normativos, aprovechando el ajuste `legal` y el tamanio de ~2,5B para inferencia economica.
- Integracion en un backend conversacional: por su compatibilidad con TGI y `endpoints_compatible`, encaja en un servicio de chat desplegado con vLLM o TGI con una sola GPU.
- Fine-tuning adicional como base legal: su tamano 2,5B y su licencia MIT lo hacen adecuado como punto de partida para nuevos ajustes en nichos legales mas concretos, manteniendo la cadena de iteraciones.
- Prototipado docente e investigacion en NLP juridico: experimentos comparativos de adaptacion LoRA en castellano con coste de GPU reducido, dado que el checkpoint ya incluye el adaptador fusionado.
- Despliegue en entornos de un solo nodo: al ocupar 5 GB en safetensors, cabe en una GPU de gama media y permite pruebas de RAG legal on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia". No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones juridicas especificas, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en safetensors (fp16/bf16): ~5 GB de pesos mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 6-8 GB para secuencias cortas, sin datos oficiales.
- Cuantizacion a 8 bits: ~2,5 GB de pesos; a 4 bits: ~1,3 GB, aunque el modelo no publica versiones cuantizadas.
- GPU recomendadas: cualquiera con 8-16 GB o mas para fp16 (RTX 4070/4080/4090, L4, A10G); en configuraciones mayores como A100/H100 el modelo queda sobredimensionado y se infrautilizaria.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se gestione el overhead de contexto (no documentado).
- Opciones de despliegue: Transformers (documentado en la card), vLLM (el autor menciona vLLM en el flujo de merge), TGI (`text-generation-inference` en tags) y endpoints compatibles. llama.cpp/Ollama no estan confirmados al no existir GGUF publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-15-merged-v1 | ~2,52B | no disponible | MIT | Publicado, sin evals | Ajuste legal en espanol, LoRA fusionado |
| jasonjimnz/MiniCPM5-2B (base) | ~2,5B (segun linaje) | no disponible | no disponible | Publicado | Modelo base sin especializacion legal |
| Otros modelos legales en espanol ~2-3B | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados |

No se dispone de comparativas cuantitativas con modelos alternativos de la misma categoria. La unica referencia fiable es el propio base MiniCPM5-2B, del que este checkpoint hereda arquitectura y parametros y al que anade el ajuste legal.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks ni evals de calidad; el rendimiento real en tareas legales es desconocido.
- Dataset privado: no se puede reproducir el entrenamiento ni auditar la composicion de datos, con riesgo de sesgos o contaminacion no detectada.
- Riesgo de alucinacion juridica: es un modelo de 2,5B ajustado sin validacion publica; las citas normativas deben verificarse siempre contra fuentes oficiales.
- Contexto e idiomas no documentados: se desconoce la ventana efectiva y si el modelo mantiene calidad fuera del espanol.
- Uso profesional: no deberia emplearse como fuente autoritativa en asesoramiento juridico sin revision humana; no hay garantias legales de exactitud.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones especificas documentadas adicionales.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la ficha: comunidad nula, sin mantenimiento ni soporte demostrado.
- Al no existir versiones cuantizadas publicadas, el despliegue en hardware muy limitado requiere cuantizar el usuario por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-15-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Perfil del autor: https://huggingface.co/jasonjimnz
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.

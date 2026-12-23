# jasonjimnz/BOE-SHEL-qwen3-4b-01-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-01-merged-v1 es un modelo de generacion de texto en castellano especializado en dominio legal, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un fine-tune por LoRA fusionado (merge_and_unload con PEFT) sobre Qwen/Qwen3-4B, con 4.022.468.096 parametros, orientado a tareas de tipo instructivo dentro del ambito del Boletin Oficial del Estado (BOE) y normativa espanola, segun indican las etiquetas legal, es y boe-shel.

El modelo forma parte de una cadena iterativa de entrenamiento denominada BOE-SHEL, donde cada iteracion parte del checkpoint fusionado de la anterior. La publicacion corresponde a la iteracion 2 de la linea qwen3-4b, tematica 01. El repositorio ocupa 8,1 GB en formato safetensors y se distribuye bajo licencia MIT, lo que facilita su reutilizacion comercial.

Su relevancia radica en ser un ejemplo de adaptacion de un modelo base generalista de 4.000 millones de parametros a un nicho regulatorio concreto mediante LoRA, un enfoque de bajo coste computacional que permite desplegar asistencia legal en hardware modesto. No obstante, la ausencia de evaluaciones publicadas y de documentacion sobre el dataset limita la valoracion objetiva de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en metadatos; la model card etiqueta el modelo como `es` y el base Qwen3-4B es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un fine-tune con LoRA en GPUs dedicadas (denominadas "Nan dedicated GPUs" en la model card) usando ficheros JSONL con formato `messages`, es decir, datos conversacionales de tipo instructivo. Posteriormente se realizo la fusion de los adaptadores con `merge_and_unload` de PEFT en CPU, generando pesos completos en safetensors.

El entrenamiento sigue un esquema de cadena iterativa: cada iteracion parte del modelo fusionado de la anterior. El checkpoint empleado para esta version es `ckpt-qwen3-4b-01-it1`. El dataset de entrenamiento es privado (sub-dataset generado del tema, almacenado en RustFS) y no se publica; no se documenta el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla del propio proceso de adaptacion LoRA y fusion.

## Capacidades

- Generacion de texto en castellano con orientacion a contenido legal y regulatorio (etiquetas `legal`, `es`, `boe-shel`).
- Formato conversacional instructivo, entrenado con datos en esquema `messages`.
- Capacidades heredadas del modelo base Qwen3-4B: generacion de texto, razonamiento, codigo y matematicas (no verificadas en este fine-tune por falta de evals).
- Soporte multilingue potencial heredado del base, aunque la model card solo etiqueta castellano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Consulta y resumen de normativa: el modelo puede recibir fragmentos de articulos o disposiciones del BOE y generar resumenes o explicaciones en castellano, aprovechando su ajuste al dominio legal.
- Asistencia en redaccion de escritos administrativos: generacion de borradores de instancias, recursos o solicitudes con terminologia juridica espanola.
- Clasificacion y etiquetado de documentos legales: categorizacion de disposiciones por materia o tipo normativo en pipelines de procesamiento documental.
- Preguntas y respuestas sobre legislacion: construccion de un asistente conversacional que responda consultas sobre normativa con contexto inyectado en el prompt.
- Extraccion estructurada de informacion: identificacion de fechas, organos emisores y referencias normativas en textos del BOE.
- Prototipado de chatbots legales de bajo coste: al tener 4.000 millones de parametros y licencia MIT, puede desplegarse en una unica GPU consumer para demos y pruebas internas.
- Generacion de datos sinteticos legales: produccion de pares pregunta-respuesta en castellano para ampliar datasets de entrenamiento en el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos, mas overhead de activaciones y cache KV (en torno a 10-12 GB en total).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o similares con 24 GB para inferencia comoda en FP16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en FP16 y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (mencionado en la model card como destino del merge), llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Evaluaciones |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-01-merged-v1 | 4,02 B | No disponible | MIT | Legal espanol (LoRA sobre Qwen3-4B) | No publicadas |
| Qwen/Qwen3-4B | 4 B | No disponible en esta ficha | Apache 2.0 (segun el modelo base) | Generalista multilingue | Publicadas por Qwen |
| Modelos legales en castellano de 3-7 B (p. ej. variantes fine-tune de Llama o Mistral) | 3-7 B | Variable | Variable | Legal espanol | Variable |

La comparativa con alternativas legales especificas en castellano no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen3-4B, este fine-tune sacrifica potencialmente generalidad a cambio de especializacion legal, sin evals que cuantifiquen la ganancia.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay evidencia cuantitativa de mejora sobre el modelo base ni de calidad en tareas legales.
- Dataset de entrenamiento privado y no documentado: se desconoce su tamano, composicion y posibles sesgos.
- Riesgo de alucinacion en contenido legal: un modelo de 4 B sin verificacion puede citar articulos o sentencias inexistentes; no debe usarse como fuente de verdad juridica.
- Longitud de contexto no documentada: se desconoce si se modifico respecto al base y cual es su ventana efectiva.
- Idiomas: solo se etiqueta castellano; el rendimiento en otros idiomas no esta verificado.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos (Apache 2.0 segun la informacion habitual del base), que conviene revisar.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: no hay validacion por parte de la comunidad.
- Publicado de forma automatizada por un loop de entrenamiento, sin revision humana documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-01-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B

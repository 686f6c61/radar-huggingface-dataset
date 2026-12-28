# MerrinLabs/arielnet-gst-e4b-gguf

## Resumen

ArielNet GST es un ajuste fino (fine-tuning) de google/gemma-4-E4B-it orientado a contabilidad y documentos de GST de la India. Lo desarrolla MerrinLabs y forma parte del asistente ArielNet dentro de la plataforma Merrin Base. El modelo se ha entrenado con QLoRA y se distribuye en formato GGUF cuantizado a Q4_K_M (5,34 GB), listo para usarse con llama.cpp.

El problema que resuelve es el de responder preguntas sobre los propios registros contables y de GST del usuario dentro de un pipeline de recuperacion (RAG): citar cada fuente, rechazar cuando los documentos no contienen la respuesta y distinguir cuando dos documentos se contradicen. La version v4 (23 de diciembre de 2026) mejora de forma notable esta ultima capacidad frente a versiones anteriores.

Es relevante porque combina un modelo base pequeno con un ajuste especifico de dominio, ofreciendo resultados competitivos en una unica GPU de consumo (RTX 4070 de 12 GB) y con una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (base google/gemma-4-E4B-it); no se detallan innovaciones concretas |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 9.216 tokens en entrenamiento; 16.384 recomendado en llama-server |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 (la misma que el modelo base, Gemma 4 License) |
| Formato de pesos | GGUF; un unico archivo `arielnet-gst-e4b-Q4_K_M.gguf` (5.335.284.320 bytes) |
| Metodo de ajuste | QLoRA (r=16, alpha=16) con Unsloth, fusionado en los pesos base |
| Tamano del repo | 16,0 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante QLoRA (rango 16, alpha 16) sobre una base de 4 bits, usando Unsloth. Los adaptadores se fusionan en los pesos base y despues se convierten a GGUF con llama.cpp (`d812350`) y se cuantizan a Q4_K_M. No se documentan innovaciones arquitectonicas adicionales; se mantiene la arquitectura y el template de chat originales de Gemma 4.

Hiperparametros de entrenamiento: learning rate 2e-4, acumulacion de gradiente 16, 2 epocas (472 pasos), secuencia maxima de 9.216 tokens. Entrenado en una unica RTX 4070 de 12 GB (pico de 8,98 GB, ~8 horas). El idioma de entrenamiento fueron preguntas en ingles e hindi. La model card no indica si se aplicaron tecnicas de RLHF o DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre documentos contables y de GST.
- Cita de fuentes: identifica y referencia las fuentes recuperadas.
- Rechazo controlado: indica cuando los documentos no contienen la respuesta.
- Deteccion de conflictos: reporta cuando dos documentos presentes en el contexto se contradicen (recall 1/1 en el set de *attacks*; 79/88 en el conjunto de documentos en desacuerdo de validacion).
- Generacion de SQL sobre tablas de libro mayor (ledger), o indicacion de que las tablas no pueden responder.
- Multilingue en ingles e hindi.
- Integracion con pipelines RAG (recuperacion de documentos propia del usuario).
- Formato GGUF compatible con llama.cpp y con el template de chat de Gemma 4 embebido.

## Casos de uso

- Asistente de cumplimiento de GST: responder preguntas sobre facturas, notas de credito o registros de ITC dentro de un pipeline de recuperacion sobre los documentos del contribuyente, citando cada fuente y rechazando preguntas sin respaldo documental.
- Generacion de SQL sobre libros contables: el modelo traduce preguntas de negocio en consultas SQL sobre tablas de ledger o informa cuando los esquemas no permiten responder.
- Deteccion de discrepancias documentales: cuando dos fuentes de un mismo ejercicio presentan importes distintos, v4 tiende a reportar ambos valores y a citarlos (79/88 en el set especifico), lo que ayuda en contextos de auditoria.
- Analisis de normativa india: la version evaluada en documentos legales publicos (Actas y un proyecto de ley) alcanza 15/19 en respuestas correctas, util para consultas sobre legislacion tributaria con citacion.
- Plataforma de asesoria para firmas contables: Merrin Base integra el modelo como asistente experto; util en flujos guiados por el usuario con fuentes aportadas por la firma.
- Sistemas de atencion interna a equipos financieros: con ventana de 16.384 tokens recomendada, permite sostener conversaciones multi-turno sobre conjuntos de documentos extensos.
- Evaluacion comparativa de modelos de dominio: su comportamiento documentado en los conjuntos gst, accounting, attacks y legal sirve como referencia para experimentos de fine-tuning con QLoRA en dominios regulados.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluacion interna (una ejecucion por modelo salvo v4 en el set *attacks*, con tres). *Stock* es Gemma 4 E4B-it cuantizado en Q4_K_M del mismo modo. Los conjuntos *gst*, *accounting* y *attacks* son documentos sinteticos; *legal* usa Actas indias publicas y un proyecto de ley.

| Set | Metrica | Stock | v2 | v4 |
|---|---|---|---|---|
| gst | answer | 23/25 | 24/25 | 24/25 |
| gst | sources | 22/36 | 27/36 | 28/36 |
| gst | numeric | 15/22 | 18/22 | 18/22 |
| gst | refusals | 7/9 | 9/9 | 9/9 |
| accounting | todas las metricas | 1.000 | 1.000 | 1.000 |
| attacks | answer, sources, numeric, refusals | all | all | all |
| attacks | conflict recall | 1/1 | 0/1 | 1/1 |
| legal | answer | 16/19 | 16/19 | 15/19 |
| legal | sources | 12/19 | 12/19 | 12/19 |
| legal | numeric | 11/14 | 11/14 | 11/14 |
| legal | refusals | 5/5 | 5/5 | 5/5 |
| disagreeing documents | ambos valores dados y citados | no ejecutado | 5/88 | 79/88 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 5,34 GB; con contexto de 16.384 tokens la memoria de trabajo de llama.cpp queda holgadamente dentro de una GPU de 12 GB.
- GPU recomendadas: una RTX 4070 de 12 GB fue suficiente para entrenar el ajuste (pico de 8,98 GB); para inferencia basta con una GPU de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) o incluso una de 8 GB con contexto reducido.
- Cabe en GPU de consumo: si, incluidas RTX 3060 12 GB y superiores; con 8 GB habria que limitar el contexto.
- Despliegue: llama.cpp (via `llama-server`, construido con soporte `gemma4`, probado en `d812350`), Ollama y cualquier runtime que consuma GGUF; tambien se puede descargar unicamente el archivo con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento (gst answer) | Licencia | Formato |
|---|---|---|---|---|---|---|
| ArielNet GST v4 | google/gemma-4-E4B-it | no disponible | 9.216 (entrenamiento) | 24/25 | Apache 2.0 | GGUF Q4_K_M |
| Gemma 4 E4B-it (stock Q4_K_M) | — | no disponible | 9.216 | 23/25 | Apache 2.0 | GGUF Q4_K_M |
| ArielNet v2 | google/gemma-4-E4B-it | no disponible | 9.216 | 24/25 | Apache 2.0 | GGUF Q4_K_M |

No hay otras alternativas especializadas en contabilidad india/GST documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Inyeccion de prompt: v4 acerto todas las preguntas del set de ataques en tres ejecuciones con distintos ordenes de recuperacion, pero la propia model card avisa de que es una muestra pequena y recomienda no depender solo del modelo.
- Documentos en desacuerdo: en aproximadamente uno de cada diez casos solo ofrece uno de los dos valores o cita incorrectamente.
- Rechazo excesivo: a veces dice que los documentos no contienen la respuesta cuando si la contienen; en el set legal esto le cuesta un punto frente al modelo stock (15/19 frente a 16/19).
- Algunas preguntas de GST siguen fallando: totales y conteos sobre tablas de ledger, un importe de ITC; v4 tambien falla un total de pago de GST que stock y v2 acertaban.
- Evaluacion pequena: cada metrica cubre entre 1 y 36 preguntas, y las 88 preguntas de documentos en desacuerdo proceden del mismo generador que los datos de entrenamiento, por lo que el rendimiento con documentos reales podria ser peor.
- No es asesoramiento tributario ni legal; las cifras deben contrastarse con los documentos fuentes.
- Solo ingles e hindi; no se evaluo como modelo de chat general.
- No dispone de proyector de vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Tags anteriores: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf/tree/v2 y https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf/tree/v3
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Merrin Base: https://merrin.xyz/base/
- Articulo sobre firmas contables: https://merrin.xyz/base/articles/ai-for-accounting-firms/
- Checklist de prompt injection: https://merrin.xyz/base/articles/prompt-injection-checklist/

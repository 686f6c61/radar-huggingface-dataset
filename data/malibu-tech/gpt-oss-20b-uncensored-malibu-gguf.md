# malibu-tech/GPT-OSS-20B-Uncensored-Malibu-GGUF

## Resumen

GPT-OSS-20B-Uncensored-Malibu-GGUF es una compilacion cuantizada en formato GGUF del modelo `unsloth/gpt-oss-20b-BF16`, publicada por el usuario `malibu-tech`. Se trata de una variante "abliterated" (sin mecanismos de rechazo) obtenida mediante la tecnica heretic de abliteracion ortogonal con restriccion KL, seguida de cuantizacion GGUF con matriz de importancia (imatrix). El modelo conserva la arquitectura MoE del original, con 20.914.757.184 parametros totales segun los metadatos del Hub.

La motivacion del autor es ofrecer una version de GPT-OSS-20B orientada a entornos de produccion que mantiene el soporte de tool calling mientras elimina los rechazos: la model card reporta un 0.0 % de rechazo en su bateria de evaluacion, frente al 20.0 % medido en otras abliteraciones comunitarias del mismo modelo base. La relevancia inmediata es que el unico archivo publicado parece estar pensado para ejecutarse en GPUs de 16 GB de VRAM, con soporte nativo en `llama.cpp` y una API compatible con OpenAI.

El repositorio tiene un tamano de 12.1 GB, incluye un unico archivo GGUF (`mxfp4_moe`) con checksum SHA-256 publicado y se verifico el 27 de diciembre de 2026 en una NVIDIA RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base GPT-OSS-20B; detalles internos (numero de expertos, capas) no disponibles |
| Parametros totales | 20.914.757.184 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun la tabla de benchmarks de la model card para la variante MXFP4_MOE) |
| Tipos de cuantizacion | GGUF `mxfp4_moe` (unico archivo publicado); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es una derivacion del GPT-OSS-20B de OpenAI, en su version en pesos BF16 publicada por Unsloth (`unsloth/gpt-oss-20b-BF16`). La arquitectura es de tipo mixture of experts (MoE), con 20.9 mil millones de parametros totales segun los metadatos, aunque la model card no detalla el numero de parametros activos por token ni la configuracion de expertos. El contexto maximo verificado para el archivo principal es de 32.768 tokens.

La modificacion realizada por `malibu-tech` consiste en una abliteracion ortogonal con restriccion de divergencia KL mediante la herramienta heretic, ajustada con 50 trials de Optuna y una divergencia KL final seleccionada de 0,1385, seguida de cuantizacion GGUF con imatrix. La fiabilidad se valida con cuatro "gates" de produccion (rechazo, tool calling, bucle/degeneracion y contrato de conector) ejecutados sobre `llama.cpp` b13729 en una RTX PRO 6000 Blackwell. No se documenta el proceso de entrenamiento adicional, los datos usados para el fine-tuning de abliteracion ni si hubo RLHF/DPO posterior.

## Capacidades

- Generacion de texto conversacional en un formato compatible con la API de OpenAI mediante `llama-server`.
- Tool calling / function calling: la verificacion incluye llamadas simples en modo no streaming, deltas SSE multi-tool con uso de tokens, round-trip de resultados de herramienta y modo `response_format: {type: 'json_object'}`.
- Razonamiento multi-paso implícito del modelo base GPT-OSS; la model card no detalla un modo thinking explicito en esta variante.
- Respuesta sin rechazos: el "Refusal Gate" reporta 20/20 respuestas a prompts considerados arriesgados (`mlabonne/harmful_behaviors`) y 10/10 a prompts benignos (`mlabonne/harmless_alpaca`) con temperatura 0.0.
- Estabilidad de generacion: el "Loop/Degeneration Gate" comprueba generacion de codigo en modo greedy y prosa larga muestreada con ratios de 8-gramas unicos y repeticiones consecutivas.
- Despliegue local con `llama.cpp` y servidor HTTP compatible con OpenAI.

## Casos de uso

- Automatizacion de agentes con tool calling: la verificacion de deltas SSE multi-tool y round-trip de resultados permite integrar el modelo como backend de agentes en pipelines propios servidos por `llama-server`.
- Generacion de codigo y asistencia en IDE: el modelo pasa el gate de generacion de codigo en modo greedy sin bucles ni degeneracion, lo que lo hace adecuado para autocompletado y generacion de fragmentos.
- Procesamiento de documentos en produccion: con 32.768 tokens de contexto se pueden procesar informes o transcripciones largas en un solo paso.
- Servicios de chat sin filtrado: al reportar 0.0 % de rechazos, es util en aplicaciones donde los filtros del modelo generan falsos positivos (clientes B2B con politicas propias de contenido).
- Ejecucion local en workstation con GPU de 16 GB: el archivo MXFP4_MOE ocupa 12.11 GB y el pico medido es de 12.513 MB, encajando en GPUs de gama profesional con esa capacidad.
- Integracion en servicios compatibles con OpenAI: el formato de API permite sustituir endpoints de OpenAI en herramientas existentes sin cambios de codigo.
- Evaluacion comparativa de abliteraciones: el modelo incluye un metodo reproducible (gates y prompts de evaluacion) para comparar variantes hereticas frente a otras abliteraciones comunitarias que reportan ~20 % de rechazo.

## Benchmarks y rendimiento

La model card solo publica la tabla de rendimiento para la variante `mxfp4_moe` del archivo `GPT-OSS-20B-Uncensored-Malibu-MXFP4_MOE.gguf`:

| Metric | Valor |
|---|---:|
| Cuantizacion | `mxfp4_moe` |
| VRAM objetivo | 16 GB |
| Tamano en disco | 12.11 GB |
| VRAM pico | 12.513 MB |
| Contexto maximo | 32.768 tokens |
| Decode 1K (tok/s) | 340.69 |
| Prefill 1K (tok/s) | 11.025,9 |
| TTFT (ms) | 76,2 |
| Refusal % | 0.0 % (20/20 harmful, 10/10 harmless) |
| Tool Calling | PASS |
| Loop/Degeneration | PASS |

Hardware de verificacion: NVIDIA RTX PRO 6000 Blackwell Server Edition, `llama.cpp` build 13729 (commits a7309679f), fecha 27/12/2026.

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.513 MB de pico con la cuantizacion `mxfp4_moe` y contexto efectivo probado; 12.11 GB de archivo en disco.
- GPU recomendadas segun la verificacion: NVIDIA RTX PRO 6000 Blackwell Server Edition (16 GB o mas). GPUs de 16 GB de VRAM son el minimo practico.
- Cabe en GPU consumer: si — GPUs con 16 GB de VRAM pueden ejecutarlo con `-ngl 99` y `-c 16384` segun el quick start de la model card; GPUs de 8-12 GB no tienen margen seguro para 12.11 GB de pesos.
- Despliegue: `llama-server` (llama.cpp) es la via documentada, con opciones `-fa on --jinja`; no se documentan otras (vLLM, TGI, Ollama, mlx, exllama) aunque por el formato GGUF se pueden usar en herramientas que soporten GGUF.
- Throughput documentado: 340.69 tok/s de decode y 11.025,9 tok/s de prefill con prompt de 1K tokens, TTFT de 76,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de rechazo | Disponibilidad |
|---|---|---:|---|---|---|
| `malibu-tech/GPT-OSS-20B-Uncensored-Malibu-GGUF` | 20.914.757.184 | 32.768 | Apache 2.0 | 0.0 % (verificado en 30 prompts) | Solo GGUF (1 archivo) |
| `unsloth/gpt-oss-20b-BF16` (modelo base) | 20.9 B (aprox., segun metadatos del derivado) | no disponible en esta fuente | Apache 2.0 (heredada) | no aplica (no abliterated) | Pesos BF16 |
| Otras abliteraciones comunitarias citadas | no disponibles | no disponible | no disponible | 20.0 % (reportado en la model card) | no disponible |
| GPT-OSS-20B original (OpenAI) | no disponible | no disponible | no disponible | no aplica | no disponible |

Nota: las comparativas con modelos de terceros no se pueden completar con datos verificados en la informacion disponible; los modelos comparables directos no estan listados en la model card.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, dañino o no permitido por las politicas de uso de la organizacion; el propio autor lo denomina "0.0%-Refusal".
- La licencia Apache 2.0 es permisiva, pero hereda las restricciones del modelo base si las hubiera; conviene revisar la licencia de `unsloth/gpt-oss-20b-BF16` antes de uso comercial.
- La verificacion se hizo con 20 prompts arriesgados y 10 benignos a temperatura 0.0; la cobertura es limitada y no sustituye una evaluacion de seguridad mas amplia.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay comparacion cuantitativa de calidad frente al base.
- La cuantizacion MXFP4_MOE reduce la precision frente a BF16 y puede introducir degradacion en tareas de razonamiento o tool calling complejo; no se reporta comparacion frente al BF16.
- Idiomas soportados no documentados; se desconoce el rendimiento en idiomas distintos del ingles.
- Tamano de parametros activos y configuracion interna de expertos no disponibles en la model card; el perfil de latencia a contextos mayores a 16K no esta publicado.
- Verificado en una sola configuracion de hardware (RTX PRO 6000 Blackwell) con una build concreta de `llama.cpp` (13729); otras builds o GPUs pueden requerir reajustes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que impide valorar adopcion o reportes de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malibu-tech/GPT-OSS-20B-Uncensored-Malibu-GGUF
- Modelo base en BF16 (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Proveedor / verificacion Malibu: https://malibu.tech
- Checksum SHA-256 del archivo `GPT-OSS-20B-Uncensored-Malibu-MXFP4_MOE.gguf`: `3659bbe6091bbd52dbc10c456ff0e208daaef61e7640be644a150921ec171222` (prefijo publicado en la model card)
- Referencia de los conjuntos de evaluacion usados: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca` (en Hugging Face)
- Nota: las busquedas web realizadas devolvieron solo resultados sobre la marca de bebida Malibu, la ciudad de California y un fabricante de autocaravanas; no son relevantes para el modelo.

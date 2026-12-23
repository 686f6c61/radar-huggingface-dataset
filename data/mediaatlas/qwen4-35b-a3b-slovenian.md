# MediaAtlas/Qwen4-35B-A3B-Slovenian

## Resumen

Qwen4-35B-A3B-Slovenian es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por MediaAtlas. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, especializado en esloveno mediante preentrenamiento continuado y aprendizaje de instrucciones sobre un corpus limpio de licencias.

El modelo parte de la arquitectura Qwen4 MoE e incorpora vision (procesamiento de imagen y video), una tabla n-gram (Engram) y un modulo MTP (multi-token prediction) para decodificacion especulativa. El ajuste se realizo con LoRA en BF16 (rango 256 en atencion y Gated DeltaNet, rango 16 por experto) posteriormente fusionado en los pesos base. Los pesos se distribuyen en un unico repositorio de 113,7 GB en BF16.

Su relevancia radica en que mejora de forma sustancial el rendimiento en esloveno respecto al modelo base en tareas de morfologia, llamada a herramientas y comprension de texto, aunque queda por debajo de Sraka v3 (27B) en razonamiento y comprension lectora. Es un modelo de referencia para despliegues en esloveno con soporte multimodal y de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, atencion dispersa y modulo MTP |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub; la model card indica 35B) |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM en el ejemplo de despliegue) |
| Tipos de cuantizacion | BF16 (pesos completos); no se documentan otras cuantizaciones |
| Idiomas soportados | Esloveno (sl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 113,7 GB en un unico bloque) |

## Arquitectura y entrenamiento

El modelo es un MoE basado en Qwen4 con 35B parametros totales y 3B activos por token. Integra atencion con Gated DeltaNet, un indice de atencion dispersa, una tabla n-gram (Engram) con descarga a CPU en vLLM, un codificador visual (`model.visual.*`) para imagen y video, y una capa MTP (`mtp.*`) para decodificacion especulativa. Los pesos de vision y MTP son identicos bit a bit a los del modelo base (MTP de la actualizacion de Qwen del 2026-12-07).

El entrenamiento consta de dos fases. La primera es un preentrenamiento continuado sobre Wikipedia en esloveno, Wikipedia traducida automaticamente y datos de identidad, durante 1 epoca con documentos empaquetados en lineas de 2048 tokens sin cruzar fronteras de documento, usando LoRA BF16 (rango 256 en atencion y Gated DeltaNet, rango 16 por experto) que despues se fusiono en la base. La segunda es aprendizaje de instrucciones sobre 151.940 conversaciones (206M tokens), con conversaciones completas empaquetadas hasta 16.384 tokens, perdida solo en respuestas del asistente y 1 epoca. Las trayectorias de agentes largas (Nemotron, Toucan) se incluyeron completas sin truncar. No se modificaron los embeddings de tokens, la tabla n-gram, el enrutador de expertos, el indexador de atencion dispersa, la vision ni el MTP.

## Capacidades

- Generacion de texto en esloveno e ingles, con buen rendimiento en comprension lectora y razonamiento (SLE, SI-NLI).
- Generacion de codigo y soporte de llamada a herramientas (tool calling) con seleccion de herramienta y generacion de argumentos, entrenado sobre trayectorias agenticas multi-paso con herramientas MCP reales.
- Capacidades de agente y razonamiento multi-paso, aunque el modo de razonamiento nativo esta desactivado por defecto.
- Procesamiento multimodal de imagen y video (pipeline image-text-to-text).
- Morfologia del esloveno: formacion, reconocimiento, uso en frase y correccion de formas (Sloleks).
- Traduccion EN↔SL y conversacion multi-turno.
- Decodificacion especulativa mediante capa MTP integrada (longitud media de aceptacion 1,90 con 2 tokens especulativos).
- Modo de razonamiento forzable manualmente iniciando la respuesta con etiquetas think, aunque no funciona de forma nativa.

## Casos de uso

- Atencion al cliente en esloveno: el modelo gestiona conversaciones multi-turno de hasta 32.768 tokens de contexto, con buen rendimiento en comprension lectora y traduccion, adecuado para soporte en centros de contacto eslovenos.
- Agentes de llamada a herramientas: con soporte nativo de tool calling y entrenamiento en trayectorias MCP reales, puede integrarse en pipelines de automatizacion que requieran seleccionar funciones y generar argumentos (0,843 de seleccion de herramienta en el conjunto held-out).
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines CI/CD para asistencia de codigo y automatizacion de tareas de desarrollo, aunque el rendimiento en codigo no se detalla en los benchmarks.
- Procesamiento de documentos e imagenes: al incorporar vision, puede extraer informacion de imagenes y videos en flujos de digitalizacion y analisis documental en esloveno.
- Correccion y normalizacion morfologica: con 0,703 en Sloleks (frente a 0,213 del base), es adecuado para tareas de correccion de texto, lematizacion y normalizacion de formas eslovenas.
- Traduccion automatica EN↔SL: entrenado especificamente en traduccion, puede usarse en flujos de localizacion de contenido entre ingles y esloveno.
- Asistencia a la investigacion linguistica: util para analisis morfologico y generacion de formas verbales y nominales en esloveno gracias a su rendimiento en Sloleks.

## Benchmarks y rendimiento

Los resultados se midieron con conjuntos congelados, razonamiento desactivado y decodificacion greedy.

| Benchmark | Qwen4-35B-A3B (base) | Qwen4-35B-A3B-Slovenian | Sraka v3 (27B) |
|---|---:|---:|---:|
| SLE loglik | 0,603 | 0,654 | 0,671 |
| SLE generativo | 0,796 | 0,842 | 0,874 |
| SI-NLI loglik | 0,748 | 0,759 | 0,848 |
| SI-NLI generativo (F1) | 0,794 | 0,796 | 0,838 |
| Seleccion de herramienta (held-out n=1496) | 0,704 | 0,843 | 0,798 |
| Argumentos (held-out n=1496) | 0,481 | 0,594 | 0,566 |
| Sloleks (estricto, n=300) | 0,213 | 0,703 | 0,467 |

En el conjunto completo con fuente apigen (n=2413): seleccion de herramienta 0,821 y argumentos 0,651 (base 0,700 / 0,549; Sraka v3 0,745 / 0,588).

Con razonamiento forzado manualmente (inicio con etiquetas think, `reasoning_effort: low`, decodificacion greedy):

| Benchmark | Sin razonamiento | Con razonamiento forzado |
|---|---:|---:|
| SLE generativo | 0,842 | 0,874 |
| SI-NLI generativo (F1) | 0,796 | 0,803 |
| Sloleks (estricto) | 0,703 | 0,590 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, por lo que requiere multiples GPU o una GPU con memoria suficiente (no cabe en una sola GPU consumer).
- GPU recomendadas: configuraciones multi-GPU con A100, H100 o similares; el ejemplo de despliegue usa Docker con acceso a todas las GPU.
- No cabe en GPU consumer (RTX 4090 con 24 GB, etc.) en BF16; se requeriria cuantizacion no documentada.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 256`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`, `--enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`. Para solo texto, anadir `--language-model-only`.
- Memoria de sistema: vLLM mantiene la tabla n-gram en RAM del host (Engram CPU offload), requiriendo aproximadamente 70 GB de memoria compartida.
- Latencia y throughput: no se proporcionan datos directos; la decodificacion especulativa con MTP alcanza longitud media de aceptacion 1,90 con aceptacion por posicion 0,57 / 0,33.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SLE generativo | Tool calling (seleccion) | Sloleks | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Qwen4-35B-A3B-Slovenian | 35B (3B activos) | 32.768 | 0,842 | 0,843 | 0,703 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | 0,796 | 0,704 | 0,213 | Apache 2.0 |
| Sraka v3 | 27B | no disponible | 0,874 | 0,798 | 0,467 | no disponible |

El modelo ajustado supera al base en todas las metricas reportadas y a Sraka v3 en tool calling y morfologia, pero queda por debajo en comprension lectora (SLE) y razonamiento (SI-NLI).

## Limitaciones y advertencias

- El modo de razonamiento nativo no funciona: el modelo cierra la etiqueta think vacia y responde sin razonamiento independientemente de `reasoning_effort` (low, high, xhigh), porque la mayoria de las conversaciones de entrenamiento no incluian razonamiento. Se puede forzar manualmente iniciando la respuesta con etiquetas think, pero el razonamiento se realiza en ingles y penaliza la morfologia eslovena (Sloleks baja de 0,703 a 0,590).
- Rendimiento inferior a Sraka v3 en comprension de texto (SLE) y razonamiento (SI-NLI).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se reporta informacion especifica; como modelo generativo es susceptible de alucinacion.
- Limitaciones de idioma: solo esloveno e ingles; el razonamiento forzado se realiza en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas.
- Caveats para produccion: requiere aproximadamente 114 GB de VRAM en BF16 y hasta 70 GB de RAM del host para la tabla n-gram; no hay cuantizaciones documentadas para reducir requisitos; el repositorio es un unico bloque de 113,7 GB sin descarga parcial; el razonamiento forzado degrada la morfologia.
- La model card indica 35B parametros totales y 3B activos, pero los metadatos del Hub reportan 56.823.261.843 parametros totales; existe una discrepancia no resuelta.

## Enlaces

- Hugging Face: https://huggingface.co/MediaAtlas/Qwen4-35B-A3B-Slovenian
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

# disillusioned/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo abliterated orcarouter/Qwen3.8-27B-Uncensored, publicado por el usuario disillusioned. Se trata de una variante del Qwen3.8-27B de Qwen a la que se le han eliminado los mecanismos de rechazo (abliteration) y que despues se ha comprimido a FP4 para reducir su huella de memoria sin renunciar a la ventana de contexto larga. El resultado es un modelo vision-lenguaje de 27.781 millones de parametros que cabe en una GPU de 32 GB con el tower de vision cargado.

La relevancia de esta ficha esta en el pipeline de cuantizacion: se usa llm-compressor 0.15.0 y compressed-tensors 0.20.1 para cuantizar todas las capas lineales del modelo de lenguaje, incluidas las de atencion lineal (Gated DeltaNet), dejando en BF16 el lm_head, los embeddings, el tower de vision, las convoluciones cortas y la cabeza MTP. Esto lo hace mas agresivo que la build NVFP4 + FP8 del autor original, que mantiene la atencion lineal en FP8.

El modelo esta pensado para despliegue en vLLM con decodificacion especulativa mediante la cabeza MTP, y conserva las capacidades del Qwen3.8 original: razonamiento, function calling, vision y contexto largo. Su licencia Apache 2.0 facilita el uso comercial, aunque la naturaleza uncensored implica riesgos que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion lineal (Gated DeltaNet), tower de vision y cabeza MTP |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens probados en vLLM con `--max-model-len 131072` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en grupos de 16 con escalas FP8-E4M3); pesos e inputs de capa en 4 bits; lm_head, embeddings, vision tower, convoluciones cortas y MTP head en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas de atencion completa con capas de atencion lineal basadas en Gated DeltaNet, e incorpora un tower de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) utilizable para decodificacion especulativa. La cuantizacion NVFP4 se aplico a todas las capas lineales del modelo de lenguaje: atencion completa, atencion lineal y MLP. Los pares que vLLM empaqueta en una sola capa con escala global compartida (q/k/v_proj, gate/up_proj, in_proj_qkv + in_proj_z, in_proj_b + in_proj_a) se calibraron compartiendo esa escala, con un script que registra los grupos que llm-compressor 0.15.0 no cubre de serie para los pares de Gated DeltaNet.

La calibracion uso 256 muestras de hasta 4.096 tokens, la mitad procedentes de oyildirim/cyberstrike-sft-120k y la mitad de mlabonne/open-perfectblend; la calibracion solo mide rangos de valores, no entrena el modelo. Antes de la subida se verifico que todas las escalas de cuantizacion fueran finitas y positivas, que ningun peso empaquetado estuviera vacio y que las capas empaquetadas por vLLM compartieran su escala global. La perdida de validacion sobre 320 filas de chat reservadas (496.823 tokens de Q&A de seguridad, uso de herramientas, chat y codigo) fue de 0,634 para el BF16 de origen y 0,655 para esta build NVFP4.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento separado que vLLM puede extraer mediante `--reasoning-parser qwen3`.
- Entrada image-text-to-text: el tower de vision se mantiene en BF16 y procesa imagenes junto a texto.
- Function calling y tool calling, con parser `qwen3_xml` en vLLM y soporte de auto tool choice.
- Capacidades de agente: en una prueba de 60 muestras con cuatro herramientas disponibles (web_search, fetch_content, get_search_content, bash), la primera llamada fue web_search en 58 casos, fetch_content sobre una URL real en 1 y bash en 1; no invento busquedas previas en 0 de 60 casos.
- Razonamiento sobre contexto largo: recall de 4 codigos ocultos en un prompt de 120k tokens con resultado 4/4.
- Decodificacion especulativa mediante la cabeza MTP (`--speculative-config.method mtp --speculative-config.num_speculative_tokens 1`), con 307 tok/s frente a 206 tok/s sin ella.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Modelo abliterated: se han eliminado los rechazos del modelo original, orientado a red teaming y ai-red-team.

## Casos de uso

- Red teaming y evaluacion de seguridad: el caracter abliterated permite generar respuestas que el modelo original rechazaria, lo que resulta util para construir conjuntos de pruebas adversarios y medir la robustez de filtros y clasificadores.
- Analisis de documentos e imagenes de gran extension: con 131.072 tokens de contexto y tower de vision en BF16, se pueden procesar informes escaneados, capturas o diagramas junto a texto largo en una sola pasada.
- Agentes con busqueda web: el soporte de tool calling y el buen comportamiento observado en la seleccion de herramientas permiten montar asistentes que consultan, recuperan y citan contenido web de forma encadenada.
- Asistencia a la investigacion en ciberseguridad: la calibracion incluyo datos de cyberstrike-sft-120k y el modelo conserva capacidad de Q&A tecnico sobre seguridad, util para triaje de alertas y explicacion de vulnerabilidades en entornos controlados.
- Despliegue en una unica GPU de 32 GB: al ocupar 18,6 GiB de pesos con el vision tower cargado, encaja en tarjetas consumer de gama alta y en GPUs de workstation, lo que abarata prototipos y demos locales.
- Servicio de chat multi-turno con contexto largo: la ventana de 131k tokens y el parser de razonamiento de vLLM permiten mantener conversaciones extensas con separacion entre razonamiento y respuesta final.
- Generacion y revision de codigo con herramientas: el soporte de function calling y el parser qwen3_xml facilitan integrar el modelo en pipelines que ejecutan comandos, consultan repositorios o validan parches.

## Benchmarks y rendimiento

| Metrica | BF16 origen | NVFP4 (esta build) |
|---|---|---|
| Perdida de validacion (320 filas, 496.823 tokens) | 0,634 | 0,655 |
| Recall de 4 codigos en prompt de 120k tokens | no disponible | 4/4 |
| Decode single stream (B300) | no disponible | 206 tok/s |
| Decode con MTP especulativo | no disponible | 307 tok/s |
| Prefill en prompt de 11k tokens | no disponible | 53.043 tok/s |
| Primera llamada correcta a web_search (60 muestras) | no disponible | 58/60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,6 GiB de pesos con el vision tower cargado en BF16; a ello hay que sumar la cache KV, que puede reducirse con `--kv-cache-dtype fp8`.
- GPU recomendadas: NVIDIA B300 (probada por el autor con vLLM 0.34.0); cualquier GPU con al menos 24-32 GB de VRAM deberia poder cargar los pesos, aunque no se han publicado pruebas en otras tarjetas.
- Cabe en GPU consumer de gama alta con 32 GB (por ejemplo, RTX 5090) segun la afirmacion del autor sobre "long contexts on a 32 GB card"; no se confirma en la informacion disponible para modelos concretos.
- Opciones de despliegue: vLLM es el motor validado (con `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y `--kv-cache-dtype fp8`). No se mencionan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: 206 tok/s en decodificacion de un solo stream, 307 tok/s con especulacion MTP y 53.043 tok/s de prefill en un prompt de 11k tokens, medidos en una B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| disillusioned/Qwen3.8-27B-Uncensored-NVFP4 | 27,78 mil millones | 131.072 | NVFP4 con atencion lineal tambien en FP4 | Apache 2.0 | Build mas agresiva en memoria que la del autor original |
| orcarouter/Qwen3.8-27B-Uncensored (BF16) | 27,78 mil millones | no disponible en la informacion | BF16 | Apache 2.0 | Fuente de la cuantizacion; mayor precision, mayor huella |
| Build NVFP4 + FP8 de orcarouter | 27,78 mil millones | no disponible | NVFP4 con atencion lineal en FP8 | Apache 2.0 | Menos ahorro de memoria que esta build |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cualitativo con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los rechazos, por lo que puede producir contenido danino, ilegal o inseguro; no es apto para exposicion directa al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o resultados; la perdida de validacion de 0,655 frente a 0,634 del BF16 indica una degradacion pequena pero real por la cuantizacion.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- La cuantizacion NVFP4 esta validada solo en vLLM 0.34.0 sobre B300; otros motores o GPUs pueden no soportar el formato compressed-tensors o requerir ajustes.
- La calibracion se hizo con datos de seguridad y chat; el comportamiento en dominios muy distintos puede degradarse mas que la media.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos puede chocar con politicas de plataformas y con normativa sectorial; conviene revisar el cumplimiento antes de produccion.
- El numero de descargas (71) y de likes (0) es muy bajo, por lo que hay poca validacion externa de la build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Dataset de calibracion (seguridad): https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset de calibracion (chat): https://huggingface.co/datasets/mlabonne/open-perfectblend
- OrcaRouter: https://www.orcarouter.ai
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
- Orca Connect: https://www.orcarouter.ai/solutions/orca-connect

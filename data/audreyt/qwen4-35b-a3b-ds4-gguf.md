# audreyt/Qwen4-35B-A3B-DS4-GGUF

## Resumen

Qwen4-35B-A3B-DS4-GGUF es una redistribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por la desarrolladora Audrey Tang bajo el identificador `audreyt`. No se trata de un modelo entrenado desde cero, sino de un repack orientado a inferencia local eficiente que combina pesos del repositorio `antirez/qwen4-35b-a3b-gguf` (variante Q4_K con expertos enrutados) con el proyector de vision `mmproj-BF16.gguf` de `unsloth/Qwen4-35B-A3B-GGUF`. El resultado es un artefacto de 30,97 GiB (34,2 GB de repositorio) pensado para el runtime propio `ds4` de la autora.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros etiquetados en el nombre, aunque el recuento real de parametros en safetensors asciende a 56.376.690.560 (56,4 mil millones), lo que sugiere que la denominacion comercial "35B" corresponde a los parametros activos o a una convencion de nombrado del autor original. Incorpora capacidades de vision, embeddings por capa (PLE, per-layer embeddings) transmitidos en streaming desde SSD y decodificacion especulativa mediante un modelo borrador DFlash2 opcional.

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible para ejecutar un MoE multimodal de gran tamano en hardware de consumo Apple Silicon de 32 GB, con ventana de contexto verificada de hasta 131.072 tokens mediante streaming desde disco. La licencia Apache 2.0 facilita su adopcion comercial, aunque la ficha tecnica del modelo base no esta incluida en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados, embeddings por capa (PLE) y soporte de vision |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); 35B segun denominacion comercial |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 131.072 tokens verificado en Apple Silicon 32 GB con `--ssd-streaming`; 262.144 rechazado por presupuesto de memoria |
| Tipos de cuantizacion | Q4_K (expertos enrutados MoE), Q8_0 (capas densas y lm_head), Q4_0 (PLE en streaming), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero separado `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion transformer convencional sobre tronco denso y capas de expertos enrutados. El repack de Audrey Tang preserva los expertos enrutados en Q4_K, mantiene las capas densas y la cabeza de lenguaje en Q8_0 (decision justificada porque Q4_0 en densas ahorraba solo 0,70 GiB pero degradaba la extraccion JSON estructurada y decodificaba mas lento en Apple Silicon) y transmite los embeddings por capa (PLE) en Q4_0 desde SSD. El tronco residente y `lm_head` ocupan 20,21 GiB; el PLE transmitido suma 10,73 GiB adicionales, o se mantiene en RAM con `--ngrams-in-ram`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO. La innovacion tecnica destacable del repack es la integracion con el runtime `ds4` (rama `feat/qwen4-pi-kami-parity`), que soporta decodificacion especulativa mediante el modelo borrador DFlash2 de `RadixArk/Qwen4-35B-A3B-Dflash2` (790 MB en safetensors, activado con `DS4_DFLASH2_TAP_MODE=4`) y verificacion de paridad probabilistica (`max|dp| = 0.0`) en el endpoint `/v1/systemone`.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Capacidades de vision gracias al proyector `mmproj-BF16.gguf` (860,98 MiB) cargado con `--vision`.
- Razonamiento con modo de decodificacion especulativa opcional (DFlash2), que acelera la generacion sin alterar la distribucion de salida verificada.
- Extraccion estructurada tipo JSON validada mediante el endpoint `/v1/extract` del runtime `ds4`.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`), incluyendo `/v1/systemone` para probabilidades por token.
- Conversion de chino simplificado a tradicional mediante la opcion `--opencc s2tw`.
- Soporte de contexto largo (131.072 tokens) con streaming de pesos desde SSD.
- No se especifican capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de 32 GB: el repack esta verificado para ejecutarse con `--ssd-streaming` bajo un presupuesto de 21,33 GiB de working set, lo que permite desplegar un MoE de 56B en un MacBook o Mac Studio de gama alta sin GPU dedicada.
- Extraccion de datos estructurados: el endpoint `/v1/extract` con capas densas en Q8_0 permite convertir texto libre en JSON con campos validados, adecuado para pipelines de ingestion de documentos donde la fidelidad del esquema es critica.
- Asistentes conversacionales con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones con historiales extensos o documentos adjuntos sin truncamiento, usando el modo `conversational` del modelo.
- Analisis de imagenes con texto: la carga del proyector de vision (`--vision ./mmproj-BF16.gguf`) habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados combinadas con razonamiento textual.
- Investigacion en decodificacion especulativa: la integracion con DFlash2 y la verificacion de paridad probabilistica (`max|dp| = 0.0`) convierten este repack en un banco de pruebas reproducible para estudiar el impacto de draft models en latencia y calidad.
- Prototipado de servidores compatibles con OpenAI: `ds4-server` expone endpoints `/v1/*` en `127.0.0.1:11508`, lo que permite sustituir APIs en la nube por inferencia local en entornos de desarrollo o pruebas de integracion.
- Procesamiento de texto en chino: la opcion `--opencc s2tw` facilita flujos de normalizacion entre variantes del chino, util en localizacion o analisis de corpus regionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de calidad internas: paridad probabilistica `max|dp| = 0.0` en `/v1/systemone` y exito en la extraccion estructurada de `/v1/extract` en modos de streaming y en RAM. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 21,33 GiB de presupuesto de working set en Apple Silicon 32 GB (14 GB de huella fisica, 18,49 GiB de asignacion planificada GPU+KV+cache).
- Tronco residente + `lm_head` en Q8_0: 20,21 GiB; PLE transmitido en Q4_0: 10,73 GiB adicionales (o en RAM con `--ngrams-in-ram`).
- GPU recomendadas: no se especifican GPU dedicadas en la informacion disponible; el unico hardware verificado es Apple Silicon de 32 GB.
- Cabe en GPU de consumo: no confirmado. El tamano del fichero (30,97 GiB) excede la VRAM de RTX 4090 (24 GB), por lo que requeriria offloading o streaming; no hay datos de ejecucion en GPU NVIDIA.
- Opciones de despliegue: runtime `ds4` (`ds4-server`) de `audreyt/ds4`, rama `feat/qwen4-pi-kami-parity`; no se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 esta disponible como optimizacion opcional, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| audreyt/Qwen4-35B-A3B-DS4-GGUF | 56,4B (35B nominal) | 131.072 verificado | Si (mmproj BF16) | Apache 2.0 | GGUF | Hugging Face, runtime ds4 |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (35B nominal) | no disponible | Si | Apache 2.0 | safetensors | Hugging Face |
| antirez/qwen4-35b-a3b-gguf | 35B (Q4_K enrutado) | no disponible | no disponible | Apache 2.0 (presumible) | GGUF | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | no disponible | Si (mmproj) | Apache 2.0 (presumible) | GGUF | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes. El repack de Audrey Tang se diferencia por el esquema de cuantizacion mixta (Q4_K + Q8_0 + Q4_0), el streaming de PLE y la integracion con decodificacion especulativa DFlash2.

## Limitaciones y advertencias

- El modelo no ha sido entrenado por la autora del repack; cualquier sesgo del modelo base Qwen4-35B-A3B se hereda sin mitigacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores facticos.
- La cuantizacion Q4_K en expertos y Q4_0 en PLE introduce perdida de precision respecto al modelo en BF16; la model card solo verifica paridad en endpoints concretos, no en generacion abierta.
- El contexto de 131.072 tokens esta verificado exclusivamente en Apple Silicon de 32 GB con `--ssd-streaming`; en otros hardware o configuraciones el limite puede variar. `-c 262144` se rechaza por exceso de presupuesto.
- El modelo borrador DFlash2 no se redistribuye en el repositorio y debe descargarse de `RadixArk/Qwen4-35B-A3B-Dflash2` en un commit fijado; su ausencia desactiva la decodificacion especulativa.
- Dependencia de un runtime no estandar (`ds4`): no hay evidencia de compatibilidad con llama.cpp, Ollama, vLLM o TGI, lo que limita la portabilidad.
- Idiomas soportados no documentados; la unica referencia linguistica es la conversion s2tw para chino.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audreyt/Qwen4-35B-A3B-DS4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (antirez): https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- GGUF de unsloth (proyector de vision): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime ds4: https://github.com/audreyt/ds4
- Proyecto pi-kami: https://github.com/audreyt/pi-kami

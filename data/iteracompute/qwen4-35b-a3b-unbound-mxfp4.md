# IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4

## Resumen

Qwen4-35B-A3B-Unbound-MXFP4 es una cuantizacion de precision mixta, publicada por IteraCompute, del modelo `nokeepai/Qwen4-35B-A3B-Unbound`, una variante afinada del Qwen4 MoE de 35.000 millones de parametros totales y 3.000 millones activos. La build convierte los expertos enrutados del bloque `FusedMoE` a OCP MXFP4 (grupo de 32, busqueda de exponente E8M0 con tres candidatos por bloque) y la tabla PLE de 128 fragmentos a FP8-E4M3, manteniendo en BF16 nativo las 30 capas Gated DeltaNet, las 10 capas QSA de atencion dispersa, los mixers Hyper-Connection, los 40 expertos compartidos, los routers, los 333 tensores de vision, los embeddings y las 31 cabezas MTP.

El resultado es un checkpoint que reduce el peso en disco de 105,84 GiB (BF16) a 42,70 GiB, con 23,63 GiB de pesos residentes en GPU si se activa el offload de PLE en vLLM. Esto permite ejecutar un MoE multimodal de esta escala en una unica GPU de 32 GB, como una RTX 5090, y tambien en H100, A100 o aceleradores AMD ROCm mediante el kernel Marlin W4A16.

Su relevancia inmediata es practica: combina una licencia Apache-2.0 permisiva con un formato de cuantizacion estandarizado (OCP MXFP4 via `compressed-tensors`) que evita el bloqueo en un solo fabricante, algo poco comun en builds FP4 de modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas QSA (atencion dispersa), mixers Hyper-Connection, cabezas MTP |
| Parametros totales | 35B (35.000 millones, segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (3.000 millones, segun el identificador del modelo) |
| Longitud de contexto | no disponible (la model card cita evaluacion RULER a 32K) |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, E8M0, W4A16) en expertos enrutados; FP8-E4M3 en tabla PLE; BF16 nativo en el resto |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con vLLM y `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con una arquitectura hibrida poco convencional: 30 capas de Gated DeltaNet (mecanismo de estado lineal con compuertas) combinadas con 10 capas de QSA, una atencion dispersa, mas mixers Hyper-Connection entre capas. El bloque de expertos usa `FusedMoE` con 40 expertos compartidos y routers, y el modelo incorpora una tabla PLE (probablemente *Per-Layer Embeddings*) de 128 fragmentos, ademas de un codificador visual con 333 tensores `model.visual.*` y 31 tensores `mtp.*` para decodificacion especulativa con Multi-Token Prediction.

La cuantizacion de IteraCompute no modifica el entrenamiento, solo los pesos: cada bloque de 32 pesos de los 20.480 cortes de expertos enrutados busca entre tres exponentes E8M0 candidatos (`E_base - 1`, `E_base`, `E_base + 1`) el que minimiza el error de reconstruccion. El SQNR medio resultante es de 18,906 dB (minimo 17,76 dB, equivalente a un RMSE de aproximadamente 11,34%). La tabla PLE se comprime a FP8-E4M3 (19,07 GiB) y el resto de tensores criticos permanece en BF16 sin tocar. La build se genero desde el commit fijado `51d1db697eb4613ba5aa478d485f0df0feb06190` con validacion estructural y fichero `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y otros idiomas.
- Codigo y matematicas (el modelo base reporta 81,3% en MMLU y 94% en BFCL).
- Capacidades multimodales: el checkpoint conserva intactos los 333 tensores de vision.
- Tool calling y function calling nativo (BFCL exact tool calls del 94% en el modelo base).
- Soporte de agentes y razonamiento multi-paso, con cabezas MTP para decodificacion especulativa.
- Recuperacion de contexto largo: RULER 32K con 40/40 en el modelo base.
- Modo de pensamiento (thinking) segun la model card del modelo base, aunque no se detalla en la informacion disponible.
- Reduccion del 87% en deriva de escritura multilingue respecto al BF16, segun el autor.

## Casos de uso

- Asistente de codigo en produccion: el modelo soporta tool calling con 94% de exactitud en BFCL, por lo que puede integrarse en pipelines de CI/CD para generar parches, ejecutar pruebas y consultar APIs mediante function calling.
- Atencion al cliente multilingue: con contexto de al menos 32K tokens (RULER 40/40) y soporte de ingles, chino y otros idiomas, puede gestionar conversaciones multi-turno largas con historial extenso.
- Agente autonomo con herramientas externas: las cabezas MTP y el soporte de razonamiento multi-paso permiten planificar y ejecutar secuencias de llamadas a herramientas, siempre con moderacion y aprobacion humana por el 0,2% de rechazos de unboundBench.
- Analisis de documentos e imagenes: los tensores de vision en BF16 permiten procesar capturas, diagramas o PDFs renderizados junto a texto en un unico modelo.
- Despliegue en una sola GPU de consumo: con 23,63 GiB de pesos en GPU y offload de PLE a RAM o SSD, cabe en una RTX 5090 de 32 GB, lo que habilita prototipado local de un MoE de 35B.
- Servicio de inferencia en cluster heterogeneo: al soportar Marlin W4A16 en H100/A100 y ROCm en MI350X/MI355X, permite servir el mismo checkpoint en flotas NVIDIA y AMD sin reconvertir pesos.
- Generacion aumentada por recuperacion (RAG) en contexto largo: la ventana de 32K y el bajo coste de memoria permiten inyectar muchos fragmentos recuperados sin superar el presupuesto de VRAM.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base (`nokeepai/Qwen4-35B-A3B-Unbound`) en BF16, no de esta build cuantizada. La model card no publica benchmarks del checkpoint MXFP4.

| Benchmark | Modelo base BF16 | Build MXFP4 |
|---|---|---|
| MMLU | 81,3% | no disponible |
| BFCL (exact tool calls) | 94% | no disponible |
| RULER 32K | 40/40 | no disponible |
| unboundBench (tasa de rechazo) | 0,2% | no disponible |
| SQNR medio de pesos | referencia | 18,906 dB (min. 17,76 dB) |

## Requisitos de hardware

- VRAM estimada: 23,63 GiB de pesos residentes en GPU con offload de PLE activado (`--engram-config '{"disk_offload":true}'`); sin offload, los 19,07 GiB de la tabla PLE se suman a la GPU.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) de forma nativa; AMD ROCm (MI350X/MI355X); Hopper (H100) y Ampere (A100, RTX 3090, RTX 4090) mediante Marlin W4A16.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB con offload de PLE; en RTX 4090 de 24 GB el margen es muy ajustado y depende del offload y de la longitud de contexto.
- Opciones de despliegue: vLLM (libreria declarada), con kernels Marlin W4A16 para Ampere/Hopper y soporte nativo en Blackwell y ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4 | 35B totales / 3B activos | 32K (RULER) | SQNR 18,906 dB; benchmarks del cuantizado no disponibles | Apache-2.0 | Hugging Face, vLLM |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | 32K (RULER) | MMLU 81,3%, BFCL 94%, RULER 40/40 | Apache-2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | 32K (RULER) | SQNR 20 dB (parcial); 24,57 GiB en GPU | Apache-2.0 | Hugging Face |

La diferencia clave entre MXFP4 y NVFP4 es de compatibilidad: MXFP4 es un formato OCP abierto que funciona en NVIDIA y AMD, mientras que NVFP4 esta orientado a Blackwell. El coste es una perdida de fidelidad de aproximadamente 1 dB de SQNR y 0,94 GiB adicionales de pesos en GPU.

## Limitaciones y advertencias

- El modelo base Unbound reduce los rechazos en unboundBench al 0,2%, lo que implica una tendencia a no negarse ante peticiones sensibles; es obligatorio aplicar moderacion, politicas y aprobacion humana antes de conectar herramientas externas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks del checkpoint cuantizado no se han publicado.
- La cuantizacion MXFP4 introduce un error de reconstruccion de pesos de aproximadamente 11,34% RMSE; el impacto en tareas de razonamiento fino o codigo no esta medido.
- El contexto maximo no se declara explicitamente; la evaluacion RULER a 32K sugiere ese orden, pero no confirma el limite real.
- El soporte multilingue se declara de forma generica (en, zh, multilingual); no hay evaluaciones por idioma.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El offload de PLE a RAM o SSD introduce latencia adicional dependiente del ancho de banda de memoria host.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la build comparten esa licencia; conviene revisar los terminos del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Commit de referencia: `51d1db697eb4613ba5aa478d485f0df0feb06190` (sin URL directa disponible)

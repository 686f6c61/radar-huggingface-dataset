# Cheblan/Qwen4-35B-A3B-faf

## Resumen

Qwen4-35B-A3B-faf es una version pre-cuantizada en formato `.faf` del modelo Qwen/Qwen4-35B-A3B, publicada por el desarrollador Cheblan. Se trata de un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado para ejecutarse en memoria unificada de AMD Strix Halo (Ryzen AI Max+ 395, 128 GB de LPDDR5X-8533, arquitectura gfx1151 / RDNA 3.5) mediante el motor de inferencia faf.

El paquete incluye dos variantes de pesos: `weights_speedy.faf` (24,24 GiB), cuantizada con GPTQ FP64 ActOrder sobre una ventana de calibracion de 1.048.576 tokens, y `weights_near_native.faf` (36,05 GiB), una referencia de alta precision en Q8. La cuantizacion prioriza la precision en expertos (q5g64) y capas de mezcla, manteniendo `embed` en bf16 y `lm_head`, `attn_o`, `hc_down` y `hc_up` en q8g64.

Su relevancia radica en que permite desplegar un modelo multimodal de tipo imagen-texto, con 1 millon de tokens de contexto nativo y soporte de decodificacion especulativa con cabezas MTP, en un equipo de escritorio con memoria unificada en lugar de un servidor con GPU H100. La licencia Apache 2.0 facilita su uso comercial, siempre que se respete la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (30 capas GDN + 10 capas QSA, 256 expertos enrutados top-8 + 1 experto compartido, cabezas MTP en `mtp.layers.0`) |
| Parametros totales | 35.000 millones (indicado en el nombre y la model card como 35B) |
| Parametros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (configurado en calibracion como 256 x 4.096) |
| Tipos de cuantizacion | GPTQ ActOrder FP64 en `weights_speedy.faf`: exp_gu/exp_down q5g64, gdn_in/gdn_out q6g64, attn_o/hc/lm_head q8g64, attn_qkv/sh/ple_kv/mtp_fc q8g32, embed bf16. Referencia Q8 en `weights_near_native.faf` (`default=q8g64`, `gdn_in=q8g32`, `attn_qkv=q8g32`, `sh_gu=q8g32`, `embed=bf16`) |
| Idiomas soportados | No disponible en el repositorio. El corpus de calibracion es 80,5 % ingles y codigo, 8,6 % multilingue, 7,8 % ruso y 3,1 % chino; no implica idiomas oficialmente soportados |
| Licencia | Apache 2.0 |
| Formato de pesos | `.faf` (faf v6), con `model.safetensors` y tags de safetensors en el repositorio; repo de 86,4 GB en total |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE hibrida con 40 capas: 30 capas GDN (gated delta network, una variante de atencion linear con estado recurrente) y 10 capas QSA (atencion con sparsity), lo que combina eficiencia de atencion linear con capacidad de recuperacion de contexto largo en el 25 % de las capas. Complementariamente, el checkpoint incorpora una capa MTP (`mtp.layers.0`) pensada para decodificacion especulativa, y un modulo PLE (predictive lookup embeddings) con sus propias matrices `ple_kv` y `hc_up`/`hc_down`.

La cuantizacion la realiza el autor con scripts propios del repositorio `Cheblan/faf` (`tools/quantize_qwen4moe_pareto_gptq.py`). El pack `weights_speedy.faf` aplica GPTQ en precision FP64 con ActOrder, grupos estaticos (`static_groups=True`) y una contraccion Empirical Bayes con tau=384 en los expertos, usando un corpus de calibracion de 2.827 registros UTF-8 (9,77 MB, sha256_16 `9aa8e69cebdbfe58`), estrictamente compatible con AGPL-3.0, con 256 secuencias de 4.096 tokens en perfil v31. Los scripts de calibracion y conversion son `tools/calib/render_calib.py`, `tools/calib/stream_buf.py` y `tools/convert_qwen4moe.cpp`. No hay informacion sobre datos de preentrenamiento, RLHF o DPO del modelo base, solo sobre el proceso de cuantizacion. El runtime `faf-server` incluye una opcion de proyeccion de la direccion de rechazo (`uncensor = on`) que modifica el comportamiento de seguridad; conviene tratarlo como un caveat y no como una capacidad documentada del modelo.

## Capacidades

- Generacion de texto multimodal: la pipeline es `image-text-to-text`, con entrada de imagen y texto.
- Razonamiento y modo "thinking": el corpus de calibracion incluye `math_stem_think`, y la model card menciona etiquetas think en el formato del modelo base.
- Codigo e instrucciones: el corpus de calibracion dedica 42 chunks a instrucciones de codigo y 34 a matematica y STEM.
- Uso agentico y multirroundo: 44 chunks de calibracion son de `agentic_multiturn_tools`, y el tag `agentic` apunta a soporte de llamadas a herramientas y razonamiento en varios pasos.
- Contexto largo de hasta 1.048.576 tokens, con evaluacion especifica en cola larga (`WT2-32K tail @ first=28672`).
- Decodificacion especulativa mediante cabezas MTP (`speculative-decoding`, `mtp` en tags).
- Capacidades multilingues en la calibracion (ingles, ruso y chino), pero sin declaracion oficial de idiomas soportados.
- Compatibilidad especifica con AMD Strix Halo gfx1151 y el motor `faf` (no es un checkpoint genérico de llama.cpp ni de vLLM).

## Casos de uso

- Atencion al cliente automatizada de contexto largo: el modelo puede mantener hilos de conversacion de cientos de miles de tokens, releyendo historiales completos de incidencias sin truncar, gracias a su ventana nativa de 1.048.576 tokens y a las capas GDN/QSA que reducen el coste de atencion en contexto largo.
- Analisis de documentos e imagenes de forma conjunta: al ser `image-text-to-text`, sirve para extraer informacion de capturas, formularios escaneados o diagramas junto al texto asociado, alimentando un pipeline en el que el modelo responde directamente con la ficha extraida.
- Agente de desarrollo de codigo con herramientas: el entrenamiento y la calibracion orientados a `agentic_multiturn_tools` y `code_instruct` lo hacen adecuado para un bucle agente que inspeccione repositorios, ejecute comandos y aplique parches en varios pasos.
- Razonamiento matematico y STEM de largo alcance: en problemas con enunciados o derivaciones que no caben en una ventana de 8K-32K, el contexto de 1M permite arrastrar todas las hipotesis previas sin resumir.
- Despliegue en estacion de trabajo con memoria unificada: en un equipo AMD Ryzen AI Max+ 395 de 128 GB, el pack `weights_speedy.faf` (24,24 GiB) deja margen sobrado para el cache KV a contextos largos, lo que permite prototipar un asistente privado en local sin servidor GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye evaluacion contra BF16 en `WT2-4K`, `OOD-v3-4K`, `S4K` y cola larga, por lo que es util como referencia para estudiar el impacto de GPTQ ActOrder en modelos MoE frente a Q8.
- Procesamiento por lotes de transcripciones o registros: con el corpus de calibracion en 80,5 % texto y codigo, encaja en tareas de extraccion estructurada (`raw_structured`) a partir de conversaciones y logs largos.
- Generacion especulativa en servidor local: las cabezas MTP permiten activar decodificacion especulativa en `faf-server` para reducir la latencia por token a cambio de algo mas de memoria.

## Benchmarks y rendimiento

Los datos disponibles son evaluacion de calidad de cuantizacion contra el BF16 del propio checkpoint en cuatro conjuntos, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Suite | Arm | Mean KLD | p50 | p95 | max | Top-1 | Delta PPL | BF16 PPL |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| WT2-4K (4.095) | old | 0,02909 | 0,00917 | 0,11402 | 2,6647 | 92,87 % | +0,0680 | 6,1427 |
| WT2-4K (4.095) | v2 | 0,03114 | 0,00930 | 0,12144 | 2,4047 | 92,97 % | +0,0677 | 6,1427 |
| WT2-4K (4.095) | v3 | 0,02849 | 0,00892 | 0,10880 | 1,2446 | 93,26 % | +0,0325 | 6,1427 |
| WT2-4K (4.095) | v3.1 | 0,03098 | 0,00964 | 0,11583 | 1,7744 | 93,04 % | +0,0526 | 6,1427 |
| WT2-4K (4.095) | Q8 nn | 0,01633 | 0,00487 | 0,06596 | 1,7209 | 95,51 % | +0,0247 | 6,1427 |
| OOD-v3-4K (4.095) | old | 0,13924 | 0,00595 | 0,59802 | 18,3446 | 91,40 % | -0,2315 | 14,7137 |
| OOD-v3-4K (4.095) | v2 | 0,13487 | 0,00639 | 0,52654 | 19,5465 | 91,94 % | -0,1183 | 14,7137 |
| OOD-v3-4K (4.095) | v3 | 0,12578 | 0,00614 | 0,52610 | 16,8793 | 92,06 % | -0,0024 | 14,7137 |
| OOD-v3-4K (4.095) | v3.1 | 0,13009 | 0,00591 | 0,54465 | 12,8843 | 92,53 % | -0,4482 | 14,7137 |
| OOD-v3-4K (4.095) | Q8 nn | 0,11876 | 0,00415 | 0,51334 | 12,2305 | 93,09 % | -0,1141 | 14,7137 |
| S4K (297) | old | 0,03096 | 0,01338 | 0,10082 | 1,3490 | 93,27 % | +0,1855 | 6,8579 |
| S4K (297) | v2 | 0,03051 | 0,01336 | 0,10185 | 0,9410 | 93,60 % | +0,0961 | 6,8579 |
| S4K (297) | v3 | 0,02700 | 0,01310 | 0,10545 | 0,4553 | 94,61 % | -0,0616 | 6,8579 |
| S4K (297) | v3.1 | 0,03400 | 0,01474 | 0,10028 | 1,2127 | 92,93 % | +0,0218 | 6,8579 |
| S4K (297) | Q8 nn | 0,02138 | 0,00849 | 0,07038 | 0,4496 | 92,93 % | +0,0442 | 6,8579 |

La evaluacion de cola larga (`WT2-32K tail @ first=28672`) aparece mencionada en la model card, pero los datos de esa tabla estan truncados en la informacion disponible. El repositorio no publica cifras de throughput o latencia medidos.

## Requisitos de hardware

- Memoria: `weights_speedy.faf` ocupa 26.032.275.456 bytes (24,24 GiB) y `weights_near_native.faf` ocupa 38.709.411.840 bytes (36,05 GiB); el repo completo suma 86,4 GB. A ello hay que anadir el cache KV, que a contexto de 1M puede ser considerable en memoria unificada.
- Configuracion objetivo: AMD Strix Halo con gfx1151 (AMD Ryzen AI Max+ 395, 128 GB de memoria unificada LPDDR5X-8533). El pack esta diseñado para ejecutarse en esa plataforma mediante el motor `faf`.
- GPUs NVIDIA: no disponible. No hay informacion en el repositorio sobre compatibilidad con A100, H100, RTX 4090 u otras GPU, ni si cabe en memoria grafica de consumo.
- Una GPU de consumo con 24 GB no puede cargar por si sola los 24,24 GiB de `weights_speedy.faf` mas cache KV y overhead; en una RTX 4090 de 24 GB no cabria completo.
- Opciones de despliegue: `faf-server` (motor faf, repositorio yl `Cheblan/faf`); con mejoras de decodificacion especulativa via MTP. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI con este formato `.faf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-faf (este) | 35B totales / ~3B activos | 1.048.576 | `.faf` (GPTQ ActOrder, pack Q8 separado) | Apache 2.0 | Optimizado para AMD Strix Halo y motor faf |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.048.576 | BF16 (safetensors) | Apache 2.0 | Referencia de calidad; requiere mas memoria que el pack cuantizado |
| `weights_near_native.faf` | 35B totales / ~3B activos | 1.048.576 | `.faf` Q8 | Apache 2.0 | Alta precision, 36,05 GiB; menor perdida frente a BF16 (KLD 0,016 en WT2-4K) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion disponible sobre otros MoE de 35B-A3B comparables |

## Limitaciones y advertencias

- Sesgos: no se han publicado evaluaciones de sesgo; el corpus de calibracion esta dominado por ingles y codigo (80,5 %), lo que puede degradar el comportamiento en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, no hay datos de tasa de alucinacion. Las cifras de KLD (p. ej. 0,03098 de media y max 1,7744 en WT2-4K para v3.1) indican desviacion frente a BF16, especialmente en la cola de tokens mas improbables.
- Idiomas: el repositorio no declara idiomas soportados; la mezcla de calibracion (ingles, ruso, chino, multilingue) no garantiza calidad equivalente.
- Licencia: Apache 2.0, reutilizable comercialmente, pero incluye un `LICENSE` propio y es un derivado cuantizado de Qwen/Qwen4-35B-A3B; conviene revisar tambien los terminos y avisos del modelo base.
- Runtime especifico: el formato `.faf` no es un formato estandar; requiere el motor `faf` del mismo autor. No hay portabilidad documentada a llama.cpp, vLLM, Ollama o TGI.
- Hardware: el pack esta pensado para memoria unificada AMD gfx1151; con GPU NVIDIA no hay informacion de compatibilidad.
- Modificacion de comportamiento: `faf-server` trae activado por defecto un `Runtime Uncensor` con proyeccion de direccion de rechazo (`uncensor = on`), que altera el comportamiento de seguridad del modelo base. Debe revisarse antes de ponerlo en produccion.
- Evaluacion limitada: los benchmarks publicados son de calidad de cuantizacion vs BF16 del propio checkpoint, no de capacidades (no hay MMLU, HumanEval, GSM8K ni resultados de vision). La tabla de cola larga de 32K esta truncada en la informacion disponible.
- Versionado: el autor publica varias iteraciones (`old`, `v2`, `v3`, `v3.1`) y no hay declaracion de que ninguna sea definitiva; los fingerprints (`prebuilt_fingerprint: 29388f0e2380e77d`, `source_fingerprint: 7403bf0680f2a0d0`) deben verificarse al descargar.
- Adopcion reduzida: el repositorio tiene 404 descargas y 1 like, por lo que no hay un ecosistema grande de usuarios ni soporte comunitario contrastado.

## Enlaces

- [Hugging Face: Cheblan/Qwen4-35B-A3B-faf](https://huggingface.co/Cheblan/Qwen4-35B-A3B-faf)
- [Repositorio del motor faf](https://github.com/Cheblan/faf)
- [Coleccion de cuantizaciones faf](https://huggingface.co/collections/Cheblan/faf-quantizations)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

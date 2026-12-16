# dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF

## Resumen

`dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF` es una cuantizacion GGUF de precision mixta de **Qwen4-35B-A3B**, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, 256 expertos enrutados y arquitectura hibrida Gated DeltaNet + atencion dispersa con 1M de tokens de contexto. Lo publica el usuario dkappe, no el equipo de Qwen, y deriva del checkpoint oficial `Qwen/Qwen4-35B-A3B` (licencia Apache-2.0).

La particularidad de este build es que reutiliza el manifiesto de asignacion por tensor (`tensor-allocation`) publicado por IST-DASLab para su release `Q4_K_S` GSQ-RCO, pero **no** sus pesos cuantizados: parte del BF16 de `unsloth/Qwen4-35B-A3B-GGUF`, sube cada tipo dos niveles de cuantizacion y cuantiza localmente con `llama-quantize`. El resultado es un shard de 30,32 GB (28 GiB) con un promedio de ~10,11 BPW sobre el conjunto completo de 912 tensores.

Es relevante como ejemplo practico de cuantizacion heterogenea guiada por manifiesto, pero **el repositorio esta incompleto**: solo incluye el shard 1 (los 911 tensores del LLM) y falta el shard 2 con la tabla n-gram (`per_layer_token_embd.weight`), indispensable para ejecutar el modelo. Sin ese fichero, el GGUF no arranca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`; hibrida Gated DeltaNet + atencion dispersa, MoE con 256 expertos enrutados |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Precision mixta: Q8_0 (361 tensores), F32 (335), Q6_K (127), BF16 (78), Q5_K (8), Q4_K (2); ftype global Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards; solo se publica el shard 1) |

Datos adicionales del build: 30.323.933.536 bytes (28 GiB) para el shard 1; 911 tensores en el shard 1 y 912 en el mapeo completo; `token_embd.weight` (1,02 GB) mantenido en BF16; capa draft MTP (`blk.40.*`) incluida en Q6_K; ~10,1139 BPW sobre el conjunto de 912 tensores (incluyendo la copia BF16 de 39.063,38 MiB de la tabla PLE); shard 1 aislado ≈ 28.910,59 MiB. Tiempo de cuantizacion ~9,7 min con mmap y 32 GB de RAM (`--max-buffer-size 2048`). No se uso imatrix.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de **Gated DeltaNet** (mecanismo de atencion lineal con estado recurrente) con capas de **atencion dispersa**, dentro de un esquema MoE de 256 expertos enrutados que activa 3B de los 35B parametros por token. La arquitectura se identifica en el GGUF como `qwen4exp` e incluye una capa draft MTP (multi-token prediction) en `blk.40.*`, presente en el shard 1 cuantizada a Q6_K. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada imagen+texto.

Sobre el entrenamiento del modelo base no hay informacion en la model card: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: los tres shards BF16 de `unsloth/Qwen4-35B-A3B-GGUF` (36,11 + 35,74 + 40,96 GB) se fusionaron con `llama-gguf-split --merge` (112,8 GB, 912 tensores) y se re-dividieron con `--split-max-size 75G` para aislar el shard del LLM. Cada tipo del manifiesto `Q4_K_S` de DASLab se mapeo dos niveles hacia arriba (Q2_0/Q2_K → Q4_K; Q3_K → Q5_K; IQ4_XS/Q4_K → Q6_K; Q6_K de `output.weight` → Q8_0; Q8_0 sin cambios; BF16/F32/F16 sin cambios), y se anadio `per_layer_token_embd.weight=BF16` para copiar la tabla PLE sin cuantizar. El generador ordena las entradas por longitud descendente de nombre porque `llama-quantize --tensor-type` compila cada nombre como `std::regex` y usa `regex_search` con primera coincidencia (de lo contrario `output.weight` eclipsaria a `blk.40.attn_output.weight`). Es un build k-quant escalar de llama.cpp: no hay pesos aprendidos por GSQ ni se re-ejecuto RCO con un presupuesto de 6,5 bpw, sino que se reutiliza el resultado de busqueda de DASLab desplazado, lo que el autor califica explicitamente de heuristica.

## Capacidades

- Generacion de texto y razonamiento con ventana de contexto de hasta 1M tokens.
- Procesamiento multimodal imagen-texto segun el `pipeline_tag` declarado (`image-text-to-text`).
- Eficiencia de inferencia propia de un MoE: 3B parametros activos por token frente a 35B totales.
- Decodificacion especulativa mediante la capa draft MTP (`blk.40.*`) incluida en el shard.
- Tabla n-gram por capa (`per_layer_token_embd.weight`, tipo PLE/Engram) usada como lookup de una fila por token, mapeada desde SSD y nunca en VRAM.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- **Evaluacion de estrategias de cuantizacion heterogenea**: el repo sirve como referencia reproducible para quien quiera aplicar un manifiesto por tensor de un release ajeno (DASLab) sobre pesos BF16 propios, subiendo tipos dos niveles y verificando la asignacion con la tabla de histograma. Util para laboratorios que calibran el compromiso tamano/calidad en modelos MoE.
- **Inferencia local de contexto largo en hardware con ~30 GB de VRAM**: con el modelo base de 1M de tokens de contexto y 3B activos, encaja en estaciones de trabajo con una GPU de 32-48 GB (o dos consumer de 24 GB) para analisis de documentos extensos, resumenes de repositorios o revision de contratos largos.
- **Procesamiento de documentos con imagen y texto**: el pipeline `image-text-to-text` permite extraer informacion de capturas, formularios escaneados o diagramas acompanados de instrucciones textuales, integrado en pipelines de digitalizacion.
- **Servicio de chat con decodificacion especulativa**: la capa MTP incluida permite acelerar la generacion en llama.cpp, util en asistentes conversacionales con muchos usuarios concurrentes donde cada token cuenta en latencia.
- **Despliegue en entornos air-gapped con llama.cpp**: al ser GGUF y no requerir frameworks Python pesados, se puede servir con llama.cpp (build 12973 o superior, commit `59b716523`, soporte Qwen4 via `ggml-org/llama.cpp#33626`) en infraestructura sin acceso a internet.
- **Prototipado de agentes con contexto de 1M**: el modelo puede mantener estado de conversacion o de tarea muy largo; sin embargo, antes de usarlo en produccion hay que completar el shard 2 con una tabla n-gram compatible y validar calidad, ya que el autor no ejecuto benchmarks de tarea.
- **Cuantizacion de referencia para pipelines CI**: el script `scripts/gen_q6k_tensor_types.py` y la invocacion exacta de `llama-quantize --keep-split --tensor-type-file` documentan un flujo automatizable para regenerar el shard tras actualizaciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ejecuto benchmarks de tarea y que las cifras de DASLab se midieron con la tabla BF16 (no con la tabla `UD-Q5_K_M` de 15,36 GB usada en su prueba de humo). Solo se documenta el rendimiento del proceso de cuantizacion (~9,7 min) y las metricas de tamano/BPW.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~28-30 GB para el shard 1 en Q6_K con precision mixta; la tabla n-gram no consume VRAM (lookup mapeado desde SSD, una fila por token), pero ocupa disco: 40,96 GB en BF16, 21,76 GB en Q8_0 o 11,52-15,36 GB en builds UD de unsloth.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S 48 GB o RTX 6000 Ada; en consumer, dos RTX 4090 de 24 GB (48 GB combinados) o una RTX 5090 de 32 GB.
- **Cabe en consumer GPU**: si, en configuraciones de 32 GB o dual-GPU de 24 GB; no cabe en una unica GPU de 16 GB o menos sin descargar capas a RAM.
- **RAM del sistema**: 32 GB suficientes para cuantizar con `--max-buffer-size 2048`; para inferencia conviene al menos 32-64 GB para cache y mapeo de la tabla PLE.
- **Opciones de despliegue**: llama.cpp (obligatorio: build 12973, commit `59b716523`, con soporte Qwen4); el formato GGUF no es compatible con vLLM/TGI sin conversion a otro formato. El shard 2 debe colocarse junto al shard 1 con el nombre `Qwen4-35B-A3B-GSQ-RCO-Q6_K-00002-of-00002.gguf` o pasarse con `--ple`.
- **Latencia y throughput**: no disponible; el autor solo realizo una prueba de humo sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Tamano en disco | Licencia | Estado |
|---|---|---|---|---|---|
| dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF | 35B / 3B | 1M | 30,32 GB (shard 1) + tabla n-gram aparte | Apache-2.0 | Incompleto: falta shard 2 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Q4_K_S) | 35B / 3B | 1M | 20,92 GB / 4,50 BPW | Apache-2.0 | Completo, con tablas n-gram BF16 y Q8_0 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q5_K_M) | 35B / 3B | 1M | shard 2 de 15,36 GB (UD-IQ4_NL: 11,52 GB) | Apache-2.0 | Completo, builds UD |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B / 3B | 1M | 112,8 GB en 3 shards | Apache-2.0 | Checkpoint de referencia |

Este build ocupa una posicion intermedia en precision (~10,11 BPW globales, 30,32 GB) entre el BF16 original (112,8 GB) y el Q4_K_S de DASLab (20,92 GB), pero con la desventaja de que no es autonomo: depende de una tabla n-gram externa que el usuario debe obtener por su cuenta.

## Limitaciones y advertencias

- **Repositorio incompleto**: falta el shard 2 (`per_layer_token_embd.weight`), necesario en tiempo de ejecucion. Sin el, el modelo no arranca. Hay que aportar una tabla compatible (BF16 de 40,96 GB, Q8_0 de 21,76 GB o un shard UD de unsloth de 11,52-15,36 GB) y colocarla con el nombre de split esperado o pasarla con `--ple`.
- **Asignacion heuristica, no optima**: el manifiesto es el resultado de busqueda de DASLab para Q4_K_S desplazado dos niveles; no se re-ejecuto RCO a 6,5 bpw ni se usaron pesos aprendidos por GSQ. La calidad real de esta combinacion no esta medida.
- **Sin benchmarks**: no hay evaluaciones de tarea; el autor solo hizo una prueba de humo con la tabla `UD-Q5_K_M`. No se puede afirmar paridad de calidad con el BF16.
- **Dependencia de version de llama.cpp**: requiere soporte Qwen4 (`ggml-org/llama.cpp#33626`, build 12973, commit `59b716523`); versiones anteriores no cargaran la arquitectura `qwen4exp`.
- **Riesgo de alucinacion y sesgos**: no disponible; no hay informacion sobre sesgos del modelo base ni evaluaciones de robustez.
- **Idiomas**: no declarados; no se puede asumir cobertura multilingue concreta.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la tabla n-gram que se anada, que puede tener su propia licencia.
- **Caveat de produccion**: al no haber imatrix ni validacion de calidad, no se recomienda su uso en produccion sin una evaluacion propia frente al BF16 o al Q4_K_S de DASLab.
- **Uso de disco**: ademas de los 30,32 GB del shard 1, hay que reservar entre 11,5 y 41 GB para la tabla n-gram segun la variante elegida.

## Enlaces

- Hugging Face: https://huggingface.co/dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GSQ-RCO de IST-DASLab (manifiesto y tablas n-gram): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Builds UD de unsloth (input BF16 y shards n-gram alternativos): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626

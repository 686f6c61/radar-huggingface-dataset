# LeonidasTGBU/Temple-Tiny-Dory2-4B-Complete

## Resumen

Temple-Tiny-Dory2-4B-Complete es un paquete de publicacion autonomo de un modelo de lenguaje de aproximadamente 4.234B de parametros activos, desarrollado por el usuario LeonidasTGBU bajo las etiquetas temple-models y runa-os. Se distribuye como un bundle "completo" que incluye los pesos base en 6 shards safetensors (7,89 GiB), parches de motor para vLLM y kernels de serving, un manifiesto de integridad SHA-256, artefactos de cuantizacion H-Tern de 5 trits y un "cartucho" Engram v2 con metricas de reduccion de perplejidad.

El modelo emplea una arquitectura propietaria `Dory2ForCausalLM` con 52 capas totales pero solo 6 capas de atencion, atencion multi-cabeza latente (MLA) con subsampleado k4v2 y una ventana nominal de 262.144 posiciones mediante RoPE con theta 1.000.000. Segun el recibo de serving incluido, el modelo declara no ser MoE y cuenta con 24 cabezas de atencion, 8 cabezas KV, dimension oculta 3072 y vocabulario de 131.072 tokens.

Su relevancia ahora es limitada pero singular: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y toda la informacion tecnica procede exclusivamente de la model card del autor y del recibo de roofline incluido. Es un artefacto de investigacion de autor individual, orientado a servir contextos muy largos (hasta 200K verificados con recall 1,0 en NIAH) con un consumo de KV cache reducido en ~31x frente a bf16 estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2 (`Dory2ForCausalLM`), transformer con atencion latente multicabezas (MLA) y atencion subsampleada; 52 capas, de las cuales 6 son capas de atencion |
| Parametros totales | no disponible |
| Parametros activos | 4.234B (no MoE) |
| Longitud de contexto | 262.144 posiciones (`max_position_embeddings`); evaluado con `ctx_len` 200.000 |
| Tipos de cuantizacion | Cuantizacion H-Tern de 5 trits incluida en `htern/`; bf16 nativo para el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards, 7,89 GiB) + manifiesto `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

La arquitectura declarada en el recibo de serving es `dory2`: 52 capas con `num_attn_layers: 6`, `hidden_size: 3072`, 24 cabezas de atencion, 8 cabezas KV y `head_dim: 128`. La atencion es MLA con dimension latente `d_c = 256` y dimension RoPE `d_r = 64`, lo que permite un perfil de cache subsampleado k4v2 (`k4v2_g128`) con una tasa de compresion medida de 31,03x frente a KV en bf16 (792 bytes/token frente a 24.576 bytes/token). El recibo reporta que esta compresion pasa la comprobacion de absorcion con diferencia maxima absoluta de 6e-08, aunque la ratio de compresion del probe es 2,194. Asimismo, informa de un unico buffer RoPE de 1.048.576 bytes con error maximo fp64 de 1,192e-07 y `yarn_factor: 1.0`.

En cuanto a entrenamiento, la model card no documenta numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo que si describe es un componente "Engram v2 Cuckoo Cartridge" cuyo informe indica `passed=True` con `base_nll=3.409378` y `plugged_nll=0.330306` (ganancia NLL de 3,079). Tambien reporta un recibo de atencion a largo contexto (`check2_200k_rope_niah`) con 4 aciertos sobre 4 needles colocados en posiciones 20.000, 80.000, 140.000 y 190.000, depths 0,1 / 0,4 / 0,7 / 0,95, recall 1,0. Existe un `check2b_dense_256_uuid_niah` cuyo resultado no esta completo en el texto disponible. La supervision de mencion de "bo15_flag: eval.fleet_200k_mla_3x_gate_v1" sugiere un protocolo de evaluacion interno propietario del autor.

## Capacidades

- Generacion de texto autoregresiva en `transformers` con `trust_remote_code=True`.
- Procesamiento de contextos muy largos: ventana declarada de 262.144 tokens y evaluacion NIAH hasta 200.000 con recall 1,0 en las profundidades probadas.
- Carga de "cartuchos" Engram v2 para modificar el comportamiento del modelo con diferentes pesos de NLL; el buckled cartridge incluido reduce la NLL de 3,409 a 0,330 sobre el conjunto evaluado.
- Ejecucion con un plugin de vLLM propietario (`engine_patches/temple_vllm_plugin`) y kernels de serving incluidos.
- Cuantizacion alternativa mediante artefactos H-Tern de 5 trits junto con un kernel empaquetado (`packed_5trit_kernel.py`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No hay evidencia en la documentacion de soporte de tool calling, function calling, agentes multi-paso, vision, audio ni razonamiento especifico en modo "thinking". La ruta de checkpoint de referencia se llama `p1_nothink_33k_live`, lo cual sugiere que la version publicada no es la variante con etiquetas think.

## Casos de uso

- Recuperacion de aguja en pajar sobre documentacion corporativa larga: el recibo NIAH 200K con recall 1,0 permite indexar y consultar un "needle" en posiciones intermedias de libros o expedientes extensos con una sola pasada y una cache de KV de 0,1475 GiB frente a 4,578 GiB en bf16.
- Analisis de codigo a escala de monorepo: la combinacion de 262K de contexto y MLA con compresion 31x permite cargar la totalidad de un repositorio mediano en una sola ventana, util para revisiones de dependencias, busqueda de simbolos o explicacion de modulos.
- Investigacion sobre decodificacion con cartuchos Engram: el paquete incluye el cartucho `engrams/v2` y scripts de co-adaptacion (`dual_engram_coadapt.py`), por lo que sirve como artefacto reproducible para estudiar la modificacion de NLL con extraccion de memoria externa.
- Serving en un nodo con GPU consumer: el modelo en bf16 ocupa ~7,89 GiB de pesos mas una cache KV de ~150 MiB para 200K, lo que permite colocar en una unica GPU de 24 GB configuraciones de 16K o 32K con margen sobrado.
- Prototipado de un servidor compatible con OpenAI: el plugin de vLLM y el tag `endpoints_compatible` facilitan exponer el modelo como endpoint local para evaluacion con la API de chat completions.
- Evaluacion de cuantizacion de 5 trits: los artefactos H-Tern y el kernel empaquetado permiten medir el impacto en perplejidad de un esquema de baja numeracion alternativo a int4/int5.
- Pruebas de reproducibilidad de infraestructura de investigacion: el manifiesto `SHA256SUMS.txt` y los scripts `runa_flags.py` y `flags.toml` permiten verificar el estado exacto de pesos y flags de ejecucion en una flota.

## Benchmarks y rendimiento

No hay benchmarks estandar publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son los recibos internos incluidos:

| Prueba | Resultado |
|---|---|
| Engram v2 cartridge (`passed`) | `base_nll=3.409378`, `plugged_nll=0.330306`, `nll_gain=3.079072` |
| NIAH 200K (`check2_200k_rope_niah`) | 4/4 aciertos, `needle_recall=1.0`, posiciones 20K / 80K / 140K / 190K |
| Compresion de KV shot (MLA k4v2) | `compression_ratio=31.03`, `sub4_probe_compression_ratio=2.194` |
| Error RoPE fp64 | max 1,192e-07 sobre un buffer de 1 MiB |
| Absorcion de atencion | max `abs_diff=6e-08` |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8.467.889.560 bytes (~7,89 GiB) en bf16. Hay que sumar activaciones y cache KV; con MLA k4v2 la cache a 200K son 0,1475 GiB y a 16K serian del orden de 12 MiB, muy por debajo de los 4,578 GiB que ocuparia una cache bf16 completa.
- GPU recomendadas: por debajo de 10 GiB de pesos, cabe con holgura en GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070) y de 16/24 GB (RTX 4060 Ti 16 GB, RTX 4090) con contexto ampliado. En gama profesional, A100, H100, L40S o RTX 6000 Ada permiten ademas servirlos con el plugin de vLLM.
- Encaje en GPU consumer: si, para inferencia en bf16 en una GPU de 12 GB o superior con cuantizacion adicional o contextos volubles.
- Opciones de despliegue: vLLM con `engine_patches/temple_vllm_plugin` (comando documentado con `--max-model-len 16384 --gpu-memory-utilization 0.85`), `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`, y kernel de 5 trits empacado. No hay instrucciones de llama.cpp, Ollama, TGI ni GGUF en el repo.
- Latencia y throughput: no disponibles. El recibo informa de "P4 Roofline Receipt" como marco de medicion, pero no expone numeros de throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publico | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Dory2-4B-Complete (LeonidasTGBU) | 4.234B activos, no MoE | 262.144 nominales / 200K NIAH verificado | no disponible | interno (NLL, NIAH) | Hugging Face, 0 descargas |
| Otros modelos de ~4B con contexto extendido (familia habitual de 4B) | ~4B | hasta 128K en configuraciones tipicas | depende del proveedor | no disponible en esta ficha | no disponible |
| Otros modelos MLA con contexto muy largo (~4B - 70B) | variable | 128K-1M | variable | no disponible en esta ficha | no disponible |

No se dispone de numeros comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- No hay licencia declarada en el repositorio. En consecuencia, no se puede asumir permiso de uso comercial, redistribucion ni modificacion derivada. Todo despliegue productivo debe consultarse con el autor antes de ejecutarse.
- El modelo requiere `trust_remote_code=True` y ejecuta codigo Python incluido en el propio repositorio (`temple_vllm_plugin`, scripts de kernels de 5 trits, scripts de Engram). Esto implica riesgo de ejecucion arbitraria en el entorno de reasoning; requiere revision de seguridad previa.
- Solo 6 de 52 capas tienen atencion. Esta arquitectura inusual no cuenta con evaluacion publica externa, por lo que su comportamiento fuera de las tareas probadas (NIAH, NLL con engram) es desconocido.
- Los datos de evaluacion (`nll_gain=3.079`, `needle_recall=1.0`) los aporta el propio autor y no hay evidencia independiente de replicabilidad.
- No hay documentacion sobre multilingue, sesgos demograficos, ni conducta en produccion (tool calling, agentes).
- El cartucho Engram reduce la NLL hasta 0,330 sobre el conjunto de prueba propio; esta cifra anormalmente baja sugiere sobreajuste al prefijo o dataset de evaluacion, y no debe extrapolarse a tareas generales.
- El `yarn_factor: 1.0` en la prueba a 200K indica que la extension se logra con RoPE puro configurado a theta 1e6; el comportamiento mas alla de 200K no esta verificado, a pesar de `max_position_embeddings` de 262.144.
- El repositorio pesa 9,3 GB, lo que incluye pesos, parches y artefactos H-Tern; el bootstrap en un entorno de CI requiere descarga completa y verificacion de sumas SHA-256.
- Los tags declarados como `endpoints_compatible` y `runa-os` no tienen documentacion publica que respalde su significado operativo.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-Complete
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la busqueda web.

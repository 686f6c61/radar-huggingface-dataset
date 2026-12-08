# IteraCompute/MiniCPM5-15B-A2.5B-MXFP4

## Resumen

MiniCPM5-15B-A2.5B-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer MoE (mixture of experts) desarrollado por OpenBMB. La version cuantizada la publica IteraCompute bajo licencia Apache 2.0. El modelo base cuenta con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, lo que lo situa en la categoria de MoE de 15B con activacion reducida, disenado para tareas de generacion de texto, razonamiento, codigo y tool calling.

El objetivo de esta build es reducir el peso de los pesos de 27,95 GiB (BF16) a 9,29 GiB, una reduccion del 66,8%, lo que permite ejecutar el modelo en GPUs consumer de 12, 16 y 24 GB (RTX 3090, 4070 Ti, 4080, 4090, 5070 Ti, 5080, 5090), en servidores Ampere/Hopper (A100, L40S, H100 con Marlin W4A16) y en AMD Instinct con ROCm. La cuantizacion preserva en BF16 nativo los 28 bloques de atencion con gated attention, los 27 expertos compartidos, los 27 routers MoE, los embeddings, el lm_head y las RMSNorms.

La relevancia actual de esta ficha reside en que ofrece una via practica para desplegar un MoE de 15B con contexto largo (512K segun la model card) en hardware de gama media, manteniendo un SQNR medio de 18,985 dB en los expertos enrutados. La model card esta orientada a vLLM con soporte de tool calling mediante parser Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated attention (28 capas) y 27 expertos compartidos |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2,5B (A2.5B) |
| Longitud de contexto | 512K en gated attention; el ejemplo de despliegue usa max-model-len 65536 |
| Tipos de cuantizacion | MXFP4 (E2M1 4-bit, group_size=32, escalas E8M0 uint8 con busqueda MSE); W4A16; tambien existe build NVFP4 del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 10,0 GB de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 28 capas de atencion que emplean gated attention (use_gated_attention=true) y 27 capas con expertos compartidos (mlp.shared_experts) mas routers MoE (mlp.gate) con un sesgo de correccion en FP32 (e_score_correction_bias). Los expertos enrutados se distribuyen en 160 expertos por capa (layers.1..27.mlp.experts.0..159), con proyecciones gate, up y down, sumando 12.960 matrices cuantizadas, mas 3 matrices del MLP denso de la capa 0.

El proceso de cuantizacion de IteraCompute aplica MXFP4 a los expertos enrutados y al MLP denso, con busqueda de exponente E8M0 por bloque de 32 elementos (tres candidatos: floor(log2(amax/6)) + {-1, 0, +1}) para minimizar el error cuadratico de reconstruccion. El resto de componentes (atencion, expertos compartidos, routers, embeddings, lm_head y RMSNorms) se mantienen en BF16/FP32 nativo, ocupando 2,54 GiB. Los tensores cuantizados ocupan 6,75 GiB. La build se genero desde el commit fijado 7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6 del modelo base, con scripts abiertos en el repositorio IteraCompute/qwen4-35b-a3b-quant y sumas SHA256 publicadas.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento de multiples pasos y modo de pensamiento (la model card del modelo base lo presenta como medalla de oro en IMO/CMO, segun el autor de la cuantizacion).
- Generacion de codigo y tareas de programacion.
- Tool calling / function calling, con soporte de parser Hermes en vLLM y flag --enable-auto-tool-choice.
- Capacidades de agente y razonamiento multi-step.
- Contexto largo: gated attention hasta 512K segun la model card, con despliegue practico a 65.536 tokens en el ejemplo de vLLM.
- Multilingue limitado a ingles y chino.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana de hasta 512K (limitada a 65.536 en el ejemplo de despliegue), lo que permite incluir historiales extensos y documentacion de producto en el prompt.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD como asistente de revision de codigo o generacion de parches, con despliegue en vLLM y parser Hermes.
- Agentes autonomos con herramientas: la combinacion de MoE de 2,5B activos y tool calling permite orquestar flujos multi-step (consulta de APIs, ejecucion de comandos, recuperacion de informacion) con coste de inferencia reducido.
- Asistente de razonamiento tecnico: para tareas de matematicas y logica (el modelo base se presenta con resultados de medalla en olimpiadas), desplegado en una unica GPU consumer de 24 GB.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo que superan la ventana tipica de 8K-32K tokens, aprovechando el contexto extendido.
- Despliegue en estaciones de trabajo con GPU unica: al ocupar 9,29 GiB de pesos, cabe en RTX 4090, 4080, 3090 o 5090, lo que permite prototipado local y entornos de desarrollo sin acceso a clústeres.
- Servicio de inferencia en servidores Ampere/Hopper: mediante vLLM con Marlin W4A16 en A100, L40S o H100, o en AMD Instinct con ROCm, para cargas de produccion con throughput moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de expertos | 18,985 dB |
| SQNR medio (build NVFP4) | 20,447 dB |
| Tamano BF16 | 27,95 GiB (30,01 GB) |
| Tamano MXFP4 | 9,29 GiB (9,97 GB) |
| Reduccion de VRAM | -66,8% |
| Tensores cuantizados | 6,75 GiB |
| Tensores BF16/FP32 protegidos | 2,54 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,29 GiB de pesos mas overhead de KV cache y activaciones; con max-model-len 65.536 y gpu-memory-utilization 0,90 el consumo real dependera del lote.
- GPU consumer compatibles: RTX 3090, 4070 Ti, 4080, 4090, 5070 Ti, 5080 y 5090 (12, 16 y 24 GB).
- Servidores: A100, L40S y H100 mediante vLLM con Marlin W4A16; AMD Instinct con ROCm.
- Despliegue recomendado: vLLM con --trust-remote-code, --enable-prefix-caching, --enable-auto-tool-choice y --tool-call-parser hermes. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (BF16) | 15B | 2,5B | 512K | safetensors BF16 | Apache 2.0 | Referencia; 27,95 GiB, no cabe en 24 GB |
| MiniCPM5-15B-A2.5B-NVFP4 (IteraCompute) | 15B | 2,5B | 512K | NVFP4 | Apache 2.0 | 9,69 GiB, SQNR 20,447 dB, solo Blackwell |
| MiniCPM5-15B-A2.5B-MXFP4 (esta ficha) | 15B | 2,5B | 512K | MXFP4 | Apache 2.0 | 9,29 GiB, SQNR 18,985 dB, Ampere/Ada/Hopper/Blackwell/ROCm |

No se dispone de datos de benchmarks para comparar el rendimiento de tarea con modelos de la competencia (por ejemplo, otros MoE de 15B) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La cuantizacion MXFP4 introduce perdida de fidelidad en los expertos enrutados (SQNR medio 18,985 dB, inferior a la build NVFP4 en aproximadamente 1,5 dB); puede afectar a tareas sensibles a la precision numerica.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La ventana de 512K corresponde a la model card del modelo base; el ejemplo de despliegue limita a 65.536 tokens, por lo que el contexto efectivo depende de la configuracion de vLLM y de la VRAM disponible.
- Requiere --trust-remote-code en vLLM y el formato compressed-tensors; no es compatible con todos los runtimes de inferencia.
- La build NVFP4 ofrece mayor fidelidad pero solo funciona en Blackwell; MXFP4 prioriza compatibilidad y menor VRAM a costa de SQNR.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- https://github.com/IteraCompute/qwen4-35b-a3b-quant

# Beling86/Swift1.5-Qwen3.8-Flash-Next-ISTA-3.66BPW-BF16PLE-H512

## Resumen

Swift1.5-Qwen3.8-Flash-Next-ISTA-3.66BPW-BF16PLE-H512 es una cuantizacion asimetrica de tipo ISTA (formato `IQ3_S g128-lean`) del modelo de texto `ukisai/Swift1.5-Qwen3.8-Flash-Next`, publicada por el usuario Beling86 el 28 de diciembre de 2026. La cuantizacion combina pesos de 3 y 4 bits por grupo, `embed_tokens` en BF16, una tabla PLE (Perceiver/embedding externo) de 16 bits descargada a SSD y transformadas ortogonales de Hadamard por bloques (`H_512` en `in` y `H_128` en `down`), afinada con AutoRound `SignRoundV2 + NeUQI`.

El modelo base es un transformer de mezcla de expertos (MoE) de 48 capas con atencion tipo "qwen4_exp_text", orientado a generacion de texto. La version cuantizada reduce el peso a unos 3,66 bits por parametro efectivos, lo que permite servir el modelo en GPUs de arquitectura Ampere (sm80) con vLLM, manteniendo una fidelidad alta frente al profesor BF16: 92,97 % de coincidencia top-1 y un incremento de perplejidad de 3,324 a 3,412.

Es relevante para desarrolladores que necesiten desplegar un MoE de gran tamano en hardware sm80 o anterior, donde las tecnicas de cuantizacion de 4 bits con rotacion Hadamard y descarga de embeddings permiten ajustar el modelo en memoria sin degradar demasiado la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 48 capas, atencion `qwen4_exp_text`, con Hyper-Connections y PLE externo |
| Parametros totales | No disponible (el autor no publica el recuento verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ISTA asimetrico `IQ3_S g128-lean` (3-4 bits por grupo), `W6g128` en `lm_head`, BF16 en `embed_tokens`, routers, Hyper-Connections, PLE `key/value_proj`, `in_proj_a/b` y normas; PLE completo en BF16 |
| Idiomas soportados | No disponible |
| Licencia | `other` (heredada del modelo base; consultar terminos en el repositorio) |
| Formato de pesos | `safetensors` con metadatos de cuantizacion AutoRound/Hadamard |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mezcla de Expertos (MoE) con 48 capas y atencion `qwen4_exp_text`. Sobre esa arquitectura, la version cuantizada aplica una asignacion mixta de bits: en los `down_proj` de los 48 bloques MoE se usan 39 capas en `W4g128` y 9 capas en `W3g128` (concretamente las capas 1, 8, 10, 12, 13, 20, 21, 30 y 36); en `gate_proj` y `up_proj` se usa una capa en `W4g128` (capa 47), 10 en `W3g64` y 37 en `W3g128`; y la `lm_head` se mantiene en `W6g128`. Los routers, las Hyper-Connections, las proyecciones del PLE y las normas permanecen en BF16.

La innovacion principal es la combinacion de AutoRound (`SignRoundV2 + NeUQI`) con rotacion ortogonal de Hadamard por bloques, con `moe_hadamard_in_block_size: 512` y `moe_hadamard_down_block_size: 128`, y cuantizacion asimetrica `moe_asymmetric_w13_w2: true`. Ademas, la tabla PLE completa en BF16 se reparte en 33 shards descargados a SSD, lo que reduce la huella de VRAM en tiempo de inferencia a costa de latencia de acceso a disco. No se especifican datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto autoregresiva en modo solo texto.
- Razonamiento y generacion de codigo, sujetos a la calidad del modelo base (no se publican evaluaciones especificas).
- Soporte de la arquitectura MoE con enrutado por token a traves de los 48 bloques.
- Ejecucion en vLLM sobre GPUs sm80 (Ampere), segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en produccion sobre GPUs Ampere (A100, A10G): el formato ISTA de 3,66 bits por parametro permite cargar el modelo en vLLM en tarjetas sm80 sin necesidad de H100, manteniendo 92,97 % de acuerdo top-1 con el profesor BF16.
- Servicio de chat multi-turno: al ser un modelo solo texto, se integra en backends de conversacion (vLLM con API compatible OpenAI) para atender peticiones concurrentes con enrutado MoE.
- Evaluacion academica de metodos de cuantizacion: el repositorio publica metricas de KL divergence por percentiles (media 0,07918, mediana 0,00508, P99 1,3758) utiles como referencia para comparar tecnicas como AutoRound, Hadamard y cuantizacion asimetrica.
- Generacion de codigo en pipelines internos: el modelo base puede usarse para autocompletar y reescribir codigo, con la precaucion de que no se publican benchmarks de codigo para esta version cuantizada.
- Prototipado en entornos con VRAM limitada: la descarga del PLE en BF16 a SSD (33 shards) permite ejecutar el modelo en maquinas con menos memoria, asumiendo penalizacion de latencia por acceso a disco.
- Comparativa de fidelidad de cuantizacion: los datos de perplejidad (3,324 BF16 vs 3,412 cuantizado) sirven para decidir si la perdida de calidad es aceptable antes de sustituir el profesor en produccion.

## Benchmarks y rendimiento

El autor publica una evaluacion de divergencia KL con vocabulario completo frente al profesor Swift1.5 BF16 con PLE activo:

| Metrica | Valor |
|---|---|
| KL media (±SEM) | 0,07918 ± 0,00207 |
| KL mediana | 0,00508 |
| P90 / P95 / P99 / P99.9 | 0,1422 / 0,3354 / 1,3758 / 4,5313 |
| Acuerdo top-1 | 92,97 % |
| Perplejidad (BF16 → cuantizado) | 3,324 → 3,412 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 160,1 GB en disco, incluyendo los 33 shards de PLE en BF16; con descarga del PLE a SSD, la huella en VRAM es inferior al tamano total del repo, pero no se publica una cifra concreta.
- GPUs recomendadas: arquitecturas sm80 (Ampere) como A100 o A10G, segun las etiquetas del repositorio; no se documenta soporte especifico en Hopper (sm90) ni Blackwell.
- GPU de consumo: no disponible. No hay datos que confirmen que quepa en RTX 3090 ni RTX 4090.
- Opciones de despliegue: vLLM (etiqueta explicita), con el runtime "humming" que aparece en las etiquetas del repositorio. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye variantes comparables del mismo modelo base ni cuantizaciones equivalentes de otros autores.

## Limitaciones y advertencias

- Modelo solo texto: no hay soporte de vision, audio ni multimodalidad.
- La licencia es `other`, heredada del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`; es obligatorio revisar los terminos del modelo base antes de cualquier uso comercial.
- No se publican idiomas soportados ni evaluaciones por idioma; se desconoce la calidad en castellano.
- La fidelidad de la cuantizacion se degrada en la cola de la distribucion: el KL P99.9 alcanza 4,5313, muy por encima de la mediana, lo que puede traducirse en tokens atipicos incorrectos en dominios raros.
- Requiere cargar 33 shards de PLE en BF16 desde SSD, lo que introduce dependencia de almacenamiento y latencia variable.
- La descarga del PLE y las transformadas Hadamard estan optimizadas para sm80; el comportamiento en otras arquitecturas no esta documentado.
- Al ser una cuantizacion de un modelo base de terceros, cualquier sesgo o alucinacion del modelo original se preserva y puede amplificarse ligeramente por la perdida de precision.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-ISTA-3.66BPW-BF16PLE-H512
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next

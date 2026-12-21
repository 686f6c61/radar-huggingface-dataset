# Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP

## Resumen

`Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP` es una cuantizacion mixta de precision realizada con AutoRound sobre el modelo base `Qwen/Qwen3.8-Flash-Next` de Qwen. El checkpoint empaqueta los pesos con un promedio de 3,43 bits por peso (contando pesos, escalas, puntos cero y partes en BF16), sin capas W2, y esta disenado especificamente para servir el modelo en GPU de 64 GiB con margen limitado para la cache KV. El autor publica el desglose de precision por componente y una evaluacion de fidelidad frente al modelo BF16.

La relevancia tecnica del checkpoint reside en dos decisiones: por un lado, la cuantizacion mixta por tipo de capa (expertos enrutados en W3A16, atencion y proyecciones en W8A16, proyecciones GDN en W4A16/W8A16 y parametros criticos en BF16), y por otro, la inclusion del cabezal de decodificacion especulativa MTP (multi-token prediction) en GPU con un coste adicional de aproximadamente 1,0 GiB. Ademas, se mantiene la tabla de embeddings por capa (PLE) oficial de Qwen en FP8 E4M3, que vLLM descarga a memoria de host.

El modelo base es un transformer MoE con atencion lineal GDN y atencion QSA, y el checkpoint incorpora el codigo y la configuracion necesarios para su despliegue con vLLM y `--trust-remote-code`. El repositorio ocupa 106,3 GB y acumula 83 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN, atencion QSA y cabezal MTP; arquitectura declarada en los tags como `qwen4_exp_text` |
| Parametros totales | No disponible de forma verificada; la model card menciona una tabla PLE de 51,2 B parametros por capa y 48 capas MoE, sin cifra total de parametros del modelo |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta AutoRound: W3A16 grupo 128 simetrico, W4A16 grupo 64 simetrico, W8A16 grupo 128 simetrico, BF16 y FP8 E4M3 con escala global (PLE); promedio de 3,43 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, formato `auto_round:auto_gptq`; shards PLE en `ple-*.safetensors` |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion lineal GDN (con proyecciones `in_proj_qkv`, `in_proj_z` e `out_proj`) y capas de auto-atencion QSA (con proyecciones `q/k/v/o_proj` e `indexer.index_qk_proj`), junto con 48 capas MoE enrutadas (L0-L47), expertos compartidos (`mlp.shared_expert`), hiper-conexiones y una tabla de embeddings por capa (PLE) de 51,2 B parametros. El checkpoint no reentrena el modelo: aplica cuantizacion post-entrenamiento con AutoRound 0.16.1 (algoritmo SignRound) y conserva el cabezal MTP del modelo base para decodificacion especulativa.

El conjunto de calibracion empleado por el autor fue de 512 muestras de 2.048 tokens (1,05 M tokens) equilibradas en cinco dominios (chat, codigo, matematicas, contexto largo y prosa) con la plantilla ChatML de Qwen. La asignacion de precision es heterogenea: los expertos enrutados de las 48 capas MoE usan W3A16 (grupo 128, simetrico, sin capas W2); las proyecciones GDN usan W4A16 (grupo 64) y W8A16 (grupo 128); la auto-atencion QSA y los expertos compartidos usan W8A16; y los gates, hiper-conexiones, proyecciones PLE, embeddings, LM head y normas se mantienen en BF16. El cabezal MTP suma 1,03 GiB con expertos en W3A16 y `self_attn`/`fc_*` en W8A16. No se documentan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen.
- Razonamiento y resolucion de problemas, con fidelidad medida en los dominios de chat, codigo, matematicas y prosa.
- Generacion de codigo, con una tasa de acuerdo top-1 del 95,6 % frente al modelo BF16 en el dominio de codigo.
- Soporte de contexto largo (el conjunto de calibracion incluye un dominio especifico de contexto largo; la longitud maxima no se especifica).
- Decodificacion especulativa mediante cabezal MTP incluido en el checkpoint, que acelera la generacion en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 64 GiB con margen para cache KV: el checkpoint ocupa 51,3 GiB de pesos en GPU (50,2 GiB del backbone mas 1,0 GiB del cabezal MTP) y descarga la tabla PLE a memoria de host, lo que permite servir el modelo en A100 80GB, H100 80GB o GPUs de 64 GiB con espacio para el contexto activo.
- Inferencia de baja latencia con decodificacion especulativa: el cabezal MTP incluido permite generar varios tokens por paso de verificacion en vLLM, reduciendo la latencia por token en cargas interactivas de chat.
- Generacion de codigo en pipelines de desarrollo: el dominio de codigo muestra un acuerdo top-1 del 95,6 % frente al BF16 y una perplejidad practicamente identica (1,842 frente a 1,815), lo que lo hace adecuado para autocompletado y generacion de fragmentos de codigo.
- Asistentes conversacionales multi-turno: el dominio de chat mantiene un acuerdo top-1 del 87,8 % y una perplejidad de 7,635 frente a 7,686 del BF16, con una KL media de 0,093, suficiente para dialogos con plantilla ChatML.
- Razonamiento matematico asistido: con una KL media de 0,066 y acuerdo top-1 del 94,6 % en el dominio de matematicas, el modelo es util para resolucion de problemas paso a paso en entornos educativos o de analisis.
- Procesamiento de documentos largos: la arquitectura incorpora atencion lineal GDN y el entrenamiento de calibracion cubre contexto largo, lo que permite tareas de resumen y extraccion sobre entradas extensas siempre que la cache KV quepa en la GPU.
- Evaluacion comparativa de cuantizaciones: el checkpoint publica metricas de fidelidad (KL, acuerdo top-1, perplejidad) por dominio, lo que lo convierte en una referencia para comparar esquemas de cuantizacion mixta sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente al modelo BF16 con profesor forzado y vocabulario completo, sobre un conjunto de 24 secuencias de 1.024 tokens (24.552 posiciones) disjunto del conjunto de calibracion. Tanto el profesor BF16 como el candidato cuantizado se ejecutan con PLE activo (PLE BF16 transmitido por SSD frente a PLE FP8 oficial).

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL BF16 → Quant |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 24552 | 0,114 | 0,0092 | 1,95 | 91,1 % | 3,507 → 3,540 |
| Chat | 10230 | 0,093 | 0,026 | 1,09 | 87,8 % | 7,686 → 7,635 |
| Code | 5115 | 0,112 | 0,0003 | 2,51 | 95,6 % | 1,842 → 1,815 |
| Math | 5115 | 0,066 | 0,0026 | 1,28 | 94,6 % | 2,308 → 2,369 |
| Prose | 4092 | 0,227 | 0,0079 | 3,35 | 89,5 % | 1,859 → 1,974 |

Adicionalmente se reporta KL P99.9 de 5,5255 y maximo de 13,872. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos en GPU: 51,3 GiB en total (50,2 GiB del backbone no PLE mas 1,0 GiB del cabezal MTP). La tabla PLE (aproximadamente 47,7 GiB en FP8) se descarga a memoria de host mediante `cpu_offload`.
- Memoria de host recomendada: al menos 48 GiB adicionales para alojar la tabla PLE descargada.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o GPUs de 64 GiB (por ejemplo, MI250X o aceleradores con 64 GiB de VRAM); el autor indica que el checkpoint esta disenado para GPUs de 64 GiB con margen limitado para cache KV.
- GPU de consumo: no cabe en RTX 4090 (24 GiB) ni en GPUs de 48 GiB sin descarga parcial adicional de pesos.
- Opciones de despliegue: vLLM, con `--trust-remote-code --dtype bfloat16` y la configuracion `--engram-config '{"cpu_offload": true, "use_thp": true}'`; requiere ejecutar antes `vllm-patch.py` con el Python del entorno de vLLM para parchear la busqueda de bit-width de `INC RoutedExperts`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el cabezal MTP esta pensado para decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP | No disponible (48 capas MoE, PLE de 51,2 B) | No disponible | Mixta, 3,43 bits por peso promedio | No disponible | Hugging Face, 83 descargas |
| Qwen/Qwen3.8-Flash-Next (modelo base) | No disponible | No disponible | BF16 (mas PLE FP8 oficial) | No disponible | Hugging Face |
| Otras cuantizaciones AutoRound del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos sobre alternativas equivalentes con los que comparar parametros, contexto, rendimiento y licencia; la unica comparacion documentada es la fidelidad frente al modelo base BF16 en la seccion de benchmarks.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede confirmar el uso comercial del checkpoint ni del modelo base.
- Los idiomas soportados no estan documentados.
- La cuantizacion introduce degradacion medible: KL media de 0,114, KL P99 de 1,95 y acuerdo top-1 del 91,1 % en el conjunto de evaluacion; el dominio de prosa es el mas afectado (KL media 0,227, PPL 1,859 → 1,974).
- El checkpoint requiere `--trust-remote-code` y un parche previo (`vllm-patch.py`) para el bit-width de `INC RoutedExperts`; sin ese parche el servicio en vLLM puede fallar.
- La tabla PLE se descarga a memoria de host, por lo que el rendimiento depende del ancho de banda de PCIe y de la memoria de host disponible; el autor menciona transmision por SSD en la evaluacion de fidelidad.
- No hay resultados de benchmarks estandar publicados; las unicas metricas disponibles son de fidelidad frente al BF16, no de calidad absoluta en tareas.
- El numero de parametros activos y la longitud de contexto del modelo base no se especifican, lo que dificulta estimar coste por token y capacidad de contexto en produccion.
- El repositorio tiene 0 likes y 83 descargas, por lo que no existe validacion comunitaria significativa del checkpoint.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; al ser una cuantizacion de un modelo base sin documentacion de alineamiento, no se puede asumir un comportamiento seguro en produccion sin evaluacion propia.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

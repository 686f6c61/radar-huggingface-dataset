# Beling86/Ling3.2-Air-3.59BPW-MTP

## Resumen

Ling3.2-Air-3.59BPW-MTP es una cuantizacion mixta de precision realizada con AutoRound sobre el modelo base inclusionAI/Ling-3.2-air, publicado por el usuario Beling86 en Hugging Face. El resultado es un checkpoint de aproximadamente 53,5 GiB en safetensors, con un promedio de 3,59 bits por peso sobre los parametros de texto retenidos, sin capas W2 (es decir, ningun componente queda por debajo de 3 bits). La cuantizacion elimina la torre de vision y el proyector del modelo original, por lo que el resultado es un modelo exclusivamente de texto.

El interes practico de esta ficha radica en que demuestra una estrategia de cuantizacion granular por capa y por tipo de componente (expertos enrutados en W3/W4, atencion KDA y MLA en W8, routers, embeddings y normas en BF16) que permite servir un modelo MoE de gran tamano en una unica GPU de 64 GB o superior mediante vLLM 0.32+, incluyendo una cabeza MTP de decodificacion especulativa de 1,5 GiB.

La model card reporta metricas de fidelidad frente al modelo oficial (KL media de 0,253 sobre 24.552 posiciones, acuerdo top-1 del 89,7 %), lo que permite evaluar el coste de la cuantizacion antes de desplegar. La licencia del modelo cuantizado no esta indicada en la informacion disponible, por lo que debe verificarse contra la del modelo base antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion KDA y MLA (tipo `bailing_hybrid`, `bailing_moe_v3`) |
| Parametros totales | No disponible (el modelo base es inclusionAI/Ling-3.2-air; la model card no indica el numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | AutoRound 0.16.1 (SignRound), formato `auto_round:auto_gptq`; W3A16 y W4A16 en expertos enrutados, W8A16 en atencion y MLP denso, BF16 en routers, embeddings, LM head y normas; media de 3,59 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (53,5 GiB en total: 52,0 GiB de backbone + 1,5 GiB de cabeza MTP) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.2-air, una arquitectura MoE hibrida con dos mecanismos de atencion diferenciados: KDA (atencion lineal) y MLA (Multi-head Latent Attention). La cuantizacion conserva 42 capas de backbone mas una capa 42 adicional que implementa la cabeza MTP (multi-token prediction) para decodificacion especulativa. El reparto de precision es el siguiente: 8 capas MoE (3, 5, 6, 9, 14, 17, 20, 24) usan W4A16 con grupo 128 simetrico; 5 capas MoE (2, 18, 27, 28, 40) usan W3A16 con grupo 64 simetrico; y 27 capas MoE usan W3A16 con grupo 128 simetrico. Las proyecciones de atencion KDA y MLA, el MLP denso de las capas 0-1 y los expertos compartidos de las capas 2-41 se mantienen en W8A16 con grupo 128 simetrico, mientras que routers, embeddings, LM head y normas permanecen en BF16. La proyeccion `f_proj` de KDA y la `g_proj` head-wise de MLA se conservan tambien en BF16.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card del cuantizado documenta unicamente el proceso de calibracion: el checkpoint fuente oficial en block-FP8 de 128x128 se descomprime al vuelo a BF16 durante la calibracion y la evaluacion KL. La innovacion tecnica destacable de esta publicacion es la preservacion de la cabeza MTP en precision mixta (expertos W4A16, MLA y expertos compartidos W8A16, router y `g_proj` en BF16), lo que permite mantener la decodificacion especulativa tras cuantizar.

## Capacidades

- Generacion de texto conversacional en modo solo texto (la torre de vision y el proyector han sido eliminados del checkpoint).
- Razonamiento multi-paso y soporte de agentes, segun la arquitectura MoE del modelo base.
- Decodificacion especulativa mediante la cabeza MTP incluida en la capa 42, que acelera la generacion en vLLM.
- Ventana de contexto de hasta 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de vision: no disponibles (eliminadas en esta cuantizacion).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener el historial completo de un cliente y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: la evaluacion KL especifica un dominio de codigo con acuerdo top-1 del 92,6 % y PPL de 2,90 a 2,95, lo que indica que la cuantizacion degrada muy poco el rendimiento en codigo; puede integrarse en pipelines de revision o autocompletado.
- Asistente de analisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos en una sola pasada, con la cabeza MTP reduciendo la latencia de generacion.
- Razonamiento matematico asistido: el dominio de matematicas muestra un acuerdo top-1 del 87,9 % y una PPL que incluso mejora ligeramente (5,32 a 5,05), por lo que es viable para tutoria o resolucion de problemas paso a paso.
- Despliegue en una unica GPU de 64 GB o superior: al ocupar 53,5 GiB en safetensors, el modelo cabe en una A100 80 GB, H100 80 GB o GPU equivalente, lo que simplifica la infraestructura frente a servir el modelo base en FP8 o BF16.
- Evaluacion de estrategias de cuantizacion: las metricas KL por dominio publicadas en la model card convierten este checkpoint en una referencia util para investigadores que comparan tecnicas de cuantizacion mixta en modelos MoE.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de la cuantizacion frente al modelo oficial inclusionAI/Ling-3.2-air, evaluadas con teacher forcing sobre un conjunto reservado de 24 x 1.024 tokens:

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL ref → cuant |
|---|---:|---:|---:|---:|---:|---:|
| all | 24.552 | 0,253 | 0,0064 | 5,07 | 89,7 % | 3,92 → 3,84 |
| chat | 10.230 | 0,198 | 0,0132 | 3,91 | 89,7 % | 4,93 → 4,70 |
| code | 5.115 | 0,287 | 0,0001 | 6,01 | 92,6 % | 2,90 → 2,95 |
| math | 5.115 | 0,391 | 0,0040 | 7,54 | 87,9 % | 5,32 → 5,05 |
| prose | 4.092 | 0,174 | 0,0250 | 1,68 | 88,3 % | 2,21 → 2,30 |

Adicionalmente se reporta P99,9 KL = 16,71 y max = 25,9. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 53,5 GiB de pesos en safetensors (52,0 GiB de backbone + 1,5 GiB de cabeza MTP); a esto hay que sumar la cache KV para la longitud de contexto configurada, no cuantificada en la model card.
- GPU recomendadas: una unica GPU de 64 GB o superior (A100 80 GB, H100 80 GB o equivalente) segun la propia model card.
- Cabe en GPU de consumo: no disponible; con 53,5 GiB de pesos no cabe en GPUs de consumo de 24 GB ni de 48 GB en una sola tarjeta.
- Opciones de despliegue: vLLM 0.32+ (diseno previsto por el autor), con dos parches obligatorios en `vllm-patch.py` para vLLM 0.32/0.33. Comando de ejemplo: `vllm serve Beling86/Ling3.2-Air-3.59BPW-MTP --trust-remote-code --dtype bfloat16 --max-model-len 262144`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La cabeza MTP esta pensada para decodificacion especulativa, pero la model card no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Ling3.2-Air-3.59BPW-MTP | No disponible | 262.144 | Mixta 3,59 BPW (W3/W4/W8/BF16) | No disponible | Hugging Face, 395 descargas, 2 likes |
| inclusionAI/Ling-3.2-air | No disponible | No disponible | Block-FP8 128x128 | No disponible | Hugging Face (modelo base oficial) |
| Otras cuantizaciones de Ling-3.2-air | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria mas alla de la relacion con el modelo base oficial.

## Limitaciones y advertencias

- La cuantizacion elimina la torre de vision y el proyector: el modelo no puede procesar imagenes.
- La licencia del checkpoint cuantizado no esta indicada; debe verificarse la licencia de inclusionAI/Ling-3.2-air antes de uso comercial.
- Los idiomas soportados no estan documentados.
- La cuantizacion introduce degradacion medible: KL media de 0,253, P99 de 5,07 y P99,9 de 16,71, con un maximo de 25,9; los dominios de matematicas y codigo presentan la mayor KL media (0,391 y 0,287 respectivamente).
- Requiere vLLM 0.32+ con dos parches manuales (`vllm-patch.py`); sin ellos se producen fallos de CUDA OOM en la construccion del modelo y errores de captura de CUDA graph.
- El checkpoint usa `custom_code` y requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo remoto.
- Riesgo de alucinacion: no documentado en la model card; debe asumirse el comportamiento estandar de un modelo de lenguaje.
- Sesgos conocidos: no documentados en la informacion disponible.
- La model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Ling3.2-Air-3.59BPW-MTP
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air

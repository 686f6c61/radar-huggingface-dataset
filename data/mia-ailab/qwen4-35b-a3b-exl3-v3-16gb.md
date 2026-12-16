# Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB

## Resumen

Qwen4-35B-A3B-EXL3-v3-16GB es una cuantizacion de tipo EXL3 (formato nativo de ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab. La ficha corresponde al nivel "16GB" de una serie de cinco cuantizaciones (12GB, 16GB, 3.0bpw, 3.5bpw y 24GB) construidas sobre el mismo modelo base y orientadas a un equilibrio entre huella de VRAM y fidelidad respecto al BF16 original. Emplea una arquitectura MoE (mezcla de expertos) con capacidades de vision y decodificacion especulativa MTP, y esta pensada para ejecutarse en GPUs de consumo con 16 GB de VRAM mediante ExLlamaV3 v1.7.1+ y TabbyAPI.

El atractivo principal de esta variante es que reduce los pesos de texto en GPU a 12,03 GiB (2,5 bpw) manteniendo una divergencia KL de 0,03576 nats frente al BF16 y un 94,49 % de acuerdo Top-1, lo que supone una mejora del 14,3 % en KL y +0,64 % en Top-1 respecto a la version EXL3 v2 de 16 GB. Incluye ademas una tabla Engram cuantizada en RAM de host (~9,8 GiB, frente a ~40 GiB en BF16) y soporte completo de vision y decodificacion especulativa MTP sin necesidad de shards externos del modelo base. Esta pensada para desarrolladores que quieran desplegar un modelo multimodal MoE de gama alta en hardware de consumo sin sacrificar demasiada calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, formato EXL3 de ExLlamaV3; modelo base qwen4_moe |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 7.319.734.768 parametros en los pesos completos reportados por metadatos del Hub |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion cubre conversaciones de 4K tokens con seguimiento hasta posicion 4.096 |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (16 GB); la serie incluye 2,0 bpw, 3,0 bpw, 3,5 bpw y 4,0 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos (MoE) multimodal con 35B parametros totales y 3B activos por token, disenada para procesar texto e imagenes (pipeline image-text-to-text). Esta cuantizacion concreta aplica el formato EXL3 de ExLlamaV3 a 2,5 bits por peso (bpw) sobre los pesos de texto, reduciendo el peso en GPU a 12,03 GiB y el tamano total del repositorio a 23,56 GiB (2,61 bpw de media incluyendo Engram, MTP y vision). Se mantienen intactas las capacidades de vision y la decodificacion especulativa MTP, y la tabla Engram se cuantiza en RAM de host (~9,8 GiB frente a ~40 GiB en BF16).

La evaluacion publicada por Mia-AiLab compara la cuantizacion frente al BF16 original mediante evaluacion teacher-forced sobre 123 conversaciones held-out de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados en 11 dominios, con 43.409 tokens dispersos mas alla de la posicion 2.051). No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; estos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se detallan en esta ficha de cuantizacion. La innovacion tecnica destacable de esta variante es la mejora en la cuantizacion EXL3 v3 respecto a v2 (reduccion del 14,3 % en KL y +0,64 % en Top-1) manteniendo el mismo presupuesto de VRAM.

## Capacidades

- Generacion de texto multimodal (entrada image-text-to-text): procesa imagenes y texto combinados.
- Razonamiento y matematicas: el dominio de matematicas obtiene un KL de 0,02652 y un Top-1 del 95,65 % en la evaluacion.
- Generacion y edicion de codigo: dominios de Code Generation (KL 0,02930, Top-1 94,16 %) y Code Editing (KL 0,02507, Top-1 96,64 %).
- Tool calling y function calling: dominios especificos de Single Tool Calls (Top-1 97,90 %), Parallel Tool Calls (Top-1 97,66 %) y Tool Abstention (Top-1 91,50 %).
- Razonamiento multi-paso y agentes: dominio Multi-Step Tools (Top-1 92,68 %) y Agentic Coding (Top-1 96,21 %).
- Conversacion multi-turno: dominio Multi-Turn Chat (Top-1 91,56 %) y General Chat (Top-1 92,73 %).
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa MTP (multi-token prediction) soportada de serie.
- Tabla Engram cuantizada en RAM de host para memoria extendida sin shards externos.
- Vision integrada compatible con ExLlamaV3 y TabbyAPI.

## Casos de uso

- Asistente multimodal en GPU de consumo: el modelo cabe en 16 GB de VRAM (12,03 GiB de pesos de texto) y procesa imagenes y texto, adecuado para prototipos locales de vision-lenguaje en una RTX 4090 o similar.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con un Top-1 del 91,56 % en el dominio Multi-Turn Chat, suficiente para dialogos de soporte con contexto de hasta 4K tokens.
- Agentes con tool calling en produccion: los dominios de Single Tool Calls y Parallel Tool Calls alcanzan Top-1 de 97,90 % y 97,66 % respectivamente, lo que lo hace apto para orquestacion de funciones y llamadas paralelas a APIs.
- Generacion de codigo asistida: el dominio Code Generation mantiene un Top-1 del 94,16 % con KL 0,02930, util para autocompletado y generacion en editores o pipelines de CI/CD.
- Edicion y refactorizacion de codigo: el dominio Code Editing obtiene Top-1 del 96,64 %, adecuado para tareas de modificacion de codigo existente con contexto largo.
- Razonamiento matematico y resolucion de problemas: con Top-1 del 95,65 % en matematicas, sirve para tutoria o resolucion paso a paso en dominios cuantitativos.
- Agentes de codificacion autonoma: el dominio Agentic Coding alcanza Top-1 del 96,21 %, apropiado para bucles de agente que editan y ejecutan codigo de forma iterativa.
- Procesamiento de documentos con imagenes: al soportar vision, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.

## Benchmarks y rendimiento

Evaluacion teacher-forced frente a BF16 de Qwen/Qwen4-35B-A3B sobre 123 conversaciones held-out de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados, 11 dominios).

| Metrica | EXL3 v3 (Default) | EXL3 v3 (FP16 Kernels) | EXL3 v2 previo |
|---|---:|---:|---:|
| KL global vs BF16 (nats) | 0,03576 (-14,3 % vs v2) | 0,03587 | 0,04172 |
| Acuerdo Top-1 global | 94,49 % | 94,48 % | 93,85 % |
| PPL cuantizada (BF16 = 1,9880) | 1,9850 (-0,15 %) | 1,9846 (-0,17 %) | no disponible |
| KL contexto largo disperso (>2.051) | 0,02428 (Top-1 95,21 %) | 0,02480 (Top-1 95,28 %) | no disponible |
| Pesos de texto en GPU / tamano total | 12,03 GiB / 23,56 GiB (2,61 bpw medio) | 12,03 GiB / 23,56 GiB | no disponible |

Resultados por dominio (16 GB / 2,5 bpw):

| Dominio | Tokens puntuados | KL Default | Top-1 Default | PPL (drift) |
|---|---:|---:|---:|---:|
| Parallel Tool Calls | 6.109 | 0,02083 | 97,66 % | 1,3524 (-0,88 %) |
| Code Editing | 13.420 | 0,02507 | 96,64 % | 1,6362 (-0,16 %) |
| Mathematics | 26.820 | 0,02652 | 95,65 % | 1,5664 (+0,06 %) |
| Multi-Step Tools | 9.423 | 0,02928 | 92,68 % | 2,0612 (-0,68 %) |
| Code Generation | 23.425 | 0,02930 | 94,16 % | 2,1609 (-0,03 %) |
| General Chat | 13.472 | 0,03921 | 92,73 % | 2,7442 (+0,06 %) |
| Single Tool Calls | 5.719 | 0,03975 | 97,90 % | 1,2916 (-0,69 %) |
| Short Chat | 6.803 | 0,05209 | 93,93 % | 2,5192 (+1,31 %) |
| Tool Abstention | 8.586 | 0,05243 | 91,50 % | 2,5921 (-0,01 %) |
| Agentic Coding | 5.035 | 0,05666 | 96,21 % | 1,6511 (-4,13 %) |
| Multi-Turn Chat | 10.134 | 0,06201 | 91,56 % | 2,9625 (+0,91 %) |

Fidelidad por posicion de contexto (16 GB / 2,5 bpw):

| Rango de posicion | Tokens puntuados | KL Default | Top-1 Default | Drift PPL |
|---|---:|---:|---:|---:|
| 1 - 512 | 18.708 | 0,05988 | 92,98 % | +0,29 % |
| 513 - 2.048 | 66.750 | 0,03649 | 94,44 % | -0,25 % |
| 2.049 - 4.096 | 43.488 | 0,02431 | 95,21 % | -0,19 % |
| >2.051 (Sparse QSA) | 43.409 | 0,02428 | 95,21 % | -0,18 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de fidelidad de cuantizacion (KL, Top-1, PPL) frente al BF16, no benchmarks de capacidad absoluta.

## Requisitos de hardware

- VRAM para inferencia: 12,03 GiB de pesos de texto en GPU para esta variante de 16 GB (2,5 bpw). El tamano total del repositorio es de 23,56 GiB, que incluye Engram, MTP y vision.
- Memoria de host: la tabla Engram cuantizada ocupa ~9,8 GiB en RAM de host (frente a ~40 GiB en BF16).
- GPU recomendadas: el nivel "16GB" esta disenado para GPUs con 16 GB de VRAM (por ejemplo RTX 4090, RTX 4080, A4000). Existen variantes de la serie para 24 GB (RTX 3090/4090, A5000) y 12 GB.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores con esta variante; la variante 12GB (2,0 bpw) cubre GPUs de 12 GB.
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI, ambos compatibles de serie con vision, decodificacion especulativa MTP y Engram cuantizado en RAM de host.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-16GB (este) | 35B totales / 3B activos | no disponible (evaluado hasta 4K) | 0,03576 | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen4-35B-A3B-EXL3-v3-24GB | 35B totales / 3B activos | no disponible (evaluado hasta 4K) | 0,01375 | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen4-35B-A3B-EXL3-v3-3.0bpw | 35B totales / 3B activos | no disponible (evaluado hasta 4K) | 0,02274 | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen4-35B-A3B-EXL3-v3-12GB | 35B totales / 3B activos | no disponible (evaluado hasta 4K) | 0,06111 | Apache 2.0 | Hugging Face (Mia-AiLab) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | referencia (0) | Apache 2.0 | Hugging Face (Qwen) |

No se dispone en la informacion proporcionada de comparativas frente a modelos de otros autores (por ejemplo, otras familias MoE multimodales de tamano similar); por tanto, la comparativa se limita a las variantes de la misma serie y al modelo base BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo base es de Qwen y la ficha no detalla su evaluacion de sesgos.
- Riesgo de alucinacion: la cuantizacion a 2,5 bpw introduce una divergencia KL de 0,03576 nats y un acuerdo Top-1 del 94,49 % respecto al BF16; en dominios de conversacion (Multi-Turn Chat, General Chat) el Top-1 baja a ~91,5-92,7 %, por lo que puede aumentar la tasa de errores en dialogos abiertos.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; la evaluacion cubre hasta 4K tokens y no se especifica la longitud de contexto maxima del modelo base. El rendimiento en posiciones iniciales (1-512) es peor (KL 0,05988, Top-1 92,98 %) que en posiciones medias y largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- Caveats para produccion: requiere ExLlamaV3 v1.7.1+ o TabbyAPI (no es compatible con llama.cpp, vLLM ni Ollama en formato EXL3); necesita ~9,8 GiB adicionales de RAM de host para la tabla Engram; el tamano total del repositorio (23,56 GiB) excede los 16 GB nominales de VRAM, por lo que el almacenamiento y la RAM de host deben dimensionarse en consecuencia.
- La cuantizacion EXL3 es especifica de ExLlamaV3 y no es portable a otros motores de inferencia sin reconversion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 24GB (4,0 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw
- Variante 12GB (2,0 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB
- ExLlamaV3 (motor de inferencia): https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Perfil de Qwen en Hugging Face: https://huggingface.co/Qwen

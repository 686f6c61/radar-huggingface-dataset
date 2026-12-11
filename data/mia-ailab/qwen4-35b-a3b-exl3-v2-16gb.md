# Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-16GB

## Resumen

Qwen4-35B-A3B-EXL3-v2-16GB es una cuantizacion en formato EXL3 v2 del modelo base Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto, razonamiento, codigo y uso de herramientas. Esta version cuantizada reduce el checkpoint a 23,55 GiB en disco (12,03 GiB de pesos de texto residentes en GPU y 9,84 GiB de tabla Engram cuantizada en RAM host), lo que permite ejecutarlo en GPUs de 16 GB de VRAM.

La relevancia de esta publicacion radica en su relacion calidad/espacio: segun la model card, mantiene una divergencia KL de 0,0417 frente al BF16 de referencia y un 93,85% de acuerdo Top-1 sobre 128.266 tokens evaluados, con una penalizacion de perplejidad de solo -0,24% (ligeramente mejor que la referencia). Ademas incluye torre de vision en BF16 (0,83 GiB) y cabeza MTP cuantizada (0,42 GiB) para decodificacion especulativa, lo que la convierte en una opcion practica para despliegue local con ExLlamaV3 y TabbyAPI.

El formato EXL3 v2 es propietario del ecosistema ExLlamaV3 (turboderp) y no es compatible con llama.cpp, vLLM ni Ollama. Esta pensado para inferencia de alta velocidad en GPUs consumer de gama alta o profesionales, con tasas de decodificacion de hasta 430,4 tok/s por usuario usando decodificacion especulativa. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 35B nominales (7.319.734.768 tensores reales en safetensors del repo cuantizado) |
| Parametros activos | ~3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 2,5 bpw (esta release); la serie incluye 2,0 bpw y 4,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 v2), con torre de vision BF16 y cabeza MTP cuantizada |
| Libreria de inferencia | exllamav3 (v1.7.1+) / TabbyAPI |
| Tamano del checkpoint | 23,55 GiB total (12,03 GiB GPU + 9,84 GiB tabla Engram en host) |
| Tamano del repo | 25,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta release no modifica la arquitectura: es una cuantizacion post-entrenamiento del checkpoint BF16 original mediante el pipeline EXL3 v2 de MiaAI Lab, que aplica cuantizacion por capas a 2,5 bits por peso (bpw) sobre los pesos de texto y una tabla Engram cuantizada que reduce su huella de 40,96 GiB en BF16 a 9,84 GiB (4,2x menor). La torre de vision se mantiene en BF16 y la cabeza MTP (Multi-Token Prediction) se cuantiza por separado para habilitar decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada. La model card de la cuantizacion se centra en la fidelidad respecto al BF16 de referencia, medida mediante divergencia KL de vocabulario completo sobre 215 conversaciones reservadas (128.266 tokens de asistente), con evaluacion por dominio (herramientas, matematicas, codigo, chat general, chat multiturno, edicion de codigo y codificacion agentica).

## Capacidades

- Generacion de texto y conversacion multiturno con contexto conversacional.
- Razonamiento y matematicas (dominio evaluado con KL de 0,0350 y Top-1 del 94,40%).
- Generacion y edicion de codigo (KL de 0,0352 y 0,0514 respectivamente; Top-1 del 93,55% y 95,82%).
- Tool calling / function calling, incluyendo llamadas en paralelo, simples, multietapa y escenarios sin llamada (evaluados por separado en la model card).
- Codificacion agentica (KL de 0,0579, Top-1 del 95,04%, con mejora de perplejidad del -8,82% frente a BF16).
- Capacidades multimodales: incluye torre de vision en BF16 (0,83 GiB), por lo que el modelo base soporta entrada de imagenes.
- Decodificacion especulativa mediante cabeza MTP cuantizada (0,42 GiB), con 77% de tasa de aceptacion.
- Compatibilidad con ExLlamaV3 y TabbyAPI para servir via API compatible con OpenAI.

## Casos de uso

- Asistente de codigo en local: con 12,03 GiB de pesos en GPU y soporte de edicion y generacion de codigo, puede desplegarse en una RTX 4090 o RTX PRO 6000 para autocompletado y refactorizacion en el IDE sin enviar codigo a la nube.
- Agente de tool calling en produccion: los dominios de herramientas muestran los KL mas bajos de la evaluacion (0,0167 en llamadas paralelas, 0,0184 en simples), lo que lo hace adecuado para orquestacion de APIs y pipelines con function calling fiable.
- Codificacion agentica: la mejora de perplejidad del -8,82% en este dominio sugiere buena estabilidad en bucles de agente multi-paso (leer fichero, editar, ejecutar tests), adecuado para integracion en CI/CD.
- Atencion al cliente automatizada: el modelo soporta conversaciones multiturno y el checkpoint incluye chat multiturno evaluado (KL 0,0473, Top-1 92,62%); con TabbyAPI se puede servir a multiples usuarios (993 tok/s agregados a 8 usuarios).
- Procesamiento de documentos con vision: al incluir torre de vision BF16, puede extraer informacion de capturas, diagramas o formularios en flujos de automatizacion documental.
- Razonamiento matematico y tutoria: el dominio de matematicas mantiene Top-1 del 94,40% frente a BF16, suficiente para asistencia educativa o resolucion de problemas paso a paso.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: el objetivo declarado de esta release es encajar en GPUs de 16 GB, lo que habilita prototipado e inferencia local en hardware consumer de gama alta.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion frente al BF16 de referencia y de throughput.

| Metrica | Valor |
|---|---|
| Divergencia KL global vs BF16 | 0,0417 |
| Acuerdo Top-1 global | 93,85% |
| Delta de perplejidad global | -0,24% |
| Tokens evaluados | 128.266 (215 conversaciones) |
| KL dominio Tools (paralelo) | 0,0167 |
| KL dominio Matematicas | 0,0350 |
| KL dominio Generacion de codigo | 0,0352 |
| KL dominio Codificacion agentica | 0,0579 |
| Top-1 dominio Codificacion agentica | 95,04% |

Throughput medido en 1x RTX PRO 6000 con ExLlamaV3 v1.7.1 (tiempo de carga 37,0 s):

| Carga de trabajo | Throughput |
|---|---|
| Decodificacion 1 usuario (plana) | 233,6 tok/s |
| Decodificacion 1 usuario (MTP especulativa) | 430,4 tok/s (77% aceptacion) |
| Decodificacion agregada 4 usuarios | 646,2 tok/s (161,6 tok/s/usuario) |
| Decodificacion agregada 8 usuarios | 993,0 tok/s (124,1 tok/s/usuario) |
| Prefill prompt 2K | 18.470 tok/s |
| Prefill prompt 8K | 21.542 tok/s |

## Requisitos de hardware

- VRAM: 12,03 GiB de pesos de texto residentes en GPU mas KV cache; encaja en GPUs de 16 GB.
- RAM de sistema: 16 GB o mas recomendados; la tabla Engram cuantizada de 9,84 GiB se mapea en memoria automaticamente por ExLlamaV3.
- GPU recomendadas: RTX PRO 6000 (referencia de las mediciones), RTX 4090 (24 GB), RTX 4080 Super / 5080 (16 GB) y GPUs profesionales con 16 GB o mas.
- Cabe en GPU consumer de 16 GB (RTX 4080, 4070 Ti Super, 5070 Ti, 5080) siempre que se disponga de RAM suficiente para la tabla Engram.
- Motor de inferencia: ExLlamaV3 v1.7.1+ o TabbyAPI construido sobre ExLlamaV3 v1.7.1+. No compatible con llama.cpp, vLLM ni Ollama.
- Latencia: decodificacion de 233,6 tok/s por usuario en modo plano y 430,4 tok/s con MTP especulativa en RTX PRO 6000; prefill de 18.470 a 21.542 tok/s segun longitud de prompt.
- Tiempo de carga medido: 37,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | bpw / cuantizacion | Pesos GPU | Disco total | KL vs BF16 | Top-1 | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v2-12GB | 35B MoE (3B activos) | 2,0 bpw | 10,15 GiB | 21,68 GiB | 0,0716 | 91,75% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-v2-16GB (esta) | 35B MoE (3B activos) | 2,5 bpw | 12,03 GiB | 23,55 GiB | 0,0417 | 93,85% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-v2-24GB | 35B MoE (3B activos) | 4,0 bpw | 17,65 GiB | 29,18 GiB | 0,0148 | 96,40% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (3B activos) | BF16 | no disponible | no disponible | referencia | referencia | Apache 2.0 |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros linajes (por ejemplo Llama, Mistral o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce degradacion respecto a BF16: KL de 0,0417 y Top-1 del 93,85%, con mayor perdida en dominios como codificacion agentica (KL 0,0579) y chat multiturno (KL 0,0473).
- El formato EXL3 v2 solo funciona con ExLlamaV3 v1.7.1+ y TabbyAPI; no es portable a llama.cpp, vLLM, TensorRT-LLM ni Ollama.
- Requiere RAM de sistema adicional para la tabla Engram (9,84 GiB mapeados), lo que puede ser limitante en equipos con poca memoria.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El repo tiene 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- Las metricas de throughput se han medido en una unica GPU (RTX PRO 6000); el rendimiento en GPUs de 16 GB sera inferior y dependera del ancho de banda de memoria.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-16GB
- Release 12GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-12GB
- Release 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Mia-AiLab: https://huggingface.co/Mia-AiLab
- ExLlamaV3 (motor de inferencia): https://github.com/turboderp-org/exllamav3
- Perfil de turboderp: https://github.com/turboderp

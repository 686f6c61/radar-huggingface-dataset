# Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.5bpw es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Se trata de una version comprimida a 2,50 bits por peso (bpw) en las proyecciones de los expertos enrutados, disenada especificamente para desplegar un modelo MoE de gran tamano en GPUs con 16 GB de VRAM. El checkpoint completo ocupa 55,26 GB en disco, pero solo 13,28 GB (12,37 GiB) residen en la GPU; el resto se descarga a RAM del host mediante memmap.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo multimodal con torre de vision, atencion lineal hibrida y decodificacion especulativa (MTP) en hardware de consumo, manteniendo una fidelidad muy alta respecto al modelo BF16 original: un KL de 0,04569 y un Top-1 del 93,66% sobre 128.266 tokens de evaluacion en 11 dominios. La licencia Apache 2.0 del modelo base se conserva, lo que facilita su uso comercial.

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 27.630.700.051 parametros totales segun los safetensors (el nombre comercial "35B" no coincide con el recuento real). Esta cuantizacion emplea el formato EXL3 con codebook `mcg` y `out_scales=always`, y requiere el motor de inferencia TensorFold o exllamav3 para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida (atencion lineal + self-attention, QSA indexer, hyper-connections, MTP) |
| Parametros totales | 27.630.700.051 (segun safetensors del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,50 bpw (expertos enrutados), 6 bpw (dense/linear_attn/self_attn/shared_expert/lm_head), 8 bpw (hyper-connections), BF16 byte-exact (torre de vision, routers, norms, conv1d) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 empaquetado, 128.641 tensores en 13 shards) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas principales y 30.720 proyecciones enrutadas, complementado por proyecciones densas de atencion lineal y self-attention, un indice QSA, expertos compartidos y proyecciones PLE (Engram). Incorpora ademas hyper-connections, una torre de vision y un modulo MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion EXL3 aplica una asignacion de bits guiada por sensibilidad: el patron `30x 2,2,3 + 10x 3,3,3` sobre los expertos enrutados, sin ningun fallback a mayor precision.

El checkpoint incluye una tabla n-gram PLE de tipo Engram de 40,96 GB en 128 shards que reside en RAM del host, junto con `embed_tokens` (1,02 GB), tambien en CPU. La torre de vision se mantiene en BF16 byte-exact, de modo que las capacidades multimodales no se degradan por la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO en la documentacion proporcionada. La herramienta de conversion es exl3-fast-quant de Mia-AiLab, y el motor de servicio recomendado es TensorFold.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contextos largos (chat, chat_multi, chat_short en la evaluacion).
- Razonamiento matematico (dominio `math` evaluado con Top-1 del 94,73%).
- Generacion y edicion de codigo (`code` 93,64%, `code_edit` 95,70%).
- Razonamiento agentico sobre codigo (`code_agentic` 94,71%).
- Tool calling y function calling, incluyendo llamadas en paralelo (`tools_parallel` 98,17%) y multi-paso (`tools_multistep` 93,49%).
- Deteccion de no-llamada de herramientas (`tools_nocall` 91,64%).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de vision en BF16).
- Decodificacion especulativa mediante MTP integrado.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y puede invocar herramientas de CRM o ticketing; el dominio `chat_multi` retiene un Top-1 del 91,90% frente a BF16, lo que garantiza coherencia conversacional tras la cuantizacion.
- Agentes de codigo en produccion: con `code_agentic` al 94,71% y soporte de tool calling multi-paso, puede integrarse en pipelines de CI/CD para revisar parches, ejecutar tests y proponer correcciones.
- Edicion de codigo asistida: el dominio `code_edit` (95,70%) lo hace adecuado para tareas de refactorizacion y aplicacion de diffs en IDE o bots de PR.
- Automatizacion de soporte tecnico con llamada a APIs: `tools_parallel` al 98,17% permite resolver peticiones que requieren varias llamadas simultaneas a servicios externos.
- Procesamiento de documentos con imagen: la torre de vision en BF16 permite extraer y razonar sobre capturas, formularios o diagramas sin perdida de fidelidad visual.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: al ocupar solo 12,37 GiB en GPU, cabe en GPUs de consumo como RTX 4080/4090, habilitando prototipado local de agentes multimodales.
- Razonamiento matematico asistido: con `math` al 94,73%, sirve para tutoria o verificacion de calculos en entornos educativos.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools_parallel | 0,01579 | 98,17% | 1,3341 → 1,3303 | -0,28% |
| tools | 0,01647 | 97,81% | 1,3926 → 1,3799 | -0,91% |
| math | 0,03116 | 94,73% | 1,6826 → 1,6962 | +0,81% |
| code | 0,03940 | 93,64% | 2,4327 → 2,4781 | +1,86% |
| chat | 0,04758 | 92,41% | 2,8810 → 2,8855 | +0,16% |
| tools_multistep | 0,04762 | 93,49% | 2,4300 → 2,4054 | -1,01% |
| code_edit | 0,05035 | 95,70% | 1,8587 → 1,8526 | -0,33% |
| chat_multi | 0,05639 | 91,90% | 2,7967 → 2,8100 | +0,47% |
| chat_short | 0,05962 | 91,40% | 2,9523 → 2,9768 | +0,83% |
| tools_nocall | 0,06148 | 91,64% | 2,7948 → 2,8216 | +0,96% |
| code_agentic | 0,07452 | 94,71% | 2,4278 → 2,3268 | -4,16% |
| Total (128.266 tok) | 0,04569 | 93,66% | 2,2999 → 2,3044 | +0,20% |

Comparativa interna de la serie EXL3 del mismo autor (misma evaluacion):

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| EXL3-2.5bpw (este) | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,37 GiB de pesos en GPU, mas KV cache. Con 16 GB de VRAM queda margen para cache de contexto amplio.
- RAM del host: al menos 42 GB para `embed_tokens` (1,02 GB) y la tabla Engram PLE (40,96 GB), servida por memmap.
- Almacenamiento: 55,26 GB para el checkpoint completo (13 shards).
- GPUs recomendadas: RTX 4080/4090 (16 GB) como objetivo declarado; tambien valido en A100, H100 o L40S si se busca mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM.
- Opciones de despliegue: TensorFold (motor recomendado por el autor) o exllamav3. No es compatible con llama.cpp, Ollama, vLLM ni TGI, que no soportan el formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM GPU | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.5bpw (este) | 27,63 B | no disponible | EXL3 safetensors | 12,37 GiB | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-2.0bpw | 27,63 B | no disponible | EXL3 safetensors | 10,46 GiB | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.0bpw | 27,63 B | no disponible | EXL3 safetensors | 14,71 GiB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 27,63 B | no disponible | safetensors BF16 | no disponible | Apache 2.0 |

Las alternativas de otros fabricantes en la misma categoria no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere motores especificos (TensorFold o exllamav3); no funciona con el stack habitual de llama.cpp, Ollama o vLLM.
- La tabla Engram PLE de 40,96 GB debe residir en RAM del host; en maquinas con menos de 48 GB de RAM el despliegue fallara o degradara.
- La cuantizacion introduce una perdida medible: KL global de 0,04569 y Top-1 del 93,66% frente a BF16, con mayor degradacion en `code_agentic` (KL 0,07452) y `tools_nocall` (KL 0,06148).
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios de baja fidelidad.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Longitud de contexto: no disponible; el margen de VRAM para KV cache depende del contexto efectivo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Formato EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3
- Conversor exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de servicio TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab

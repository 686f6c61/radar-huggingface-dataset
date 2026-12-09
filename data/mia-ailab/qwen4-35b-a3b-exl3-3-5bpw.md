# Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Se trata de una version EXL3 (formato de cuantizacion de exllamav3) que reduce los pesos del modelo original a 3,50 bits por peso (bpw) en las proyecciones de expertos enrutados, manteniendo componentes criticos como la torre de vision, los routers, las normas y el `lm_head` en 8 bpw o BF16 exacto. El objetivo es permitir el despliegue del modelo completo en una GPU de 24 GB de VRAM conservando una calidad cercana al BF16 original.

El modelo base es un transformer MoE (mixture of experts) multimodal con 29.924.951.571 parametros totales almacenados en safetensors y una arquitectura denominada `qwen4_moe`. Incorpora atencion lineal (`linear_attn`), atencion estandar (`self_attn`), un indexador QSA, expertos compartidos, hyper-connections, una torre de vision y un modulo MTP (multi-token prediction). El repositorio ocupa 59,9 GB en disco porque incluye la tabla Engram PLE de n-gramas en RAM de host (40,96 GB) y el `embed_tokens` (1,02 GB), aunque los pesos residentes en GPU son solo 17,87 GB (16,64 GiB).

La relevancia de esta ficha radica en que demuestra una via practica para servir un modelo MoE multimodal de casi 30.000 millones de parametros en hardware de consumo profesional (24 GB), con una divergencia KL media de 0,01987 y un 95,97% de coincidencia Top-1 frente al BF16 exacto sobre 128.266 tokens de evaluacion en 11 dominios. Es, por tanto, una opcion atractiva para investigadores y desarrolladores que necesitan capacidades multimodales y de tool calling sin acceso a clusters de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`) con atencion lineal, atencion estandar, indexador QSA, expertos compartidos, hyper-connections, torre de vision y MTP |
| Parametros totales | 29.924.951.571 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (codebook `mcg`, `out_scales=always`); expertos enrutados a 3,50 bpw; componentes densos a 8 bpw; vision, routers, normas y conv1d en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 128.641 tensores en 14 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE principales y 30.720 proyecciones enrutadas. Combina atencion lineal y atencion estandar, e incluye un indexador QSA, expertos compartidos, hyper-connections, una torre de vision para entrada image-text-to-text y un modulo MTP para prediccion multi-token. La cuantizacion EXL3 aplica una asignacion de bits guiada por sensibilidad (`30× 3,3,4 + 10× 4,4,4`) sobre las proyecciones enrutadas, sin fallbacks, y mantiene en 8 bpw (sin perdida) las proyecciones densas `linear_attn`, `self_attn`, QSA, `shared_expert`, PLE, hyper-connections y `lm_head`. La torre de vision, routers, normas y `conv1d` se conservan en BF16 exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion de precision mixta con verificacion de paridad empaquetada en GPU (`0.000000e+00` de discrepancia) y el uso de una tabla Engram PLE de n-gramas alojada en RAM de host (40,96 GB, 128 shards) para complementar los pesos residentes en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contextos cortos, medios y multiples turnos.
- Razonamiento matematico y resolucion de problemas.
- Generacion y edicion de codigo, incluidos escenarios de codigo agente.
- Tool calling y function calling, tanto en llamada unica como en llamadas paralelas y multi-paso, con deteccion de ausencia de llamada (`tools_nocall`).
- Capacidades multimodales de entrada image-text-to-text gracias a la torre de vision en BF16.
- Razonamiento agente multi-paso orientado a tareas con herramientas y codigo.
- Prediccion multi-token (MTP) para decodificacion especulativa interna.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos (pedidos, cuentas, tickets) gracias a su soporte de llamadas paralelas y multi-paso, con una calidad cercana al BF16 segun la evaluacion en los dominios `chat`, `chat_multi` y `tools`.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD para autocompletar, revisar y editar codigo, con soporte de `code_edit` y `code_agentic` y una divergencia KL baja en estos dominios (0,03184 y 0,04524 respectivamente).
- Agentes autonomos con herramientas: el modulo MTP y el tool calling multi-paso permiten construir agentes que planifican, invocan APIs y encadenan pasos, con un 95,39% de coincidencia Top-1 en `tools_multistep`.
- Asistente multimodal de documentacion: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para responder preguntas o extraer informacion.
- Razonamiento matematico asistido: util para tutoria, verificacion de calculos y resolucion paso a paso, con un 96,42% de Top-1 en el dominio `math`.
- Despliegue en estacion de trabajo con GPU de 24 GB: al ocupar 16,64 GiB de VRAM en pesos, deja margen para cache KV y permite servir el modelo en una unica RTX 4090 o similar, lo que facilita prototipado e investigacion local.
- Evaluacion comparativa de cuantizaciones: la serie EXL3 publicada por Mia-AiLab (de 2,0 a 4,0 bpw) permite a investigadores medir el compromiso calidad/VRAM en sus propios dominios.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de retencion frente al BF16 exacto sobre 128.266 tokens de asistente en 11 dominios. No son benchmarks de capacidad absoluta (MMLU, HumanEval, GSM8K), sino medidas de divergencia respecto al modelo original.

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools | 0,00862 | 98,35% | 1,3926 → 1,3853 | -0,53% |
| tools_parallel | 0,00940 | 98,83% | 1,3341 → 1,3397 | +0,43% |
| math | 0,01500 | 96,42% | 1,6826 → 1,6847 | +0,13% |
| chat | 0,01593 | 95,65% | 2,8810 → 2,8753 | -0,20% |
| chat_short | 0,01825 | 95,59% | 2,9523 → 2,9590 | +0,23% |
| chat_multi | 0,01951 | 95,35% | 2,7967 → 2,7929 | -0,14% |
| code | 0,02231 | 94,87% | 2,4327 → 2,4215 | -0,46% |
| tools_multistep | 0,02439 | 95,39% | 2,4300 → 2,4194 | -0,44% |
| tools_nocall | 0,02453 | 94,52% | 2,7948 → 2,7922 | -0,09% |
| code_edit | 0,03184 | 96,85% | 1,8587 → 1,8377 | -1,13% |
| code_agentic | 0,04524 | 95,59% | 2,4278 → 2,3083 | -4,92% |
| Overall (128.266 tok) | 0,01987 | 95,97% | 2,2999 → 2,2923 | -0,33% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,64 GiB (17,87 GB) de pesos residentes en GPU, con margen adicional para cache KV.
- RAM de host necesaria: aproximadamente 42 GB para `embed_tokens` (1,02 GB) y la tabla Engram PLE de n-gramas (40,96 GB en 128 shards), accesible por memmap.
- Espacio en disco: 59,85 GB para el checkpoint completo (14 shards).
- GPU recomendadas: RTX 4090 (24 GB) o cualquier GPU con al menos 24 GB de VRAM; tambien A100, H100 y GPUs profesionales de 24 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos con 24 GB o mas. No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: motor TensorFold (citado en la model card); el formato EXL3 es propio de exllamav3, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa mas directa es con las otras cuantizaciones de la misma serie EXL3, evaluadas sobre el mismo conjunto de 128.266 tokens.

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| Qwen4-35B-A3B-EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| Qwen4-35B-A3B-EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| Qwen4-35B-A3B-EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| Qwen4-35B-A3B-EXL3-3.5bpw (esta) | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| Qwen4-35B-A3B-EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

Frente a otras familias de modelos no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada mide retencion frente al BF16, no capacidad absoluta; no hay benchmarks tipo MMLU, HumanEval o GSM8K para esta cuantizacion.
- El dominio `code_agentic` muestra la mayor divergencia (KL 0,04524) y una mejora atipica de perplejidad (-4,92%), lo que sugiere que el comportamiento en escenarios de codigo agente puede diferir del modelo original.
- El formato EXL3 requiere el motor exllamav3 o TensorFold; no es compatible de forma nativa con ecosistemas como vLLM, llama.cpp u Ollama.
- Requiere aproximadamente 42 GB de RAM de host para la tabla Engram PLE y el `embed_tokens`, ademas de 60 GB de disco, lo que puede ser un cuello de botella en entornos con poca memoria.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma del modelo base en la documentacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B y de las dependencias (exllamav3 es MIT).
- El numero de descargas (101) y likes (0) indica una adopcion todavia muy limitada; no hay validacion independiente de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Serie EXL3 2.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Serie EXL3 2.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Serie EXL3 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Serie EXL3 3.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Serie EXL3 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Formato y conversor exllamav3: https://github.com/turboderp-org/exllamav3
- Acelerador exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de servicio TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab

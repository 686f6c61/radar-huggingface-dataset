# Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y publicado por Mia-AiLab. Se trata de una variante EXL3 (formato de cuantizacion de ExLlamaV3) que reduce los pesos de los expertos enrutados del modelo MoE a 2,00 bits por peso, manteniendo el torre de vision, routers, normas y proyecciones densas en BF16 o en precisiones superiores. El objetivo es claro: hacer desplegable un modelo MoE de 35 000 millones de parametros (con 3 000 millones activos) en GPUs de consumo con 12-16 GB de VRAM.

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantizacion extrema (2 bits) sobre modelos MoE con vision es hoy viable sin colapso de calidad: el Top-1 frente a BF16 exacto se mantiene en el 91,79 % en un conjunto de evaluacion de 11 dominios y 128 266 tokens. Por otro, ilustra un patron de despliegue hibrido: los pesos de GPU ocupan 11,23 GB, mientras que la tabla de embeddings y una tabla n-grama (Engram PLE) residen en RAM de host mediante memmap, sumando 42 GB adicionales en disco.

El resultado es un checkpoint de 53,21 GB en disco (128 641 tensores en 12 shards) que se sirve con el motor TensorFold y que conserva capacidades multimodales (image-text-to-text), tool calling y decodificacion especulativa (MTP) en un perfil de hardware muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, QSA indexer, shared_expert, hyper-connections, MTP y torre de vision |
| Parametros totales | 26 607 289 875 (segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3 000 millones (A3B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mcg`, `out_scales=always`; expertos enrutados a 2,00 bpw, densas a 6 bpw, hyper-connections a 8 bpw, vision y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 12 shards, 128 641 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE principales y 30 720 proyecciones enrutadas. Incorpora componentes poco habituales: atencion lineal (`linear_attn`), atencion con indexador QSA, un `shared_expert` comun a todas las capas, hyper-connections y un modulo MTP (multi-token prediction) para decodificacion especulativa. La torre de vision (`model.visual.*`) permite entrada image-text-to-text. La cuantizacion EXL3 aplica 2,00 bpw exclusivamente a los expertos enrutados (sin fallbacks, 0 segun la model card), mientras que las proyecciones densas, el `lm_head` y el MTP se mantienen a 6 bpw, y las hyper-connections a 8 bpw (descrito como lossless). Los routers, normas, `conv1d` y la torre de vision quedan en BF16 byte-exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de compresion y en la evaluacion de fidelidad frente a BF16, no en el entrenamiento original. El checkpoint completo pesa 53,21 GB en disco, de los cuales 11,23 GB son pesos residentes en GPU y el resto (embed_tokens de 1,02 GB y tabla Engram PLE de 40,96 GB en 128 shards) se sirve desde RAM de host por memmap.

## Capacidades

- Generacion de texto conversacional multi-turno, con evaluacion especifica en dominios `chat`, `chat_multi` y `chat_short`.
- Razonamiento matematico (dominio `math` evaluado con PPL y Top-1 frente a BF16).
- Generacion y edicion de codigo (`code`, `code_edit`, `code_agentic`), incluyendo flujos agente.
- Tool calling y function calling, con soporte de llamadas en paralelo (`tools_parallel`) y multi-paso (`tools_multistep`), ademas de deteccion de no-llamada (`tools_nocall`).
- Capacidades multimodales image-text-to-text gracias a la torre de vision conservada en BF16.
- Decodificacion especulativa mediante el modulo MTP incluido en la cuantizacion.
- Razonamiento agente multi-paso (el dominio `code_agentic` muestra incluso una mejora de PPL del 7,21 % frente a BF16, probablemente por ruido de cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con 11,23 GB de pesos en GPU, el modelo cabe en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) y 16 GB (RTX 4060 Ti 16 GB, RTX 4080), permitiendo inferencia multimodal y tool calling en estaciones de trabajo sin GPU de datacenter.
- Asistente de codigo en IDE: el dominio `code` mantiene un Top-1 del 91,89 % frente a BF16 y `code_edit` del 94,99 %, lo que hace viable su uso como copiloto de edicion y refactorizacion con contexto de repositorio.
- Agentes autonomos con tool calling: los dominios `tools_parallel` (97,90 % Top-1) y `tools` (97,04 %) indican que la cuantizacion preserva con fidelidad la estructura de llamadas a herramientas, adecuado para orquestadores de agentes.
- Automatizacion de flujos agente sobre codigo: `code_agentic` mantiene Top-1 del 93,40 %, util para pipelines de CI/CD que requieren parcheo automatico o generacion de tests.
- Procesamiento de documentos con vision: al conservar la torre visual en BF16, puede emplearse para extraccion de informacion de imagenes y PDFs renderizados en entornos con VRAM limitada.
- Atencion al cliente y chat multi-turno: los dominios `chat_multi` (89,67 %) y `chat_short` (88,71 %) son los de menor fidelidad, por lo que es adecuado para prototipos y entornos de bajo riesgo, no para produccion critica sin validacion adicional.
- Servicio de inferencia economico: el motor TensorFold permite servir el modelo con pesos en GPU y tablas en RAM de host, reduciendo el coste por instancia frente a un despliegue BF16.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto del modelo base, sobre 128 266 tokens de asistente en 11 dominios (datos de la model card):

| Dominio | KL asistente (↓) | Top-1 (↑) | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools_parallel | 0,02265 | 97,90 % | 1,3341 → 1,3323 | -0,13 % |
| tools | 0,02957 | 97,04 % | 1,3926 → 1,3868 | -0,42 % |
| math | 0,05501 | 93,27 % | 1,6826 → 1,7385 | +3,32 % |
| code | 0,06050 | 91,89 % | 2,4327 → 2,5007 | +2,80 % |
| tools_multistep | 0,07609 | 91,03 % | 2,4300 → 2,4116 | -0,75 % |
| code_edit | 0,07700 | 94,99 % | 1,8587 → 1,8338 | -1,34 % |
| chat | 0,08298 | 89,78 % | 2,8810 → 2,8786 | -0,08 % |
| tools_nocall | 0,09541 | 89,46 % | 2,7948 → 2,7860 | -0,32 % |
| chat_multi | 0,09558 | 89,67 % | 2,7967 → 2,8109 | +0,51 % |
| chat_short | 0,10355 | 88,71 % | 2,9523 → 2,9748 | +0,76 % |
| code_agentic | 0,10620 | 93,40 % | 2,4278 → 2,2527 | -7,21 % |
| Overall (128 266 tok) | 0,07526 | 91,79 % | 2,2999 → 2,3070 | +0,31 % |

Comparativa interna de la serie EXL3 del mismo autor (mismo conjunto held-out):

| Modelo | bpw enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw (esta ficha) | 2,00 | 10,46 GiB | 0,07526 | 91,79 % |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66 % |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38 % |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25 % |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97 % |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden fidelidad frente al BF16 del modelo base, no calidad absoluta.

## Requisitos de hardware

- VRAM para inferencia: 11,23 GB (10,46 GiB) de pesos residentes en GPU para la variante 2,0 bpw. Hay que anadir el coste de cache KV, que depende del contexto y del batch; no disponible en la informacion proporcionada.
- RAM de host: aproximadamente 42 GB para `embed_tokens` (1,02 GB) y la tabla Engram PLE (40,96 GB, 128 shards) servidos por memmap.
- Disco: 53,21 GB para el checkpoint completo en 12 shards.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, RTX 4080 y superiores cumplen el requisito de VRAM; A100, H100 y L40S quedan sobradamente cubiertos. No se especifica soporte para GPUs sin suficiente VRAM o con memoria unificada.
- Cabe en GPU de consumo: si, en modelos de 12 GB o mas, siempre que se disponga de RAM de host suficiente para las tablas externas.
- Opciones de despliegue: el formato EXL3 requiere el motor TensorFold (citado en la model card) o el ecosistema exllamav3. No es compatible directamente con llama.cpp, Ollama, vLLM ni TGI en el estado descrito.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | VRAM GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 26,6 B totales / 3 B activos | no disponible | EXL3, 2,00 bpw | 10,46 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-3.0bpw | 26,6 B totales / 3 B activos | no disponible | EXL3, 3,00 bpw | 14,71 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-24GB | 26,6 B totales / 3 B activos | no disponible | EXL3, 4,00 bpw | 18,51 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 26,6 B totales / 3 B activos | no disponible | safetensors BF16 | no disponible | Apache 2.0 | Hugging Face |

Las alternativas de otros autores o familias no estan disponibles en la informacion proporcionada; la comparativa se limita a la serie EXL3 del mismo autor y al modelo base.

## Limitaciones y advertencias

- La cuantizacion a 2,00 bpw degrada mas la calidad que las variantes superiores: el Top-1 global baja al 91,79 % frente al 96,53 % de la variante 4,00 bpw, y la KL es 4,8 veces mayor.
- Los dominios conversacionales (`chat`, `chat_multi`, `chat_short`) presentan la peor fidelidad (KL entre 0,083 y 0,104), por lo que no se recomienda su uso en produccion conversacional sin validacion.
- El checkpoint depende del motor TensorFold y del ecosistema exllamav3; no es portable a otros runtimes sin reconversion.
- Requiere aproximadamente 42 GB de RAM de host para las tablas externas, lo que puede ser un cuello de botella en servidores con memoria limitada o en entornos contenedorizados.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base; no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se aportan garantias adicionales sobre la cuantizacion.
- El numero de parametros reportado por safetensors (26,6 B) difiere de la denominacion comercial (35B-A3B); conviene verificar el conteo real antes de dimensionar infraestructura.
- El modelo fue creado en diciembre de 2026 segun metadatos de Hugging Face; verificar la vigencia del checkpoint y del motor antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab

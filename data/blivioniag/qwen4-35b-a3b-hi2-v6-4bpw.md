# BlivionIaG/Qwen4-35B-A3B-HI2-v6-4bpw

## Resumen
Qwen4-35B-A3B-HI2-v6-4bpw es una cuantizacion de 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario BlivionIaG bajo el formato propietario HI2 v6.0 (`u24_trellis`). El checkpoint combina pesos cuantizados a 4 bits (W4A8, con activaciones simetricas INT8 por token) con tablas de embeddings `int8row`, e incluye la torre de vision, por lo que mantiene la capacidad image-text-to-text del modelo original. El objetivo es reducir el peso de 105,84 GiB (BF16) a 40,55 GiB para servir el modelo en hardware AMD RDNA2 (`gfx1030`) mediante el fork `opengfx1030/vllm-rdna`.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE (mezcla de expertos) de etiqueta `qwen4_moe`, con 40 capas, 256 expertos enrutados por capa y 8 activos por token, ademas de atencion lineal y expertos compartidos. El checkpoint cuantizado conserva 27.661.563.438 parametros en safetensors (frente a los 113.646.722.552 bytes del original en BF16). La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

Su relevancia es doble: por un lado demuestra una via de cuantizacion agresiva (4,41 bits por peso efectivos) con perdida de calidad muy contenida (KLD de 0,036 nats/token frente a BF16 y acuerdo Top-5 del 99,75 %); por otro, esta orientado especificamente a servir modelos MoE multimodales en GPUs AMD consumer de la familia RDNA2, un nicho con pocas alternativas maduras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con atencion lineal, expertos compartidos, torre de vision y MTP |
| Parametros totales | 27.661.563.438 (checkpoint cuantizado); modelo base: 113.646.722.552 bytes en safetensors BF16 |
| Parametros activos | 8 expertos enrutados de 256 por capa, en 40 capas (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HI2 v6.0 W4A8: pesos `u24_tri_f2_k4_d2` (94,39 %) y `plain8` (5,61 %); activaciones simetricas INT8 por token; tablas `int8row` para embeddings y PLE; 4,41 bpw medidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 43,6 GB de repo); requiere vLLM con soporte HI2 |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa (8 activos por token), complementado con mecanismos de atencion lineal, indexadores dispersos, expertos compartidos, mezcladores de hiper-conexion y proyecciones de estado conv/GDN. Incluye torre de vision (pipeline image-text-to-text) y un modulo MTP (multi-token prediction). El checkpoint cuantizado mantiene 1.006 tensores sin cuantizar (normas, routers, mezcladores, proyecciones de estado, torre de vision y MTP) en `dense_dtype = preserve`.

La cuantizacion se realizo con la herramienta `hi2` v6.0 del propio autor. Se aplico una transformacion 1D FWHT-128 en la entrada (`col_seed = 0x12345678`) y una rotacion externa `outer_svh` (`row_seed = 0x9E3779B9`, `rot_out = 1`), con codebooks `u24_trellis` (trellis de Viterbi 2x4). La calibracion uso 524.288 tokens balanceados de 6 dominios y un proceso de QAD (quantization-aware distillation) por capas con activaciones A8 (`a8_pertok_rfs_act`), que mejoro 39 de las 40 capas respecto al optimo PTQ. Los embeddings `embed_tokens` y los 128 shards de embeddings n-gram PLE se almacenan como tablas `int8row` (8,008 y 8,125 bpw respectivamente) y se fijan en memoria de host via UVA durante el servicio.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text) gracias a la torre de vision preservada.
- Razonamiento agentico y uso de herramientas: el autor evalua dominios especificos de `agentic_coding` y `tool_use`, lo que sugiere soporte de tool calling y flujos multi-paso.
- Generacion de codigo y tareas de investigacion profunda (`deep_research` en la evaluacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de prediccion multi-token (MTP) integrado en el modelo base.

## Casos de uso
- Servicio de modelos MoE multimodales en GPUs AMD RDNA2: el checkpoint esta disenado para `opengfx1030/vllm-rdna` sobre `gfx1030`, permitiendo desplegar un modelo de 35B en hardware AMD consumer con 40,55 GiB de pesos.
- Asistente conversacional multimodal: al conservar la torre de vision, puede gestionar conversaciones que combinen imagenes y texto con contexto multi-turno.
- Agente de codigo en pipelines: los dominios `agentic_coding` y `tool_use` evaluados indican idoneidad para tareas de generacion y edicion de codigo con llamadas a herramientas.
- Investigacion y sintesis documental: el dominio `deep_research` evaluado sugiere uso en tareas de recuperacion y razonamiento sobre documentos largos.
- Despliegue con presupuesto de VRAM ajustado: la reduccion de 105,84 GiB a 40,55 GiB permite servir el modelo en configuraciones donde el BF16 no cabe.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar HI2 v6.0 frente a GGUF (`UD-Q4_K_XL`) o versiones PTQ en tareas de investigacion sobre compresion de modelos.
- Prototipado de bajo coste: con solo 47 descargas y licencia Apache 2.0, sirve para experimentar con cuantizacion W4A8 en entornos de investigacion.

## Benchmarks y rendimiento
Evaluacion end-to-end frente al checkpoint BF16 original sobre 18 ventanas retenidas de 2048 tokens (36.846 tokens, 6 dominios):

| Split | KLD vs BF16 (nats/tok) | Top-1 disagreement | Top-5 agreement | Aceptacion esperada | PPL (BF16 → HI2 v6.0) | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|
| wikitext2 | 0,051735 | 9,526 % | 99,577 % | 92,001 % | 7,5045 → 7,5263 | 1,00291 |
| chat_reasoning | 0,015517 | 4,315 % | 99,984 % | 95,532 % | 3,8670 → 3,8699 | 1,00075 |
| agentic_coding | 0,046466 | 4,657 % | 99,511 % | 95,786 % | 2,0727 → 2,0534 | 0,99070 |
| tool_use | 0,020183 | 4,429 % | 99,967 % | 95,644 % | 3,1316 → 3,1175 | 0,99548 |
| deep_research | 0,061941 | 8,289 % | 99,528 % | 92,339 % | 4,6427 → 4,4366 | 0,95560 |
| long_tail | 0,019804 | 5,699 % | 99,951 % | 94,977 % | 3,8668 → 3,8757 | 1,00232 |
| **Agregado** | **0,035941** | **6,153 %** | **99,753 %** | **94,380 %** | **3,8742 → 3,8400** | **0,99115** |

Comparativa de referencia sobre las mismas 18 ventanas:

| Checkpoint | Formato y huella | KLD vs BF16 | Top-1 disagreement | Top-5 agreement | PPL (ratio) |
|---|---|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (BF16) | 105,84 GiB safetensors | 0,000000 | 0,000 % | 100,000 % | 3,8742 (1,00000) |
| HI2 v6.0 QAD (este modelo) | W4A8 + int8row PLE, 40,55 GiB | 0,035941 | 6,153 % | 99,753 % | 3,8400 (0,99115) |
| HI2 v6.0 PTQ (`qad = false`) | W4A8 + int8row PLE | 0,035337 | 6,408 % | 99,788 % | 3,8489 (0,99346) |
| HI2 v5.0 QAD | W4A8 + int8row PLE, 39,93 GiB | 0,038378 | 6,598 % | 99,745 % | 3,8727 (0,99961) |
| unsloth GGUF `UD-Q4_K_XL` | GGUF mixto, 43,28 GiB texto | 0,028380 | 5,892 % | 99,832 % | 3,8672 (0,99819) |

## Requisitos de hardware
- VRAM estimada: los pesos cuantizados ocupan 40,55 GiB; a ello hay que sumar las tablas `int8row` (19,85 GiB) que se fijan en memoria de host via UVA, mas la cache KV y las activaciones.
- GPU objetivo: AMD RDNA2 (`gfx1030`, familia RX 6000) mediante `opengfx1030/vllm-rdna`. No se documenta soporte para NVIDIA A100/H100 ni RTX 4090 en la informacion disponible.
- En consumer GPU: el checkpoint esta pensado para GPUs AMD consumer de RDNA2, aunque el tamano de pesos (40,55 GiB) exige configuraciones con suficiente VRAM o reparto entre GPU y memoria de host.
- Opciones de despliegue: vLLM con el fork `opengfx1030/vllm-rdna` (libreria declarada). No se confirma soporte en llama.cpp, Ollama ni TGI para este formato HI2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad vs BF16 |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HI2-v6-4bpw (este) | 27,66 B en safetensors cuantizado | no disponible | HI2 v6.0 W4A8, 40,55 GiB | Apache 2.0 | KLD 0,0359; Top-5 99,75 % |
| BlivionIaG/Qwen4-35B-A3B-HI2-4bpw (v5.0 QAD) | similar | no disponible | HI2 v5.0, 39,93 GiB | Apache 2.0 | KLD 0,0384; Top-5 99,75 % |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-Q4_K_XL`) | similar | no disponible | GGUF mixto, 43,28 GiB (solo texto) | Apache 2.0 | KLD 0,0284; Top-5 99,83 % |
| Qwen/Qwen4-35B-A3B (BF16) | 113,65 GB en safetensors | no disponible | BF16, 105,84 GiB | Apache 2.0 | referencia |

## Limitaciones y advertencias
- El formato HI2 v6.0 es propietario del autor y requiere vLLM modificado (`opengfx1030/vllm-rdna`); no es portable a otras herramientas de inferencia sin conversion.
- El checkpoint esta optimizado para AMD RDNA2 (`gfx1030`); el rendimiento en otras arquitecturas de GPU no esta documentado.
- La cuantizacion introduce una divergencia Top-1 del 6,153 % frente a BF16 y un KLD de 0,0359 nats/token; en tareas sensibles a la precision exacta (por ejemplo, codigo o matematicas estrictas) conviene validar el comportamiento.
- Las tablas `int8row` (19,85 GiB) se fijan en memoria de host via UVA, lo que incrementa los requisitos de RAM del sistema anfitrion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base Qwen, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la model card; aplican las advertencias habituales de los modelos generativos.
- Con solo 47 descargas y 0 likes, la validacion por parte de la comunidad es practicamente nula; conviene tratar el checkpoint con cautela en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el formato de cuantizacion y el fork de vLLM pueden tener sus propias condiciones que deben revisarse.

## Enlaces
- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v6-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta de cuantizacion: https://github.com/BlivionIaG/hi2
- Fork de vLLM para RDNA: https://github.com/opengfx1030/vllm-rdna
- Version anterior HI2 v5.0: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-4bpw
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

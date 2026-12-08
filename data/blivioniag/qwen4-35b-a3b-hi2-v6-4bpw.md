# BlivionIaG/Qwen4-35B-A3B-HI2-v6-4bpw

## Resumen

Qwen4-35B-A3B-HI2-v6-4bpw es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BlivionIaG. Se trata de un checkpoint W4A8 (pesos de 4 bits, activaciones INT8 simetricas por token) generado con la herramienta propia `hi2` v6.0, que emplea codigos de cuantizacion tipo trellis (`u24_trellis`) y un esquema de embeddings n-grama (PLE) almacenados en tablas INT8 por fila. El objetivo es reducir el peso del checkpoint original de 105,84 GiB a 40,55 GiB (2,61x mas pequeno) manteniendo la fidelidad respecto al modelo en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), 40 capas, 256 expertos enrutados por capa con 8 activos por token, atencion lineal y torre de vision. El checkpoint cuantizado conserva la torre de vision y el modulo MTP (multi-token prediction), por lo que mantiene la funcionalidad multimodal completa. Esta pensado para servir con vLLM sobre GPUs AMD RDNA2 (`gfx1030`) mediante el fork `opengfx1030/vllm-rdna`.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible cuantizar a ~4,41 bits por peso un MoE multimodal de gran tamano con perdida de calidad muy contenida (KLD de 0,0359 nats/token, acuerdo Top-5 del 99,75 % frente a BF16); por otro, valida una via de despliegue en hardware AMD consumer y de gama media que tradicionalmente ha estado peor soportado que NVIDIA. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal, 40 capas, 256 expertos enrutados por capa, 8 activos por token, torre de vision y modulo MTP |
| Parametros totales | 27.661.563.438 (segun safetensors); el modelo base declara 113.646.722.552 B en BF16 |
| Parametros activos | 8 de 256 expertos por token y capa (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: pesos `u24_tri_f2_k4_d2` (trellis 2x4, 94,39 %) y `plain8` (5,61 %); activaciones INT8 simetricas por token; embeddings en tablas `int8row` (8,008-8,125 bpw); 4,4109 bpw medidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 43,6 GB de repo); requiere vLLM con soporte `hi2` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa, de los cuales 8 se activan por token. Incorpora atencion lineal, indexadores dispersos, expertos compartidos, una torre de vision para entrada de imagen y un modulo de prediccion multi-token (MTP). El checkpoint cuantizado conserva sin cuantizar 1.006 tensores correspondientes a normalizaciones, routers, mezcladores de hiper-conexion, proyecciones de estado conv/GDN, la torre de vision y el MTP.

La cuantizacion se realizo con `hi2` v6.0 sobre 30.971 tensores lineales logicos (80 grupos MoE apilados en 40 capas x 256 expertos, mas atencion, indexadores dispersos, atencion lineal, expertos compartidos y `lm_head`). Los pesos se codifican con un trellis Viterbi `u24_tri_f2_k4_d2` (94,39 %) y redondeo `gptaq_a8` en mosaicos 16x16 (5,61 %). Las activaciones usan INT8 simetrico por token (`pertok_sym_int8`) con transformada FWHT-128 de entrada y rotacion SVH de salida. La calibracion empleo 524.288 tokens balanceados de 6 dominios y un proceso de destilacion consciente de cuantizacion (QAD) por capas con `a8_pertok_rfs_act`, que mejoro 39 de las 40 capas respecto al optimo PTQ. Los embeddings de tokens y los 128 shards de embeddings n-grama PLE se guardan en tablas INT8 por fila (19,85 GiB en total) y se fijan en memoria del host via UVA en el momento del servicio.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con torre de vision preservada sin cuantizar.
- Generacion de codigo y tareas de codificacion agentica, segun los dominios de evaluacion del autor.
- Uso de herramientas (tool use / function calling), evaluado explicitamente en el split `tool_use`.
- Razonamiento multi-paso y agentes, con aceptacion esperada del 95,8 % en `agentic_coding`.
- Investigacion profunda (`deep_research`), con el mejor ratio de perplejidad de todos los splits (0,9556).
- Prediccion multi-token (MTP) para decodificacion especulativa, conservada en el checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno y puede gestionar contexto largo gracias a la ventana del modelo base; la cuantizacion reduce el coste por instancia y permite desplegar varias replicas en una sola GPU AMD RDNA2.
- Generacion de codigo en produccion: soporta tool calling y ha sido evaluado en `agentic_coding` con una perplejidad de 2,0534 (mejor que BF16), lo que lo hace apto para integrarse en pipelines de CI/CD que invocan herramientas externas.
- Agentes autonomos de investigacion: el split `deep_research` muestra el mayor margen de mejora frente a BF16 (ratio PPL 0,9556), por lo que es adecuado para tareas de busqueda y sintesis multi-paso.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, puede extraer informacion de facturas, formularios o capturas y responder preguntas sobre ellas en un mismo flujo.
- Asistente de codigo en estaciones de trabajo con GPU AMD: el checkpoint esta disenado para `opengfx1030/vllm-rdna` sobre `gfx1030` (RDNA2), lo que habilita inferencia local en hardware que no dispone de soporte CUDA.
- Servicio de chat multimodal de bajo coste: con 40,55 GiB de pesos y activaciones INT8, cabe en GPUs de 48 GB o en configuraciones multi-GPU consumer, reduciendo el coste por token frente al BF16.
- Evaluacion de calidad de cuantizacion: util como referencia para investigadores que comparan esquemas W4A8 en MoE multimodales, dado que el autor publica KLD, JSD, acuerdo Top-1/Top-5 y aceptacion esperada por dominio.

## Benchmarks y rendimiento

Evaluacion end-to-end frente al checkpoint BF16 original sobre 18 ventanas retenidas de 2048 tokens (36.846 tokens, 6 dominios):

| Split | KLD vs BF16 (nats/tok) | Desacuerdo Top-1 | Acuerdo Top-5 | Aceptacion esperada | PPL (BF16 → HI2 v6.0) | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|
| `wikitext2` | 0,051735 | 9,526 % | 99,577 % | 92,001 % | 7,5045 → 7,5263 | 1,00291 |
| `chat_reasoning` | 0,015517 | 4,315 % | 99,984 % | 95,532 % | 3,8670 → 3,8699 | 1,00075 |
| `agentic_coding` | 0,046466 | 4,657 % | 99,511 % | 95,786 % | 2,0727 → 2,0534 | 0,99070 |
| `tool_use` | 0,020183 | 4,429 % | 99,967 % | 95,644 % | 3,1316 → 3,1175 | 0,99548 |
| `deep_research` | 0,061941 | 8,289 % | 99,528 % | 92,339 % | 4,6427 → 4,4366 | 0,95560 |
| `long_tail` | 0,019804 | 5,699 % | 99,951 % | 94,977 % | 3,8668 → 3,8757 | 1,00232 |
| **Agregado** | **0,035941** | **6,153 %** | **99,753 %** | **94,380 %** | **3,8742 → 3,8400** | **0,99115** |

Comparativa de checkpoints sobre las mismas 18 ventanas:

| Checkpoint | Formato y huella | KLD vs BF16 | JSD | Desacuerdo Top-1 | Acuerdo Top-5 | Aceptacion esperada | PPL (ratio) |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (BF16) | BF16, 105,84 GiB, multimodal completo | 0,000000 | 0,000000 | 0,000 % | 100,000 % | 100,000 % | 3,8742 (1,00000) |
| **Este modelo (QAD)** | HI2 v6.0 W4A8 + `int8row` PLE, 40,55 GiB, con torre de vision | 0,035941 | 0,007883 | 6,153 % | 99,753 % | 94,380 % | 3,8400 (0,99115) |
| HI2 v6.0 PTQ (`qad = false`) | HI2 v6.0 W4A8 + `int8row` PLE, 40,55 GiB | 0,035337 | 0,007680 | 6,408 % | 99,788 % | 94,409 % | 3,8489 (0,99346) |
| BlivionIaG/Qwen4-35B-A3B-HI2-4bpw (v5.0 QAD) | HI2 v5.0 W4A8 + `int8row` PLE, 39,93 GiB | 0,038378 | 0,008463 | 6,598 % | 99,745 % | 94,090 % | 3,8727 (0,99961) |
| HI2 v5.0 PTQ (`qad = false`) | HI2 v5.0 W4A8 + `int8row` PLE, 39,93 GiB | 0,042338 | 0,009198 | 6,853 % | 99,718 % | 93,800 % | 3,8746 (1,00010) |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-Q4_K_XL` + `engram-Q8_0`) | GGUF mixto, 43,28 GiB, solo texto, activaciones FP16/FP32 | 0,028380 | 0,006433 | 5,892 % | 99,832 % | 94,852 % | 3,8672 (0,99819) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden fidelidad de cuantizacion, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 40,55 GiB; anadiendo la cache KV y las activaciones INT8, se recomienda un minimo de 48 GB de VRAM para contexto moderado.
- Las tablas `int8row` (19,85 GiB, embeddings de tokens y PLE) se fijan en memoria del host via UVA, por lo que se necesita RAM del sistema adicional suficiente (al menos 20 GiB libres) ademas de la VRAM.
- GPU objetivo: AMD RDNA2 (`gfx1030`), servido con `opengfx1030/vllm-rdna`. No se documenta soporte para CUDA en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: si, en configuraciones AMD RDNA2 de gama alta (por ejemplo, RX 7900 XTX de 24 GB requeriria offload parcial de capas o de tablas PLE; se necesitan al menos 48 GB efectivos para carga completa).
- Opciones de despliegue: vLLM mediante el fork `opengfx1030/vllm-rdna`; llama.cpp solo se menciona como herramienta de evaluacion del profesor BF16, no como runtime de este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (HI2 v6.0 QAD)** | 27,66 B (MoE, 8 activos) | no disponible | 0,035941 | Apache 2.0 | safetensors, vLLM AMD |
| Qwen/Qwen4-35B-A3B (BF16) | 113,65 B en BF16 | no disponible | 0,000000 (referencia) | Apache 2.0 | safetensors, multimodal completo |
| BlivionIaG/Qwen4-35B-A3B-HI2-4bpw (v5.0 QAD) | 27,66 B (MoE) | no disponible | 0,038378 | Apache 2.0 | safetensors, 39,93 GiB |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-Q4_K_XL`) | 27,66 B (MoE) | no disponible | 0,028380 | Apache 2.0 | GGUF, 43,28 GiB, solo texto |

El GGUF de unsloth obtiene mejor KLD (0,0284 frente a 0,0359) pero pierde la torre de vision y usa activaciones FP16/FP32, lo que incrementa el coste de computo. La version v5.0 de HI2 es ligeramente peor en KLD pero algo mas pequena (39,93 frente a 40,55 GiB). El BF16 original es la referencia de calidad pero cuadruplica el peso.

## Limitaciones y advertencias

- La cuantizacion introduce un desacuerdo Top-1 del 6,153 % frente a BF16; en tareas sensibles a tokens exactos (codigo, matematicas, JSON estricto) conviene validar la salida.
- El peor dominio en fidelidad es `wikitext2` (KLD 0,0517, desacuerdo Top-1 del 9,53 %), lo que sugiere mayor deriva en texto generico y de cola larga.
- El checkpoint esta disenado y validado para vLLM sobre AMD RDNA2 (`gfx1030`) con el fork `opengfx1030/vllm-rdna`; no se documenta compatibilidad con CUDA, llama.cpp ni Ollama.
- Las tablas PLE requieren fijarse en memoria del host via UVA, lo que anade requisitos de RAM y puede afectar a la latencia en sistemas con poca memoria.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base Qwen4-35B-A3B y de la herramienta `hi2`.
- El checkpoint se publico el 2026-12-08 con 0 descargas y 0 likes; no hay evidencia de validacion independiente por terceros.
- El autor no publica resultados de benchmarks academicos, solo metricas de fidelidad de cuantizacion; no debe interpretarse el ratio PPL como mejora de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v6-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta de cuantizacion: https://github.com/BlivionIaG/hi2
- Fork de vLLM para RDNA2: https://github.com/opengfx1030/vllm-rdna
- Checkpoint previo v5.0: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-4bpw
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

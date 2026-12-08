# BlivionIaG/Qwen4-35B-A3B-HI2-4bpw

## Resumen
Qwen4-35B-A3B-HI2-4bpw es un checkpoint cuantizado a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario BlivionIaG. No se trata de un modelo entrenado desde cero, sino de una compresion agresiva del modelo base mediante la herramienta propia `hi2` v5.0, que combina cuantizacion W4A8 (pesos INT4/INT8 con activaciones INT8 simetricas por token) con un esquema de embeddings n-grama en tablas INT8 (`int8row`). El resultado ocupa 39,93 GiB frente a los 105,84 GiB del original, es decir, un 2,65x mas pequeno.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Qwen, con 256 expertos enrutados por capa, 8 activos por token, y una torre de vision. El checkpoint cuantizado conserva la torre de vision, el MTP y las proyecciones de estado, y esta pensado para servir en GPUs AMD RDNA2 (`gfx1030`) mediante el fork `opengfx1030/vllm-rdna`. Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de gran tamano en hardware de consumo AMD con una perdida de calidad medida muy baja (KLD de 0,0316 nats/token, ratio de perplejidad 1,0013).

La propuesta es, por tanto, una via practica para desplegar Qwen4-35B-A3B en entornos con VRAM limitada o con GPUs AMD no soportadas por vLLM upstream, manteniendo un 99,78 % de acuerdo Top-5 con el modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion, indexadores dispersos, atencion lineal, expertos compartidos y torre de vision |
| Parametros totales | 27.391.971.216 (safetensors del checkpoint cuantizado); el modelo base declara 113.646.722.552 B en BF16 |
| Parametros activos | 8 expertos de 256 por capa y por token (no se especifica el total de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: 97,16 % INT4 y 2,84 % INT8 en lineales; activaciones INT8 simetricas por token (`pertok_sym_int8`); tablas `int8row` INT8 para embeddings; 4,2594 bpw medidos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards) para vLLM; no se publican GGUF en este repo |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del Qwen4-35B-A3B original, no un modelo entrenado de nuevo. La arquitectura subyacente es un MoE multimodal con 40 capas y 256 expertos enrutados por capa (8 activos por token), acompanado de expertos compartidos, proyecciones de atencion lineal y conv/GDN, indexadores dispersos, torre de vision y una cabeza MTP (multi-token prediction). El proceso de cuantizacion afecta a 30.981 tensores lineales logicos agrupados en 80 stacks MoE, mas atencion, expertos compartidos y `lm_head`.

La tecnica `hi2` v5.0 aplica una transformada FWHT-128 por columna, codebooks gaussianos INT8 (`gauss_lm_i8`) y codebooks aprendidos por experto (`cb4_i8`) en las capas aceptadas por QAD. La calibracion usa 524.288 tokens balanceados de 6 dominios (con 360 fallbacks de baja cobertura de 30.720 proyecciones, un 98,83 % calibradas por Hessiano y 15 con cero tokens). Sobre esa base se aplica QAD por capas con `A8-STE`, latentes STE y codebooks `cb4_i8` (128 secuencias x 100 pasos), con 7 de 40 capas mejoradas y 33 de 40 mantenidas en el optimo PTQ. Los embeddings n-grama (PLE) se almacenan en 128 shards INT8 de 1.250.028 x 128, fijados en memoria host via UVA en el momento de servir.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision se conserva sin cuantizar.
- Razonamiento de varios pasos y uso de herramientas (tool calling / function calling), segun los dominios de evaluacion `tool_use` y `agentic_coding`.
- Generacion de codigo y tareas de coding agentico.
- Investigacion profunda (`deep_research`) y contextos de cola larga (`long_tail`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de decodificacion especulativa implicita via MTP y aceptacion de tokens estimada del 94,39 %.
- Inferencia optimizada para vLLM en AMD RDNA2 mediante `opengfx1030/vllm-rdna`.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y responder con baja latencia gracias a la cuantizacion W4A8 y a la decodificacion especulativa MTP, que reduce el coste por token generado.
- Asistente de codigo en produccion: los dominios `agentic_coding` y `tool_use` muestran una degradacion minima frente a BF16 (KLD 0,019 y 0,021 nats/token), por lo que es adecuado para pipelines de CI/CD que invocan herramientas y editan codigo.
- Agentes autonomos con tool calling: la alta aceptacion de tokens (95,84 % en `tool_use`) permite encadenar llamadas a funciones y APIs con un coste computacional reducido.
- Analisis de documentos con imagenes: al conservar la torre de vision, puede procesar capturas, diagramas o formularios y responder en texto, util para extraccion de datos y soporte interno.
- Despliegue en estaciones de trabajo AMD: pensado para GPUs RDNA2 (`gfx1030`) con vLLM-rdna, permite servir un MoE multimodal de 35B en hardware que no soporta las builds oficiales de vLLM.
- Investigacion profunda y sintesis: el dominio `deep_research` mantiene un ratio de perplejidad de 1,0023, adecuado para resumir y sintetizar grandes volumenes de texto.
- Prototipado y evaluacion de tecnicas de cuantizacion: el repo incluye `hi2v5_report.json` y `tensor_sha256_manifest.json`, utiles para reproducir y auditar el proceso.

## Benchmarks y rendimiento
Evaluacion end-to-end frente al checkpoint BF16 original, sobre 36 ventanas retenidas de 2048 tokens (73.728 tokens en 6 dominios):

| Split | KLD vs BF16 (nats/tok) | Top-1 desacuerdo | Top-5 acuerdo | Aceptacion esperada | PPL (BF16 → HI2) | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|
| wikitext2 | 0,06742 | 10,16 % | 99,50 % | 91,19 % | 6,524 → 6,549 | 1,0039 |
| chat_reasoning | 0,02810 | 7,65 % | 99,94 % | 92,94 % | 8,349 → 8,367 | 1,0022 |
| agentic_coding | 0,01931 | 2,75 % | 99,85 % | 97,42 % | 1,703 → 1,699 | 0,9981 |
| tool_use | 0,02066 | 4,61 % | 99,90 % | 95,84 % | 2,638 → 2,642 | 1,0014 |
| deep_research | 0,02563 | 7,03 % | 99,54 % | 95,20 % | 3,243 → 3,251 | 1,0023 |
| long_tail | 0,02856 | 7,28 % | 99,95 % | 93,75 % | 5,018 → 5,017 | 0,9998 |
| **Agregado** | **0,03161** | **6,58 %** | **99,78 %** | **94,39 %** | **3,981 → 3,986** | **1,0013** |

Comparativa de referencia sobre las mismas 36 ventanas:

| Checkpoint | Formato y tamano | KLD vs BF16 | JSD | Top-1 desacuerdo | Top-5 acuerdo | Aceptacion | Ratio PPL |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B | BF16 (105,84 GiB) | 0,00000 | 0,00000 | 0,00 % | 100,00 % | 100,00 % | 1,0000 |
| BlivionIaG/Qwen4-35B-A3B-HI2-4bpw (QAD) | HI2 v5.0 W4A8 + int8row (39,93 GiB) | 0,03161 | 0,00727 | 6,58 % | 99,78 % | 94,39 % | 1,0013 |
| HI2 v5.0 solo PTQ (baseline 262k) | HI2 v5.0 W4A8 + int8row (39,94 GiB) | 0,03550 | 0,00801 | 6,95 % | 99,74 % | 94,11 % | 1,0025 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL + engram-Q8_0) | GGUF mixto (43,29 GiB, solo texto) | 0,02255 | 0,00530 | 5,77 % | 99,83 % | 95,19 % | 0,9994 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 39,93 GiB en safetensors; a ello se suman las tablas `int8row` (19,85 GiB) que se fijan en memoria host via UVA, por lo que el consumo efectivo de VRAM depende de la configuracion de vLLM-rdna.
- GPU recomendadas: AMD RDNA2 (`gfx1030`), segun el autor; el modelo esta disenado para `opengfx1030/vllm-rdna`. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el objetivo declarado es hardware AMD RDNA2; no se confirma que quepa en GPUs de consumo concretas ni se detalla el minimo de VRAM.
- Opciones de despliegue: vLLM mediante el fork `opengfx1030/vllm-rdna`. No se publican pesos GGUF en este repo, por lo que llama.cpp u Ollama no son aplicables directamente a este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; la aceptacion esperada de tokens del 94,39 % sugiere un beneficio en decodificacion especulativa, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Calidad vs BF16 (KLD) |
|---|---|---|---:|---|---:|
| BlivionIaG/Qwen4-35B-A3B-HI2-4bpw | 27,39 B en checkpoint (base 113,6 B) | no disponible | safetensors, 39,93 GiB | apache-2.0 | 0,03161 |
| unsloth/Qwen4-35B-A3B-GGUF | mismo base | no disponible | GGUF, 43,29 GiB (solo texto) | apache-2.0 | 0,02255 |
| Qwen/Qwen4-35B-A3B (BF16) | 113,6 B | no disponible | safetensors, 105,84 GiB | apache-2.0 | 0,00000 |

El checkpoint de unsloth obtiene mejor KLD y mejor ratio de perplejidad, pero es solo texto y no incluye la torre de vision. La ventaja de la variante HI2 es la preservacion del multimodal y el soporte para AMD RDNA2.

## Limitaciones y advertencias
- La cuantizacion introduce un desacuerdo Top-1 del 6,58 % frente a BF16; en tareas sensibles a la precision (codigo critico, matematicas exactas) conviene validar las salidas.
- El peor dominio en KLD es `wikitext2` (0,06742 nats/token) y el peor en desacuerdo Top-1 tambien (10,16 %), lo que sugiere mayor deriva en texto generico que en dominios agenticos.
- Las tablas `int8row` (19,85 GiB) requieren memoria host fijada via UVA; en entornos con RAM limitada o sin soporte UVA el rendimiento puede degradarse.
- Dependencia de un fork no oficial de vLLM (`opengfx1030/vllm-rdna`); no hay garantia de mantenimiento ni de compatibilidad con versiones futuras.
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir el contexto del modelo base sin verificarlo.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el fork de vLLM pueden tener sus propias condiciones; conviene revisarlas.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- No se publican resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), solo metricas de fidelidad frente a BF16.
- El checkpoint tiene 110 descargas y 1 like; es un artefacto reciente y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de la herramienta hi2: https://github.com/BlivionIaG/hi2
- Fork de vLLM para RDNA2: https://github.com/opengfx1030/vllm-rdna
- GGUF comparable de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

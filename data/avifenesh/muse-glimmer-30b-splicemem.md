# Avifenesh/Muse-Glimmer-30B-SpliceMem

## Resumen
SpliceMem es un adaptador LoRA de rango 64 (alpha 128) publicado por el usuario Avifenesh sobre el modelo base meta-models/Muse-Glimmer-30B, un modelo multimodal de 30B de parametros con 52 capas de lenguaje. El adaptador se entrena para explotar una arquitectura de memoria KV "splicing" que codifica cada documento por separado y conserva unicamente las 13 capas globales NoPE (sin rotary embeddings), reduciendo el coste de KV cache de 53,2 a 13,3 KB/token (factor 4,0x) y permitiendo concatenar bloques en cualquier orden sin rotar claves.

La propuesta es relevante porque ataca el cuello de botella de memoria en contextos largos multi-documento: en lugar de mantener la cache completa de las 52 capas, el modelo aprende a responder leyendo solo las 13 caches globales. El adaptador pesa 838.462.672 bytes en adapter_model.safetensors y se distribuye bajo licencia Apache 2.0. Fue la entrada de su autor en la White Circle Halo Competition (categoria ft-meta) y se entrena con el framework Halo 1.3.0 mediante DistributedSelfDistillationTrainer y FSDP2.

El repositorio incluye dos checkpoints: el LoRA principal v12-Gold (checkpoint-250, en la raiz) y una segunda variante v15_gold_c300 entrenada con ejemplos de contexto largo para diagnosticar si la caida en AA-LCR provenia de olvido de pesos o de la codificacion separada de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con 52 capas de lenguaje; 39 capas con sliding-window RoPE (ventana de 2.048 tokens) y 13 capas globales NoPE (capas 3, 7, ..., 51) |
| Parametros totales | 30B en el modelo base (Muse-Glimmer-30B); adaptador LoRA de rango 64 con 838.462.672 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; se evalua con contextos de hasta 95K tokens (AA-LCR) y 32K-128K (LongBench-v2 Multi-Doc) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la evaluacion se hace en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-30B tiene 52 capas de lenguaje: 39 usan RoPE con ventana deslizante de 2.048 tokens y 13 capas globales (3, 7, ..., 51) emplean NoPE, es decir, sin embeddings rotatorios. Esta mezcla permite que las capas globales atiendan sin posicion relativa, de modo que sus caches KV pueden concatenarse en cualquier orden sin rotar claves. El adaptador SpliceMem se entrena para leer directamente esas 13 caches globales, de forma que el modelo pueda responder consultas multi-documento sin recomputar ni mantener las 39 caches locales.

El entrenamiento se realiza con un LoRA de rango 64 y alpha 128 que adapta las proyecciones q_proj, k_proj, v_proj, o_proj, self_attn.gate_proj, mlp.gate_proj, mlp.up_proj y mlp.down_proj en las 52 capas de lenguaje. Se usa el framework Halo 1.3.0 con DistributedSelfDistillationTrainer y FSDP2, sobre el dataset Avifenesh/splicemem-muse-glimmer-data. El checkpoint principal es v12-Gold (checkpoint-250); la variante v15_gold_c300 se entrena adicionalmente con ejemplos de contexto largo. No se especifica el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

La innovacion tecnica clave es la "splicing memory" (Two-Tier routing): en lugar de recalcular todo el contexto, se codifica cada documento una vez y se conservan solo las 13 caches NoPE; opcionalmente, un esquema Two-Tier re-prefija los k bloques mas relevantes en la capa L1 SWA mientras el resto permanece en 13L-NoPE.

## Capacidades
- Generacion de texto y razonamiento multi-paso sobre documentos largos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) heredado del modelo base Muse-Glimmer-30B.
- Razonamiento multi-documento con splicing de caches KV en cualquier orden.
- Capacidad de responder consultas multi-hop (multi-saltos) sobre bloques concatenados.
- Evaluado en tareas de QA de contexto largo: 2wikimqa, hotpotqa, multifieldqa_en y LongBench-v2 Multi-Doc.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el modelo aborda razonamiento multi-hop.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo "thinking" o vision/audio especial: no disponible; el pipeline declara image-text-to-text.

## Casos de uso
- Analisis de carteras de documentos financieros: el modelo puede procesar conjuntos de 90K-95K tokens (por ejemplo, 63 documentos de empresa en AA-LCR) manteniendo solo las 13 caches globales, con Two-Tier routing a k=20 para recuperar precision en tareas aritmeticas entre documentos.
- Busqueda multi-hop en bases documentales: en 2wikimqa y hotpotqa, el adaptador alcanza 73,36% y 66,04% respectivamente en 13L-NoPE, lo que lo hace adecuado para QA que requiere encadenar hechos de varios documentos.
- Atencion al cliente con historial largo: al reducir la KV cache de 53,2 a 13,3 KB/token (4,0x), permite mantener conversaciones multi-turno con contexto extenso en menos VRAM.
- Evaluacion de documentos legales o regulatorios: LongBench-v2 Multi-Doc 32K-128K alcanza 51,79% en 13L-NoPE con 143,6x de warm TTFT mas rapido, util para revision de contratos o expedientes largos.
- Asistente de investigacion sobre corpus academicos: los conjuntos de un solo tema mantienen precision (Academia 80,0%), adecuado para resumen y QA sobre papers.
- Clasificacion y extraccion sobre imagenes y texto: el pipeline image-text-to-text permite tareas VLM; en HO9 los items VLM suben de 68,0% a 70,0%.
- Despliegue en produccion con vLLM: evaluado en vLLM 0.32.0, con mejora de precision de 65,63% a 69,52% en HO9 (p=0,00082), apto para pipelines de inferencia de alto rendimiento.

## Benchmarks y rendimiento

| Benchmark | Base 13L Splice | v12-Gold 13L Splice | Base Full 52L | v12-Gold Full 52L |
|---|---|---|---|---|
| Held-out ho250 (250 items, 3 seeds) | 25,07 ± 1,01% | 80,93 ± 2,05% (21,41x warm TTFT) | 85,87% | 86,53% |
| LongBench 2wikimqa (200 items) | 3,92% | 73,36% (27,4x warm TTFT) | 71,75% | 82,93% |
| LongBench hotpotqa (200 items) | 19,79% | 66,04% (48,5x warm TTFT) | 55,20% | no disponible |
| LongBench multifieldqa_en (150 items) | 42,21% | 49,90% (25,3x warm TTFT) | 46,06% | no disponible |
| LongBench-v2 Multi-Doc 32K-128K (56 items) | no disponible | 51,79% (143,6x warm TTFT, 36,4x end-to-end) | 44,64% | no disponible |
| HO9 general + VLM (899 items, vLLM 0.32.0) | 65,63% | 69,52% (p=0,00082) | no disponible | no disponible |
| AA-LCR (100 conjuntos, ~90K-95K tokens) | 23,0% (13L-NoPE) | 54,0% (Two-Tier k=14) | 80,0% (Meta) | 76,0% (v15-Gold Full 52L) |

En ho250, invertir el orden de bloques da 81,20 ± 1,74% con 96,40% de acuerdo entre ordenes. En AA-LCR, Two-Tier k=20 con v15-Gold alcanza 55,0% (7,3x warm TTFT mas rapido); los conjuntos de un solo tema mantienen precision (Academia 80,0%, Marketing 83,3%, Government 72,7%-81,8%). En Company_Documents (63 items), k=20 da 46,03% frente a 77,78% en Full 52L con los mismos pesos v15-Gold.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 30B, por lo que en BF16 requiere del orden de 60 GB de pesos mas la KV cache. La splicing reduce la KV cache de 53,2 a 13,3 KB/token, un factor 4,0x.
- GPU recomendadas: no disponible en la informacion; el framework Halo se ejecuta en la imagen halo:blackwell-1.3.0, lo que sugiere GPU Blackwell (B200/GB200) para entrenamiento. Para inferencia en BF16 se necesitan GPU de 80 GB o superiores (A100/H100).
- Cabe en consumer GPU: no directamente en BF16; requeriria cuantizacion (no disponible en la informacion) o descarga por capas.
- Opciones de despliegue: vLLM 0.32.0 (evaluado), transformers con PEFT (PeftModel.from_pretrained + merge_and_unload), attn_implementation="sdpa"; llama.cpp/Ollama/TGI no disponibles en la informacion.
- Latencia y throughput: warm TTFT 21,41x mas rapido en ho250, 27,4x en 2wikimqa, 48,5x en hotpotqa, 25,3x en multifieldqa_en, 143,6x en LongBench-v2 Multi-Doc y 36,4x end-to-end; 7,3x en AA-LCR con Two-Tier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpliceMem v12-Gold (este) | 30B base + LoRA r64 | hasta 95K evaluado | 2wikimqa 73,36%; hotpotqa 66,04% | Apache 2.0 | Hugging Face (31 descargas) |
| Muse-Glimmer-30B base (Full 52L) | 30B | no disponible | 2wikimqa 71,75%; ho250 85,87% | no disponible | Hugging Face (meta-models) |
| SpliceMem v15-Gold (variante) | 30B base + LoRA r64 | hasta 95K | AA-LCR 55,0% (k=20); Full 52L 76,0% | Apache 2.0 | Incluido en el repo (v15_gold_c300/) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias
- Cadenas de 3-4 saltos entre bloques: cada bloque se codifica por separado y los enlaces entre bloques solo se forman al leer las 13 caches globales; en AdvKV-120 (pruebas de colision de 4 permutaciones) la precision cae a 45,0% y 55,0%.
- Aritmetica entre 10+ documentos a 95K: en AA-LCR, 13L-NoPE baja de 80,0% (Meta) a 23,0%; Two-Tier routing solo recupera hasta 54,0%-55,0%.
- Reconciliacion de cifras en Company_Documents: 46,03% con k=20 frente a 77,78% en Full 52L.
- El orden de llegada entre bloques se descarta; no hay atencion entre bloques durante el prefill.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; el modelo es un adaptador sobre un base de 30B y las tareas de QA multi-documento muestran degradacion en escenarios de muchos saltos.
- Limitaciones de contexto o idioma: idiomas no especificados; la ventana de las capas locales es de 2.048 tokens y la splicing depende de las 13 capas globales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base meta-models/Muse-Glimmer-30B tiene licencia no disponible en la informacion, lo que puede condicionar el uso comercial combinado.
- Caveat de produccion: el adaptador se evalua en BF16 con merge_and_unload; no hay datos de cuantizacion ni de despliegue en llama.cpp/Ollama. El repo tiene 31 descargas y 0 likes, lo que indica validacion limitada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-30B-SpliceMem
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset: https://huggingface.co/datasets/Avifenesh/splicemem-muse-glimmer-data
- Writeup: https://huggingface.co/spaces/Avifenesh/muse-splicemem
- Rama de submission: https://github.com/avifenesh/halo/tree/ft-meta-splicemem
- Manifest: https://github.com/avifenesh/halo/blob/ft-meta-splicemem/competition/submission.yaml
- Post en X: https://x.com/avi_fenesh/status/2132341923494895736

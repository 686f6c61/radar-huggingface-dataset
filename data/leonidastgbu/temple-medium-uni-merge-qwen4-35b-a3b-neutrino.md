# LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino

## Resumen

Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino es un checkpoint derivado del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicado por el usuario LeonidasTGBU en Hugging Face. Combina un merge aditivo de cinco "levers" (KL-LoRA, Engram v2, DFlash-2, WS-Loop y cuantización) sobre una arquitectura MoE etiquetada como `qwen4_moe`, con 15.752.653.495 parámetros en pesos y un tamaño de repositorio de 17,7 GB.

El modelo se distribuye en pesos safetensors de 8 bits con licencia Apache 2.0 y una cuantización propietaria denominada SuperTern-v3.5 (FWHT + VQ4D-256), que según la model card consigue una compresión de 6,43× respecto a BF16 con un coseno medio de 0,94704. Es relevante porque el autor documenta un proceso de verificación ("ship gate") con resultados de benchmarks sobre el modelo base en BF16 y NVFP4, y añade variantes de cuantización de bajo bit para despliegue en VRAM reducida.

No obstante, los resultados de la variante Neutrino que da nombre al repositorio muestran una degradación severa del rendimiento en el conjunto de benchmarks probado (macro media de 23,42 % frente a 88,11 % en NVFP4), por lo que debe tratarse como un artefacto experimental de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`, derivada de Qwen4 MoE) |
| Parametros totales | 15.752.653.495 (según metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura "35B-A3B" del modelo base sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible (se menciona una prueba de "16K Long-Horizon" en benchmarks) |
| Tipos de cuantizacion | BF16, NVFP4 (e2m1, blk16), SuperTern-v3.5 (FWHT + VQ4D-256), pesos empaquetados en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bequetas `qwen4_moe` en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un finetune/merge del checkpoint inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, que a su vez procede de una familia Qwen4 MoE. La model card describe el proceso como un "uni-merge" aditivo de cinco levers con alpha=0,40: (1) KL-LoRA con fusión de sopa en FP32 sobre 42 proyecciones; (2) un módulo Engram v2 de capa L2 que reduce la NLL de 0,32852 a 0,14845 (54,8 % de caída relativa) con 812 aciertos; (3) un drafter DFlash-2 con sidecar KV-QAT calibrado en 40 capas, con MSE que pasa de 5,31252 a 0,02355; (4) WS-Loop con k=3 (NLL de 0,22967 a 0,22698, KL de 0,00031); y (5) cuantización y compresión sobre 745 tensores.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se especifican innovaciones de atención más allá de las mencionadas (DFlash-2 podría ser un mecanismo de decodificación especulativa, pero la model card no lo desarrolla con precisión técnica suficiente). Sí se indica que se verificó un "ship gate" con `--require-nvfp4 --require-ternary --require-5bench` sin fallos.

## Capacidades

- Generación de texto en inglés (los benchmarks reportados, como IFEval, ARC-Challenge y GPQA-Diamond, están en inglés).
- Razonamiento y conocimiento general: ARC-Challenge 93,94 % en BF16 y GPQA-Diamond 61,62 % en BF16.
- Matemáticas: GSM8K 96,74 % y MATH-500 91,60 % en BF16.
- Generación de código: HumanEval+ 87,80 % y MBPP+ 76,46 % en BF16.
- Seguimiento de instrucciones: IFEval prompt-strict 79,11 % / inst-strict 84,89 % en BF16.
- Tool calling / function calling: BFCL 100 % (40/40) tanto en BF16 como en NVFP4 y en la variante Neutrino (2,50 % en el caso Neutrino, degradado).
- Coherencia con ventanas largas: "Coherency-64" 98,44 % en BF16 y 100 % en NVFP4; "16K Long-Horizon" 100 % en BF16 y NVFP4.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Multilingüismo: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código asistida en entornos de desarrollo: el modelo obtiene 87,80 % en HumanEval+ y 76,46 % en MBPP+ en BF16, lo que lo hace apto para autocompletado y revisión de código en pipelines locales si se despliega en la variante NVFP4 (84,15 % en HumanEval+).
- Agentes conversacionales con llamadas a herramientas: el 100 % en BFCL (40/40) en BF16 y NVFP4 permite construir agentes que invoquen APIs externas de forma fiable, siempre que se use la variante BF16/NVFP4 y no la Neutrino.
- Resolución de problemas matemáticos y razonamiento paso a paso: GSM8K 96,74 % y MATH-500 91,60 % en BF16 lo hacen adecuado para tutores o asistentes de análisis cuantitativo.
- Evaluación de modelos y experimentación en cuantización de bajo bit: el repositorio documenta un proceso de cuantización reproducible (SuperTern-v3.5, NVFP4) útil para investigadores que quieran medir degradación al comprimir un MoE de ~35B a ~17,7 GB.
- Generación de texto con contexto largo en tareas de documentación técnica: los tests de "16K Long-Horizon" (100 % en BF16 y NVFP4) indican que el modelo mantiene coherencia a 16K tokens, útil para resumen o QA sobre documentos extensos.
- Investigación en arquitecturas MoE con módulos auxiliares: los Engram v2 y WS-Loop k=3 están documentados con métricas concretas (NLL, KL), por lo que el checkpoint sirve como base para estudios sobre memorias externas y lazos de razonamiento en MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card (suite "Inkling v3", vLLM 0.36.0 sobre RTX PRO 6000 Blackwell):

| Benchmark (split) | BF16 | NVFP4 | Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|
| ARC-Challenge (1172) | 93,94 % (1101/1172) | 94,37 % (1106/1172) | 37,54 % (440/1172) |
| GPQA-Diamond (198) | 61,62 % (122/198) | 66,67 % (132/198) | — |
| GSM8K (1319) | 96,74 % (1276/1319) | 95,30 % (1257/1319) | 3,64 % (48/1319) |
| MATH-500 (500) | 91,60 % (458/500) | 90,40 % (452/500) | — |
| IFEval prompt-strict (541) | 79,11 % (428/541) | 76,16 % (412/541) | — |
| HumanEval+ (164) | 87,80 % (144/164) | 84,15 % (138/164) | — |
| MBPP+ (378) | 76,46 % (289/378) | 74,07 % (280/378) | — |
| BFCL Tool Calling (40) | 100,00 % (40/40) | 100,00 % (40/40) | 2,50 % (1/40) |
| Coherency-64 (64) | 98,44 % (63/64) | 100,00 % (64/64) | 50,00 % (32/64) |
| 16K Long-Horizon (20) | 100,00 % (20/20) | 100,00 % (20/20) | — |
| Macro media 10 benchmarks | 88,57 % | 88,11 % | 23,42 % (4-bench MC/smoke) |

Notas: la columna Neutrino (SuperTern-v3.5) solo cubre 4 benchmarks y está explícitamente etiquetada como "MC/smoke". El delta NVFP4 vs BF16 en la macro media es de -0,46 pp. No hay resultados comparativos con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,7 GB en disco (SuperTern-v3.5, 8 bits); la variante BF16 pesa 113,66 GB y la NVFP4 37,56 GB según la model card.
- GPU recomendadas: RTX PRO 6000 Blackwell (la model card reporta vLLM 0.36.0 sobre esta GPU); para BF16 se requiere hardware con ≥100 GB de memoria (A100 80GB ×2 o H100 80GB ×2); para NVFP4, ≥48 GB (A6000/L40S/A100 40GB); para SuperTern-v3.5, ≥24 GB en principio por tamaño, aunque la degradación de calidad desaconseja usarlo en producción.
- Cabe en GPU de consumo: la variante SuperTern-v3.5 (17,7 GB) cabría en RTX 4090 (24 GB) por memoria, pero su rendimiento verificado es muy bajo; NVFP4 (37,56 GB) no cabe en una sola RTX 4090.
- Opciones de despliegue: vLLM 0.36.0 (probado), llama.cpp/Ollama no documentados en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino (BF16) | 15,75B | no disponible | Macro 88,57 % en 10 benchmarks propios | Apache 2.0 | Hugging Face (0 descargas) |
| Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino (NVFP4) | 15,75B | no disponible | Macro 88,11 % | Apache 2.0 | Hugging Face |
| Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino (SuperTern-v3.5) | 15,75B | no disponible | Macro 23,42 % (4 benchmarks) | Apache 2.0 | Hugging Face |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como `base_model`) |

No se han aportado datos de otros modelos comparables (Qwen4 MoE oficial, DeepSeek, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La variante Neutrino (SuperTern-v3.5) muestra una degradación masiva en los benchmarks publicados (GSM8K 3,64 % frente a 96,74 % en BF16; ARC-Challenge 37,54 % frente a 93,94 %), por lo que no es adecuada para uso productivo pese a su reducido tamaño.
- El repositorio tiene 0 descargas y 0 likes, y se creó el 2026-12-29 (actualizado el mismo día): no hay evidencia comunitaria independiente de su calidad.
- El autor es un usuario individual (LeonidasTGBU) y las afirmaciones sobre el "ship gate verificado" y las ganancias de los levers no han sido auditadas externamente.
- Los benchmarks se ejecutaron sobre vLLM 0.36.0 en RTX PRO 6000 Blackwell; pueden variar en otro hardware o backend de inferencia.
- La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, lo que impide evaluar sesgos o alineamiento.
- Los idiomas soportados no están documentados; todos los benchmarks reportados son en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en producción sin evaluación propia.
- La etiqueta "35B-A3B" del modelo base sugiere un MoE con ~3B parámetros activos, pero el repositorio reporta 15,75B parámetros en pesos: hay una discrepancia no aclarada entre la nomenclatura y los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Neutrino
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

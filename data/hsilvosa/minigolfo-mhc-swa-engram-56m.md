# hsilvosa/minigolfo-mhc-swa-engram-56m

## Resumen
minigolfo-mhc-swa-engram-56m es una familia de checkpoints de entrenamiento (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) publicada por el usuario hsilvosa dentro del proyecto Parámetro Golfo, una iniciativa orientada a modelos de lenguaje en lenguas peninsulares con un presupuesto computacional acotado (hasta 3 × 10¹⁷ FLOPs y 500.000 filas distintas). El modelo es un causal LM de arquitectura híbrida: un backbone transformer de 20 capas con mezcla de atención local SWA-128 y capas globales, atención desacoplada GQA, residuales DeepSeek mHC-4 sobre el politopo de Birkhoff, y una capa MoE de 128 expertos con top-6.

La cifra que da nombre al repositorio (56m) corresponde a sus 56.222.206 parámetros activos, mientras que el total asciende a 863.840.775, una ratio típica de un MoE muy disperso. Está entrenado sobre 765 millones de tokens del corpus `rubenfb23/parametro-golfo-train` con reparto lingüístico 40/20/20/20 entre castellano, catalán, gallego y euskera, y su ventana de contexto está fijada en 1.000 tokens.

Su relevancia radica en dos aspectos: por un lado, es un experimento reproducible (código de entrenamiento publicado en GitHub) con especificaciones muy detalladas de arquitectura, optimizador y FLOPs; por otro, ofrece un punto de referencia abierto (licencia MIT) para modelos multilingües de tamaño pequeño en lenguas románicas y vascuence, un nicho con pocos modelos públicos que cubran las cuatro lenguas a la vez.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal: 20 capas (14 SWA-128 en bloques `[128, 256]` + 6 globales en `[2, 5, 9, 13, 16, 19]`), GQA 6/2 (`dh=64`, `Q=384`/`KV=128`), RoPE + QK-Norm, residuales DeepSeek mHC-4 (4 streams sobre politopo de Birkhoff, Sinkhorn-Knopp ×5), MoE-128 × 160 top-6 + experto compartido con compuerta, DeepSeek Engram en capas `[3, 8, 13, 18]` + post-backbone |
| Parámetros totales | 863.840.775 |
| Parámetros activos | 56.222.206 |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantización | No disponible (el repo solo contiene pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El backbone es un transformer de 20 capas con `d=512`, combinación de atención de ventana deslizante SWA-128 por bloques y capas globales. Incluye varias innovaciones: atención desacoplada con `Q=384 / KV=128` (GQA 6/2), `QK-Norm`, máscara causal intra-documento (`<eos>=1`), `XSA`, `head-gate H²`, `ValueRes v0`, `Canon-A/C (k=8)` y `ReadoutSkip`. Los residuales mHC-4 de inspiración DeepSeek mantienen 4 streams proyectados al politopo de Birkhoff mediante 5 iteraciones de Sinkhorn-Knopp en atención y MoE (40 sub-capas).

La capa MoE emplea `128 × 160 top-6` con experto compartido y compuerta (`512`, `Spline-KAN7`, `F.grouped_mm` en BF16), con balanceo ponderado por idioma `40/20/20/20 × byte^0,65`. Además, integra una memoria léxica/morfológica: `MorphEmbed (48d)`, `lex_v6` (`10×262k×96` en ByteLevel UTF-8), `ROSA-0 (16g)` y `ROSA-2 (8g, L=10)`, y una cabeza bilineal directa `Engram-to-Logits` (`6×131k×16 → 64d → 16.384`), además de un puntero `4×32` con inducción neural `j+1` y 5 sufijos Kneser-Ney `top-24` más 14 estadísticas exactas.

El entrenamiento consume 765 millones de tokens (500.000 filas distintas + 265.000 repetidas, 1,53 épocas exactas) con `NorMuon V4` (`NS5` 2D / `NS3` expertos, `Cautious WD=0,025`) más `Safe Dense-Only AdEMAMix` (`alpha=3,0`, `beta3=0,995`) y `AdamW` en tablas dispersas. Incluye dropout tensorial acoplado a la época y `DualWeightEMA` post-hoc (`alpha=0,0012` en `ck_100`). El coste computacional medido es de `2,8991 × 10¹⁷` FLOPs.

## Capacidades
- Generación de texto causal con máscara intra-documento (adecuada para completar o continuar párrafos, no para chat instructivo, que no está documentado).
- Modelado de lenguaje en cuatro lenguas: castellano, catalán, gallego y euskera, con reparto de mezcla 40/20/20/20.
- Memoria léxica y morfológica explícita (`MorphEmbed`, `lex_v6`, `Engram-to-Logits`, puntero neural) pensada para modelar morfología y vocabulario de lenguas con flexión rica.
- Modelado estadístico de n-gramas mediante sufijos Kneser-Ney `top-24` y 14 estadísticas exactas, un mecanismo poco común en modelos causales estándar.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo pensamiento.

## Casos de uso
- Investigación y reproducibilidad experimental: el proyecto publica el commit exacto del código de entrenamiento (`57fb1d845dedb1238617fff8bd376bc3841e0f28`), por lo que sirve como caso de estudio para experimentos MoE de bajo presupuesto FLOPs en lenguas peninsulares.
- Modelado de lenguaje para lenguas minorizadas: cubre catalán, gallego y euskera junto al castellano, útil en proyectos que necesitan un LM base para continuar preentrenamiento o comparar perplejidad/BPB en las cuatro lenguas.
- Extracción de perplejidad y benchmark de corpus: con `lm_eval==0.4.13` y `transformers==4.57.6`, el modelo publica BPB por idioma en `spanislm_bpb_heldout` v1.2, por lo que puede servir como referencia de evaluación para nuevos corpus.
- Completado y sugerencia de texto fuera de línea (autocompletado de campo): pese a la ventana de 1.000 tokens, su cabeza con estadísticas n-grama y memoria léxica puede resultar útil en aplicaciones de predicción local de palabras o corrección.
- Investigación de arquitecturas híbridas y residuales: útil para estudiar el impacto de SWA, GQA y los residuales mHC-4 en modelos pequeños.
- Docencia y formación: la licencia MIT y las especificaciones detalladas facilitan su uso en talleres sobre preentrenamiento de modelos MoE y optimizador NorMuon/AdEMAMix.
- Evaluación de herramientas de cuantización: aun con 863 M de parámetros totales y 56 M activos, el modelo permite probar cuantizaciones que no están soportadas oficialmente, dado que no aporta formatos GGUF listos para usar.

## Benchmarks y rendimiento

Resultados de `spanislm_bpb_heldout` v1.2 (BPB por idioma, pesos 0,40/0,20/0,20/0,20) con `lm_eval==0.4.13`, `transformers==4.57.6`, `prefix_token_id=1`, `max_position_embeddings=1000`:

| Corte | Tokens (rep) | ES (0,40) | CA (0,20) | GL (0,20) | EU (0,20) | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 76,5 M (0) | 1,0964 | 1,2178 | 1,2735 | 1,3884 | 1,2145 |
| ck_025 | 191,2 M (0) | 0,9812 | 1,0806 | 1,1377 | 1,2391 | 1,0840 |
| ck_050 | 382,5 M (0) | 0,9088 | 0,9933 | 1,0484 | 1,1376 | 0,9994 |
| ck_075 | 573,8 M (73,8k) | 0,8807 | 0,9578 | 1,0128 | 1,0948 | 0,9653 |
| ck_100 | 765,0 M (265k) | 0,8665 | 0,9388 | 0,9955 | 1,0745 | 0,9483 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 863 M de parámetros totales y 56 M activos, se puede ejecutar en tarjetas consumer; estimaciones en FP16/BF16 rondarían los 1,8-2,4 GB de pesos; en cuantización de 8 bits o 4 bits (si se convierte a GGUF) podría ocupar menos de 1 GB, aunque no hay cuantizaciones oficiales.
- GPU recomendadas: cualquier RTX 30/40 con al menos 4 GB de VRAM debería bastar para inferencia a 1.000 tokens de contexto; en entornos de servidor, A100/H100 o L4 no serían necesarios, pero permitirían paralelizar el MoE.
- Cabe en GPU consumer: sí, en RTX 3060/4060 o superiores.
- Opciones de despliegue: la model card solo documenta `transformers` con `trust_remote_code=True`; no se proporcionan ficheros GGUF ni configuración para llama.cpp, Ollama, vLLM o TGI, por lo que esas alternativas requerirían conversión y portabilidad del código personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No hay comparativas formales publicadas en la información disponible. Como referencia estructural, el diseño MoE-128 top-6 con 56 M activos y 863 M totales se asemeja en filosofía a modelos como OLMoE (1B/7B activos/totales) o Mixtral, pero de menor tamaño y con foco en lenguas peninsulares. No hay datos suficientes para elaborar una tabla comparativa cuantitativa.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| minigolfo-mhc-swa-engram-56m | 863.840.775 | 56.222.206 | 1.000 | MIT | Este modelo |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | No hay datos publicados de modelos similares en la información disponible |

## Limitaciones y advertencias
- Es un modelo de preentrenamiento (causal LM), no un modelo instructivo: no incorpora ajuste por RLHF/DPO documentado y su uso en chat directo puede producir salidas incoherentes.
- Ventana de contexto muy corta (1.000 tokens), lo que impide usos con documentos largos, conversaciones multi-turno extensas o agentes con historial amplio.
- Datos de entrenamiento limitados (765 M de tokens, 1,53 épocas), por lo que el rendimiento en tareas de código, matemáticas o razonamiento no está demostrado.
- Riesgo de alucinación inherente a modelos de este tamaño; su cabeza con estadísticas n-grama y memoria léxica puede sesgar las salidas hacia completados plausibles pero no veraces.
- Desbalance entre lenguas: el reparto de 40/20/20/20 privilegia castellano frente a euskera, gallego y catalán, y los BPB muestran peor rendimiento en euskera (1,0745 frente a 0,8665 en castellano).
- Licencia MIT: permite uso comercial, pero el código personalizado (`trust_remote_code=True`) no está cubierto por la garantía de la licencia y debe auditarse antes de llevarlo a producción.
- Requiere `trust_remote_code=True`: obliga a ejecutar código del autor, lo que supone un riesgo de seguridad en entornos no controlados.
- No hay versiones cuantizadas ni soporte documentado para runtimes de producción (vLLM, llama.cpp), lo que puede dificultar el despliegue en servidores.

## Enlaces
- Hugging Face: https://huggingface.co/hsilvosa/minigolfo-mhc-swa-engram-56m
- Código de entrenamiento: https://github.com/hsilvosa/parametro-golfo/commit/57fb1d845dedb1238617fff8bd376bc3841e0f28
- Dataset: `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`)

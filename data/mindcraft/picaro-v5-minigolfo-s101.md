# Mindcraft/picaro-v5-minigolfo-s101

## Resumen

Picaro V5 (`picaro-v5-s101`) es un modelo de lenguaje causal multilingüe desarrollado por Mindcraft dentro del marco comunitario Parámetro Golfo (Parámetro Minigolfo). Cubre cuatro lenguas: español, catalán, gallego y euskera, y se presenta como una entrega de presupuesto estricto (`≤ 3,0 × 10¹⁷` FLOPs y `≤ 500.000` filas del dataset común `rubenfb23/parametro-golfo-train`).

El modelo emplea una arquitectura MoE con 128 expertos y un presupuesto de cómputo muy reducido, orientada a la modelización de lenguaje en lenguas peninsulares con recursos limitados. Su relevancia radica en la documentación exhaustiva de ablaciones controladas (IsoFLOP) y resultados negativos, así como en la combinación de innovaciones sobre el flujo residual (Clean-CLB S=2 con transformada de Cayley), el optimizador NorMuon NS-5 y una memoria de n-gramas extendida con posterior bayesiano y autómata UTF-8.

El repositorio ocupa 38,4 GB y se publica bajo licencia Apache 2.0. No consta información sobre el tamaño total de parámetros ni sobre la longitud de contexto en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal con 128 expertos, FFN compartida y flujo residual ortogonal de 2 streams (Clean-CLB S=2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (+0,22 % de parámetros activos atribuidos a Clean-CLB S=2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño MoE de grano fino con expertos compartidos, inspirado en DeepSeekMoE y con estrategia de equilibrio sin pérdida auxiliar. Sobre esa base incorpora `Clean-CLB S=2`, una mezcla residual de dos streams mediante matrices ortogonales exactas parametrizadas por transformada de Cayley racional, con puertos de escritura separados para la rama MoE enrutada y la FFN compartida. Se preservan `x0-mix`, los saltos U-Net por canal, dos Value Embeddings simétricas y `ReadoutSkip/backout`. En ablación IsoFLOP controlada (38,4 M tokens), esta aportación reporta −6,62 mBPB en las cuatro lenguas.

El entrenamiento emplea lote `B=48` durante 15.800 pasos, optimizador `NorMuon NS-5` en los 128 expertos 3D, EMA con calentamiento rápido y 10 tablas hash dispersas. Sobre el total de tokens, la red puramente neuronal alcanza 0,9448 BPB sin memoria externa ni interpolación. La evaluación se realiza con `lm_eval==0.4.13` en FP32 y `prefix_token_id=1` sobre `bpb_heldout v1.2`.

La model card documenta además varias líneas que no funcionaron, como el lote `B=32` con `NS-4` a escala completa (0,9484 BPB, +3,6 mBPB respecto a `B=48 + NS-5`), el paquete `B1_A1` (OEC + Attention Sinks + SSMax + PLE→V + SGFB + BoV + Memory Mosaic, +3,32 mBPB) y `Polar Express FP16 + NorMuon solo en MLP + ortogonalización Q completa` (+0,36 mBPB).

## Capacidades

- Generación de texto y modelado de lenguaje causal en español, catalán, gallego y euskera.
- Modelo base: no se documenta ajuste por instrucciones ni RLHF/DPO.
- No consta soporte explícito de tool calling, function calling ni modo de razonamiento.
- No consta soporte de visión, audio ni modalidades adicionales.
- Capacidad de modelización estadística incorporada: memoria de n-gramas crudos (órdenes 3–8) y canónicos (3–6), unanimidad M/B, posterior bayesiano intra-documento sobre seis escalas y autómata UTF-8 de 12 estados (RFC 3629) como máscara determinista.
- Interpolación de pesos entre cortes (`0,8·W(ck_100) + 0,2·W(ck_075)`).

## Casos de uso

- Investigación en modelización de lenguas peninsulares: el modelo sirve como referencia de bajo presupuesto de cómputo (≤ 3,0 × 10¹⁷ FLOPs) para estudiar el comportamiento de arquitecturas MoE en español, catalán, gallego y euskera con datos limitados.
- Evaluación reproducible con `lm_eval`: los cortes publicados (`ck_010` a `ck_100`) permiten reproducir la curva de aprendizaje con `bpb_heldout v1.2` y comparar técnicas de entrenamiento (NorMuon, Clean-CLB, memoria de n-gramas) frente a baselines del marco Parámetro Golfo.
- Estudio de decodificación restringida UTF-8: el autómata determinista de 12 estados (RFC 3629) ejemplifica cómo integrar máscaras de validez sintáctica sin reentrenamiento.
- Análisis de técnicas de flujo residual ortogonal: la parametrización Cayley y los puertos separados de escritura son reutilizables como referencia en investigaciones sobre Hyper-Connections y estabilidad del entrenamiento.
- Generación de texto asistida en contextos de recursos muy limitados: la baja huella de cómputo del presupuesto Minigolfo permite experimentar con ajustes finos sobre datasets pequeños de las cuatro lenguas.
- Benchmarking de optimizadores de segunda generación: los resultados documentados para `NorMuon NS-5` frente a `NS-4` y `Polar Express FP16` son un punto de partida reproducible para comparar estrategias de entrenamiento en MoE.

## Benchmarks y rendimiento

Resultados oficiales de `bpb_heldout v1.2` en FP32:

| Corte | ES | CA | GL | EU | Ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0264 | 1,1466 | 1,1982 | 1,3113 | 1,1418 |
| `ck_025` | 0,9450 | 1,0443 | 1,0990 | 1,1949 | 1,0457 |
| `ck_050` | 0,8987 | 0,9852 | 1,0412 | 1,1270 | 0,9901 |
| `ck_075` | 0,8748 | 0,9530 | 1,0098 | 1,0886 | 0,9602 |
| `ck_100` | 0,8593 | 0,9314 | 0,9891 | 1,0637 | 0,9406 |

- Red neuronal pura (`ck_100`, sin memoria externa ni interpolación): 0,9448 BPB.
- Con memoria extendida, posterior bayesiano y DFA UTF-8, sin interpolación: 0,9418 BPB.
- Con interpolación `0,8·W(ck_100) + 0,2·W(ck_075)`, memoria extendida, posterior bayesiano y DFA UTF-8: 0,9406 BPB.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 38,4 GB en safetensors, lo que orienta el orden de magnitud del almacenamiento de pesos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en safetensors; no consta conversión a GGUF ni existencia de integraciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La documentación solo referencia entregas anteriores del mismo marco Parámetro Golfo (`alberti-v4`, `moe128g-ns5`, `moe128-memoria`, `ns5-memoria-interp`) como líneas base de ablación, pero no se ofrecen sus fichas completas ni tablas comparativas externas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni RLHF documentado; no debe esperarse formato de chat ni seguimiento de instrucciones complejas.
- Los resultados publicados son únicamente de perplejidad/BPB por idioma; no hay evaluaciones de razonamiento, código o conocimientos factuales.
- No consta longitud de contexto, lo que impide validar casos de uso con ventanas largas.
- El euskera presenta la peor métrica del conjunto (1,0637 BPB incluso en `ck_100` y 1,0691 en la red neuronal pura), lo que indica peor calidad relativa en esa lengua.
- El modelo combina memoria estadística externa de n-gramas, posterior bayesiano y autómata UTF-8; los resultados finales (0,9406 BPB) dependen de esa capa adicional, no solo de los pesos neuronales (0,9448 BPB).
- Riesgo de alucinación no evaluado en la documentación; al ser un modelo base, la generación larga sin verificación es advertencia habitual.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-v5-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Hyper-Connections (Zhu et al., ICLR 2025): https://arxiv.org/abs/2409.19606
- Cheap Orthogonal Constraints (Lezcano-Casado & Martínez-Rubio, ICML 2019): https://arxiv.org/abs/1901.08428
- DeepSeekMoE (Dai et al., ACL 2024): https://arxiv.org/abs/2401.06066
- Auxiliary-Loss-Free Load Balancing (Wang et al., 2024): https://arxiv.org/abs/2408.15664
- Muon optimizer: https://kellerjordan.github.io/posts/muon/

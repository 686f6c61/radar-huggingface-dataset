# Mindcraft/picaro-v6-minigolfo-s101

## Resumen

Picaro V6 (`picaro-v6-s101`) es un modelo de lenguaje causal multilingüe desarrollado por Mindcraft, entrenado desde cero para cuatro lenguas peninsulares: español, catalán, gallego y euskera. Se enmarca en el presupuesto estricto «Parámetro Minigolfo», que fija un límite de 3,0 × 10¹⁷ FLOPs de entrenamiento y 500.000 filas distintas del dataset común `rubenfb23/parametro-golfo-train`. El modelo se distribuye con licencia Apache-2.0 en formato safetensors, con un repositorio de 35,7 GB.

Técnicamente combina una arquitectura MoE con mezcla residual ortogonal de dos streams mediante transformada de Cayley racional, puertos separados para expertos enrutados y FFN compartida, optimizador NorMuon NS-5 y AdEMAMix en capas densas. Su resultado principal es 0,9393 BPB en el conjunto `bpb_heldout v1.2` en el corte final (`ck_100`) aplicando interpolación 80/20 en pesos y memoria causal de frases con filtro HMM. Es relevante ahora porque demuestra que un entrenamiento de presupuesto muy reducido puede alcanzar métricas de compresión cercanas a las de modelos multilingües de mayor escala en lenguas de recursos limitados como gallego y euskera.

No obstante, la model card no publica parámetros totales, longitud de contexto, pipeline ni datos de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que varias especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts y mezcla residual ortogonal de 2 streams (Clean-CLB S=2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin versiones GGUF) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `Clean-CLB S=2` que mezcla dos streams residuales mediante una transformada de Cayley racional, con puertos separados para el componente `routed MoE` y la FFN compartida, lo que añade un 0,22 % de parámetros según la model card. El entrenamiento usa lote subcrítico B=48 durante 15.800 pasos, optimizador NorMuon NS-5 en tensores 2D y expertos 3D, y AdEMAMix en las capas densas (`Safe Dense-Only AdEMAMix`). Se incorpora memoria de n-gramas `r3..r7` entrenada de forma conjunta desde el paso 0, con máscara estricta de fronteras `<eos>` y rasgo de unanimidad M/B por contexto.

Sobre el checkpoint final se aplica interpolación 80/20 en pesos entre `ck_100` y `ck_075` (incluyendo la compuerta `ng_gate`, a 0 FLOPs adicionales), una memoria causal de frases de aparición única con longitudes `LENS = 4, 5, 7, 11, 19` y filtro HMM causal (`stay=0,94`), posterior bayesiano, supresión de pares BPE incompatibles, prior léxico y un autómata determinista UTF-8 de 12 estados (RFC 3629). El presupuesto computacional final declarado es de 2,9722 × 10¹⁷ FLOPs, con 0 filas adicionales de calibración.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera con el mismo modelo (single-model).
- Modelado de lenguaje y medición de perplejidad/BPB por lengua mediante `lm_eval==0.4.13` (configuración oficial con `prefix_token_id=1`).
- Compresión y predicción de tokens con memoria n-gramática y memoria de frases integrada en inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento, visión, audio u otras modalidades: no disponible.
- Garantía de corrección UTF-8 en la decodificación gracias al autómata determinista RFC 3629.

## Casos de uso

- Evaluación comparativa de compresión multilingüe: usar el modelo con `bpb_heldout v1.2` para medir bits por byte en es, ca, gl y eu y comparar directamente con los cinco cortes publicados (`ck_010` a `ck_100`) sin necesidad de reentrenar.
- Investigación de presupuestos computacionales estrictos: reproducir el entrenamiento bajo el límite de 3,0 × 10¹⁷ FLOPs y 500.000 filas para validar técnicas como NorMuon NS-5, AdEMAMix y mezcla residual de Cayley.
- Puntuación y filtrado de corpus para lenguas ibéricas de recursos limitados: aprovechar el bajo BPB en gallego (0,9874) y euskera (1,0609) para priorizar textos de calidad en pipelines de curación de datos.
- Fine-tuning ligero para tareas de generación en euskera o gallego: al partir de pesos safetensors Apache-2.0 y un modelo específico para estas lenguas, sirve como base para clasificación de documentos, resumen o normalización ortográfica.
- Decodificación con restricciones UTF-8 en producción: el autómata determinista RFC 3629 y la supresión de pares BPE incompatibles reducen la emisión de secuencias inválidas, útil en generadores de texto con post-proceso mínimo.
- Análisis de arquitecturas MoE con memoria externa: la combinación de `routed MoE`, FFN compartida y memoria de n-gramas/frases permite estudiar el efecto de la memoria estadística integrada sobre la perplejidad.
- Base para experimentos de interpolación de pesos: el esquema 80/20 entre checkpoints (tronco y `ng_gate`) es reproducible y sirve para estudiar técnicas de model soup sin coste computacional.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor en `bpb_heldout v1.2`, FP32, con `lm_eval==0.4.13` y `prefix_token_id=1`. Los valores son bits por byte (menor es mejor); no se comparan con modelos externos.

| Corte | ES | CA | GL | EU | Ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0256 | 1,1448 | 1,1974 | 1,3064 | 1,1399 |
| `ck_025` | 0,9439 | 1,0433 | 1,0975 | 1,1902 | 1,0437 |
| `ck_050` | 0,8970 | 0,9839 | 1,0389 | 1,1226 | 0,9879 |
| `ck_075` | 0,8746 | 0,9542 | 1,0091 | 1,0868 | 0,9598 |
| `ck_100` | 0,8583 | 0,9315 | 0,9874 | 1,0609 | 0,9393 |

Métricas de verificación declaradas para el checkpoint final con interpolación 80/20 y memoria de frases: `future_diff = 0,0`, `batch_diff = 0,0` y `logsumexp_err ≤ 3,58 × 10⁻⁷` en los cinco cortes. El entrenamiento sin interpolación ni memoria de frases alcanza 0,9411 BPB en `ck_100`. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la información no indica número de parámetros totales ni activos, por lo que no se puede estimar con precisión).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con los datos publicados; el repositorio pesa 35,7 GB en safetensors, lo que sugiere requisitos significativos en FP32/BF16.
- Opciones de despliegue: no se menciona soporte confirmado para vLLM, llama.cpp, Ollama o TGI; el modelo se publica solo en safetensors y evaluado con `lm_eval==0.4.13`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos modelos mencionados en la model card son los propios checkpoints de la serie Picaro (v5, `moe128-memoria-conjunta`), sin datos cuantitativos de terceros para establecer una tabla de comparación.

| Modelo | Parametros | Contexto | Rendimiento (BPB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picaro-v6-s101 | no disponible | no disponible | 0,9393 ponderado (bpb_heldout v1.2) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El presupuesto de entrenamiento es extremadamente limitado (≤ 3,0 × 10¹⁷ FLOPs, ≤ 500.000 filas), por lo que el conocimiento factual y las capacidades de razonamiento complejo son previsiblemente reducidas.
- Solo cubre cuatro idiomas (es, ca, gl, eu); no hay evidencia de transferencia a otras lenguas ni de inglés.
- El euskera presenta el peor BPB (1,0609 en `ck_100`), lo que refleja un ajuste inferior al del español (0,8583).
- La model card no documenta evaluación de seguridad, sesgos, toxicidad ni calidad instructiva; el modelo se presenta como causal-LM base, no como modelo alineado.
- Riesgo de alucinación no cuantificado, pero alto para un modelo entrenado con menos de 500.000 filas y sin datos de alineamiento (RLHF/DPO no mencionados).
- Las métricas publicadas son exclusivamente de modelado de lenguaje (BPB); no hay evaluaciones de tareas downstream que permitan juzgar capacidades generativas reales.
- No se publican longitud de contexto ni tipo de tokenizador (aunque se mencionan pares BPE), lo que dificulta predecir el comportamiento en prompts largos.
- El uso comercial está permitido por la licencia Apache-2.0, pero se recomienda verificar el fichero `NOTICE` por las atribuciones de terceros incluidas.
- El repo tiene pocas descargas y ningún «like» en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindcraft/picaro-v6-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- Hyper-Connections: https://arxiv.org/abs/2409.19606
- Cheap Orthogonal Constraints (Cayley): https://arxiv.org/abs/1901.08428
- DeepSeekMoE: https://arxiv.org/abs/2401.06066
- Auxiliary-Loss-Free Load Balancing: https://arxiv.org/abs/2408.15664
- Muon optimizador: https://kellerjordan.github.io/posts/muon/
- NorMuon: https://arxiv.org/abs/2510.05491
- AdEMAMix: https://arxiv.org/abs/2409.03137
- MiniCPM: https://arxiv.org/abs/2404.06395
- Scaling Laws Beyond Fixed Training Durations: https://arxiv.org/abs/2405.18392
- GQA: https://arxiv.org/abs/2305.13245
- RoFormer (RoPE): https://arxiv.org/abs/2104.09864
- Scaling Vision Transformers: https://arxiv.org/abs/2302.05442
- KAN: https://arxiv.org/abs/2404.19756
- Breaking the Softmax Bottleneck: https://arxiv.org/abs/1711.03953
- Pointer Sentinel Mixture Models: https://arxiv.org/abs/1609.07843
- Byte Latent Transformer: https://arxiv.org/abs/2412.09871
- DeepSeek Engram (Conditional Memory via Scalable Lookup): https://github.com/deepseek-ai/Engram
- RFC 3629 (UTF-8): https://datatracker.ietf.org/doc/html/rfc3629

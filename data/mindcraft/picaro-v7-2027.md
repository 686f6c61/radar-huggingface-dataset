# Mindcraft/picaro-v7-2027

## Resumen

Picaro V7 (`picaro-v7-2027`) es un modelo de lenguaje causal multilingüe desarrollado por Mindcraft, orientado a español, catalán, gallego y euskera. Se presenta bajo la restricción experimental denominada "Parámetro Minigolfo", que fija un presupuesto máximo de entrenamiento de 3,0 × 10¹⁷ FLOPs y 500.000 filas distintas del conjunto `rubenfb23/parametro-golfo-train`. El modelo parte del tronco congelado de `picaro-v6-s101` (0,9393 BPB) y añade tres mejoras de post-entrenamiento sin reentrenar el backbone: `HDCM-Fusion`, `OGRD-Phrase` y `EG-CLR`.

La arquitectura es un transformer causal de tipo Mixture-of-Experts (MoE) con tags `moe`, `parametro-golfo` y `minigolfo`. El tamaño del repositorio es de 40,3 GB en formato safetensors. Su relevancia radica en que combina memoria exacta de n-gramas, desambiguación guiada por oráculo y un refinador competitivo Top-48 para reducir la perplejidad en cuatro lenguas peninsulares con un presupuesto de cómputo muy acotado.

Los resultados oficiales en `bpb_heldout v1.2` (FP32, `lm_eval==0.4.13`) sitúan el corte `ck_100` en 0,9370 BPB ponderado (ES 0,8565 · CA 0,9299 · GL 0,9844 · EU 1,0578), una mejora de 2,25 mBPB respecto a `picaro-v6-s101`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Mixture-of-Experts (MoE); capa softmax con `d=512` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un causal LM de tipo MoE construido sobre el tronco congelado de `picaro-v6-s101` (configuración `Clean-CLB S=2 + B=48/NS-5`, con co-entrenamiento conjunto y memoria exacta `r3..r7`, interpolación 80/20, memoria de frases y DFA UTF-8). Sobre ese backbone se aplican tres módulos de post-entrenamiento que suman 155.147 parámetros entrenables (+1,3635 PF), lo que lleva el total a 2,9858 × 10¹⁷ FLOPs, dentro del límite de 3,0 × 10¹⁷.

Los tres componentes son: `HDCM-Fusion` (5.973 parámetros), que amplía las tablas exactas de n-gramas con recuento de frecuencia documental `df`, bigramas selectivos `r2_sel`, 8-gramas `r8` y órdenes canónicos insensibles a mayúsculas y tildes `c3..c6`, combinando distribuciones mediante un Product-of-Experts sobre soporte disperso (K=24) condicionado por incertidumbre neuronal; `OGRD-Phrase` (20 escalares), que sustituye el reparto uniforme sobre coincidencias múltiples de la memoria de frases por un oráculo neuronal causal centrado por entropía con softmax-1 dependiente de profundidad; y `EG-CLR` (149.154 parámetros), un refinador competitivo Top-48 con autoatención de 4 cabezas (`d_r=64`) que conserva exactamente el logsumexp de la cohorte base.

La calibración se realizó mediante validación cruzada de 4 pliegues sobre 4.000 filas secuenciales consecutivas de la época 2 (`[258.400, 262.400)`), con tablas de evaluación estrictamente disjuntas del tramo 4. No se indica el número total de tokens de entrenamiento ni composición detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje con memoria exacta de n-gramas (órdenes `r2` a `r8`) y memoria de frases de aparición única.
- Desambiguación de coincidencias léxicas mediante oráculo neuronal causal (`OGRD-Phrase`).
- Refinamiento competitivo de la cohorte Top-48 de tokens candidatos con conservación exacta de logsumexp (`EG-CLR`).
- Normalización canónica insensible a mayúsculas y tildes (`c3..c6`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Evaluación de modelos con presupuesto de cómputo acotado: el modelo sirve como referencia reproducible bajo la restricción "Parámetro Minigolfo" (≤ 3,0 × 10¹⁷ FLOPs y ≤ 500.000 filas) para investigar mejoras de post-entrenamiento sin reentrenar el backbone.
- Modelado de lenguaje en lenguas peninsulares de bajos recursos: cubre catalán, gallego y euskera junto con español, con métricas BPB por idioma (EU 1,0578 · GL 0,9844 · CA 0,9299 · ES 0,8565 en `ck_100`).
- Investigación en memoria exacta de n-gramas: `HDCM-Fusion` permite estudiar la combinación de tablas exactas `r3..r7` con frecuencia documental `df` y bigramas selectivos en tareas de modelado de lenguaje.
- Estudio de desambiguación guiada por oráculo: `OGRD-Phrase` eleva el acierto `follow` del rastreador HMM del 28,97 % al 34,68 % en prefijos multi-coincidencia, útil en experimentos de retrieval aumentado.
- Refinamiento de la capa softmax: `EG-CLR` rompe el cuello de botella de rango de `d=512` arbitrando la cohorte Top-48 sin añadir embeddings por token, relevante para investigaciones sobre eficiencia de la cabeza de salida.
- Reproducción de experimentos con validación cruzada: el esquema de 4 pliegues sobre `[258.400, 262.400)` y la evaluación con `lm_eval==0.4.13` permiten replicar la comparativa entre cortes `ck_010` a `ck_100`.

## Benchmarks y rendimiento

Resultados oficiales en `bpb_heldout v1.2` (FP32, `lm_eval==0.4.13`, `prefix_token_id=1`):

| Corte | ES | CA | GL | EU | Ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0256 | 1,1448 | 1,1974 | 1,3064 | 1,1399 |
| `ck_025` | 0,9439 | 1,0433 | 1,0975 | 1,1902 | 1,0437 |
| `ck_050` | 0,8970 | 0,9839 | 1,0389 | 1,1226 | 0,9879 |
| `ck_075` | 0,8746 | 0,9542 | 1,0091 | 1,0868 | 0,9598 |
| `ck_100` | 0,8565 | 0,9299 | 0,9844 | 1,0578 | 0,9370 |

Mejoras documentadas por componente (OOF en 4/4 idiomas): `HDCM-Fusion` −0,57 mBPB; `OGRD-Phrase` −1,34 mBPB; ambos juntos −1,07 mBPB en evaluación oficial FP32 (de 0,9393 a 0,9382 BPB); `EG-CLR` −1,07 mBPB OOF y −1,18 mBPB adicionales en `bpb_heldout`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 40,3 GB en safetensors, lo que sugiere requisitos elevados de memoria, pero no se especifican cifras por cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Picaro V7 (`picaro-v7-2027`) | no disponible (MoE) | no disponible | 0,9370 BPB ponderado (`ck_100`) | Apache-2.0 | Hugging Face |
| `picaro-v6-s101` | no disponible | no disponible | 0,9393 BPB | no disponible | Referenciado como tronco base |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información es frente a `picaro-v6-s101`, del que Picaro V7 mejora 2,25 mBPB en los cuatro idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo se presenta con métricas BPB, no con evaluaciones de factualidad.
- Limitaciones de contexto o idioma: cobertura restringida a español, catalán, gallego y euskera; no se documenta longitud de contexto ni comportamiento fuera de esas lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo depende de material de terceros listado en el fichero `NOTICE` con atribuciones Apache-2.0 a múltiples contribuyentes, que deben conservarse.
- Caveat de producción: el modelo está formulado bajo un presupuesto experimental ("Parámetro Minigolfo") y su evaluación se limita a BPB en `bpb_heldout`; no hay benchmarks de tareas downstream, ni datos de latencia, ni guía de despliegue. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-v7-2027
- Dataset de entrenamiento referenciado: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- Referencia OGRD (Ostapenko): https://github.com/ArthurOstapenko/ (enlace parcial en la model card)
- Papers referenciados en los tags: arXiv:2409.19606, arXiv:1901.08428, arXiv:2401.06066, arXiv:2408.15664, arXiv:2510.05491, arXiv:2409.03137, arXiv:1711.03953, arXiv:1609.07843

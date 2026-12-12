# cambash23/Inkling-2-Mini-DFlash2-v103-5L-B16-WiSE70-BF16

## Resumen

Inkling-2-Mini DFlash2 `v103-5L-B16-WiSE70-BF16` es un modelo borrador (drafter) de decodificación especulativa paralela, publicado por el usuario cambash23 sobre el modelo base `incoai/Inkling-2-Mini-DFlash2`. No es un modelo generativo autónomo: su función es proponer tokens candidatos que un modelo objetivo de mayor tamaño (Inkling-2-Mini) verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida. El autor lo describe como "lossless", es decir, con paridad bit a bit respecto al drafter original en decodificación greedy.

El modelo tiene 494.983.424 parámetros en BF16 (unos 945 MiB), 5 capas y un `block_size` de 16, lo que le permite proponer hasta 16 tokens por ronda de verificación. Se ha adaptado específicamente para el checkpoint cuantizado a 4,70 bpw `cambash23/Inkling-2-Mini-FITQ-4.70bpw-v103-selfcalib`, aunque el autor indica compatibilidad con el modelo original de Thinking Machines Lab.

La relevancia técnica está en que combina un ajuste fino con WiSE-FT (mezcla lineal 70/30 entre el drafter entrenado y los pesos originales en BF16) con entrenamiento on-policy sobre características del objetivo en cinco dominios. El resultado, según la model card, es una mejora del 18,0 % en velocidad en codificación agéntica y una tasa de aceptación del 81,6 % frente al 74,3 % del drafter original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificación especulativa paralela (DFlash2), 5 capas, `block_size=16` |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el modelo objetivo admite cuantización FITQ 4,70 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa paralela de tipo DFlash2, con 5 capas y capacidad de proponer bloques de hasta 16 tokens por ronda. Se inicializa desde el drafter de Inco AI y se ajusta con un esquema WiSE-FT de mezcla lineal de pesos: `0.7 * D3_5L_B16_step600 + 0.3 * Stock_BF16`. Este tipo de interpolación, descrito por Wortsman et al. (arXiv:2109.01903), busca conservar la robustez del modelo original mientras se incorpora la especialización del ajuste fino.

El entrenamiento se realizó con características on-policy del modelo objetivo capturadas en cuatro puntos exactos (`[5, 23, 41, 48]`) sobre cinco dominios: codificación agéntica, contexto largo, razonamiento de un solo turno con etiquetas think, chat general/STEM/multilingüe y código/matemáticas fuera de distribución. Se empleó enmascaramiento dual con `B=8` y `B=16`, y un anclaje L2 al backbone original. El toolkit de entrenamiento es `shanedertrain/photon-forge` y el runtime requiere TensorFold con soporte de `block_size <= 16` (parches 0015–0017 y PRs upstream 7633 y 7634). La variable `TF_INKLING2_DFLASH2_SHARED_MAX_K=7` optimiza el batching multi-stream con `c >= 4`.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa paralela sobre Inkling-2-Mini.
- Aceleración de inferencia sin pérdida de calidad: paridad bit a bit en 18/18 ejecuciones greedy a `T=0` frente al drafter original.
- Especialización en codificación agéntica, contexto largo, razonamiento con etiquetas think y chat general/STEM/multilingüe.
- Soporte de batching multi-usuario mediante `TF_INKLING2_DFLASH2_SHARED_MAX_K=7`.
- Funcionamiento en flujos de decodificación especulativa con verificación paralela de hasta 16 tokens por ronda.
- No soporta tool calling ni agentes por sí mismo: hereda esas capacidades del modelo objetivo que verifica sus propuestas.

## Casos de uso

- Aceleración de servidores de inferencia para Inkling-2-Mini: se integra en TensorFold como drafter y reduce el coste por token verificado en decodificación greedy, con paridad bit a bit respecto al drafter original.
- Codificación agéntica de alto throughput: en la prueba `core6_ledger_c1` con 1.536 tokens alcanza 510,0 tok/s frente a 432,3 tok/s del drafter original, lo que lo hace adecuado para pipelines de generación de código con muchas llamadas cortas.
- Despliegue multiusuario en hardware CMP 170HX: con `c=16` y contextos de 128K sostiene 1.785,1 tok/s (pico 1.875,2), útil para servicios con muchas sesiones concurrentes.
- Evaluación de razonamiento de un solo turno: el dominio `onpolicy_reason` obtiene 9,118 tokens por ronda a `B=16`, lo que acelera benchmarks de razonamiento con etiquetas think.
- Procesamiento de contexto largo: los valores `val_long` (5,896) y `val_ood_long` (3,598) indican que el drafter mantiene aceptación razonable en secuencias extensas, adecuado para resumen y análisis de documentos largos.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar WiSE-FT aplicado a drafters y el efecto del enmascaramiento dual `B=8`/`B=16`.

## Benchmarks y rendimiento

Resultados de aceptación offline del autor (`E[tokens/round]` a `B=16`, con `B=8` entre paréntesis):

| Drafter | `val_short` | `val_ood_med` | `val_long` | `val_ood_long` | `onpolicy_reason` | `onpolicy_general` | SCORE / BASE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock BF16 | 5,802 (5,151) | 4,842 (4,304) | 4,678 | 3,428 | 7,742 (5,974) | 4,791 (4,152) | 5,398 / 4,688 |
| D3 (5L-B16, 600 st) | 8,451 (5,971) | 6,159 (4,743) | 6,036 | 3,561 | 9,243 (6,295) | 5,357 (4,266) | 6,613 / 6,052 |
| WiSE70-BF16 | 8,227 (5,930) | 6,061 (4,719) | 5,896 | 3,598 | 9,118 (6,291) | 5,366 (4,284) | 6,529 / 5,946 |

Verificación en vivo sobre `Inkling-2-Mini FITQ v1.0.3-selfcalib` en 1× CMP 170HX (80 GiB, 180 W):

| Métrica | Resultado |
|---|---|
| Paridad lossless | 18/18 ejecuciones greedy bit-idénticas |
| `qual_gates` | 8/8 PASS |
| `Easy-54` | 54/54 (100,0 %) en 89,5 s (36,19 passed/min) |
| `CORE6` | 5/6 (37/38 = 97,4 %) a 207,0 tok/s e2e (+9,4 % vs `v103-opt`) |
| Codificación agéntica (`core6_ledger_c1`, 1.536 tok, `T=0`) | 510,0 tok/s (α = 7,76, 81,6 % aceptación) vs 432,3 tok/s (α = 5,77) del Stock BF16 `B=8` (+18,0 %) |
| Throughput `c=1` | 421,7 / 296,6 / 256,1 tok/s |
| Throughput `c=8` | 1.337 (pico 1.448) / 753,3 / 800,1 tok/s |
| Throughput `16×128K c=16` | 1.785,1 (pico 1.875,2) / 954,5 / 1.066,3 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 945 MiB en BF16 para el drafter; hay que sumar la memoria del modelo objetivo Inkling-2-Mini y del runtime TensorFold.
- GPU validadas por el autor: 1× CMP 170HX con 80 GiB y límite de 180 W.
- No se documenta compatibilidad con GPUs consumer (RTX 4090, etc.); el requisito de TensorFold con soporte de `block_size <= 16` limita el despliegue a entornos con los parches indicados.
- Opciones de despliegue: TensorFold (runtime principal) con los parches 0015–0017 y los PRs upstream 7633 y 7634; toolkit de entrenamiento `shanedertrain/photon-forge`.
- Variable de entorno recomendada para batching multi-stream: `TF_INKLING2_DFLASH2_SHARED_MAX_K=7`.
- Latencia por bloque: 1,30 ms por pase a `B=16` (frente a 1,17–1,30 ms del Stock BF16).
- Throughput e2e medido: 207,0 tok/s en `CORE6` y hasta 1.785,1 tok/s con `c=16` y contextos de 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Block size | Aceptación / SCORE | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Inkling-2-Mini DFlash2 WiSE70-BF16 (este) | 495 M | 16 | SCORE 6,529; 81,6 % aceptación en agéntico | Apache-2.0 | Hugging Face (cambash23) |
| Stock Inkling-2-Mini-DFlash2 | 495 M | 16 | SCORE 5,398; 74,3 % aceptación en agéntico | Apache-2.0 | Hugging Face (incoai) |
| D3 5L-B16 (paso intermedio del autor) | 495 M | 16 | SCORE 6,613; sin verificación en vivo publicada | Apache-2.0 | No publicado como checkpoint independiente |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Inkling-2-Mini y el runtime TensorFold con soporte de `block_size <= 16`.
- El rendimiento medido se limita a una única GPU CMP 170HX a 180 W; no hay datos de latencia o throughput en A100, H100 ni GPUs consumer.
- La paridad lossless se ha verificado solo en 18 ejecuciones greedy a `T=0`; no se documenta comportamiento en muestreo estocástico.
- El checkpoint está especializado para `cambash23/Inkling-2-Mini-FITQ-4.70bpw-v103-selfcalib`; la compatibilidad con el modelo original de Thinking Machines Lab se afirma pero no se cuantifica en la model card.
- El autor reconoce un compromiso: WiSE70 pierde ligeramente frente a D3 puro en `val_short`, `val_long` y `onpolicy_reason`, aunque gana en robustez fuera de distribución (`val_ood_long`).
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un drafter, estos riesgos dependen del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue requiere aplicar parches no fusionados en TensorFold, lo que añade coste de mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cambash23/Inkling-2-Mini-DFlash2-v103-5L-B16-WiSE70-BF16
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint cuantizado objetivo: https://huggingface.co/cambash23/Inkling-2-Mini-FITQ-4.70bpw-v103-selfcalib
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
- Paper PHOTON: https://arxiv.org/abs/2512.20687
- Toolkit de entrenamiento: https://github.com/shanedertrain/photon-forge
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- PR TensorFold #7633: https://github.com/ashhart/TensorFold/pull/7633
- PR TensorFold #7634: https://github.com/ashhart/TensorFold/pull/7634
- Parches CMP 170HX: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold/pull/4
- Motor de inferencia: https://github.com/shanedertrain/inkling-cmp-engine
- Evaluación Easy-54 / CORE6: https://github.com/lotar/inkling-2-mini-rtx
- Mia's AI Lab: https://github.com/MiaAI-Lab
- Sybil Solutions: https://github.com/sybil-solutions/inference-optimisation-skill

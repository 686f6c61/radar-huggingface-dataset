# ARRANCORE/DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF

## Resumen

DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF es una cuantización en formato GGUF de un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario ARRANCORE en Hugging Face. El modelo base es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, y el drafter original procede de `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` (528 millones de parámetros en BF16). No se han entrenado nuevos pesos: se trata de una recuantización tensor a tensor con asignación mixta de precisión por grupo (SWIM, Surgical Weight-wise Imatrix Mixed-precision) orientada a reducir el consumo de VRAM del borrador sin degradar la tasa de aceptación.

El objetivo declarado es liberar 83 MiB de VRAM del drafter (de 320,7 MiB a 237,8 MiB, un −25,8 %) manteniendo paridad estricta en la tasa de aceptación de tokens (Δτ −0,6 %, considerada paridad con 5 ganancias y 7 pérdidas sobre 12 pares). En una GPU de 16 GB como la RTX 4070 Ti SUPER, esos 83 MiB equivalen a unos 14 000 tokens de contexto adicionales en precisión f16 sobre el modelo objetivo, o a margen de cómputo para el MoE.

Es relevante ahora porque la decodificación especulativa en modelos MoE grandes (el objetivo Cascade-3 tiene 30B totales y 3B activos, con 128 expertos) tiene un umbral de rentabilidad alto (τ ≈ 2,9), y cada MiB de VRAM del borrador compite directamente con el contexto y el cómputo del modelo principal. Esta variante permite reducir ese coste sin perder calidad de borrador, y se integra en llama.cpp estándar (b13724 o superior, sin parches).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 con bloques nativos de 8 tokens; el modelo objetivo es un MoE Nemotron Cascade-3 (30B A3B, 128 expertos, 6 capas de atención) |
| Parámetros totales | 528.123.648 (528M, metadatos del Hub) |
| Parámetros activos | No aplica al drafter; el modelo objetivo tiene 3B activos de 30B |
| Longitud de contexto | No disponible como límite propio del drafter; en el ejemplo de uso se configura el objetivo con `-c 32768` |
| Tipos de cuantización | Mezcla por grupo: attention output IQ3_XXS; attention q/k/v, fc, conv_proj y selector_hidden IQ4_NL; selectores Q3_K; FFN down IQ2_XXS; FFN gate/up IQ4_NL (todos los tipos IQ con matriz de importancia on-policy) |
| Idiomas soportados | No disponibles (el drafter opera en inglés y ruso en las mediciones publicadas: en-code, ru-code, en-prose, ru-prose) |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`) |
| Formato de pesos | GGUF (también referencias a BF16 en el drafter original) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de 528M parámetros cuyo bloque de draft nativo es de 8 tokens (`n_max 7` en las pruebas). Se ha obtenido por recuantización por grupos de tensores del drafter BF16 original (`leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2`), es decir, no ha habido entrenamiento ni pesos nuevos: cada grupo se rebajó de precisión de forma independiente y se conservó solo si mantenía la paridad de aceptación. La matriz de importancia (imatrix) se recogió on-policy durante sesiones especulativas reales del propio drafter.

Técnicamente, los tipos de bloque 256 (Q3_K, IQ2, IQ3) no pueden aplicarse a tensores de anchura 2688 del drafter, por lo que esos grupos emplean IQ4_NL (bloque 32), mientras que los selectores (anchura 256) usan Q3_K. La memoria del drafter son 237,8 MiB en esta variante frente a 320,7 MiB de la referencia Q4_K propia y frente a la Q4_K_M oficial del mismo draft, que supone un −28,1 %. No hay datos sobre composición del dataset de entrenamiento del drafter original ni sobre RLHF/DPO en la información disponible.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre el objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`.
- Aceptación de borradores a la par que la referencia Q4_K (Δτ −0,6 %, 5+/7−, considerada paridad).
- Comportamiento en trayectorias de llamadas a herramientas de agentes (agent tool-call trajectories): −0,4 % respecto a la referencia.
- Paridad en pérdida, «lossless idéntico a la referencia».
- Operación con decodificación greedy y con el contrato de muestreo de NVIDIA (temperature 1.0, top_p 0.95, top_k −1).
- Compatibilidad con llama.cpp stock b13724 o superior (`nemotron_h_moe` ya registra las entradas de capa para drafts, sin parche); tipo de spec `draft-dflash`.
- Multilingüe limitado: evaluado con inglés y ruso (código y prosa).
- No es un modelo de propósito general: no genera respuestas por sí mismo, solo propone tokens al modelo objetivo.

## Casos de uso

- Decodificación especulativa de código con decodificación greedy: sobre un objetivo Cascade-3 cuantizado a Q2_0, el borrador acelera la generación en código en inglés a ×1,19 (greedy), con una tasa de aceptación de τ 3,63, por encima del umbral de rentabilidad (τ ≈ 2,9). Es el único escenario en el que el autor recomienda activarlo según sus mediciones.
- Despliegue en GPU de 16 GB con ventana de 32k: el trunk Q2_0 ocupa 9265 MiB de pesos en una RTX 4070 Ti SUPER; liberar 83 MiB en el drafter permite mantener la ventana de 32k o ganar unos 14 000 tokens f16 de contexto.
- Servidores de inferencia con Granulate llama-server y seguimiento en producción: la tarjeta indica consultar `/metrics` para decidir si mantener el borrador activo, ya que por debajo de τ 2,9 cuesta rendimiento.
- Investigación sobre cuantización mixta con imatrix: la metodología SWIM (bajar cada grupo de tensores de uno en uno y conservar solo los que mantienen paridad) sirve como referencia reproducible para cuantizar otros borradores de 500M con anchuras no divisibles por 256.
- Integración en pipelines de agentes con tool calling: las trayectorias de llamadas a herramientas muestran −0,4 % de variación, por lo que es viable en entornos agenticos donde el borrador se reutiliza entre turnos.
- Ajuste de parámetros de especulación (`--spec-draft-n-max 7`, `--spec-draft-p-min`, `--top-k`): el autor documenta mediciones de n_max 7 vs 5 vs 3 que permiten ajustar el coste por ronda de verificación en MoE de 128 expertos.

## Benchmarks y rendimiento

| Métrica (objetivo LayerFit-Q2_0, RTX 4070 Ti SUPER 16 GB, llama.cpp b13724) | Valor |
|---|---|
| τ en en-code (greedy) | 3,63 (referencia) |
| τ en ru-code | 2,61 (referencia) |
| τ en ru-prose | 1,81 (referencia) |
| Δτ de esta tarjeta vs referencia Q4_K | −0,6 % (5+/7−), paridad |
| Δτ vs Q4_K_M oficial del mismo draft | −28,1 % de VRAM (comparación de memoria) |
| VRAM del drafter, MiB | 237,8 (vs 320,7 referencia Q4_K; 285,5 variante L; 240,4 candidate-combo3) |
| Throughput del trunk solo | 163 t/s (contrato de muestreo) / 214 t/s (greedy) |
| Speed-up con borrador (temperature 1.0, top_p 0.95, top_k −1) | ×0,94 en-code, ×0,69 ru-code, ×0,60 en-prose, ×0,55 ru-prose |
| Speed-up con greedy | ×1,19 en-code; resto más lento |
| Umbral de rentabilidad en MoE de 128 expertos | τ ≈ 2,9 (una ronda de verificación cuesta ≈2,9 pasos de trunk) |
| Efecto de `--top-k 20` vs `-1` | trunk 163 → 214 t/s (el encadenado top_p sobre 131k logits supone un 34 % de coste) |
| Trayectorias de tool calling de agentes | −0,4 % vs referencia |
| Pérdida | Idéntica a la referencia |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este drafter en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 237,8 MiB en la variante M; 285,5 MiB en la L; 240,4 MiB en candidate-combo3; 320,7 MiB en la referencia Q4_K. El repo GGUF pesa 1,2 GB (incluye varias tarjetas).
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB (medición del autor) con el trunk Q2_0 (9265 MiB de pesos) y ventana de 32k; GPU de más VRAM permitirían cuantizaciones superiores del objetivo, donde el borrador rinde mejor según el autor («use the draft where it pays — greedy code, or a less quantized target»).
- Cabe en GPU de consumo: sí, en la RTX 4070 Ti SUPER de 16 GB del ejemplo; el espaço exacto en tarjetas de 8 GB no se documenta.
- Opciones de despliegue: llama.cpp b13724 o superior stock (no requiere parche), con `--model-draft`, `--spec-type draft-dflash`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`, `--n-gpu-layers-draft 99`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: trunk 163 t/s con el contrato de muestreo y 214 t/s con greedy; con borrador, ×0,55–0,94 según modo y idioma (sin ganancia salvo greedy en código, ×1,19).
- Memoria por token: 6 KiB/token en f16 con el objetivo (6 capas de atención), por lo que 83 MiB ≈ 14 000 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | VRAM drafter (MiB) | Δτ vs referencia | Licencia | Formato |
|---|---|---|---|---|---|
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M (esta ficha) | 528M | 237,8 | −0,6 % (5+/7−), paridad | OpenMDW 1.1 | GGUF |
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-L | 528M | 285,5 | −0,2 % (3+/3−), paridad | OpenMDW 1.1 | GGUF |
| DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-candidate-combo3 | 528M | 240,4 | −0,6 % (4+/6−), paridad | OpenMDW 1.1 | GGUF |
| DFlash2-Cascade-3-30B-A3B Q4_K (referencia del autor) | 528M | 320,7 | base | OpenMDW 1.1 | GGUF |
| DFlash2 original (leventct, BF16) | 528M | no disponible | reporta 4,02 sobre profesor BF16 | no disponible | BF16 |
| Q4_K_M oficial del mismo draft | 528M | +28,1 % vs esta | no disponible | no disponible | GGUF |

No se dispone de comparación con borradores de otras familias (EAGLE, Medusa, otros draft models) en la información proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo autónomo: no debe usarse como modelo de texto general sin su objetivo Cascade-3.
- Sin ganancia de velocidad en el contrato de muestreo de NVIDIA (×0,55 a ×0,94 según idioma y modo); solo acelera en greedy con código en inglés (×1,19) sobre el objetivo Q2_0 medido.
- Rentabilidad dependiente del objetivo: con un objetivo menos cuantizado o un MoE de distinto número de expertos, el umbral de rentabilidad cambia; verificar con `/metrics`.
- En ru-prose y ru-code la tasa de aceptación baja a 1,81–2,61, por debajo del umbral de 2,9, por lo que empeora el rendimiento.
- License OpenMDW 1.1 (etiqueta `other`): revisar los términos en el enlace antes de uso comercial; la model card no detalla restricciones adicionales.
- Riesgos de alucinación y sesgos: no documentados para el drafter; heredados del modelo objetivo si se usa en producción.
- Idiomas: solo inglés y ruso evaluados; cobertura de otros idiomas no disponible.
- Las tasas de aceptación greedy son deterministas, pero las mediciones con muestreo tienen ruido; el autor lo declara explícitamente.
- Restricción de arquitectura: los tipos de bloque 256 no encajan en tensores de anchura 2688, obligando a IQ4_NL en esos grupos; recuantizar de forma grosera puede degradar la paridad.
- Dependencia de runtime: requiere llama.cpp b13724 o superior; versiones anteriores no soportan `draft-dflash`.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter original: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Código de construcción: https://github.com/vmfu/DFlash2-Cascade-3-30B-A3B-SWIM-VRAMfree-M-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf

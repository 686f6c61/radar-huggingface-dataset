# eastriver/hirpa-125m-core

## Resumen

HIRPA 125M Core (`slot_delta_3to1`) es un modelo de generación de texto de 123.505.650 parámetros desarrollado por el usuario eastriver, escalado desde el baseline HIRPA de 28M. Se trata de una arquitectura no-transformer, tokenizer-free y byte-level: procesa directamente bytes UTF-8 en bruto (0..255) junto a 12 tokens de rol protegidos, con un vocabulario total de 268 entradas. Combina capas GatedDeltaNet y puertas de atención completa NoPE en proporción 3:1, con 16 capas físicas y un bucle de mezcla (`mixer_loop_count=2`).

El modelo resuelve un problema concreto: razonamiento multi-paso con abstención explícita. Mediante un `exit_gate` de 769 parámetros (stick-breaking) itera entre 1 y 4 pasadas con pesos compartidos y emite un token único `<abstain>` (ID 266) cuando falta evidencia. Está entrenado sobre `tasksource/proofwriter` (46.362 filas balanceadas en negación) y `nvidia/When2Call`, y se evalúa sin LLM anfitrión ("zero host LLMs").

Su relevancia es experimental: demuestra que el cuello de botella en razonamiento multi-hop a esta escala es el volumen de datos (un aumento de 14x en filas de ProofWriter eleva la precisión P2 del 44,4% al 57,5%) más que los parámetros (4,4x parámetros con los mismos datos dio resultados idénticos al 28M). Licencia dual MIT o Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer: 3:1 GatedDeltaNet / NoPE full-attention, 16 capas fisicas, `d=768`, `ffn=2304`, `mixer_loop_count=2`, pesos compartidos entre pasadas |
| Parametros totales | 123.505.650 |
| Parametros activos | No es MoE (pesos compartidos en 1..4 pasadas; no disponible el desglose exacto) |
| Longitud de contexto | No disponible (procesa bytes UTF-8 en bruto; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible como lista; entrenamiento menciona 11 idiomas (Mojo base) y evaluaciones en `en/ko/ja` |
| Licencia | Dual MIT o Apache 2.0 (a eleccion) |
| Formato de pesos | safetensors (`model.safetensors` + `exit_gate.safetensors` en revisiones Stage 3+; `config.json`) |

## Arquitectura y entrenamiento

La arquitectura es híbrida no-transformer: 16 capas físicas con proporción 3:1 entre bloques GatedDeltaNet (atención lineal con estado delta) y "puertas" de atención completa NoPE (sin positional encoding). La dimensión de modelo es 768 y la FFN 2304. Un `exit_gate` de 769 parámetros con stick-breaking decide el número de pasadas (1 a 4) reutilizando pesos, y existe un token dedicado `<abstain>` (ID 266) para rechazar respuestas sin evidencia. El vocabulario es de 268 entradas: bytes brutos 0..255 más 12 tokens de rol protegidos.

El entrenamiento se organiza en revisiones encadenadas: `stage12-125m-v1` (base `/goal` + Mojo en 11 idiomas, 2.400 + 600 pasos, lr 8e-4 / 3e-4), `ouro-abstain-125m-v1` (Stage 3 Ouro + `<abstain>` + Dual-Host Gram base, 800 pasos sin exposición a ProofWriter), y las revisiones de ProofWriter balanceado en negación (`clean-pw-nb-fwd-dec-125m-v1` con 3.318 filas / 800 pasos y `clean-pw-nb-xl-fwd-dec-125m-v1` con 46.362 filas / 1.600 pasos). La revisión principal entrena con `ans_ce + 0.2 * thk_ce` sobre etiquetas think. La distribución del XL es `maj=0.333`, `neg=0.333`, `subj=0.336`, `tools=0.333`, `len_gap=0.043`.

## Capacidades

- Generación de texto a nivel de byte sin tokenizador externo (contrato de bytes verificado: 75,0% de precisión en `byte_contract`).
- Razonamiento multi-paso sobre ProofWriter (profundidades d3/d4/d5 alcanzan 68,3 / 66,7 / 64,2% en P2).
- Abstención explícita mediante token `<abstain>` y calibración probabilística (ECE de 0,0132 en XL).
- Iteración adaptativa de cómputo con `exit_gate` (1 a 4 pasadas).
- Evaluaciones de política (`policy_allow`: 98,3% de precisión, 93,3% de grupo) y tareas `/goal` (observación, K=5, K=50, inyección de datos, causal, temperatura).
- Soporte parcial de tool calling: cero-shot en `When2Call` se mantiene en nivel de azar (29,7-34,0% global).
- Capacidades multilingües parciales: entrenamiento y evaluación mencionan en/ko/ja; prosa abierta en coreano e inglés no está en alcance.
- Capacidades de "bits": `bitfield` 70,3%, pero `xor` y `endian` a 1,6% (puerta `<data>` no entrenada).

## Casos de uso

- Razonamiento lógico con abstención: en dominios donde una respuesta errónea es peor que no responder (verificación de políticas, cumplimiento normativo), el token `<abstain>` y la ECE baja (0,0132) permiten filtrar casos inciertos sin modelos adicionales.
- Detección de evidencia insuficiente: en pipelines de问答 sobre hechos acotados, el mecanismo de abstención (recall 50,0% en XL) permite derivar a fallback humano.
- Sistemas de bajo coste en CPU: 123M parámetros y pesos safetensors de 2,0 GB (repo) permiten inferencia local sin GPU en entornos embebidos.
- Investigación de arquitecturas alternativas al transformer: útil como referencia reproducible para evaluar GatedDeltaNet y NoPE frente a transformers de escala similar.
- Prototipado de agentes con presupuesto de cómputo adaptativo: el `exit_gate` permite ajustar latencia según dificultad.
- Procesado de bytes sin tokenizador: útil en entornos con alfabetos raros o binarios donde los tokenizers estándar degradan el rendimiento.

## Benchmarks y rendimiento

Todos los resultados sin LLM anfitrión, sobre divisiones congeladas e idénticas a las de `eastriver/hirpa-28m-core`.

| Metric | `28M` (`3.3K`) | `125M` (`3.3K`) | `125M` XL (`46.4K`) |
| --- | ---: | ---: | ---: |
| `proofwriter_nb_eval` P2 Acc (630, azar 33,3%) | 45,9% | 44,4% | 57,5% |
| `proofwriter_nb_eval` P2 `answerable_acc` / `abstain_recall` | 43,1% / 51,4% | 47,1% / 39,1% | 61,2% / 50,0% |
| `proofwriter_nb_eval` P2 Brier / ECE (10-bin) | 0,598 / 0,075 | 0,619 / 0,120 | 0,5176 / 0,0132 |
| `proofwriter_nb_eval` `abstain_auroc` (P2 / P3) | 0,716 | 0,711 (`P4: 0,718`) | 0,7241 / 0,7242 |
| `proofwriter_nb_eval` `d3 / d4 / d5` (P2) | 48 / 47 / 53% | 48 / 53 / 39% | 68,3 / 66,7 (73,3) / 64,2% |
| `proofwriter_nb_fwd_eval` (180, etiquetas think) Acc | 48,9% (ans 35,0%, abs 76,7%) | 48,9% (ans 35,8%, abs 75,0%) | 56,1% (ans 43,3%, abs 81,7%) |
| `eval_ood` P2 Acc / Grp (660/180, en/ko/ja) | 76,8% / 37,8% | 64,1% / 14,4% | 64,9% / 17,2% (Sel@50 77,6%) |
| `policy_allow` Acc / Grp (Stage 3: 98,3% / 93,3%) | 84,2% / 60,0% | 96,7% / 86,7% | 98,3% / 93,3% |
| `byte_contract` Acc | 60,8% | 74,2% | 75,0% |
| `empty_shelf_ood` AUROC(`<abstain>`) / loop | 0,8126 / 1,11% | 0,7422 / 0,0% | 0,7052 / 0,0% |
| `/goal` `obs / K=5 / K=50 / data_inject / causal / temp` | 100 / 100 / 100 / 98,4 / 93,8 / 96,9% | 100 / 100 / 98,4 / 95,3 / 100 / 98,4% | 100 / 100 / 98,4 / 98,4 / 100 / 98,4% |
| `/goal` `bitfield / xor / endian / abstain` | 92,2 / 79,7 / 84,4 / 31,3% | 64,1 / 0,0 / 0,0 / 81,3% | 70,3 / 1,6 / 1,6 / 25,0% |
| Stage 2 `heldout_bpb` / `mojo_bpb` | 3,2737 / 1,1743 | 3,2589 / 1,0730 | (de `stage12-125m-v1`) |

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial; con 123,5M parámetros en fp32 serían ~0,5 GB de pesos más activaciones; el repo de 2,0 GB sugiere pesos en precisión superior o artefactos adicionales.
- GPU recomendadas: no disponible; el ejemplo de carga usa `torch.device("cpu")`, lo que indica viabilidad en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con ≥4 GB (estimación orientativa), aunque no se publican medidas.
- Opciones de despliegue: el modelo se carga con `safetensors` y el repositorio `hirpa` (funciones `_build_scaled_arm` y `ProtectedByteSubwordTokenizer`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única referencia interna es el baseline `eastriver/hirpa-28m-core`, frente al cual el 125M XL mejora en precisión P2 (44,4% → 57,5%) y ECE (0,120 → 0,0132), pero empeora en `eval_ood` (64,1% → 64,9% en Acc, 14,4% → 17,2% en Grp, frente a 76,8%/37,8% del 28M).

| Modelo | Parametros | Contexto | ProofWriter P2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eastriver/hirpa-125m-core` | 123,5M | No disponible | 57,5% (XL) | MIT / Apache 2.0 | Hugging Face + repo `hirpa` |
| `eastriver/hirpa-28m-core` | 28M | No disponible | 45,9% | MIT / Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Puerta `<data>` sin entrenar en Stage 1 (`trust_data=0,0315`, `write_data=0,0311` a lr 8e-4): tareas `checksum_xor` y `endian_uint16` en 1,6%, y `xor`/`endian` en 0,0-1,6%.
- Desempeño desigual por profundidad: d0 (46,7%) muy por debajo de d3-d5 (64,2-68,3%) y `expected_exit_pass` invertido respecto a profundidad (d0: 2.196 → d5: 2.077).
- Cero-shot en `When2Call` se mantiene en nivel de azar (29,7-34,0% global, 25,6-33,5% en `has_tools`), por lo que el tool calling no es fiable sin ajuste.
- `risk_score` subentrenado en `eval_ood` (42,5%, `option_mass 0,006`), arrastrando el resultado global de `eval_ood` por debajo del 28M en Acc (64,1% vs 76,8%).
- Prosa conversacional y narrativa abierta en coreano e inglés fuera de alcance hasta disponer de corpus conversacionales.
- Riesgo de alucinación: existe salvaguarda `<abstain>`, pero `abstain_recall` es de solo el 50,0% en XL; un 50% de respuestas sin evidencia no se abstendrán.
- Licencia dual MIT/Apache 2.0 permite uso comercial; las restricciones de los datasets (`tasksource/proofwriter`, `nvidia/When2Call`) no se detallan en la model card y conviene verificarlas antes de redistribución.
- La precisión global de P2 es del 57,5%, insuficiente para uso en producción sin revisión humana.
- Ventana de contexto no documentada: cualquier aplicación de conversación multi-turno requiere validación empírica previa.

## Enlaces

- Hugging Face: https://huggingface.co/eastriver/hirpa-125m-core
- Repositorio GitHub HIRPA: https://github.com/eastriverlee/hirpa
- Registro de experimentos: https://github.com/eastriverlee/hirpa/blob/main/ideas/experiment-log.md
- Modelo baseline 28M: https://huggingface.co/eastriver/hirpa-28m-core
- Dataset `tasksource/proofwriter`: https://huggingface.co/datasets/tasksource/proofwriter
- Dataset `nvidia/When2Call`: https://huggingface.co/datasets/nvidia/When2Call
- Revisiones: `clean-pw-nb-xl-fwd-dec-125m-v1` (main), `clean-pw-nb-fwd-dec-125m-v1`, `ouro-abstain-125m-v1`, `stage12-125m-v1`

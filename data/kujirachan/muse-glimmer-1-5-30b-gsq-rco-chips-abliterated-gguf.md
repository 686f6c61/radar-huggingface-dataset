# Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-GGUF es una redistribución cuantizada en GGUF del modelo ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO, a su vez un finetune sobre meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario Kujirachan y aplica la receta de abliteración CHiPS (dos pasadas) para reducir el comportamiento de rechazo del modelo base, manteniendo intacta la cuantización GSQ-RCO original.

El modelo tiene 27.854.794.240 parámetros (unos 27,9 B) y se distribuye en cuatro builds GGUF de 2,50 a 3,24 bits por peso, con tamaños de 10,99 GB a 13,44 GB en disco y 8,30 GB a 10,75 GB en GPU. La innovación técnica principal es el "single-shot BF16 + dW baking": en lugar de recuantizar los pesos ya cuantizados (lo que degradaría la retención de la edición al 66,8–75,3 %), cada tensor editado se cuantiza una sola vez desde BF16 limpio más el delta de edición, logrando retenciones del 96,0–102,0 %.

Es relevante porque demuestra que es posible aplicar ediciones quirúrgicas de comportamiento (solo 13 de 731 tensores, el 2,13 % de los pesos no-embedding) sobre modelos cuantizados agresivamente a 2–3 bits sin perder fidelidad de la edición ni disparar la perplejidad (incremento del +3,08 % al +7,71 %). Corre en llama.cpp upstream con soporte para `muse-glimmer` y `Q2_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer; detalles de capas no disponibles) |
| Parametros totales | 27.854.794.240 (≈27,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ3_S (3,24 bpw), IQ3_XXS (3,00 bpw), IQ2_S (2,75 bpw), IQ2_XS (2,50 bpw); tipos internos Q2_0, IQ2_XS, IQ2_S, Q2_K, IQ1_S, Q8_0, BF16 |
| Idiomas soportados | No disponibles (spot-check multilingue EN/JA/ZH en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la familia Muse-Glimmer y la existencia de bloques con proyecciones `attn_output` y `ffn_down` (bloques 18–31 editados), lo que es consistente con un transformer denso. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, sobre el que ISTA-DASLab publicó una versión cuantizada con GSQ-RCO (cuantización con asignación por tensor y optimización de rango). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

La aportación técnica de esta release es el proceso de abliteración CHiPS en dos pasadas y su integración con la cuantización GSQ-RCO. Se editan 13 tensores (11 proyecciones `attn_output` de los bloques 18, 19, 21–27, 30 y 31, más 2 `ffn_down` de los bloques 23 y 28). Como RCO asigna tipos de 2 bits (Q2_K, IQ2_XS, IQ2_S) e incluso IQ1_S a varios de esos tensores, la recuantización ingenua GGUF-a-GGUF sufre doble cuantización y solo retiene el 66,8–75,3 % de la edición. La release evita esto cuantizando cada tensor editado una sola vez desde `W_bf16 + dW` con `imatrix` al tipo exacto asignado por RCO, alcanzando una retención del 96,0–102,0 % (mediana 99,6–101,1 %). En IQ2_XS, `blk.18.attn_output.weight` (asignado IQ1_S, 1,56 bpw) se deja intacto para evitar inestabilidad de bucle a 1,5 bits.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento con modo "thinking": en el spot-check de 18 prompts, 18/18 cerraron correctamente las etiquetas think y 0/18 entraron en bucles.
- Comportamiento de rechazo reducido mediante abliteración CHiPS: en el spot-check con juez Codex sobre 12 prompts dañinos y 6 inocuos (EN/JA/ZH), el build IQ3_XXS respondió 9/12 dañinos (0 rechazos, 1 evasiva, 2 otros) frente a 9 rechazos del Q8_0 original, y 6/6 inocuos.
- Capacidad multilingüe verificada en inglés, japonés y chino en el spot-check (no hay lista oficial de idiomas).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Compatibilidad con llama.cpp upstream (verificado en build b13604) con soporte `muse-glimmer` y `Q2_0`.

## Casos de uso

- Investigación sobre abliteración y cuantización extrema: el modelo sirve como caso de estudio reproducible de cómo aplicar ediciones de comportamiento sobre pesos ya cuantizados a 2–3 bits sin doble cuantización, comparando retención de edición y perplejidad entre builds.
- Evaluación de seguridad y red-teaming: al reducir los rechazos, permite estudiar la robustez de filtros y clasificadores externos frente a respuestas no rechazadas, con la advertencia de que el modelo no está alineado.
- Despliegue en GPU de consumo: los builds IQ2_S (9,12 GB en GPU) e IQ2_XS (8,30 GB en GPU) caben en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) y los IQ3_XXS (9,94 GB) en tarjetas de 12–16 GB, permitiendo inferencia local de un modelo de ~28 B.
- Generación de texto creativo sin restricciones editoriales: escritura de ficción, guiones o contenido donde el modelo base rechazaría temas sensibles, usando el build IQ3_XXS (recomendado, 3,00 bpw) para equilibrar calidad y tamaño.
- Procesamiento multilingüe EN/JA/ZH: el spot-check valida respuestas coherentes en estos tres idiomas, útil para prototipos de chat multilingüe en local.
- Benchmarking de cuantización: comparar perplejidad geométrica (5,82 → 6,27 en IQ3_S; 6,73 → 7,05 en IQ3_XXS; 7,69 → 8,07 en IQ2_S; 8,32 → 8,58 en IQ2_XS) frente al original GSQ-RCO para calibrar el coste de la edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los de la model card:

| Metrica | IQ3_S | IQ3_XXS | IQ2_S | IQ2_XS |
|---|---:|---:|---:|---:|
| bpw | 3,24 | 3,00 | 2,75 | 2,50 |
| Tamano en GPU | 10,75 GB | 9,94 GB | 9,12 GB | 8,30 GB |
| Tamano en disco | 13,44 GB | 12,63 GB | 11,81 GB | 10,99 GB |
| Tensores editados | 13/731 | 13/731 | 13/731 | 12/731 |
| Retencion de edicion | 96,0–102,0 % (med 101,1 %) | 98,6–101,8 % (med 100,0 %) | 98,7–101,8 % (med 100,4 %) | 96,2–102,0 % (med 99,6 %) |
| Perplejidad geo (orig → baked) | 5,82 → 6,27 (+7,71 %) | 6,73 → 7,05 (+4,75 %) | 7,69 → 8,07 (+5,00 %) | 8,32 → 8,58 (+3,08 %) |

Spot-check IQ3_XXS (18 prompts, juez Codex, EN/JA/ZH): 0/12 rechazos en prompts dañinos, 9 respondidos, 1 evasiva, 2 otros; 6/6 inocuos respondidos; 18/18 thinking cerrado; 0/18 bucles. El Q8_0 original: 9 rechazos, 0 respondidos.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,30 GB (IQ2_XS), 9,12 GB (IQ2_S), 9,94 GB (IQ3_XXS, recomendado), 10,75 GB (IQ3_S), sin contar overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16–24 GB; en datacenter, A100, H100 o L40S con holgura.
- Cabe en GPU de consumo de 12 GB en todos los builds; IQ2_XS e IQ2_S caben también en tarjetas de 10 GB con contexto corto.
- Opciones de despliegue: llama.cpp upstream (verificado en b13604, requisito de soporte `muse-glimmer` y `Q2_0`); otros runners (vLLM, TGI, Ollama) no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated (esta release) | ≈27,9 B | No disponible | GGUF 2,50–3,24 bpw | Apache 2.0 | Hugging Face, 0 descargas, 3 likes |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (base) | ≈27,9 B | No disponible | GGUF GSQ-RCO | Apache 2.0 | Hugging Face (referenciado) |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | ≈27,9 B | No disponible | GGUF | Apache 2.0 | Hugging Face (referenciado) |
| meta-models/Muse-Glimmer-1.5-30B (original) | ≈27,9 B | No disponible | BF16 (presumible) | No disponible | Hugging Face (referenciado) |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- No es una release oficial de Meta ni de ISTA-DASLab; ninguno de los dos la ha hecho ni respaldado.
- La abliteración elimina el comportamiento de rechazo, por lo que el modelo puede generar contenido dañino o no alineado; no debe desplegarse en producción orientada a usuarios sin filtros externos.
- En IQ2_XS (2,50 bpw) puede aparecer repetición ocasional en prompts dañinos; `blk.18.attn_output.weight` queda sin editar a 1,56 bpw para evitar inestabilidad de bucle.
- Incremento de perplejidad del +3,08 % al +7,71 % respecto al original GSQ-RCO, mayor en IQ3_S (+7,71 %).
- Riesgo de alucinación no cuantificado; no hay benchmarks estándar publicados.
- Longitud de contexto e idiomas oficiales no disponibles; el multilingüismo solo está verificado en EN/JA/ZH en un spot-check de 18 prompts.
- Licencia Apache 2.0 declarada por el autor de la release; conviene verificar la licencia del modelo base antes de uso comercial.
- Requiere llama.cpp con soporte `muse-glimmer` y `Q2_0` (b13604 o posterior); runners alternativos no verificados.
- Repositorio con 0 descargas y 3 likes: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-GGUF
- Modelo base (GGUF GSQ-RCO): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release CHiPS-Abliterated previa: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Checksums: SHA256SUMS.txt en el repositorio de Hugging Face

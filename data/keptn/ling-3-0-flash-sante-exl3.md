# keptn/ling-3.0-flash-sante-exl3

## Resumen

Ling-3.0-flash-Sante KTQ-v1 es una cuantización de precisión mixta del modelo inclusionAI/Ling-3.0-flash-Sante, publicada por el usuario keptn en Hugging Face. No es un modelo entrenado desde cero, sino una conversión de pesos orientada a inferencia local y en servidor sobre GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB), mediante el runtime Radiance y el plugin radiance-ktq. El modelo base emplea la arquitectura BailingMoeV3, con 42 capas (35 de atención lineal KDA y 7 de MLA con KV comprimido), 512 expertos enrutados con top-8 activos y 262.144 tokens de contexto nativo.

El interés de esta ficha reside en que demuestra una de las primeras cadenas de cuantización funcionales del ecosistema AMD ROCm/RDNA 4 fuera de los entornos CUDA habituales, incorporando decodificación especulativa nativa mediante un borrador MTP de una capa (blk.42). La cuantización se llama KTQ-v1 (Knapsack Trellis Quant) y aplica asignación dinámica por programación de mochila con Hessianos ponderados por router sobre las capas MoE, con objetivos de precisión desde K2,75 hasta K6,0 bits.

El modelo está marcado como orientado a dominio clínico por su origen (Sante), pero el autor advierte explícitamente de que no está validado clínicamente ni debe usarse para decisiones médicas. La licencia es MIT, lo que facilita su uso comercial, siempre que se asuman las limitaciones de calidad derivadas de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (transformer híbrido con atención lineal KDA + MLA comprimida) |
| Parametros totales | no disponible (pesos cuantizados entre 2,75 y 6,0 bits por bloque) |
| Parametros activos | top-8 de 512 expertos enrutados (MoE) |
| Longitud de contexto | 262.144 tokens (nativo del modelo base) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), con objetivos de bits por capa entre K2,75 y K6,0, mezcla de precisión con Hessianos ponderados por router |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato nativo de Radiance); repo de 275,4 GB en total, con ficheros individuales desde 54,44 GiB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia BailingMoeV3: un transformador MoE de 42 capas en el que 35 capas usan atención lineal KDA (Kernel Decoupled Attention) y solo 7 usan MLA con KV comprimido, lo que reduce enormemente el coste de memoria de la caché KV (9,00 KiB por token en BF16). El MoE tiene 512 expertos enrutados con top-8 activos. Ling-3.0-flash-Sante es una variante orientada a dominio clínico del modelo base Ling-3.0-flash, aunque los detalles exactos del conjunto de entrenamiento, número de tokens vistos y composición del dataset no están disponibles en la información publicada.

La contribución específica de este repositorio es la cuantización. KTQ-v1 es una cuantización trellis de precisión mixta en la que la asignación de bits por capa y proyección se resuelve mediante programación dinámica del tipo knapsack, usando Hessianos de `H_down` ponderados por el router para asignar más bits a los expertos más consultados. Los rangos de precisión efectivos van de K2,75 a K6,0 bits por peso, con los expertos compartidos y el tronco denso fijados a K6,0. El paquete incluye además un drafter especulativo MTP de una capa (blk.42) con 66,2 % de aceptación a 3 tokens, lo que acelera la decodificación 1,87x respecto a MTP-0. No hay indicios de RLHF o DPO adicional aplicado por keptn sobre el modelo base.

## Capacidades

- Generación de texto de dominio general y clínico (heredadas del modelo base Sante).
- Razonamiento y contexto largo, con ventana nativa de 262.144 tokens.
- MoE de 512 expertos con top-8, lo que reduce cómputo activo por token.
- Decodificación especulativa nativa mediante drafter MTP de una capa incluido en el paquete.
- Atención lineal KDA en 35 de las 42 capas, lo que permite contextos muy largos con caché KV reducida.
- Soporte de cuantización de precisión mixta (KTQ-v1) con distintos niveles de calidad/VRAM según el fichero.
- No dispone de capacidad de visión (el modelo base es text-only).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia local de dominio clínico (investigación): desplegar el modelo en un servidor con 2x Radeon AI PRO R9700 (32 GiB cada una) usando el fichero `m350.rad` y exponer una API compatible con WARP/OpenAI para experimentación con corpus médicos en un entorno controlado, con la advertencia de que no es una herramienta clínica.
- Investigación sobre atención lineal en contextos de hasta 262k tokens: usar los ficheros m450 o m500 como objeto de estudio para medir la degradación de calidad frente a BF16 con la métrica `med_eval_v1` y `eval160` documentada por el autor.
- Evaluación de cuantización de precisión mixta en MoE: el paquete incluye recetas (m350, m375, m450, m500) que permiten reproducir el ladder de KL entre niveles y validar métodos de asignación tipo knapsack con Hessianos.
- Generación asistida en pipelines de investigación biomédica: usar el modelo como generador de borradores para resúmenes de literatura o extracción estructurada de información, siempre con revisión humana y sin uso diagnóstico.
- Referencia de implementación de decodificación especulativa en ROCm: el drafter MTP-3 incluido y las métricas de aceptación (66,2 %) sirven como caso de estudio para ingeniería de motores de inferencia en GPUs AMD.
- Benchmarking de hardware AMD RDNA 4: los parámetros de configuración publicados (max-num-batched-tokens 2048, kernels libr4d_bailing, etc.) permiten construir comparativas de rendimiento frente a GPUs NVIDIA en tareas de generación de texto con contexto largo.
- Prototipado de agentes conversacionales multi-turno con contexto muy largo: la caché KV comprimida (9 KiB/token en BF16) permite mantener sesiones de 131k tokens con `max-num-seqs: 8` en 2x 32 GiB, adecuado para chat prolongado con documentos extensos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 (KL divergence y Top-1 match) y de throughput en Radeon AI PRO R9700. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

| Fichero | Tamano | med_eval_v1 KL (Top-1) | eval160 KL (Top-1) | Decode 300 W |
|---|---:|---:|---:|---:|
| m350.rad | 54,44 GiB | 0,01555 (94,85 %) | 0,02653 (94,59 %) | 227,3 t/s (TP2) |
| m375.rad | 57,96 GiB | 0,01200 (95,60 %) | 0,02173 (95,30 %) | no medido |
| m450.rad | 68,51 GiB | 0,00736 (96,51 %) | 0,01421 (96,40 %) | no medido |
| m500.rad | 75,55 GiB | 0,00666 (96,94 %) | 0,01233 (96,88 %) | no medido |

Métricas adicionales del autor: 578,0 t/s combinado a `c=8` con MTP-3, prefill de 6.844 t/s a 2k y 3.868 t/s a 64k en 2x R9700. La aceptación del drafter MTP-3 es del 66,2 %.

## Requisitos de hardware

- VRAM estimada: 54,44 GiB (m350) hasta 75,55 GiB (m500) por fichero; con tensor parallel TP2 se reparte entre dos tarjetas, con TP4 entre cuatro.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB; también compatibles con TP4 en 4x 24 GiB o 4x 32 GiB según el autor.
- Configuración mínima documentada: 2x 32 GiB (TP2) para m350 en VRAM pura con 291.872 tokens KV BF16 (2,2 sesiones completas de 131k con `max-num-seqs: 8`); m375 cabe en 2x 32 GiB hasta 65.536 de contexto; para 131k+ con m375 se recomienda `expert_tiered` con 2.048 MiB de host-pool.
- ¿Cabe en GPU de consumo? No: el fichero más pequeño ocupa 54,44 GiB, por encima de GPUs consumer de 24 GiB. Requiere al menos dos tarjetas profesionales de 32 GiB o su equivalente.
- Opciones de despliegue: runtime Radiance con plugin radiance-ktq (versión ktq-2.9.0-r0.6.10 o superior) y kernels `libr4d_bailing,libr4d,libavx,ktqi,spechub`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 227,3 t/s a b=1 con MTP-3 en TP2 300 W; 578,0 t/s a c=8; prefill de 6.844 t/s a 2k y 3.868 t/s a 64k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| inclusionAI/Ling-3.0-flash-Sante (BF16 original) | no disponible | 262.144 | MIT (según repo derivado) | Hugging Face |
| keptn/ling-3.0-flash-sante-exl3 (m350, este repo) | cuantizado KTQ-v1 | 262.144 | MIT | Hugging Face |
| keptn/ling-3.0-flash-sante-exl3 (m500) | cuantizado KTQ-v1 | 262.144 | MIT | Hugging Face |

No se dispone de datos de modelos alternativos comparables de la misma categoría (cuantizaciones de Ling-3.0-flash-Sante para ROCm) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni está validado clínicamente: no usar para diagnóstico, tratamiento, triaje, prescripción ni decisión sanitaria alguna.
- Riesgo elevado de alucinación: los LLM generan errores plausibles (dosis incorrectas, citas inventadas, contraindicaciones omitidas); la cuantización añade aproximación adicional frente a BF16.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque hereda los sesgos del modelo base.
- Idiomas soportados no documentados.
- Licencia MIT, lo que permite uso comercial, pero el autor exige responsabilidad total del usuario y no ofrece garantía alguna.
- Dependencia de un runtime propietario-específico (Radiance) y de un plugin (radiance-ktq) fuera de los ecosistemas habituales (vLLM, llama.cpp, Transformers).
- La cuantización KTQ-v1 introductión aproximaciones medibles (pérdida de 3 a 5 puntos porcentuales de Top-1 match en m350 frente a BF16).
- El repo tiene 275,4 GB en total por contener varios ficheros; es necesario seleccionar el fichero adecuado al hardware disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Radiance (runtime): https://codeberg.org/StillDeadcode/radiance
- radiance-ktq (plugin): https://codeberg.org/keptn42/radiance-ktq
- Configuración de ejemplo TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Fichero m350: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3/blob/main/ling-3.0-flash-sante-ktq-v1-m350.rad
- Fichero m375: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3/blob/main/ling-3.0-flash-sante-ktq-v1-m375.rad
- Fichero m450: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3/blob/main/ling-3.0-flash-sante-ktq-v1-m450.rad
- Fichero m500: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3/blob/main/ling-3.0-flash-sante-ktq-v1-m500.rad

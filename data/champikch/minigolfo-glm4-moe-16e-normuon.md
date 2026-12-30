# Champikch/minigolfo-glm4-moe-16e-normuon

## Resumen

minigolfo-glm4-moe-16e-normuon es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por Champikch para la categoría Minigolfo del proyecto Parámetro Golfo (CervantesLabs). Emplea la arquitectura `Glm4MoeForCausalLM` nativa de `transformers`, con 12 capas MoE de dimensión 512, 16 expertos enrutados con selección top-2 más un experto compartido, y atención con GQA 8/2 y QK-Norm.

El modelo tiene 176.797.696 parámetros totales, de los cuales 44.677.120 están activos por token. Está entrenado sobre el dataset `rubenfb23/parametro-golfo-train` con 960.000 filas y 960,0 M tokens, con una longitud de contexto de 1.000 tokens. Soporta cuatro idiomas: español, catalán, gallego y euskera, e incorpora el tokenizador oficial `spanislm-16k-baseline`.

Su relevancia radica en ser un modelo pequeño y de código abierto (licencia Apache 2.0) entrenado con el optimizador NorMuon y balanceo de carga sin pérdida auxiliar, lo que lo convierte en un caso de estudio técnico para entrenamiento eficiente de MoE en lenguas ibéricas. El repositorio ocupa 3,5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glm4MoeForCausalLM (transformer MoE) |
| Parametros totales | 176.797.696 |
| Parametros activos | 44.677.120 |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 12 capas MoE, `d=512`, `h_moe=512`, 16 expertos enrutados top-2 más 1 compartido, GQA 8/2, QK-Norm, embeddings compartidos e inicialización residual `0,02/sqrt(2L)`.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 12 capas con dimensión de modelo 512 y dimensión de experto 512. El enrutado utiliza 16 expertos con top-2 por token más un experto compartido. El balanceo de carga se realiza sin pérdida auxiliar: se emplea un `e_score_correction_bias` dinámico en FP32 con `gamma=1e-3` hasta el 70 % del entrenamiento y un decaimiento lineal a 0 en el 80 %, con enrutado en FP32. La atención usa GQA con ratio 8/2 y QK-Norm.

El entrenamiento se hizo desde cero sobre el dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con 960.000 filas en orden estricto y 960,0 M tokens, con contexto de 1.000. Se utilizó el optimizador NorMuon (NS5 con normalización por fila) en las matrices 2D ocultas y AdamW en embeddings, router y normas, con recorte de gradiente desacoplado. El cómputo `F_tri` sobre parámetros activos es de `2,928e17` (`6ND` activos = `2,573e17`, `NS5` sobre todos los expertos = `3,437e16`, `F_tri + NS5 = 3,271e17`). No se menciona uso de RLHF ni DPO. El tokenizador es `spanislm-16k-baseline`.

## Capacidades

- Generación de texto autorregresiva en español, catalán, gallego y euskera.
- Modelo de lenguaje causal base: no se documenta fine-tuning para instrucciones, chat ni tool calling.
- Soporte multilingüe limitado a las cuatro lenguas indicadas en la model card.
- Capacidad de enrutado MoE eficiente: solo 44.677.120 parámetros activos por token.
- No se documentan capacidades de visión, audio, agentes, function calling ni modo de razonamiento explícito.

## Casos de uso

- Modelado de lenguaje y evaluación de perplejidad en lenguas ibéricas: adecuado para medir BPB/perplejidad en es, ca, gl y eu con el benchmark `spanislm_bpb_heldout`, dado que su contexto de 1.000 tokens y su entrenamiento desde cero lo hacen útil como referencia base.
- Fine-tuning para tareas downstream en español o catalán: el tamaño reducido (176,8 M parámetros totales, 44,7 M activos) permite ajustar en una única GPU consumer con margen de memoria.
- Experimentación en investigación de arquitecturas MoE: el uso de NorMuon y balanceo sin pérdida auxiliar con `e_score_correction_bias` lo convierte en un banco de pruebas reproducible con la librería `transformers` estándar, sin `trust_remote_code`.
- Generación de texto corto y completado en aplicaciones de bajo presupuesto: contexto de 1.000 tokens es suficiente para títulos, resúmenes breves o continuaciones en entornos sin GPU dedicada.
- Educación y docencia sobre modelos de lenguaje: la transparencia del proceso de entrenamiento (checkpoints `ck_010` a `ck_100` con curvas BPB) permite explicar cómo evoluciona la pérdida durante el entrenamiento de un MoE.
- Prototipado de pipelines de tokenización en lenguas minoritarias: el tokenizador `spanislm-16k-baseline` y las métricas por idioma (ES, CA, GL, EU) permiten comparar tokenizadores alternativos.

## Benchmarks y rendimiento

Resultados de evaluación con `spanislm_bpb_heldout` v1.2 (BPB, bits por byte, menor es mejor):

| Checkpoint | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 96,0 M | 1,1944 | 1,3480 | 1,4171 | 1,5622 | 1,3432 |
| ck_025 | 240,0 M | 1,0878 | 1,2236 | 1,2809 | 1,4143 | 1,2189 |
| ck_050 | 480,0 M | 1,0185 | 1,1385 | 1,1991 | 1,3189 | 1,1387 |
| ck_075 | 720,0 M | 0,9682 | 1,0744 | 1,1384 | 1,2433 | 1,0785 |
| ck_100 | 960,0 M | 0,9391 | 1,0421 | 1,1003 | 1,2028 | 1,0447 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 350-400 MB solo para pesos (176,8 M parámetros × 2 bytes), más overhead de activaciones y caché KV; el repo completo en safetensors ocupa 3,5 GB, lo que sugiere pesos en mayor precisión o múltiples checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, RTX 3090) con holgura amplia; también funciona en GPU de gama baja (GTX 1650 4 GB) y en CPU.
- Cabe sin problemas en GPU consumer y en entornos de CPU con cuantización a int8/int4 (no se proporcionan cuantizaciones oficiales).
- Opciones de despliegue: `transformers` (nativo, sin `trust_remote_code`); compatible con vLLM, TGI y llama.cpp/GGUF mediante conversión (no se documenta soporte oficial de cuantizaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-glm4-moe-16e-normuon | 176,8 M totales / 44,7 M activos | 1.000 | BPB ponderado 1,0447 (heldout v1.2) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (1.000 tokens): no apto para conversaciones multi-turno largas, RAG con documentos extensos ni razonamiento de cadena larga.
- Modelo base entrenado desde cero: no se documenta alineación con instrucciones ni ajuste con RLHF/DPO, por lo que la calidad de chat probablemente sea reducida.
- Riesgo de alucinación en lenguajes naturales: sin verificación factual en el entrenamiento descrito.
- Cobertura lingüística restringida a es, ca, gl y eu; no hay indicación de rendimiento en inglés u otros idiomas.
- El euskera presenta el peor BPB (1,2028) de los cuatro idiomas, lo que sugiere menor calidad relativa.
- Las métricas publicadas son BPB sobre un benchmark propio (`spanislm_bpb_heldout` v1.2), sin validación externa contra benchmarks estándar.
- Aunque la licencia es Apache 2.0, que permite uso comercial, el autor no documenta garantías de calidad ni soporte; el uso en producción debe evaluarse caso por caso.
- El número de descargas y likes es 0, y la model card está recién publicada: no hay evidencia de adopción comunitaria ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Champikch/minigolfo-glm4-moe-16e-normuon
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio del proyecto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo

# eidonix/Muse-Glimmer-1.5-30B-BVT-6.00bpw

## Resumen

Muse-Glimmer-1.5-30B-BVT-6.00bpw es una cuantización estática de posentrenamiento (PTQ, sin pasos de QAD) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario eidonix. Utiliza el esquema Blackwell Vector Trellis (BVT) en configuración dual-plane PAIR8K con formato E4M3 y un presupuesto efectivo de 6,00 bpw, lo que reduce los pesos lineales de texto cuantizados a 18,88 GB (7,07 GB menos que la referencia MXFP8 de 8,25 bpw).

El modelo resuelve el problema del coste de memoria y de ancho de banda de un modelo multimodal de 30B (23.488.920.992 parámetros según los metadatos del Hub) orientado a tareas image-text-to-text, manteniendo los tensores no cuantizados (embeddings, lm_head, normas y los 806 tensores del vision_tower y del multi_modal_projector) en BF16 bit-exacto. Es relevante porque ofrece, según la model card, una fidelidad frente al profesor BF16 superior a la de la variante QAD NVFP4 del autor original con solo 0 pasos de QAD, y con un rendimiento de decodificación en GB10 (sm_121a) de 84,6 ms por paso de 52 capas (11,8 tok/s).

La ficha se basa únicamente en la información de la model card y de los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision_tower + multi_modal_projector; detalles internos no disponibles |
| Parámetros totales | 23.488.920.992 (metadatos del Hub); el nombre comercial indica 30B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BVT dual-plane PAIR8K (R600_DUAL2, H128) con activaciones E4M3, 6,0020 bpw efectivos, PTQ estático sin QAD; pesos no lineales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors (librería transformers); repo de 28,1 GB |

## Arquitectura y entrenamiento

Se trata de una cuantización de un modelo base multimodal de meta-models (Muse-Glimmer-1.5-30B, commit 4bc2b4050e6e), no de un modelo entrenado desde cero. El procedimiento es PTQ estático con 0 pasos de QAD: se aplica cuantización Blackwell Vector Trellis (BVT) en modo dual-plane PAIR8K, con una configuración R600_DUAL2 sobre bloques H128, activaciones E4M3 y plegado de ganancia mediante un escalar beta_e. El resultado son 18,88 GB de pesos lineales de texto cuantizados a 6,0020 bpw efectivos. Todos los tensores no cuantizados —embeddings, lm_head, normas y los 806 tensores del vision_tower y del multi_modal_projector— se conservan bit-exactos en BF16.

La calibración se realizó sobre el dataset eidonix/eidocal-ptq (v1.1.0, mix_E, 1.043.476 tokens, con 0 BOS ausentes en posición 0, 0 BOS en mitad de secuencia y 0 fugas de padding), usando trazas on-policy públicas de eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b. La evaluación de calidad se hace con KLD exacta en FP64 sobre un vocabulario de 202.048 tokens frente al profesor BF16 congelado (self-KL = 0,000000, allow_bf16_reduced_precision_reduction = False) bajo cuantización de activaciones H128 + per-32 UE8M0/E4M3. Se verificó un round-trip bit-exacto (diferencia máxima absoluta 0,0) en las capas L00, L25 y L51, y se publica el SHA-256 de codebook_lut_u16 (4577dd925de45084fc0885bfc42762ebdeeb4ca0e9489630bc1db2ea4ee1cede) junto con SHA256SUMS.txt.

## Capacidades

- Generación de texto conversacional y multimodal image-text-to-text (pipeline declarado: image-text-to-text).
- Razonamiento y comprensión de imágenes mediante el vision_tower y el multi_modal_projector, conservados en BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en el Hub).
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Cuantización orientada a hardware Blackwell (sm_121a) con activaciones MXFP8/E4M3 y kernels propios en el repositorio eidonix-ai/bvt.

## Casos de uso

- Despliegue en servidores Blackwell con memoria limitada: los 18,88 GB de pesos lineales cuantizados permiten cargar el modelo completo en una GPU con 24 GB o más si el resto de tensores BF16 y el estado de activaciones caben, con un ahorro de 7,07 GB respecto a MXFP8.
- Asistentes multimodales de análisis documental: el soporte image-text-to-text y la conservación bit-exacta del vision_tower permiten procesar capturas, diagramas o documentos escaneados manteniendo la calidad del encoder visual original.
- Inferencia de bajo coste en entornos de producción con presupuesto de ancho de banda: con 11,8 tok/s y 84,6 ms por paso de 52 capas en GB10, es adecuado para cargas interactivas moderadas frente a los 8,0 tok/s de MXFP8.
- Evaluación comparativa de esquemas de cuantización: útil como referencia PTQ sin QAD para medir el impacto de 6,00 bpw frente a NVFP4 (4,50 bpw) y MXFP8 (8,25 bpw) con la misma metodología KLD sobre vocabulario completo de 202.048 tokens.
- Integración vía transformers: al publicarse en formato safetensors con library_name transformers y etiqueta endpoints_compatible, puede servirse en pipelines estándar de la librería sin recompilación ni kernel externo obligatorio.
- Experimentos de investigación sobre plegado de escalas y codebooks: el codebook_lut_u16 con SHA-256 y los checksums permiten reproducir el proceso en otros modelos de la familia Muse-Glimmer.

## Benchmarks y rendimiento

| Modelo | bpw efectivo | Tamaño lineal cuantizado | Decodificación 52L GB10 (sm_121a) | KLD OOD-15 (Top-1) | KLD EidoCal dev_384 (Top-1) | KLD EidoCal confirm_1152 SEALED (Top-1) |
|---|---:|---:|---:|---:|---:|---:|
| Meta QAD NVFP4 (con QAD) | 4,50 | 14,15 GB | 75,9 ms (13,2 tok/s) | 0,065270 (91,96 %) | 0,040756 (94,00 %) | 0,041548 (93,84 %) |
| BVT 4,50 bpw DP (0 QAD) | 4,501 | 14,16 GB | 66,4 ms (15,1 tok/s, 1,14× NVFP4) | 0,032599 (94,20 %) | 0,022509 (95,51 %) | 0,023398 (95,45 %) |
| Este modelo (BVT 6,00 bpw, 0 QAD) | 6,002 | 18,88 GB | 84,6 ms (11,8 tok/s, 1,47× FP8) | 0,013463 (96,34 %) | 0,008545 (97,22 %) | 0,008848 (97,23 %) |
| MXFP8 W8A8 de hardware (referencia FP8) | 8,25 | 25,95 GB | 124,5 ms (8,0 tok/s) | 0,011474 (96,57 %) | 0,007842 (97,31 %) | 0,008233 (97,33 %) |

Los valores de KLD se calcularon en FP64 sobre 202.048 tokens de vocabulario frente al profesor BF16 congelado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos lineales de texto cuantizados ocupan 18,88 GB; a ello se suman los tensores embeddings, lm_head, normas, vision_tower y multi_modal_projector en BF16 (tamaño exacto no disponible), por lo que el total en memoria supera los 19 GB. El repositorio pesa 28,1 GB en disco.
- GPU recomendadas: hardware Blackwell con sm_121a (el autor reporta GB10). El esquema BVT y las activaciones E4M3/MXFP8 están diseñados para esa generación; el soporte en otras arquitecturas no está documentado.
- Cabe en tarjetas de consumo de 24 GB o superiores (por ejemplo, RTX 4090 de 24 GB) solo si el total de tensores BF16 adicionales cabe en el margen; con 24 GB el margen es muy estrecho. No es viable en tarjetas de 16 GB o menos.
- Opciones de despliegue: la model card apunta a transformers. No se mencionan vLLM, llama.cpp, Ollama, TGI ni exportaciones GGUF; los kernels de referencia están en el repositorio eidonix-ai/bvt.
- Latencia y throughput: 84,6 ms por paso de decodificación en 52 capas sobre GB10 (sm_121a), equivalente a 11,8 tok/s, 1,47× más rápido que la referencia FP8 (124,5 ms, 8,0 tok/s) y 0,89× la velocidad de Meta QAD NVFP4 (75,9 ms).

## Comparativa con modelos similares

| Modelo | bpw / tamaño | Calidad KLD OOD-15 | Velocidad GB10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BVT 6,00 bpw) | 6,002 bpw / 18,88 GB | 0,013463 | 11,8 tok/s | Apache-2.0 | Hugging Face, transformers |
| BVT 4,50 bpw DP | 4,501 bpw / 14,16 GB | 0,032599 | 15,1 tok/s | Apache-2.0 | Mismo autor (según comparativa de la model card) |
| Meta QAD NVFP4 | 4,50 bpw / 14,15 GB | 0,065270 | 13,2 tok/s | No disponible | Referencia del autor original |
| MXFP8 W8A8 | 8,25 bpw / 25,95 GB | 0,011474 | 8,0 tok/s | No disponible | Referencia de hardware |

Frente al modelo base sin cuantizar (BF16) no hay datos publicados en la información disponible; la comparativa de la model card solo usa el profesor BF16 como referencia de KLD.

## Limitaciones y advertencias

- Es una cuantización de terceros (autor eidonix), no una versión oficial de meta-models; la validación se limita a la model card.
- La calidad se evalúa únicamente con KLD frente al profesor BF16 en tres conjuntos; no hay benchmarks de tareas (razonamiento, código, matemáticas) publicados, por lo que no puede garantizarse el rendimiento en tareas concretas.
- El esquema BVT y las activaciones E4M3/H128 están orientados a Blackwell (sm_121a); su comportamiento en Ampere, Ada u otras generaciones no está documentado y puede degradarse o no funcionar.
- Los idiomas soportados no están declarados; debe verificarse contra la model card del modelo base antes de usarlo en producción multilingüe.
- Riesgo de alucinación: inherente al modelo base; la cuantización añade una fuente adicional de error (KLD no nulo), especialmente observable en el conjunto OOD-15.
- La cuantización no cubre embeddings ni lm_head, que permanecen en BF16: el consumo total de memoria es sensiblemente mayor que los 18,88 GB de pesos cuantizados.
- Licencia Apache-2.0, alineada con el modelo base, pero la model card no detalla restricciones adicionales; para uso comercial conviene revisar también la licencia del base_model en meta-models/Muse-Glimmer-1.5-30B.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-6.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Trazas on-policy de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b
- Repositorio de codec y kernels BVT: https://github.com/eidonix-ai/bvt

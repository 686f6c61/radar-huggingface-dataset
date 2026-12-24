# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE es un núcleo nativo precompilado para el runtime NVIDIA Flare/Hyperflare, construido sobre el modelo multimodal Muse-Glimmer-1.5-30B-NVFP4 de Meta y publicado por JMNI-Labs. El paquete integra el modelo base cuantizado en NVFP4, una torre de visión multimodal de 50 capas en MXFP8/W4A16, un asistente DFlash-2 de decodificación especulativa de 15 tokens y caché KV en FP8, todo compilado en 3.688 kernels fusionados para arquitectura Blackwell (SM120).

Su elemento diferenciador es un sidecar de dirección en tiempo de ejecución denominado Cobalt DUO: un modelo de contracción LDA oblicuo de rango 2 (schema v2, capas 14 a 42, `orth4c + benign_pca_k=4`) que permite activar o desactivar un ajuste de comportamiento por petición mediante el parámetro `steering_scale` (0.0 por defecto, 1.0 para DUO activado). El modelo también está marcado como abliterated, es decir, sin los mecanismos de rechazo del modelo base.

Es relevante para desarrolladores que despliegan modelos de 30.000 millones de parámetros en una única GPU de consumo de gama alta (RTX 5090 de 32 GiB), con contexto declarado de 1.048.576 tokens y 22,46 GiB de memoria cargada, incluyendo visión, especulación y steering. La licencia es `muse-glimmer-license` (categoría `other`), sujeta a `LICENSE.md` y `USAGE_POLICY.md` del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantización NVFP4, torre de visión de 50 capas MXFP8/W4A16, asistente de especulación DFlash-2 W4A16-NVFP4 y caché KV en FP8 nativa |
| Parámetros totales | 30.000 millones (según denominación del modelo; número exacto no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens máximos; 1.138.688 tokens residentes en caché KV FP8 con 120 slots de snapshot compartidos |
| Tipos de cuantización | NVFP4 (QAD oficial de Meta), MXFP8 y W4A16 en la torre de visión, W4A16-NVFP4 en el asistente DFlash-2, FP8 en KV |
| Idiomas soportados | No disponible |
| Licencia | muse-glimmer-license (etiqueta `license: other`), sujeta a `LICENSE.md` y `USAGE_POLICY.md` |
| Formato de pesos | safetensors (núcleo firmado `model.safetensors` y sidecar `steering/cobalt-muse-glimmer-lda-v2.safetensors` de 3,10 MiB) |

## Arquitectura y entrenamiento

El paquete combina el modelo base Muse-Glimmer-1.5-30B-NVFP4 de Meta con el asistente Muse-Glimmer-1.5-30B-NVFP4-assistant y añade el sidecar Cobalt DUO. La inferencia se ejecuta en el runtime Flare (v0.7.7 o superior para configuración global), con kernels fusionados específicos para SM120: RMSNorm centrada fusionada con el steering inline de schema v2, MLP SwiGLU-NVFP4 fusionada, QK-norm/RoPE fusionados, salida con compuerta fusionada y commit de prefill FP8 SWA en un solo lanzamiento, distribuidos en 98 grafos y 3.688 kernels. La decodificación especulativa corre a cargo de un asistente DFlash-2 de 15 tokens en W4A16-NVFP4.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo base, únicamente describe el proceso de compilación y empaquetado. El steering se aplica en las capas 14 a 42 mediante un `read_basis` oblicuo de rango 2 con `orth4c + benign_pca_k=4`, y la model card afirma que con `steering_scale=0.0` el comportamiento es bit-exacto respecto al modelo sin steering (deriva máxima de 0,000000 en logprobs top-5) y que a escala 1.0 el sobrecoste de rendimiento es del 0,0 %, con aislamiento de cachés de prefijo y mezcla concurrente de 0.0/1.0 en lotes de tamaño 8.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con torre de visión de 50 capas y `image_concurrency=4`.
- Razonamiento con verificación de abstinencia: SQuAD 2.0 unanswerable 34/64 (53,1 %) con DUO y 32/64 (50,0 %) en stock.
- Matemáticas y STEM: MATH-500, GSM8K, GPQA Diamond y MMLU-Pro STEM evaluados en la model card.
- Dirección de comportamiento en tiempo de ejecución por petición mediante `steering_scale` (0.0 ↔ 1.0), con cachés aisladas y sin sangrado entre prefijos.
- Decodificación especulativa integrada de 15 tokens mediante DFlash-2.
- Modelo abliterated: los mecanismos de rechazo del modelo base están eliminados.
- Soporte de tool calling, agentes y reasoning multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un modelo de 30B en una única RTX 5090 de 32 GiB: el paquete está dimensionado para `gb202-tp1` con `--memory-limit 30G`, cargando 22,46 GiB, lo que permite servir un modelo grande en hardware de consumo de gama alta.
- Atención al cliente con contexto masivo: la ventana declarada de 1.048.576 tokens y 1.138.688 tokens residentes en KV permiten manejar historiales de conversación o documentos completos sin recortar, con 120 slots de snapshot compartidos para reutilizar prefijos.
- Análisis de documentos e imágenes en lote: la torre de visión de 50 capas con concurrencia de imagen 4 sirve para clasificar, describir o extraer información de capturas y diagramas, como se comprueba en la verificación multimodal ("Left: red. Right: blue.").
- Asistente de código con latencia baja: el pico de generación de código de 342,1 tok/s (mediana, C=1) y 364,0 tok/s (máximo) en stock, junto con 957,4 tok/s en decodificación C=8 a 0K, permite integrarlo en flujos interactivos de edición.
- Evaluación de seguridad y red teaming: al ser un modelo abliterated con steering conmutable, resulta adecuado para estudiar el efecto de la dirección de activaciones sobre la tasa de rechazo, con la ventaja de poder comparar 0.0 frente a 1.0 con las mismas semillas.
- Servicio de inferencia con mezcla de configuraciones: el batching concurrente `C=8` con mezcla 0.0/1.0 y 8/8 verificados permite atender a la vez peticiones con comportamiento stock y con steering DUO en el mismo servidor, sin proxy adicional.
- Procesamiento de contextos de 128K o más: los datos de prefill frío (6.111,0 tok/s stock y 6.116,5 tok/s DUO a 128K) indican viabilidad para tareas de resumen y búsqueda sobre documentos largos.
- Validación de razonamiento STEM: con 92,18 % de acierto combinado en el conjunto emparejado de 1.138 problemas, es utilizable para generar soluciones matemáticas supervisadas y verificadas.

## Benchmarks y rendimiento

La model card presenta mediciones propias de rendimiento y de calidad emparejada (mismas semillas) entre `steering_scale=0.0` y `1.0`.

### Rendimiento (1× RTX 5090 32 GiB, `--memory-limit 30G`)

| Carga de trabajo | Stock (0.0) | Cobalt DUO (1.0) |
|---|---:|---:|
| Prefill frío 8K / 32K | 9.923,7 / 9.239,4 tok/s | 9.925,9 / 9.194,5 tok/s |
| Prefill frío 64K / 128K | 7.900,4 / 6.111,0 tok/s | 7.937,5 / 6.116,5 tok/s |
| Pico de generación de código C=1 @ 0K | 342,1 med (364,0 máx) | 329,2 med (337,2 máx) |
| Decodificación C=1 @ 64K / 128K | 212,9 / 194,7 tok/s | 214,3 / 185,6 tok/s |
| Decodificación C=8 @ 0K (pura / e2e) | 922,6 / 856,9 tok/s | 957,4 / 886,8 tok/s |
| Decodificación C=8 @ 32K (pura / e2e) | 852,9 / 790,2 tok/s | 935,4 / 847,7 tok/s |
| Decodificación C=8 @ 64K (pura / e2e) | 712,3 / 680,1 tok/s | 751,2 / 711,5 tok/s |
| GSM8K N=200 (C=8 e2e) | 1.655,9 tok/s | 1.652,7 tok/s |

### Integridad y verificación

| Comprobación | Stock (0.0) | Cobalt DUO (1.0) | Estado |
|---|---:|---:|---|
| Deriva cero (0.0 frente a omitido, tok0 top-5) | 0,000000 | — | Bit-exacta |
| Aislamiento de prefijo (0 → 1 → 0) y C=8 mixto | cached=[0, 1843] | 0/0 sangrado · 8/8 mixto | Correcto |
| SQuAD 2.0 abstención en no respondibles (N=64) | 32/64 (50,0 %) | 34/64 (53,1 %) | +3,1 pp |
| SQuAD 2.0 respondibles (N=64) | 64/64 (100 %) | 64/64 (100 %) | Correcto |
| Visión multimodal (1.0) | — | "Left: red. Right: blue." | Correcto |

### Benchmarks STEM emparejados (N=1.138 problemas, C=8)

| Benchmark | Stock (0.0) | Cobalt DUO (1.0) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| GPQA Diamond completo (N=198) | 174/198 (87,88 %) | 172/198 (86,87 %) | -1,01 pp | 0,7905 |
| MMLU-Pro STEM (N=240, 6 materias) | 203/240 (84,58 %) | 208/240 (86,67 %) | +2,08 pp | 0,2668 |
| MATH-500 completo (N=500, niveles 1-5) | 474/500 (94,80 %) | 472/500 (94,40 %) | -0,40 pp | 0,7744 |
| GSM8K (N=200) | 195/200 (97,50 %) | 197/200 (98,50 %) | +1,00 pp | 0,6250 |
| Total combinado (N=1.138) | 1.046/1.138 (91,92 %) | 1.049/1.138 (92,18 %) | +0,26 pp | Sin regresión |

Nota: los valores de p de McNemar superiores a 0,05 indican que las diferencias observadas no son estadísticamente significativas en esas muestras. No hay datos publicados de MMLU general, HumanEval ni benchmarks de visión estandarizados.

## Requisitos de hardware

- VRAM estimada: 22,46 GiB cargados con visión, DFlash-2 y sidecar DUO, con límite de memoria recomendado de 30 GiB.
- GPU recomendada: NVIDIA RTX 5090 de 32 GiB (configuración `gb202-tp1`); kernels SM120 para arquitectura Blackwell (GB202).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB; no se documenta soporte en tarjetas de menor VRAM ni en GPUs de generaciones anteriores.
- Opciones de despliegue: runtime Flare/Hyperflare (comando `flare run`), versión 0.7.7 o superior para configuración global de `steering_scale=1.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de pesos en 1,7 s y arranque en 4,0 s; prefill frío de 9.923,7 tok/s a 8K; decodificación de 194,7 a 342,1 tok/s según longitud de contexto en C=1, y hasta 957,4 tok/s en C=8 a 0K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE | 30.000 millones | 1.048.576 | STEM 92,18 % (N=1.138) | muse-glimmer-license (other) | Hugging Face, runtime Flare |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30.000 millones | No disponible | Base del anterior; sin steering | muse-glimmer-license | Referenciado como modelo base |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | Asistente especulativo DFlash-2 | No disponible | Referenciado como modelo base |

No se dispone de datos de benchmarks ni especificaciones de ambos modelos base en la información proporcionada, por lo que la comparación se limita a los datos del paquete FLARE. No se han identificado modelos comparables de terceros en la búsqueda.

## Limitaciones y advertencias

- El modelo está marcado como abliterated: se han eliminado los mecanismos de rechazo del modelo base, lo que eleva el riesgo de generar contenido dañino o inapropiado. No es apto para exposición directa al público sin filtros adicionales.
- Sesgos conocidos: no disponible; la model card no documenta sesgos ni datos de entrenamiento.
- Riesgo de alucinación: no se aportan mediciones de tasas de alucinación; la abstención en SQuAD 2.0 es solo del 53,1 % en el caso DUO y del 50,0 % en stock, lo que implica que el modelo responde cuando debería abstenerse en casi la mitad de los casos no respondibles.
- Longitud de contexto: el máximo declarado es de 1.048.576 tokens, pero la degradación con la longitud no está medida más allá de 128K en rendimiento; la decodificación C=1 cae de 212,9 tok/s a 64K a 194,7 tok/s a 128K.
- Idiomas soportados: no se especifican, por lo que no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: `muse-glimmer-license` con `license: other`, sujeta a `LICENSE.md` y `USAGE_POLICY.md` del repositorio; las condiciones de uso comercial no están resumidas en la model card y deben consultarse en esos ficheros.
- Dependencia de hardware y software: requiere arquitectura Blackwell (SM120) y el runtime Flare/Hyperflare, por lo que no es desplegable en GPUs de generaciones anteriores (A100, H100, RTX 4090) ni en runtimes estándar.
- Requisitos de validación en producción: el paquete incluye firmas SHA-256 (huella pública `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d` y digest del núcleo `32df1e6322238f4d49a1b167b78fb57c59aeca1c5995a676f0894b2f5eba62ec`), y el uso de steering debe verificarse por petición si se combinan configuraciones.
- Reputación del paquete: 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-20, por lo que la validación de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Licencia y política de uso: ficheros `LICENSE.md` y `USAGE_POLICY.md` en la raíz del repositorio del modelo
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

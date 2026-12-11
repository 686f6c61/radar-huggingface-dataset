# abhinand/Qwen4-35B-A3B-RedShift-6bpw

## Resumen

Qwen4-35B-A3B-RedShift-6bpw es una cuantización de alta fidelidad del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario abhinand. Se trata de un transformer de tipo mezcla de expertos (MoE) con 34.856.643.219 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, disenado para tareas de imagen-texto-a-texto (image-text-to-text). El objetivo de esta versión es comprimir el modelo original en BF16 (unos 70 GiB) hasta unos 24-26 GiB, de modo que quepa en una única GPU de 32 GB sin renunciar a una calidad cercana a la referencia.

La innovación principal es el esquema de cuantización RedShift a 6 bits por peso (6bpw) basado en EXL3, que solo cuantiza los expertos enrutados del MoE mientras mantiene en BF16 la atención, los expertos compartidos, el `lm_head` y la torre de visión. Según la model card, esto permite conservar un contexto de 262K a 512K tokens y superar en divergencia KL y en LiveCodeBench v6 a la propia versión oficial en FP8 del modelo base.

Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de ~35B con contexto muy largo en hardware de consumo profesional (AMD R9700 y NVIDIA Blackwell `sm_120`), manteniendo una fidelidad frente a BF16 del 94,8-95,2 % en predicción del siguiente token, con velocidades de decodificación de hasta 317 tok/s en modo greedy y 5.300 tok/s de prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal, cuantización EXL3/QTIP |
| Parametros totales | 34.856.643.219 (~34,9B) |
| Parametros activos | ~3B por token (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 262K–512K tokens (soportado en 32 GB de VRAM) |
| Tipos de cuantizacion | 6bpw EXL3 (expertos enrutados); BF16 en atención, expertos compartidos, lm_head y visión; W8A16 Group-128 INT8 opcional en R9700 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text), lo que implica la presencia de una torre de visión integrada. La arquitectura activa aproximadamente 3.000 millones de parámetros por token sobre un total de casi 35.000 millones, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Incluye una cabeza MTP (multi-token prediction) que en esta cuantización se conserva en el formato FP8 oficial.

Esta versión RedShift no reentrena el modelo: es una cuantización post-entrenamiento. La innovación técnica reside en el esquema de cuantización selectiva: solo los expertos enrutados del MoE se comprimen a 5-6 bits con EXL3, mientras que los componentes sensibles a la precisión (atención, expertos compartidos, `lm_head`, torre de visión) permanecen en BF16 sobre disco. Adicionalmente, las embeddings de entrada se mantienen en RAM del host y la tabla PLE (per-layer embedding) de 19,1 GiB por capa se transmite desde disco, liberando VRAM para el contexto largo. En R9700 se ofrece además una variante W8A16 con cuantización INT8 en grupo de 128 y activaciones de 16 bits. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto y genera respuestas textuales (pipeline image-text-to-text).
- Generación de código: evaluado en LiveCodeBench v6 con un `pass@1` del 56,39 %, lo que confirma competencia sólida en programación.
- Razonamiento matemático: evaluado en MATH-500 y AIME con diferencias no significativas respecto a BF16.
- Tool calling / function calling: evaluado en BFCL v3, con una diferencia de +0,5 puntos frente a BF16 (dentro del intervalo de confianza).
- Comprensión de documentos y gráficos: evaluado en DocVQA y ChartQA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo: soporta ventanas de 262K a 512K tokens en una GPU de 32 GB.
- Modo de decodificación especulativa: la model card menciona DFlash2 (incoai) para decodificación especulativa, con picos de 317 tok/s en greedy.
- Etiquetas think: la model card no las menciona explícitamente para esta versión.

## Casos de uso

- Generación de código en producción: con un `pass@1` del 56,39 % en LiveCodeBench v6 y soporte de tool calling (BFCL v3), puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, ejecutándose en una sola GPU de 32 GB.
- Análisis de documentos técnicos largos: la ventana de 262K-512K tokens permite procesar manuales, informes o bases de código completas en una sola pasada sin chunking, algo crítico para tareas de resumen y extracción de requisitos.
- Asistente multimodal de atención al cliente: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o diagramas, manteniendo contexto largo entre turnos.
- Automatización de análisis de gráficos y dashboards: evaluado en ChartQA y DocVQA, es adecuado para extraer conclusiones de gráficas e imágenes de documentos en flujos de business intelligence.
- Razonamiento matemático asistido: con resultados en MATH-500 y AIME comparables a BF16, sirve para tutoría, verificación de cálculos y resolución de problemas paso a paso en entornos educativos o de investigación.
- Despliegue en estaciones de trabajo con GPU de consumo profesional: al caber en 32 GB (R9700 o Blackwell `sm_120`), permite montar un servidor de inferencia local para equipos de desarrollo sin depender de clústeres con A100/H100.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el impacto de esquemas EXL3 a 6bpw en modelos MoE multimodales, dado que la model card publica métricas de divergencia KL por dominio.

## Benchmarks y rendimiento

Calidad frente a BF16 (divergencia KL y coincidencia de token):

| Checkpoint | Tamano GPU | Cabe en 32 GB | KL vs BF16 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| RedShift-6bpw (este modelo) | 26,0 GiB | Sí | 0,0198 | 95,2 % |
| EXL3 5.13bpw (turboderp) | 20,7 GiB | Sí | 0,0230 | 94,7 % |
| Unsloth UD-Q6_K_XL | ~33 GiB | No | 0,0237 | 94,9 % |
| Official FP8 (W8A8) | 37,0 GiB | No | 0,0264 | 94,5 % |
| Unsloth UD-Q4_K_XL | ~24 GiB | Sí | 0,0308 | 93,9 % |
| RadixArk NVFP4 | 23,8 GiB | Sí | 0,0387 | 93,4 % |

LiveCodeBench v6 completo (2024-08-01 a 2025-05-01, n=454, sin subsetting):

| Modelo | Pesos GPU texto | pass@1 global | Easy (n=110) | Medium (n=141) | Hard (n=203) | test6 (n=175) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | ~70 GiB | 57,71 % (262/454) | 94,55 % | 68,09 % | 30,54 % | 51,43 % |
| Official FP8 | ~36 GiB | 56,17 % (255/454) | 93,64 % | 68,79 % | 27,09 % | 52,00 % |
| RedShift-6bpw | 24,35 GiB | 56,39 % (256/454) | 94,55 % | 68,79 % | 27,09 % | 54,29 % |

Diferencias downstream frente a BF16 (puntos, con IC 95 %): HumanEval +1,2; MBPP −2,5; MATH-500 +3,0; AIME (4 semillas) −2,9; BFCL v3 +0,5; ChartQA −1,0; DocVQA 0,0. Todos los intervalos incluyen el cero, por lo que ninguna diferencia es estadísticamente significativa.

Divergencia KL por dominio: prosa 0,0273; código 0,0132; matemáticas 0,0197; contexto 24K 0,0191 (frente a FP8 oficial: 0,0355; 0,0170; 0,0272; 0,0259).

Rendimiento en 1× AMD Radeon AI PRO R9700: prefill de 5.140-5.331 tok/s (5.842 tok/s con `VLLM_QWEN4_FAST_PREFILL=1`), decodificación Chat 197 tok/s de media y 237 de pico, greedy 317 tok/s de pico. En Blackwell `sm_120` (beta): 144,5 tok/s en single-stream greedy sin decodificación especulativa.

## Requisitos de hardware

- VRAM estimada: 22,3 GiB cargados en R9700 con W8A16 (26,0 GiB en BF16 denso puro; 26,7 GiB reservados en `sm_120` bajo presupuesto de 32 GB).
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) y NVIDIA Blackwell `sm_120` (32 GB, soporte beta). El modelo base BF16 requiere ~70 GiB, por lo que necesitaría A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB; no cabe en GPUs de 24 GB en su configuración completa (aunque la tabla de calidad muestra variantes de 20-24 GiB de otros autores que sí caben).
- Opciones de despliegue: vLLM (soporte principal, con variables como `VLLM_QWEN4_FAST_PREFILL`); el formato es safetensors con cuantización EXL3, no GGUF, por lo que llama.cpp/Ollama no son compatibles directamente.
- Latencia y throughput: prefill de 5.140-5.842 tok/s y decodificación de 144-317 tok/s según GPU y modo (datos de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedShift-6bpw (este) | 34,9B MoE (~3B activos) | 262K-512K | 0,0198 | apache-2.0 | Hugging Face, 125 descargas |
| EXL3 5.13bpw (turboderp) | 34,9B MoE | no disponible | 0,0230 | apache-2.0 (heredada) | Hugging Face |
| Official FP8 (W8A8) | 34,9B MoE | no disponible | 0,0264 | apache-2.0 | Hugging Face |
| Unsloth UD-Q6_K_XL | 34,9B MoE | no disponible | 0,0237 | apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad frente a BF16 (KL 0,0198; 95,2 % de coincidencia de token top), aunque las diferencias downstream no sean estadísticamente significativas.
- El soporte para Blackwell `sm_120` está marcado como beta en la model card; puede haber inestabilidades o rendimiento subóptimo.
- El modelo depende de transmisión desde disco de la tabla PLE (19,1 GiB por capa) y de embeddings en RAM del host, por lo que requiere almacenamiento rápido (NVMe) y suficiente RAM del sistema; un disco lento degradará la latencia.
- No es compatible con llama.cpp/Ollama al distribuirse en safetensors con EXL3; el despliegue está orientado a vLLM.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación proporcionada; deben asumirse los del modelo base Qwen4-35B-A3B.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base para uso comercial en produccion.
- El número de descargas (125) y likes (0) es bajo, lo que sugiere poca validación comunitaria independiente de las métricas reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluación: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw/blob/main/EVAL_REPORT.md
- Gráfico Pareto calidad-tamano: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw/resolve/main/assets/qwen4-redshift-6bpw-pareto-light.png
- Gráfico de tareas downstream: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw/resolve/main/assets/qwen4-redshift-6bpw-tasks-light.png
- Gráfico LiveCodeBench v6: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw/resolve/main/assets/qwen4-redshift-6bpw-lcb-v6-light.png

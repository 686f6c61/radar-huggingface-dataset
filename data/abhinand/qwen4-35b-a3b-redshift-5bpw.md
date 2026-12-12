# abhinand/Qwen4-35B-A3B-RedShift-5bpw

## Resumen

Qwen4-35B-A3B-RedShift-5bpw es una cuantización del modelo multimodal Qwen4-35B-A3B desarrollado por Alibaba Qwen. El modelo base es un transformer de mezcla de expertos (MoE) con 34.856 millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token, diseñado para tareas de imagen-a-texto y texto-a-texto. Esta versión concreta, publicada por el usuario abhinand bajo el nombre RedShift, aplica cuantización EXL3 de 5-6 bits exclusivamente a los expertos enrutados del MoE, manteniendo en BF16 la atención, los expertos compartidos, la cabeza de salida y el torre de visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35 mil millones de parámetros con contexto de 262K a 512K tokens en una única GPU de 32 GB, algo imposible con los pesos BF16 originales (unos 70 GiB) o incluso con la versión FP8 oficial (unos 37 GiB). El autor reporta que la cuantización supera a la FP8 oficial tanto en divergencia KL respecto a BF16 como en LiveCodeBench v6, con un tamaño en GPU de aproximadamente 24,35 GiB para los pesos de texto.

La model card está redactada para la variante de 6 bits (RedShift-6bpw), mientras que este repositorio corresponde a la variante de 5 bits (RedShift-5bpw). Los datos de rendimiento y calidad citados deben interpretarse como referencia del pipeline RedShift, no necesariamente como métricas exactas de esta variante de 5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, familia Qwen4 |
| Parametros totales | 34.856.643.219 (34,86 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (denominacion A3B) |
| Longitud de contexto | 262K–512K tokens (segun model card del pipeline RedShift) |
| Tipos de cuantizacion | EXL3 5-6 bits en expertos enrutados; BF16 en atención, expertos compartidos, lm_head y torre de visión; FP8 oficial en cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 52,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 34,86 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. La pipeline declarada es image-text-to-text, lo que indica la presencia de una torre de visión que procesa imágenes junto con el codificador de texto. La model card menciona además una tabla de embedding por capa (PLE, per-layer embedding) de 19,1 GiB que se transmite desde disco, una innovación de despliegue que permite mantener las incrustaciones de entrada en RAM del host y liberar VRAM para contexto largo.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineación. La cuantización RedShift, por su parte, aplica EXL3 de 5-6 bits únicamente a los expertos enrutados, dejando en BF16 el resto de componentes críticos para preservar la calidad. El autor reporta una divergencia KL de 0,0198 respecto a BF16 (frente a 0,0264 de la FP8 oficial) y un 95,2% de coincidencia en el siguiente token, además de conservar la cabeza MTP (multi-token prediction) oficial en FP8, lo que habilita decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de 262K a 512K tokens.
- Procesamiento de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y extracción de información de documentos e infografías.
- Generación de código, con resultados medidos en LiveCodeBench v6 y HumanEval.
- Razonamiento matemático, con evaluaciones en MATH-500 y AIME.
- Soporte de tool calling y function calling (evaluado con BFCL v3).
- Capacidades de agente y razonamiento multi-paso, favorecidas por el contexto largo y la cabeza MTP para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no confirmado en la documentación disponible.

## Casos de uso

- Asistencia de código en producción: el modelo alcanza un 56,39% de pass@1 en LiveCodeBench v6 y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests y corrección de errores con contexto de repositorio completo.
- Análisis de documentos largos: con 262K–512K tokens de contexto y torre de visión, permite procesar contratos, informes o expedientes completos junto con sus imágenes y tablas en una sola pasada.
- Atención al cliente automatizada: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar.
- Extracción de información de documentos escaneados: la combinación de visión y contexto largo permite responder preguntas sobre formularios, facturas o gráficos (evaluado en DocVQA y ChartQA).
- Razonamiento matemático asistido: útil para tutoría, verificación de cálculos y resolución de problemas paso a paso, con resultados medidos en MATH-500 y AIME.
- Despliegue en estaciones de trabajo con GPU de 32 GB: al ocupar aproximadamente 24,35 GiB en pesos de texto, permite servir el modelo en una sola AMD Radeon AI PRO R9700 o en GPUs NVIDIA Blackwell sm_120, sin necesidad de clústeres multi-GPU.
- Agentes autónomos con tool calling: la cabeza MTP y el soporte de function calling permiten construir agentes que encadenan llamadas a herramientas con baja latencia de decodificación.

## Benchmarks y rendimiento

Los datos disponibles corresponden al pipeline RedShift (variante 6bpw) según la model card. No se han publicado resultados específicos de la variante 5bpw en la información disponible.

| Benchmark | BF16 referencia | FP8 oficial | RedShift (6bpw) |
|---|---:|---:|---:|
| LiveCodeBench v6 (pass@1, n=454) | 57,71% | 56,17% | 56,39% |
| LiveCodeBench v6 easy (n=110) | 94,55% | 93,64% | 94,55% |
| LiveCodeBench v6 medium (n=141) | 68,09% | 68,79% | 68,79% |
| LiveCodeBench v6 hard (n=203) | 30,54% | 27,09% | 27,09% |
| LiveCodeBench v6 test6 (n=175) | 51,43% | 52,00% | 54,29% |
| KL divergencia vs BF16 | 0 | 0,0264 | 0,0198 |
| Coincidencia top token vs BF16 | 100% | 94,5% | 95,2% |

Diferencias downstream respecto a BF16 reportadas por el autor (intervalos de confianza al 95% que incluyen cero en todos los casos): HumanEval +1,2; MBPP −2,5; MATH-500 +3,0; AIME (4 semillas) −2,9; BFCL v3 +0,5; ChartQA −1,0; DocVQA 0,0.

Rendimiento de inferencia reportado (variante 6bpw): 5.140–5.331 tok/s de prefill de 16 bits por defecto (5.842 tok/s con `VLLM_QWEN4_FAST_PREFILL=1`), 197 tok/s de media y 237 de pico en decodificación Chat, 317 tok/s de pico en Greedy sobre 1× AMD Radeon AI PRO R9700; 144,5 tok/s en single-stream greedy sin especulación sobre Blackwell sm_120 (Beta).

## Requisitos de hardware

- VRAM estimada: aproximadamente 24,35 GiB de pesos de texto para la variante RedShift, con un total cargado de 22,3 GiB en R9700 según la model card (W8A16) y 26,7 GiB reservados en sm_120 bajo presupuesto de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, RDNA4) y NVIDIA Blackwell sm_120 (32 GB, Beta). El modelo base BF16 requiere unos 70 GiB.
- Cabe en GPU de consumo: sí, en GPUs de 32 GB; no se confirma compatibilidad con GPUs de 24 GB para esta variante.
- Opciones de despliegue: vLLM (soporte declarado en los tags), con backend EXL3/QTIP; el autor menciona `VLLM_QWEN4_FAST_PREFILL=1` como opción de prefill rápido.
- Latencia y throughput: ver sección de benchmarks (datos de la variante 6bpw, no de la 5bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en GPU | KL vs BF16 | Licencia |
|---|---|---:|---:|---:|---|
| RedShift-5bpw (este) | 34,86B (3B activos) | 262K–512K | ~24 GiB (estimado) | No disponible para 5bpw | Apache 2.0 |
| RedShift-6bpw | 34,86B (3B activos) | 262K–512K | 26,0 GiB | 0,0198 | Apache 2.0 |
| EXL3 5.13bpw (turboderp) | 34,86B (3B activos) | 262K–512K | 20,7 GiB | 0,0230 | Apache 2.0 |
| Unsloth UD-Q6_K_XL | 34,86B (3B activos) | 262K–512K | ~33 GiB | 0,0237 | Apache 2.0 |
| FP8 oficial | 34,86B (3B activos) | 262K–512K | 37,0 GiB | 0,0264 | Apache 2.0 |

## Limitaciones y advertencias

- La model card describe la variante de 6 bits; los datos de calidad y rendimiento de esta variante de 5 bits no se publican de forma específica, por lo que pueden diferir.
- La cuantización introduce degradación respecto a BF16: la divergencia KL reportada para el pipeline RedShift es de 0,0198, con un 95,2% de coincidencia en el siguiente token; en esta variante de 5 bits la pérdida podría ser mayor.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de visión y documentos largos donde el modelo puede inferir contenido no presente.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento del modelo base.
- Idiomas soportados no disponibles; no se garantiza un rendimiento uniforme fuera del inglés y el chino.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue depende de soporte de vLLM con backend EXL3/QTIP, cuya madurez en producción no se detalla.
- El soporte para Blackwell sm_120 se marca como Beta; pueden aparecer problemas de estabilidad o rendimiento.
- El despliegue requiere transmitir la tabla PLE de 19,1 GiB desde disco, lo que exige almacenamiento rápido y puede afectar a la latencia de arranque.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluación (referenciado en la model card): `EVAL_REPORT.md` dentro del repositorio
- Repositorio de la variante 6bpw (referencia de datos): https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-6bpw

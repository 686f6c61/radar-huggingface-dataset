# mazinb/Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw es una cuantizacion en formato EXL3 a 6.0 bits por peso (bpw) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una variante "abliterated" (sin censura) del Qwen4-35B-A3B original del equipo Qwen. La cuantizacion la firma el usuario mazinb y esta pensada exclusivamente para servirse con runtimes compatibles con EXL3, como TabbyAPI o exllamav3. No es un reemplazo directo para Transformers ni para vLLM.

El modelo subyacente es un MoE (mezcla de expertos) con 35B parametros totales y 3B activos por token, que combina atencion hibrida Gated DeltaNet con Qwen Sparse Attention, embeddings n-gram (PLE), un codificador de vision y una ventana de contexto nativa de 1.048.576 tokens. Esta cuantizacion conserva el pipeline image-text-to-text, es decir, acepta entradas multimodales de imagen y texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B con contexto de un millon de tokens en hardware relativamente modesto (una DGX Spark con memoria unificada de 128 GB), a costa de omitir la cabeza MTP de decodificacion especulativa y de requerir un runtime especifico. La licencia es Apache 2.0, pero el caracter "uncensored" del modelo base obliga a extremar las precauciones en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida Gated DeltaNet + Qwen Sparse Attention, embeddings n-gram (PLE) y codificador de vision |
| Parametros totales | 14.301.441.792 (segun safetensors); el modelo base se anuncia como 35B-A3B |
| Parametros activos | 3B (por token, segun el modelo base) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | EXL3 a 6.0 bpw en el decodificador, 8 bits en la cabeza, 16 bits en embeddings, 6 bits en la tabla n-gram; medicion efectiva de 6.08 bpw excluyendo la cabeza |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), mas ngram_embedding.safetensors separado |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE con atencion hibrida: combina capas de Gated DeltaNet (un mecanismo de atencion lineal de estado recurrente) con Qwen Sparse Attention, lo que permite manejar contextos de un millon de tokens con un coste computacional contenido. Incorpora embeddings n-gram (PLE) que en esta cuantizacion se almacenan en un fichero aparte de 14,60 GiB con 160.003.584 filas de 128 dimensiones a 6 bits. Dispone ademas de un codificador de vision, por lo que el pipeline es image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La cuantizacion se realizo con exllamav3 1.7.0 sobre una NVIDIA GB10 (DGX Spark, 128 GB de memoria unificada, aarch64), con calibracion de 250 filas por 2048 columnas y promocion de alta calidad activada. La reconstruccion por capas en los 40 bloques del transformer arroja un SQNR mediano de 56,17 dB (minimo 52,29, maximo 79,18), un error de norma de Frobenius relativa de 0,00355 y un error de coseno de 0,000024. La cabeza lm_head mide 8,01 bpw con SQNR de 49,30 dB. La cabeza MTP (multi-token prediction) se omitio porque los pesos no estaban presentes en los safetensors de origen, por lo que esta cuantizacion carece de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo Qwen4 base (no verificados en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" desactivable: las pruebas de velocidad se realizaron con thinking off.
- Comportamiento sin censura (abliterated): puede generar contenido que el Qwen4 original rechazaria.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Sin cabeza MTP, por lo que no dispone de decodificacion especulativa integrada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin chunking, lo que simplifica pipelines de resumen y extraccion.
- Procesamiento de imagenes con contexto textual largo: al ser image-text-to-text, sirve para tareas de document understanding donde se combinan capturas, diagramas o paginas escaneadas con instrucciones extensas.
- Investigacion en seguridad y red-teaming: al ser una variante abliterated, es adecuado para evaluar comportamientos del modelo sin las capas de rechazo del original, en entornos controlados y con supervision.
- Experimentacion local en hardware unificado: su tamano cuantizado (41,26 GiB de pesos) permite ejecutarlo en una DGX Spark o en estaciones con memoria unificada amplia, sin necesidad de un cluster de GPUs.
- Evaluacion de tecnicas de cuantizacion: los datos de SQNR y error de Frobenius por capa permiten estudiar el impacto de EXL3 a 6 bpw sobre un MoE con atencion hibrida.
- Asistencia conversacional de nicho sin restricciones de contenido: en entornos donde el filtrado del modelo original resulta limitante (ficcion, guiones, contenido creativo adulto legal), aunque con las advertencias de la seccion de limitaciones.
- Servicio de inferencia con TabbyAPI: integrable como backend OpenAI-compatible para prototipos que requieran contexto muy largo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GPQA, etc.) sobre esta cuantizacion frente al modelo bf16 de origen. El autor indica explicitamente que las cifras de la model card de OBLITERATUS corresponden al modelo sin cuantizar y no se han trasladado a esta version.

Si se documentan mediciones de velocidad en una NVIDIA GB10 con TabbyAPI y exllamav3 1.7.0, cache Q4 de 1.048.576 tokens, sin cache y con thinking off:

| Tokens de prompt | Tokens/s de prefill | Tokens/s de generacion | Contexto de la medicion |
|---:|---:|---:|---|
| 8.070 | 1.988 | 35,9 | 7 dic 2026, carga concurrente (GPU ~93%) |
| 31.964 | 1.961 | 35,1 | misma sesion |
| 64 | 711 | 35,9 | misma sesion, prefill de 90 ms |
| 28.732 | 2.755 | 48,8 | 6 dic 2026, carga ligera |
| 32.173 | 2.701 | 48,8 | misma sesion |
| 147.045 | 2.698 | 47,8 | misma sesion |

## Requisitos de hardware

- VRAM estimada: aproximadamente 35,5-35,6 GiB de memoria del proceso con cache Q4 de 1M tokens y vision activada en GB10 (memoria unificada).
- Pesos totales en disco: 41,26 GiB (cuatro shards de safetensors mas ngram_embedding.safetensors de 14,60 GiB, que debe mantenerse junto a los shards).
- GPU probada: NVIDIA GB10 (DGX Spark, 128 GB de memoria unificada, aarch64, driver 580.173.02, CUDA 13.0).
- GPU consumer: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el tamano de pesos (41,26 GiB) excede la VRAM de una RTX 4090 de 24 GB, por lo que no cabe en una sola unidad consumer convencional.
- Opciones de despliegue: TabbyAPI o exllamav3. No es compatible con Transformers ni vLLM.
- Latencia y throughput: prefill de 1.961-2.755 tokens/s y generacion de 35-49 tokens/s en GB10, segun carga; el prefill de prompts muy cortos esta dominado por la latencia (90 ms para 64 tokens).
- Tiempo de carga con vision: 8,0 s (30/30 modulos de vision y 45/45 de texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw (este) | 35B totales / 3B activos | 1.048.576 | EXL3 6.0 bpw | Apache 2.0 | Hugging Face, runtime EXL3 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1.048.576 | bf16 (104,24 GiB) | Apache 2.0 | Hugging Face, runtime estandar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | bf16 | Apache 2.0 | Hugging Face, runtime estandar |

Las tres variantes comparten arquitectura y contexto; las diferencias estan en el nivel de censura (el original mantiene los rechazos, la variante OBLITERATUS los elimina) y en el formato (bf16 frente a EXL3 6.0 bpw). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido que el Qwen4 original rechazaria; el autor declina responsabilidad por el uso o el dano derivado.
- Sin benchmarks de precision: no hay evidencia de que la cuantizacion a 6.0 bpw preserve las capacidades del bf16 en tareas como MMLU o HumanEval.
- Sin cabeza MTP: no dispone de decodificacion especulativa, lo que limita el throughput frente a variantes que si la incluyen.
- Compatibilidad restringida: solo funciona con runtimes EXL3 (TabbyAPI, exllamav3); no es drop-in para Transformers ni vLLM.
- Dependencia de fichero externo: ngram_embedding.safetensors (14,60 GiB) es obligatorio en tiempo de carga y debe acompanar a los shards.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue mas alla de lo que herede del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado en esta version.
- Sesgos: no documentados en la informacion disponible; la eliminacion de capas de rechazo puede amplificar sesgos del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored y la ausencia de evaluaciones de seguridad hacen recomendable una revision legal y etica antes de desplegarlo en produccion.
- La cuantizacion de la torre de vision se realizo sin la ruta Hessian de las capas de texto y las estadisticas de reconstruccion se reportaron como cero, por lo que su fidelidad no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mazinb/Qwen4-35B-A3B-OBLITERATED-EXL3-6.0bpw
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI

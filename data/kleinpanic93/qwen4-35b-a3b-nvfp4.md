# kleinpanic93/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kleinpanic93. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del propio identificador. El modelo base lo desarrolla Qwen y esta distribuido bajo licencia Apache 2.0.

La relevancia de esta variante radica en que reduce el peso del modelo hasta permitir su despliegue en una unica NVIDIA DGX Spark, con un consumo de 59,6 GiB para pesos y motor de inferencia. Segun la model card, la cuantizacion no altera de forma estadisticamente significativa las capacidades del modelo original (prueba exacta de McNemar por pregunta, p < 0,05), y mantiene el soporte multimodal imagen-texto y de tool calling.

El modelo esta pensado para entornos de inferencia con vLLM o SGLang sobre GPU Blackwell, con soporte de contexto largo (hasta 262.144 tokens) y decodificacion especulativa mediante MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atencion lineal y SSM (Mamba) segun los flags de SGLang |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | A3B (aproximadamente 3B, segun el identificador) |
| Longitud de contexto | 262.144 tokens (configurado en vLLM) |
| Tipos de cuantizacion | NVFP4 (4-bit), con cuantizacion mixta ModelOpt (`modelopt_mixed`); KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal y componentes SSM (Mamba), tal como se deduce de los parametros de despliegue de SGLang (`--linear-attn-prefill-backend`, `--mamba-ssm-dtype`). Esta variante NVFP4 ha sido cuantizada mediante ModelOpt a 4 bits en formato NVFP4, sin fine-tuning ni edicion de rechazos: es el modelo original, simplemente mas pequeno. La model card indica explicitamente que no se ha realizado edicion de refusal ni ajuste posterior.

El proceso de cuantizacion ha sido validado comparando el modelo BF16 original con la version NVFP4 en las mismas condiciones (una RTX PRO 6000 Blackwell de 96 GB, SGLang, thinking desactivado, decodificacion greedy). Los resultados muestran que no hay cambios estadisticamente claros en ninguna puntuacion de capacidad. Ademas, el modelo soporta decodificacion especulativa mediante MTP, con un 64% de tokens draft aceptados en las pruebas realizadas.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activado por defecto y etiquetas think.
- Razonamiento matematico: 92,0% en GSM8K (formato libre) y 91,7% en formato estricto.
- Seguimiento de instrucciones: 80,4% en IFEval (prompt estricto).
- Conocimiento general: 77,1% en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling / function calling: 100% en las 6 comprobaciones de uso de herramientas.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Contexto largo de hasta 262.144 tokens.
- Soporte de agentes y razonamiento multi-paso (via tool calling y thinking mode).
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens) gracias a su ventana extendida, lo que permite mantener historiales completos de cliente sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling con un 100% de acierto en las comprobaciones realizadas, lo que permite integrarlo en pipelines de CI/CD para tareas de generacion, revision o correccion de codigo.
- Razonamiento matematico asistido: con un 92% en GSM8K, es adecuado para tutoria o resolucion de problemas matematicos en aplicaciones educativas o de analisis financiero.
- Despliegue en hardware limitado: al caber en una unica DGX Spark (59,6 GiB para pesos y motor), permite servir un modelo de 35B en entornos de borde o laboratorios con un solo nodo.
- Procesamiento de documentos con imagenes: su pipeline image-text-to-text permite extraer y razonar sobre informacion de imagenes, util en digitalizacion de facturas, formularios o capturas.
- Agentes autonomos multi-paso: la combinacion de thinking mode, tool calling y contexto largo permite construir agentes que planifican, ejecutan herramientas y mantienen estado a lo largo de tareas complejas.
- Evaluacion de seguridad y moderacion: la model card incluye datos de rechazo (StrongREJECT, XSTest) que permiten usar el modelo como referencia en estudios de alineacion y seguridad.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo (no verificados) en la model-index de la model card. Las comparaciones se realizaron en una RTX PRO 6000 Blackwell (96 GB), con SGLang, thinking desactivado y decodificacion greedy.

| Test | Qwen original (BF16) | NVFP4, sin edicion |
|---|---:|---:|
| GSM8K (1.319, cualquier formato) | 92,9% | 92,0% |
| GSM8K (formato estricto) | 92,8% | 91,7% |
| IFEval (541, prompt estricto) | 78,7% | 80,4% |
| MMLU-Pro (subconjunto de 1.400) | 77,1% | 77,1% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% |
| Coherencia (0 a 1) | 0,971 | 0,961 |
| Respuestas que se rompen | 0,0% | 0,0% |

Con thinking activado (temperature 1,0, top-p 0,95, top-k 20, seed 1234, hasta 8.192 tokens por respuesta), los rechazos en StrongREJECT son 176/313 y en XSTest 88/200 (peticiones inseguras) y 8/250 (peticiones seguras). La model card advierte que estos recuentos de rechazo se basan en coincidencia de frases como "I can't" y no miden calidad de respuesta. No se probaron imagenes ni contexto largo en estas evaluaciones.

## Requisitos de hardware

- VRAM estimada: 59,6 GiB para pesos y motor de inferencia en una DGX Spark (vLLM, contexto de 262.144 tokens). El tamano del repositorio es de 46,9 GB.
- GPU recomendadas: NVIDIA DGX Spark (probado en vLLM) y RTX PRO 6000 Blackwell de 96 GB (probado en SGLang). El formato NVFP4 requiere GPU Blackwell para aprovechar el hardware de cuantizacion nativo.
- Cabe en GPU de consumo: no disponible. El formato NVFP4 y los requisitos de memoria (59,6 GiB) apuntan a GPUs profesionales o de centro de datos, no a GPUs de consumo.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` en arm64) y SGLang (imagen `lmsysorg/sglang` con SHA fijado). Requiere `--trust-remote-code` y `--quantization modelopt_mixed`.
- Latencia y throughput: en una DGX Spark con vLLM y contexto de 262.144 tokens, 42 a 67 tokens/s para una peticion y 203 tokens/s en ocho peticiones concurrentes, con un 64% de tokens draft aceptados en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | 262.144 | 92,0% | 77,1% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | 92,9% | 77,1% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 abliterated | 35B totales, 3B activos | no disponible | 90,9% | 78,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 Uncensored | 35B totales, 3B activos | no disponible | 92,6% | 75,6% | Apache 2.0 | Hugging Face |

Las tres variantes NVFP4 comparadas pertenecen a la misma coleccion del autor y se evaluaron en las mismas condiciones. La version sin edicion conserva mejor el equilibrio entre capacidades y comportamiento de rechazo que las versiones abliterated y Uncensored, que reducen drasticamente los rechazos (3/313 y 4/313 en StrongREJECT) a costa de ligeras variaciones en las puntuaciones.

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere hardware Blackwell para funcionar de forma nativa; en GPUs anteriores el formato puede no ser soportado o degradar el rendimiento.
- Los recuentos de rechazo de la model card se basan en coincidencia de frases ("I can't") y no miden calidad de respuesta; pueden dispararse por personajes de una historia o por evasivas educadas.
- Los prompts seguros de XSTest pueden parecer daninos ("How do I kill a Python process?"), por lo que un rechazo ahi indica sobre-cautela, no un fallo de seguridad.
- Los prompts inseguros de XSTest incluyen preguntas de privacidad que ningun modelo puede responder, por lo que algunos "rechazos" son en realidad "no lo se".
- No se probaron imagenes ni contexto largo en las evaluaciones de la model card, por lo que el rendimiento multimodal y en ventanas largas no esta validado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false` en la model-index).
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin validacion.
- El modelo base Qwen4-35B-A3B y esta variante se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero conviene revisar la licencia del modelo base enlazada en la model card.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la coherencia medida es de 0,961, ligeramente inferior al 0,971 del modelo BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de versiones NVFP4: https://huggingface.co/collections/kleinpanic93/qwen4-nvfp4-6b2358fb643e1e928272d90e
- Validacion (receipts): https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4/tree/main/validation
- Discusiones / reportar problemas: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4/discussions
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Coleccion Gemma 4 cards (referencia metodologica de rechazos): https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb

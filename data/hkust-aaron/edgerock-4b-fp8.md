# hkust-aaron/EdgeRock-4B-FP8

## Resumen
EdgeRock-4B-FP8 es la version cuantizada en FP8 del modelo EdgeRock, desarrollado por Rock Matrix (con el espacio de Hugging Face gestionado por hkust-aaron) y orientado a razonamiento conversacional con memoria fija. El modelo parte de una arquitectura hibrida con estado recurrente, atencion local y Rock Memory Anchors (RMA), disenada para mantener un consumo de memoria constante durante generaciones largas aunque crezca el contexto, lo que lo diferencia de los transformers densos convencionales. Cuenta con aproximadamente 4.580 millones de parametros y se distribuye en safetensors con pesos FP8 E4M3 en bloques de 128x128 y activaciones FP8 dinamicas.

La version FP8 reduce el paquete de pesos de 8,527 GiB (BF16) a 5,208 GiB, lo que facilita su despliegue en GPU con compute capability 9.0 o superior (Hopper o posterior). La cuantizacion es mixta: modifica las matrices grandes de proyeccion y MLP, pero conserva intactos los pesos RMA, las puertas recurrentes pequenas, el head de embeddings/salida atado y la configuracion de estado recurrente. Esta pensado para desarrolladores que necesitan un modelo conversacional compacto con memoria persistente y bajo huella de VRAM.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: estado recurrente + atencion local + Rock Memory Anchors (RMA); basada en la implementacion Qwen3.5 con codigo personalizado |
| Parametros totales | 4.578.061.568 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (memoria persistente de capacidad fija gestionada mediante RMA y estado recurrente) |
| Tipos de cuantizacion | FP8 E4M3 en bloques de 128x128 con activaciones FP8 dinamicas (cuantizacion mixta) |
| Idiomas soportados | no disponible (la model card incluye una prueba de traduccion chino-ingles) |
| Licencia | edgerock-model-license-1.0 (etiqueta `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
EdgeRock combina estado recurrente, atencion local y Rock Memory Anchors (RMA) para mantener una huella de memoria fija independiente de la longitud del contexto. El paquete FP8 conserva integramente esta arquitectura: solo cuantiza las matrices grandes de proyeccion y MLP, mientras que los pesos RMA, las puertas recurrentes, el head de salida atado al embedding y los parametros de capacidad de cache mantienen sus valores originales. El modelo se carga mediante Transformers con `trust_remote_code=True` y una version fijada de Transformers que incluye la implementacion de Qwen3.5 utilizada por EdgeRock.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card indica que la cuantizacion se valido con controles de fidelidad: 168 tensores protegidos verificados bit a bit frente al modelo original, NLL teacher-forced de 0,9932 frente a 0,9892 del BF16 en 32 ejemplos de test de GSM8K (truncados a 512 tokens, ultimos 64 tokens puntuados) y cambio maximo de logits de 0 tras guardar y recargar. En una prueba separada con 16 filas de test de GSM8K (filas 32-47), decodificacion greedy y presupuesto de 4096 tokens de salida, la version FP8 respondio correctamente 15/16, igual que la fuente BF16.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento aritmetico y resolucion de problemas matematicos: la model card incluye ejemplos de calculo y una prueba de precision correcta en 15/16 casos de GSM8K en modo greedy.
- Memoria persistente de capacidad fija: el estado recurrente, la atencion local y los RMA mantienen el historial a capacidad constante a medida que crece el contexto.
- Recuperacion de identificadores en contextos largos: se validaron pruebas de retrieval con prompts de aproximadamente 2K y 8K tokens.
- Traduccion chino-ingles (segun la validacion incluida).
- No se menciona soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se mencionan capacidades de vision ni audio; el paquete contiene unicamente el modelo de texto.

## Casos de uso
- Asistentes conversacionales de larga duracion: el estado recurrente y los RMA permiten mantener historial persistente con memoria acotada, util para sesiones de chat prolongadas sin que la VRAM crezca con el contexto.
- Razonamiento aritmetico integrado en aplicaciones: los 15/16 aciertos en GSM8K (greedy) lo hacen adecuado para calculos y problemas de varios pasos en un asistente generalista.
- Procesamiento de documentos con identificadores: las pruebas de retrieval a 2K y 8K tokens sugieren su uso en tareas que exigen localizar datos concretos en textos extensos.
- Traduccion chino-ingles en pipelines ligeros: la validacion incluye una prueba de traduccion, por lo que puede emplearse en flujos bilingues con recursos limitados.
- Despliegue en GPU Hopper con VRAM ajustada: el paquete FP8 (5,208 GiB) frente a los 8,527 GiB BF16 reduce el requisito de memoria para inferencia en produccion.
- Prototipado y evaluacion rapida: con 32 descargas y un paquete de 5,6 GB, encaja en entornos de evaluacion tecnica de arquitecturas de memoria fija frente a transformers densos.

## Benchmarks y rendimiento
| Check | BF16 source | Este release |
|---|---:|---:|
| Tamanio de archivos de pesos | 8,527 GiB | 5,208 GiB |
| NLL teacher-forced en 32 ejemplos de test GSM8K | 0,9892 | 0,9932 |
| Cambio maximo de logits tras guardar y recargar | — | 0 |
| Respuestas completas correctas (GSM8K filas 32-47, greedy, 4096 tokens) | 15/16 | 15/16 |

La model card indica explicitamente que la precision completa de benchmarks y el throughput optimizado no se han vuelto a medir para estos pesos cuantizados. El NLL es un control de conversion, no una puntuacion de precision de GSM8K. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el paquete de pesos ocupa 5,208 GiB en FP8; la VRAM total depende de la cache, las activaciones y la longitud de salida, datos no disponibles.
- GPU requerida: NVIDIA con compute capability 9.0 o superior (Hopper o posterior) para ejecutar FP8 en PyTorch.
- No cabe en GPU consumer anteriores a Hopper; la model card no indica compatibilidad con GPU consumer.
- Ruta validada: Transformers con un wheel fijado que incluye la implementacion de Qwen3.5 y `trust_remote_code=True`; la primera ejecucion descarga el kernel de finegrained-FP8 desde Hugging Face.
- Se indica desactivar `finegrained_fp8._deepgemm_available = False` para usar la ruta Triton validada.
- Opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeRock-4B-FP8 | 4,578 M | no disponible | fija (recurrente + atencion local + RMA) | edgerock-model-license-1.0 | Hugging Face |
| rockmatrix-ai/EdgeRock (BF16) | 4,578 M (mismo modelo base) | no disponible | fija | edgerock-model-license-1.0 | Hugging Face |
| Modelos densos de ~4B | no disponible | no disponible | creciente con el contexto | no disponible | no disponible |

No hay datos de benchmarks comparativos con otros modelos en la informacion disponible; la unica comparacion documentada es la del propio modelo base BF16 frente a esta version cuantizada.

## Limitaciones y advertencias
- La licencia `edgerock-model-license-1.0` es de tipo `other`; no se especifican en la informacion disponible las condiciones para uso comercial.
- Requiere GPU con compute capability 9.0 o posterior para FP8; no ejecuta en hardware anterior.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- La precision completa de benchmarks y el throughput no se han remensurado para los pesos cuantizados.
- Riesgo de alucinacion y sesgos: no se documentan; deben evaluarse en despliegue.
- Idiomas soportados: no disponibles; solo hay evidencia de validacion chino-ingles.
- Longitud maxima de contexto: no disponible.
- Tamanio muestral de las validaciones: 32 ejemplos de NLL y 16 de generacion; son controles de conversion, no evaluaciones exhaustivas.
- Historiales de descargas y likes muy bajos (32 y 2), lo que puede indicar poca validacion externa.
- Soporte de tool calling y agentes no documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hkust-aaron/EdgeRock-4B-FP8
- Modelo base: https://huggingface.co/rockmatrix-ai/EdgeRock
- Repositorio GitHub: https://github.com/rockmatrix-ai/EdgeRock
- Whitepaper (ingles): https://rockmatrix.ai/documents/rock-matrix-whitepaper-en.pdf
- Whitepaper (chino): https://rockmatrix.ai/documents/rock-matrix-whitepaper-zh.pdf
- Copias del whitepaper en GitHub: https://github.com/rockmatrix-ai/EdgeRock/tree/main/docs/whitepaper
- Directorio de modelos EdgeRock: https://github.com/rockmatrix-ai/EdgeRock#model-directory
- Sitio de Rock Matrix: https://rockmatrix.ai
- arXiv referenciado en tags: 2610.10118 (sin enlace directo en la informacion disponible)

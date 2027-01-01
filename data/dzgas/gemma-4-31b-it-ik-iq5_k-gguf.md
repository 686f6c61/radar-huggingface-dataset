# DZgas/gemma-4-31B-it-ik-IQ5_K.gguf

## Resumen

Esta ficha documenta una cuantización en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario DZgas con el identificador DZgas/gemma-4-31B-it-ik-IQ5_K.gguf. No se trata de un modelo entrenado desde cero, sino de una conversión con cuantización de precisión mixta destinada a ejecutar el modelo base de Google (un transformer de 30.697.345.596 parámetros) en equipos con 24 GB de RAM mediante ik_llama.cpp.

La propuesta técnica del autor es preservar las capas más sensibles del modelo (atención global y local en IQ6_K, token_embd en IQ5_K, FFN en IQ5_K/IQ5_KS) con el objetivo declarado de mantener una calidad casi indistinguible del original en recuperación de hechos, sacrificando fundamentalmente compresión en las capas menos críticas. El archivo resultante ocupa 22,8 GB y se apoya en una matriz de importancia generada con la herramienta estimate-imatrix de ik_llama.cpp.

Su relevancia radica en que permite ejecutar un modelo de 31B en hardware de consumo (24 GB de RAM o VRAM) sin recurrir a cuantizaciones agresivas Q3/Q4 que, según las pruebas del autor, degradan especialmente el contexto largo y los idiomas distintos del inglés. Es un artefacto dirigido a usuarios técnicos dispuestos a compilar ik_llama.cpp manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura no disponibles; el modelo base declara atención global y local) |
| Parametros totales | 30.697.345.596 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona pruebas con 1k de contexto en 24 GB de RAM) |
| Tipos de cuantizacion | IQ5_K (token_embd, ffn_gate, ffn_up), IQ6_K (atención global y local), IQ5_KS (ffn_down); cuantización mixta |
| Idiomas soportados | no disponible en la metadata; el autor advierte que las cuantizaciones Q3-Q4 dañan más los idiomas distintos del inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere ik_llama.cpp, no llama.cpp estándar) |

## Arquitectura y entrenamiento

El artefacto es una cuantización del modelo google/gemma-4-31B-it, un transformer de aproximadamente 30,7 mil millones de parámetros con mecanismos de atención global y local según la nomenclatura empleada en la model card. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La innovación técnica de esta publicación es el esquema de cuantización por capas basado en sensibilidad empírica, obtenido con estimate-imatrix de ik_llama.cpp. El autor documenta un orden de sensibilidad: atención global e local (rango IQ6_K a IQ4_NT), token_embd (IQ5_K a IQ4_NT), FFN up/gate (IQ5_K a IQ3_NT) y FFN down (IQ5_KS a IQ3_NT). Señala que estimate-imatrix no introduce sesgo de idioma, por lo que es seguro para idiomas distintos del inglés, y que IQ5_K supera a Q5_K en token_embd. Recomienda evitar la cuantización del KV cache y usar f16 para el contexto.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como "conversational").
- Recuperación de hechos: el autor afirma que la calidad en fact retrieval es casi indistinguible del modelo original.
- Capacidad de manejar contexto largo, aunque el autor advierte que es la dimensión más dañada por cuantizaciones Q3-Q4.
- Soporte multilingüe, con la advertencia de que los idiomas no ingleses son especialmente sensibles a la cuantización agresiva.
- Compatibilidad con endpoints (tag "endpoints_compatible" del Hub).
- Capacidades específicas del modelo base gemma-4-31B-it (razonamiento, código, tool calling): no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local en estaciones de trabajo con 24 GB de RAM o VRAM: el archivo de 22,8 GB cabe en una GPU de 24 GB (RTX 4090) o en memoria del sistema, permitiendo inferencia privada de un modelo de 31B sin depender de la nube.
- Asistencia conversacional de larga duración: el modelo base está orientado a conversación y el autor valida el uso con contexto de 1k en 24 GB; adecuado para chatbots multiusuario donde no se requiere contexto muy extenso.
- Recuperación de hechos sobre documentación técnica: el autor destaca que la calidad en fact retrieval es prácticamente equivalente al modelo original, lo que lo hace apto para sistemas RAG con presupuesto de memoria limitado.
- Investigación en cuantización: este repositorio sirve como referencia de esquema de cuantización por sensibilidad mixta y de uso de estimate-imatrix, reproducible con ik_llama.cpp.
- Despliegue en entornos con CPU AVX2: ik_llama.cpp requiere AVX2 como mínimo, por lo que encaja en servidores sin GPU pero con buen ancho de banda de memoria y CPU moderna.
- Evaluación comparativa de cuantizaciones: el propio autor enlaza variantes IQ4_NT (18 GB) e IQ3_NT (13 GB), permitiendo a investigadores comparar calidad frente a tamaño de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta observaciones cualitativas basadas en pruebas propias: caída notable en contextos largos e idiomas no ingleses con Q3-Q4, degradación perceptible al bajar atención de IQ6_K a IQ5_K, y que el modelo deja de reconocer palabras si token_embd cae a Q3 o menos.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,8 GB solo para pesos; con KV cache en f16 y 1k de contexto el autor indica que cabe en 24 GB de RAM (o VRAM equivalente). No se recomienda cuantizar el KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A5000/A6000 (24-48 GB), A100 40/80 GB, H100. En GPUs de 16 GB no cabe esta variante; habría que usar la IQ4_NT (18 GB) o IQ3_NT (13 GB).
- Cabe en GPU de consumo: sí, en modelos de 24 GB como la RTX 4090 o RTX 3090, y potencialmente en RTX 5090 (32 GB).
- Opciones de despliegue: ik_llama.cpp (obligatorio, requiere compilación manual; AVX2 como mínimo en CPU). No es compatible con llama.cpp estándar, Ollama o vLLM sin reconversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Variante | Tamano | Esquema de cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| Esta (gemma-4-31B-it-ik-IQ5_K) | 22 GB | IQ6_K attn, IQ5_K embd/ffn_gate/ffn_up, IQ5_KS ffn_down | Apache 2.0 | Máxima calidad según el autor; cabe en 24 GB con 1k de contexto |
| gemma-4-31B-it-ik-IQ4_NT | 18 GB | No disponible | Apache 2.0 | Menor huella, mayor degradación en contexto largo e idiomas no ingleses |
| gemma-4-31B-it-ik-IQ3_NT | 13 GB | No disponible | Apache 2.0 | El autor advierte que Q3 es el umbral mínimo; atención por debajo de Q4_NT degrada gravemente |
| google/gemma-4-31B-it | ~60+ GB en f16 | f16/bf16 | Apache 2.0 | Modelo base original; requiere hardware de gama alta |

No se dispone de datos de comparación frente a modelos de otros autores de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Requiere compilar ik_llama.cpp manualmente; no funciona con llama.cpp estándar, Ollama ni otras herramientas habituales sin adaptación.
- Requiere CPU con AVX2 como mínimo.
- La cuantización introduce degradación en contexto largo y en idiomas distintos del inglés, aunque el autor haya elegido un esquema conservador.
- El autor recomienda explícitamente no aplicar cuantización al KV cache y usar f16 para el contexto.
- No se debe bajar la atención global o local a Q3 o inferior: el modelo queda inutilizable. Tampoco token_embd a Q3 o inferior, que impide reconocer palabras.
- La longitud de contexto máxima explícitamente soportada por el modelo base no está confirmada en la información; la cifra de 1k mencionada es el contexto que cabe en 24 GB con esta cuantización.
- Las afirmaciones de calidad se basan en pruebas subjetivas del autor de la cuantización, no en benchmarks reproducibles publicados.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar los términos de uso de google/gemma-4-31B-it para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ5_K.gguf
- Variante IQ4_NT: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf
- Variante IQ3_NT: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf
- Modelo base: google/gemma-4-31B-it (referenciado en la metadata del Hub)
- Herramienta de inferencia: ik_llama.cpp (mencionada en la model card; no se proporciona URL directa)

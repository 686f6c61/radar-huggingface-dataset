# aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B-i1-GGUF es la versión cuantizada con imatrix del modelo spoomplesmaxx-catbird-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Gemma 4. Lo desarrolla el usuario aimeri y está orientado a roleplay, escritura creativa y conversación. El modelo base cuenta con 128 expertos y aproximadamente 4.000 millones de parámetros activos por token, sobre un total real de 25.233.142.046 parámetros según los pesos en safetensors.

La particularidad de esta versión es doble: por un lado, se trata de cuantizaciones GGUF ponderadas con imatrix (calibradas sobre el propio corpus de entrenamiento del modelo); por otro, el modelo ha recibido una pasada de la herramienta Heretic, que reduce los rechazos ante prompts dañinos de 49 a 1 sobre el conjunto de 100 prompts de Heretic. Esto lo convierte en una variante "abliterated" del modelo original, pensada para minimizar las negativas del modelo en contextos creativos y de rol.

Es relevante ahora porque ofrece cuantizaciones de alta calidad (KLD de 0,0188 en Q4_K_M) que caben en tarjetas gráficas de 24 GB, manteniendo un rendimiento cercano al bf16. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable con llama.cpp, llama-server y frontends compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), 128 expertos |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 16.384 tokens recomendados en llama-server (`-c 16384`); contexto de entrenamiento no especificado |
| Tipos de cuantizacion | i1-IQ3_XXS, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_M (imatrix); existen cuantizaciones estáticas en el repo hermano |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `imatrix.gguf` para calibración) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de arquitectura Gemma 4 con 128 expertos, de los cuales se activan aproximadamente 4.000 millones de parámetros por token. Fue entrenado con la "thrasher recipe" y posteriormente sometido a una pasada de Heretic para reducir rechazos. El modelo es solo texto y usa una plantilla ChatML embebida; llama.cpp añade el token `<bos>` automáticamente.

Las cuantizaciones i1 se calibraron con un imatrix generado a partir de 1.038 conversaciones (unos 4 millones de caracteres) muestreadas del split de entrenamiento del propio modelo, renderizadas con la plantilla ChatML de catbird. El proceso usó 950.272 tokens a contexto de 4.096 sobre los propios pesos, generando un imatrix nuevo (no el de la revisión v1). El imatrix conserva conteos de tokens por experto. Cinco de las 3.840 rebanadas de expertos (capas 0, 1, 2 y 10) no recibieron tokens de calibración y reciben pesos uniformes. Las proyecciones down (704 y 2.112 columnas, no múltiplos de 256) no pueden usar k-quants y se almacenan como q5_0, q8_0 o iq4_nl, lo que hace que los archivos sean mayores de lo que sugiere el nombre del tipo.

## Capacidades

- Generación de texto conversacional y creativo, con énfasis en roleplay y escritura creativa.
- Conversación multi-turno con plantilla ChatML.
- Razonamiento y respuesta a prompts técnicos (el autor verifica respuestas a preguntas como la diferencia entre mutex y semáforo).
- Modo de personaje persistente ("stays in character by design").
- Sin capacidades de visión ni audio: el modelo es solo texto.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso estructurado.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Roleplay y ficción interactiva: el modelo mantiene personajes y contexto conversacional gracias a la ventana de 16.384 tokens y a su entrenamiento específico en roleplay, con la pasada Heretic reduciendo negativas que romperían la inmersión.
- Escritura creativa asistida: generación de narrativa, diálogos y descripciones con temperatura 1.0 y top_k 64, sampler con el que el autor valida el comportamiento.
- Chat de personajes en aplicaciones de entretenimiento para adultos: la licencia Apache 2.0 permite uso comercial, aunque el autor advierte que hay que aportar moderación propia.
- Prototipado local de asistentes conversacionales: con i1-Q4_K_M (16,80 GB) cabe en una GPU de 24 GB y arranca con `llama-server --jinja -c 16384`.
- Despliegue en hardware limitado: usando `--n-cpu-moe N` se mantienen los expertos de las primeras N capas en RAM del sistema, con un coste bajo gracias a los ~4B parámetros activos.
- Investigación sobre alineación y abliteration: la comparación entre la revisión v1 (sin Heretic) y la actual permite estudiar el efecto de la pasada Heretic (KLD 0,0117 frente al bf16).
- Generación de diálogo en pipelines de contenido: la cuantización IQ4_XS (13,92 GB, KLD 0,0306) ofrece la mejor relación calidad/GB para servidores con VRAM ajustada.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL (KLD) frente al bf16 de estos mismos pesos, medidas con `llama-perplexity --kl-divergence` sobre 29 fragmentos de 4.096 tokens del split de validación de la mezcla de entrenamiento (unos 500.000 caracteres, sin marcadores ChatML).

| Cuantizacion | Tamano (GB) | KLD | Mismo token top |
|---|---|---|---|
| i1-IQ3_XXS | 11,33 | 0,1515 | 87,2% |
| i1-Q3_K_M | 13,29 | 0,0803 | 90,9% |
| i1-IQ4_XS | 13,92 | 0,0306 | 93,9% |
| i1-Q4_K_M | 16,80 | 0,0188 | 95,2% |

Comparación con las cuantizaciones estáticas del repo hermano: a 16,80 GB, i1-Q4_K_M tiene menos de la mitad de KLD que la estática Q4_K_M (0,0188 frente a 0,0509) y aproximadamente la misma que la estática Q5_K_M (0,0166, 19,13 GB). La pasada Heretic por sí sola introduce un KLD de 0,0117 frente al bf16 de catbird v1 (mismo token top 96,4%), y el i1-Q4_K_M acumula 0,0270 frente a ese bf16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,33 GB (IQ3_XXS), 13,29 GB (Q3_K_M), 13,92 GB (IQ4_XS), 16,80 GB (Q4_K_M), más overhead de contexto.
- GPU recomendadas: cualquier GPU con 24 GB o más para Q4_K_M (RTX 3090, RTX 4090, A100, H100); IQ4_XS e IQ3_XXS caben en tarjetas de 16 GB.
- Cabe en GPU de consumo: sí, Q4_K_M en una RTX 4090 o 3090 de 24 GB; IQ4_XS en tarjetas de 16 GB.
- Opción para VRAM insuficiente: `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema, con coste bajo por los ~4B parámetros activos.
- Despliegue: llama.cpp (build con soporte de Gemma 4; el autor usó `309dc34`), llama-server y llama-cli. Los archivos incluyen `general.sampling.*` para arrancar con el sampler correcto.
- Sampler recomendado: temperatura 1.0, top_k 64, top_p 0.95, min_p 0, sin penalización de repetición. En otros frontends hay que poner min_p a 0 manualmente, porque catbird entra en bucle con min_p (incluido el 0.05 por defecto de llama.cpp).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-i1-GGUF | 25,2B | ~4B | 16.384 (recomendado) | Apache 2.0 | GGUF |
| spoomplesmaxx-catbird-26B-A4B-GGUF (estático) | 25,2B | ~4B | 16.384 (recomendado) | Apache 2.0 | GGUF |
| spoomplesmaxx-catbird-26B-A4B (bf16) | 25,2B | ~4B | no disponible | Apache 2.0 | safetensors |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Modelo "abliterated" mediante Heretic: reduce rechazos ante prompts dañinos (de 49 a 1 sobre 100 prompts), lo que implica menor alineación de seguridad y mayor riesgo de generar contenido inapropiado. El autor indica explícitamente "bring your own moderation".
- Contenido para adultos: orientado a roleplay y escritura creativa sin filtros de contenido; requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- El sampler es crítico: con min_p distinto de 0 (incluido el 0.05 por defecto de llama.cpp) el modelo entra en bucle.
- Aproximadamente 1 de cada 30 respuestas termina en el token nativo `<turn|>` de Gemma en lugar de `<|im_end|>`; llama.cpp lo trata como fin de generación, pero otros frontends podrían no hacerlo.
- En i1-Q4_K_M, 3 de 64 respuestas (6 de 256 con semillas nuevas) alcanzaron el tope de 700 tokens en un prompt concreto; son respuestas largas, no bucles.
- Las proyecciones down no usan k-quants, por lo que los archivos son mayores de lo que sugiere el tipo de cuantización.
- Cinco rebanadas de expertos sin calibración reciben tratamiento uniforme, lo que puede degradar ligeramente esas capas.
- El KLD se mide sobre la misma distribución que la calibración, lo que favorece por diseño al imatrix frente a las cuantizaciones estáticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y la falta de alineación son responsabilidad del desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizaciones estáticas: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF
- Revisión v1 (sin pasada Heretic): https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF/tree/v1
- Heretic: https://github.com/p-e-w/heretic

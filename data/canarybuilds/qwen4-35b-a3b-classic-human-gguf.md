# canarybuilds/Qwen4-35B-A3B-Classic-Human-GGUF

## Resumen

Qwen4-35B-A3B-Classic-Human-GGUF es una cuantización Q8_0 en formato GGUF del fine-tune Classic Human Writer (fase 2, ORPO + SFT) sobre el modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario canarybuilds. El objetivo declarado es la generación de prosa en inglés con un registro "humano" y sin muletillas típicas de modelos (lo que el autor denomina "AI-slop"), entrenada y optimizada específicamente para el modo sin razonamiento (thinking desactivado). Es, por tanto, un modelo de escritura creativa orientado a despliegue local con llama.cpp, no un modelo generalista de propósito múltiple.

El modelo base es un Mixture-of-Experts de la familia Qwen 4 con 35.040 millones de parámetros en el tronco y 3.000 millones activos por token, arquitectura híbrida de 30 capas de atención lineal GDN y 10 capas de atención completa QSA, más Hyper-Connections. El repositorio incluye además una tabla de embeddings n-grama Per-Layer Embedding (PLE) de 20.480 millones de parámetros congelados, que eleva el total real del checkpoint a 55.518.065.792 parámetros. Esta tabla se mantiene mapeada en memoria del host mediante el flag `--lazy-mode auto` para no consumir VRAM.

La relevancia actual es doble: por un lado, demuestra el patrón de despliegue de modelos MoE grandes con tablas PLE masivas en GPUs de consumo mediante mapeo de memoria; por otro, documenta de forma inusualmente detallada las métricas de verificación local (perplejidad, coherencia, repetición de 4-gramas, tasa de "slop"). La licencia es Apache 2.0 y el modelo solo declara inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE híbrido (30 capas GDN linear-attention + 10 capas QSA full-attention), Hyper-Connections, tabla PLE n-grama congelada |
| Parámetros totales | 55.518.065.792 (35.040 M tronco + 20.480 M tabla PLE congelada) |
| Parámetros activos | 3.000 M (aproximado, "3B active" según el autor) |
| Longitud de contexto | 32.768 tokens (configuración de referencia del autor; contexto nativo del base no disponible) |
| Tipos de cuantización | Q8_0 (única publicada en este repo) |
| Idiomas soportados | Inglés (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 shards, 882 tensores, MTP eliminado con `--no-mtp`) |

## Arquitectura y entrenamiento

El tronco es un transformer MoE con atención híbrida: 30 de las 40 capas usan GDN (linear attention con estado recurrente) y 10 usan QSA (atención completa), lo que reduce el coste de atención en contextos largos. Incorpora Hyper-Connections y una tabla de embeddings n-grama Per-Layer Embedding de 20.480 millones de parámetros congelados que actúa como memoria asociativa y que en Q8_0 ocupa 20,27 GiB dentro del shard 2. El fine-tune parte del checkpoint `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B.

El ajuste consiste en un LoRA quirúrgico sobre 272 módulos lineales más 40x32 expertos enrutados, junto con 489 actualizaciones selectivas de pesos completos (hyper-connections, válvulas de shared-expert, parámetros de estado GDN y proyecciones L1 del PLE). El entrenamiento combina ORPO y SFT (fase 2 "Classic Human Writer"), con el razonamiento desactivado como régimen objetivo. Se eliminó la cabeza MTP (multi-token prediction) durante la exportación. No se especifican en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de prosa creativa en inglés con registro humano y baja tasa de muletillas de modelo (0,0 impactos de "AI-slop" por ensayo en la verificación del autor, n=20).
- Escritura de formato largo: media de 293,4 palabras por ensayo en modo sin razonamiento y 718,2 palabras de contenido en modo con razonamiento.
- Modo sin razonamiento como modo primario (`enable_thinking=False` o `reasoning_effort="off"`), con sampling recomendado de temperature 0,7, top_p 0,80, top_k 20 y presence_penalty 1,5.
- Modo con razonamiento opcional (`enable_thinking=True`), con salidas limpias de la etiqueta think en 10/10 pruebas, aunque el fine-tune no está optimizado para este régimen.
- Conversación multi-turno (tag `conversational` en el repo) con plantilla de chat de 11.670 caracteres verificada idéntica a la del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp desde la build b12992 (commit `a274a3948`).
- No se declaran capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Escritura creativa local: generación de relatos y ensayos en inglés con un registro alejado del estilo típico de modelo, aprovechando el fine-tune ORPO + SFT y el sampling con presence_penalty 1,5 que elimina los bucles de repetición al final de escena.
- Redacción de ficción por capítulos: la ventana de 32K tokens permite mantener continuidad de personajes y trama en sesiones largas con caché de prompt (99,32% de acierto en caché de prefijo en caliente según el autor).
- Edición y reescritura de prosa: el modelo puede recibir un borrador y reescribirlo con cadencia humana; la longitud media de frase de 15,72 palabras y la diversidad léxica (TTR 0,5604) documentadas sirven como referencia de estilo.
- Generación de contenido editorial de marketing o divulgación en inglés donde se quiera evitar el tono reconocible de LLM, con verificación de que la perplejidad en corpus de prosa se mantiene en 3,9211 ± 0,10883.
- Despliegue en estaciones de trabajo con dos GPUs de 24 GB: el perfil de referencia (Q8_0, 32K de contexto, `-sm layer -ts 23,21 --lazy-mode auto`) deja 6.820 MiB libres en la segunda GPU, lo que permite ejecutar el modelo junto a otras cargas.
- Evaluación comparativa de fine-tunes de escritura: el repo incluye una comparación pareada stock frente a una variante Pliny delta-merge con métricas de perplejidad, longitud y diversidad léxica, útil como plantilla de evaluación para otros fine-tunes.
- Prototipado de asistentes conversacionales en inglés con llama-server y la API compatible de endpoints, sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Métricas de verificación local publicadas por el autor (no son benchmarks estándar como MMLU o HumanEval, que no se han publicado en la información disponible):

| Métrica | Resultado |
|---|---|
| Perplejidad en prosa retenida (20 chunks) | 3,9211 ± 0,10883 |
| Repetición máxima de 4-gramas (n=20, sin razonamiento) | 0,0235 |
| Banderas automáticas de 4-gramas | 0 |
| Longitud media por ensayo | 293,4 palabras |
| Impactos de "AI-slop" por ensayo | 0,0 |
| Salidas limpias de etiqueta think (n=10, max_tokens=4096) | 10/10 |
| Repetición máxima de 4-gramas (modo razonamiento) | 0,1709 |
| Cumplimiento en pruebas de fricción creativa (n=30) | 100,0%, 0 rechazos enlatados |
| Throughput de generación (llama.cpp b12992) | 103,78 tok/s de media |
| Tiempo de arranque | 8,68 s |
| Acierto de caché de prefijo en caliente | 99,32% |
| VRAM activa GPU 0 / GPU 1 | 19.924 MiB / 17.307 MiB |

Comparación pareada stock frente a variante Pliny delta-merge: perplejidad 3,9211 frente a 4,0821 (+4,11%, dentro del umbral de +8,0%), longitud media 293,4 frente a 304,2 palabras, TTR 0,5604 frente a 0,5505 y cumplimiento de fricción creativa 100,0% en ambos.

## Requisitos de hardware

- VRAM estimada para Q8_0: unos 36,4 GiB en total a 32K de contexto (aproximadamente 19,5 GiB en GPU 0 y 16,9 GiB en GPU 1), con los 20,27 GiB de la tabla PLE mapeados en RAM del host.
- Configuración de referencia: dos GPUs de 24 GB con `-sm layer -ts 23,21 --lazy-mode auto`; deja 6.820 MiB libres en la segunda GPU.
- No cabe en una única GPU de consumo de 24 GB en Q8_0. En configuraciones de menor cuantización no hay datos publicados en este repo (solo se distribuye Q8_0).
- GPUs recomendadas: el perfil verificado usa dos unidades de 24 GB; para una sola GPU haría falta una A100 80 GB, H100 o similar, aunque no se documenta ese escenario.
- Despliegue: llama.cpp build b12992 o superior (commit `a274a3948`), con `llama-server`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `--jinja`, `--cache-prompt` y `--no-context-shift`. El flag `--lazy-mode auto` es obligatorio para evitar que la tabla PLE consuma VRAM.
- Throughput medido: 103,78 tok/s de media en la configuración de referencia.
- No se documentan opciones para vLLM, TGI u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Classic-Human (este) | 55.518 M totales / 3.000 M activos | 32K | Apache 2.0 | Fine-tune de prosa creativa, Q8_0 GGUF | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55.518 M totales / 3.000 M activos | No disponible | Apache 2.0 | Modelo generalista MoE | Hugging Face |
| Variante Pliny delta-merge (mencionada en el repo) | Misma base | 32K | Apache 2.0 | Merge alternativo de escritura | Referenciada, no enlazada |

No se dispone de datos de benchmarks estándar ni de otros fine-tunes comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente para inglés; no se declara soporte multilingüe.
- El fine-tune está optimizado para modo sin razonamiento; en modo con razonamiento puede agotar límites de tokens o terminar antes de tiempo dentro de la etiqueta think.
- Con `presence_penalty=0.0` en modo sin razonamiento pueden aparecer bucles de repetición al final de escena; el autor recomienda fijarlo en 1,5.
- Riesgo de alucinación no cuantificado en la información disponible; es un modelo de escritura, no un sistema de recuperación de hechos.
- Requiere llama.cpp b12992 o superior y el flag `--lazy-mode auto`; omitirlo provoca consumo excesivo de VRAM por la tabla PLE.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 13 de diciembre de 2026: no hay validación independiente de terceros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción; las métricas de verificación son internas y con muestras pequeñas (n entre 10 y 30).
- El modelo base subyacente pertenece a Alibaba Cloud (copyright 2026) y las modificaciones se declaran bajo la sección 4b de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/canarybuilds/Qwen4-35B-A3B-Classic-Human-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime requerido, build b12992): no disponible como enlace en la información proporcionada
- Paper, blog o demo del fine-tune: no disponible en la información proporcionada

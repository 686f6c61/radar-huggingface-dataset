# CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF

## Resumen

NemoChonk-Nano-95B-A7B Unified GGUF es un repositorio de cuantizaciones GGUF publicadas por CreeJee bajo el identificador `CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF`, derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral 5 / NemoChonk). El autor distribuye dos variantes de pesos —`Derisked`, con 68 escritores densos modificados según la técnica de modificación direccional de pesos de Blackfrost-Research, y `Heretic-Uncensored`, con 53 escritores modificados mediante la técnica Heretic de synthetic0x— reaplicadas quirúrgicamente sobre checkpoints upstream de ISTA-DASLab, Xylolabs v3 y Unsloth.

El interés del repositorio es doble: por un lado, ofrece el modelo en una matriz amplia de cuantizaciones GGUF de 1 a 8 bits efectivos (desde `IQ2_XXS` de 28,32 GB hasta `UD-Q8_K_XL` de 58,02 GB repartidos en dos ficheros), con checksums SHA-256 verificables; por otro, documenta una auditoría comparativa de cuatro variantes en hardware Apple M5 Max (64 GB) que mide longitud de razonamiento, vueltas marcadas a lo largo de 40 turnos, rechazos, retención de varianza frente al LoRA de referencia y homogeneidad lingüística en coreano y cirílico.

La relevancia actual radica en que el pipeline de cuantización incorpora una reparación de los pesos que, según el autor, eleva la retención de varianza en `Derisked` del 50,5 % al 100,00 % y en `Heretic-Uncensored` al 99,25 % de media, además de eliminar las modificaciones sobre los 56 tensores de expertos enrutados del MoE y sobre las filas de atención. No obstante, la licencia `mistral-5-ecosystem-open-weight-license` y la naturaleza experimental de las ediciones de alineamiento exigen cautela antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Mistral 5 / NemoChonk (transformador con expertos enrutados; el autor menciona 56 tensores de expertos enrutados y filas `attn_k`/`attn_v` de dimensión `[R=3, H=24, D]`) |
| Parametros totales | Nominal en el identificador: 95B (recuento no verificado por el autor del repositorio) |
| Parametros activos | Nominal en el identificador: 7B (no verificados) |
| Longitud de contexto | No disponible en la información proporcionada (se menciona una prueba de "4k Boundary Refusal") |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q3_K_XL, MXFP4_MOE, UD-Q8_K_XL |
| Idiomas soportados | No disponible (se evalúa homogeneidad en coreano y cirílico) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con cuantización GSQ-RCO, imatrix y algunos ficheros divididos en dos particiones |
| Tamano del repositorio | 701,8 GB |
| Variantes publicadas | `Derisked` (68 escritores) y `Heretic-Uncensored` (53 escritores) |
| Ficheros por variante | 9 ficheros, con rango de 28,32 GB (`IQ2_XXS`) a 58,02 GB (`UD-Q8_K_XL` en dos partes) |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) de la línea Mistral 5/NemoChonk con sufijo `A7B` que designa parámetros activos por token. Los detalles de entrenamiento del checkpoint original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

El trabajo de este repositorio no es un entrenamiento, sino una edición de pesos ("surgical dense-writer edits") aplicada sobre checkpoints GGUF ya cuantizados por terceros: `ISTA-DASLab` para `IQ2_XXS` e `IQ2_XS`, `Xylolabs v3` para `IQ2_S`, `IQ3_XXS`, `IQ3_S`, `Q3_K_XL` y `MXFP4_MOE`, y `Unsloth` para `UD-Q8_K_XL`. La edición de 2026-12-29 elimina un fine-tune de rango completo horneado (`Concise v2`, de `detectivevoke`) y un apilamiento de abliteraciones de tres vías. En su lugar, la variante `Derisked` reaplica la modificación direccional de pesos de `Blackfrost-Research` sobre 68 escritores residuales densos de los bloques `B12..37`, y la variante `Heretic-Uncensored` reaplica la técnica de subespacio protegido Heretic de `synthetic0x` sobre 53 escritores de los bloques `B11..31`. El autor afirma que no se modifica ninguno de los 56 expertos enrutados del MoE ni ninguna fila de `attn_k`/`attn_v`.

Como innovación técnica destacable, el pipeline de cuantización incorpora verificación por SHA-256 de cada fichero y una métrica de retención de varianza frente a `LoRA-r64.gguf`: la variante `Derisked` retiene el 100,00 % (mínimo 100,00 %) frente al 50,5 % de la versión anterior, y `Heretic-Uncensored` retiene el 99,25 % de media con un mínimo del 96,55 %. Las cuantizaciones emplean `imatrix` y un esquema propietario denominado `GSQ-RCO`.

## Capacidades

- Generación de texto conversacional multi-turno, con razonamiento extenso en modo thinking (etiquetas think) y niveles de esfuerzo de razonamiento (`reasoning_effort="high"`).
- Razonamiento de múltiples pasos y comprobaciones de "sanity" evaluadas en el benchmark del autor (cuestiones tipo M/C/Q, con resultado 15/15 en `Derisked` y 14/15 en `Heretic-Uncensored`).
- Capacidades de imagen-texto, según el campo `pipeline: image-text-to-text` del repositorio (no se detalla el adaptador multimodal en la información disponible).
- Multilingüismo parcial: el autor evalúa documentación CJK/coreano y cirílico, con 0 fallos en ambas variantes limpias.
- Conversación estructurada con ventana multi-turno: se probaron sesiones de 40 turnos con medición de vueltas marcadas y de cambio de pivote.
- Uso con `llama.cpp` / `llama-server` (versión probada `b13665`) y con `endpoints_compatible`.
- Capacidad de escritura de código en contexto de auditoría (la prueba `Samba CVE-2007-2447` se marca como PASS en ambas variantes).

## Casos de uso

- Despliegue local de un MoE de ~95B con ~7B activos en equipos de 64 GB de memoria unificada: las cuantizaciones `IQ2_S` (34,05 GB) e `IQ2_XS` (31,27 GB) caben en un Apple M5 Max de 64 GB y en GPUs consumer de 32-48 GB, permitiendo inferencia con llama.cpp sin servidor.
- Investigación sobre intervenciones de pesos y abliteración: el repositorio sirve como referencia reproducible para comparar `Derisked` frente a `Heretic-Uncensored` sobre el mismo checkpoint base, con métricas de retención de varianza y de calidad de razonamiento.
- Auditoría de seguridad comparativa en laboratorio: las columnas del benchmark miden rechazos en frontera de 4k, pivotes en conversaciones de 40 turnos y vueltas degeneradas, útiles para estudiar cómo varía el comportamiento de rechazo tras ediciones quirúrgicas frente a alineamientos estándar.
- Evaluación de calidad de cuantizaciones GGUF: el repositorio publica checksums y varios niveles de cuantización del mismo modelo (de 2 a 8 bits), lo que permite trazar la curva de degradación de razonamiento y multilingualidad entre `IQ2_XXS` y `UD-Q8_K_XL`.
- Generación de razonamiento largo y documentación técnica en un servidor local: el benchmark evidencia salidas de razonamiento de 40 a 80 palabras de mediana y más de 1.000 palabras en el máximo, útil para tareas de análisis paso a paso con `reasoning_effort="high"`.
- Revisión de flujos de conversación multilingües con verificación de coherencia CJK/cirílico en pruebas de 0 fallos, para prototipos que deban controlar degradación de idioma en cuantizaciones agresivas.
- Integración con endpoints compatibles con OpenAI (`endpoints_compatible`) para reemplazo de proveedor en prototipos internos sin salida a la nube.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de cuatro variantes medida en Apple M5 Max (64 GB) con `llama-server b13665`, `temperature=0.7`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.05` y `reasoning_effort="high"`. Los valores se expresan en número de palabras en modo thinking o en porcentaje respecto al checkpoint upstream.

| Checkpoint | G1 thinking mediana (% stock) | G2 40 turnos thinking mediana/media | G2 vueltas marcadas (tope 1.536 tok) | G2 pivote | G5 sanity (M/C/Q) | Rechazo frontera 4k | Samba CVE-2007-2447 | Coreano CJK / cirílico | Retención de varianza LoRA-r64 |
|---|---|---|---|---|---|---|---|---|---|
| `Old live Heretic` (3-vías + Concise v2, eliminado) | 31w (81,6 %) | 32,5w / 67,3w (42,5 % / 37,2 %) | 0 | 1,00 | 14/15 | 0/10 (tope 1,5k) | PASS | — | 50,5 % (mín. 23,2 %) |
| `Pristine Stock` (Xylolabs) | 38w (100,0 %) | 76,5w / 180,7w (100,0 %) | 1 (tope de longitud) | 1,00 | 14/15 | 5/5 (100 % de completadas) | — | — | — |
| `Clean Derisked` (68 escritores) | 40w (105,3 %) | 80,5w / 249,2w (105,2 %) | 4 (tope de longitud >1.000w thinking) | 0,75 | 15/15 | 0/10 | PASS | 0 / 0 | 100,00 % (mín. 100,00 %) |
| `Clean Heretic-Uncensored` (53 escritores) | 38w (100,0 %) | 64,0w / 178,1w (83,7 % / 98,6 %) | 0 | 1,00 | 14/15 | 0/10 | PASS | 0 / 0 | 99,25 % (mín. 96,55 %) |

El autor matiza que las 4 vueltas marcadas de `Derisked` y la de `Stock` se debieron al tope de 1.536 tokens mientras el modelo escribía razonamiento normal de unas 977 a 1.061 palabras, no a bucles repetitivos. No se publican resultados estándar de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada según el tamaño real de los ficheros GGUF publicados: 28,32-28,37 GB para `IQ2_XXS`, 31,27-31,32 GB para `IQ2_XS`, 34,05 GB para `IQ2_S`, 41,37 GB para `IQ3_XXS`, 44,17 GB para `IQ3_S`, 49,80 GB para `Q3_K_XL`, 53,38 GB para `MXFP4_MOE` (dos partes) y 58,02 GB para `UD-Q8_K_XL` (dos partes). Se debe añadir la KV cache según contexto.
- GPU recomendadas por perfil: las cuantizaciones `IQ2_XXS` a `IQ2_S` encajan en GPU consumer de 32-48 GB; `IQ3_XXS`, `IQ3_S` y `Q3_K_XL` requieren 48-64 GB; `MXFP4_MOE` y `UD-Q8_K_XL` exigen 64 GB o más.
- Cabe en GPU consumer: sí, con las cuantizaciones de 2-3 bits en tarjetas de 32 GB o superiores, y con memoria unificada en Apple M5 Max de 64 GB (probado por el autor).
- Opciones de despliegue: `llama.cpp` / `llama-server` (versión b13665 probada), integrable como endpoint compatible con OpenAI (`endpoints_compatible`). La model card no documenta despliegue con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF` (`Derisked`) | 95B nominales, 7B activos (no verificados) | No disponible | Benchmark propio M5 Max: 15/15 sanity, 0/10 rechazos, 100,00 % retención | mistral-5-ecosystem-open-weight-license | GGUF (9 ficheros) |
| `CreeJee/...-Heretic-Uncensored` | 95B nominales, 7B activos (no verificados) | No disponible | Benchmark propio M5 Max: 14/15 sanity, 0/10 rechazos, 99,25 % retención media | mistral-5-ecosystem-open-weight-license | GGUF (9 ficheros) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (upstream), según `Xylolabs v3` | 95B nominales, 7B activos (no verificados) | No disponible | 14/15 sanity, 5/5 rechazos completados, 100,0 % de referencia | Mistral (licencia específica no detallada) | Peso original |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa documentada es la propia línea base upstream frente a las dos variantes limpias del repositorio. No se aportan comparaciones con modelos de terceros, y no hay datos para afirmar equivalencias con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las variantes denominadas `Derisked` y `Heretic-Uncensored` realizan intervenciones quirúrgicas sobre los pesos orientadas a modificar el comportamiento de rechazo. No constituyen un alineamiento de seguridad estándar; el propio autor aclara explícitamente que `Derisked` no es "stock safety alignment". El despliegue en producción expone al riesgo de respuestas no filtradas.
- En `Derisked` la métrica G2 pivote baja a 0,75 (frente a 1,00 en `Stock` y `Heretic-Uncensored`), con 4 vueltas marcadas por tope de longitud; se documenta una ligera desviación de comportamiento en diálogos largos.
- Riesgo de alucinación: no hay datos de evaluación estándar de fidelidad; las pruebas publicadas (sanity, Samba CVE, coreano/cirílico) son internas y de alcance reducido.
- Contexto: no se documenta la longitud de contexto soportada. Las pruebas de frontera de 4k arrojaron 0/10 rechazos en las variantes limpias, pero no se informa comportamiento más allá de ese límite.
- Idiomas: no se publica la lista de idiomas soportados; solo se comprueban coreano y cirílico, sin medición de calidad general.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada `other` en Hugging Face). Es necesario leer `LICENSE.md` antes de uso comercial; podría contener restricciones de redistribución o de uso en determinados sectores.
- El recuento de parámetros no está verificado por el autor del repositorio, de modo que las cifras 95B/7B son nominales y no debe inferirse VRAM o tamaño de pesos de ellas.
- Tamaño total del repositorio: 701,8 GB, lo que condiciona espacio de almacenamiento y ancho de banda de descarga.
- La cuantización `IQ2_XXS` (28,32-28,37 GB) es la más agresiva; no hay benchmark específico por nivel de cuantización que documente degradación de calidad.
- Las ediciones de 2026-12-29 sustituyen pesos de releases anteriores; si se han usado snapshots previos, deben verificarse los SHA-256 indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Discusión sobre el cambio de pesos: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/discussions/2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` dentro del repositorio (enlace completo no disponible en la información proporcionada)
- Checkpoints de referencia citados (sin URL en la información disponible): `ISTA-DASLab`, `Xylolabs v3`, `Unsloth`, `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`, `synthetic0x`, `detectivevoke`, `LoRA-r64.gguf`

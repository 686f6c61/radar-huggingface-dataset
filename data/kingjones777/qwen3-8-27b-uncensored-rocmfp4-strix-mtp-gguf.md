# kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF

## Resumen
Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF es una cuantización GGUF de Qwen/Qwen3.8-27B, publicada por kingjones777, orientada específicamente a la iGPU AMD Radeon 8060S (gfx1151) del chip Strix Halo (Ryzen AI Max+ 395). El repo incluye variantes cuantizadas en formatos ROCmFP4 (ftypes 103 FAST, 106 STRIX_LEAN, 114 y 116 Q6) generadas con el pipeline ROCmFPX a partir de un GGUF BF16 del modelo base.

La particularidad del modelo es que se ha sometido a abliteración para eliminar los mecanismos de rechazo de contenido, lo que lo convierte en un artefacto de investigación y no en un modelo recomendado como valor por defecto en producción. El autor indica explícitamente que la abliteración no añade capacidad y que el repo alineado debe seguir siendo la opción de servicio por defecto.

Los pesos completos del modelo base suman 26.895.998.464 parámetros (aproximadamente 27 B) y el repo ocupa 77,9 GB en total. La cuantización ROCmFP4 STRIX_LEAN ocupa 13,59 GiB y permite inferencia local en Strix Halo con decodificación especulativa (MTP) usando un drafter Q4_0 y `--spec-draft-n-max 4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; cuantización GGUF para llama.cpp / Super Roc) |
| Parametros totales | 26.895.998.464 (~27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados en la configuración de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 ftype 103 (FAST), 106 (STRIX_LEAN); Q6 ftype 114 (AGENT) y 116 (LEAN); drafter MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Super Roc); mmproj Q8_0 para visión |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo base Qwen3.8-27B en la información proporcionada (número de capas, tipo de atención, SiLU/SwiGLU, GQA, etc.). Lo que sí se documenta es el proceso de cuantización: los pesos provienen de un GGUF BF16 del modelo base y se transforman mediante el pipeline ROCmFPX a formatos ROCm-FP4 de 4 bits, con variantes específicas para Strix Halo (gfx1151).

El autor añade dos elementos técnicos relevantes. Primero, un proceso de abliteración aplicado sobre el BF16 antes de cuantizar, que elimina los comportamientos de rechazo de contenido. Segundo, soporte de decodificación especulativa mediante un drafter MTP (`mtp-Qwen3.8-27B-Q4_0.gguf`) con `--spec-draft-n-max 4`; el autor señala que el valor por defecto de llama.cpp de 16 borradores reduce aproximadamente a la mitad el throughput alcanzable, y que el punto óptimo está en n=4. El modelo conserva un modo "thinking" controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).

## Capacidades
- Generación de texto conversacional multi-turno con ventana de contexto de hasta 131.072 tokens.
- Generación de código, con velocidades medidas de hasta 42,80 tok/s en prompts de código bajo MTP n=4.
- Modo razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en la configuración de ejemplo.
- Soporte de tool calling: las mediciones del autor reportan 7/8 en tool calls requeridos y 7/8 en automáticos.
- Soporte de decodificación especulativa (MTP) con drafter Q4_0, que mejora el throughput de generación.
- Capacidad multimodal declarada en el repo (archivo `mmproj-Qwen3.8-27B-Q8_0.gguf`), aunque la build de Super Roc 0.20.0 medida indica visión no soportada.
- Comportamiento sin rechazo de contenido por abliteración (artefacto de investigación).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre el comportamiento de rechazo en un modelo de 27 B, comparando directamente con el repo alineado del mismo autor bajo el mismo pipeline de cuantización.
- Inferencia local en equipos Strix Halo: despliegue en Ryzen AI Max+ 395 con 128 GiB de memoria unificada usando la cuantización STRIX_LEAN de 13,59 GiB, con procesamiento de prompt de 610-720 tok/s y generación de 14-44 tok/s según configuración.
- Asistentes conversacionales de contexto largo: la ventana de 131.072 tokens permite mantener conversaciones extensas o procesar documentos largos en local sin depender de la nube.
- Generación de código en local: con 42,7 tok/s en prompts de código bajo MTP n=4, es viable para autocompletado y generación de fragmentos en entornos de desarrollo sin GPU dedicada.
- Pipelines con tool calling: los resultados de 7/8 en tool calls requeridos y automáticos permiten integrarlo en flujos de agentes que invocan funciones externas, siempre que se acepte el comportamiento sin rechazo.
- Evaluación comparativa de cuantizaciones: el repo incluye cuatro ftypes (103, 106, 114, 116) que permiten medir el compromiso entre tamaño, perplejidad y velocidad en la misma arquitectura de hardware.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite reproducir y ajustar la profundidad de borradores (n=4 como punto óptimo documentado) en llama.cpp y Super Roc.
- Pruebas de concepto en GPUs AMD RDNA 3, 3.5 y 4: existe una build de vista previa (AMD Preview 1) para gfx1100/1101/1102/1103, gfx1150/1152 y gfx1200/1201, útil para validar el pipeline ROCmFP4 fuera de Strix Halo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de inferencia medidas en Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4, MTP `--spec-draft-n-max 4`, `-fa on`, ctx 8192, batch 1, temperatura 0, thinking off, medianas en caliente de 3 ejecuciones):

| Build | ftype | Tamano | prose tok/s | code tok/s |
|---|---|---|---|---|
| Unc FAST | 103 | 13,33 GiB | 23,08 | 42,80 |
| Unc STRIX_LEAN | 106 | 13,59 GiB | 24,73 | 42,70 |
| Unc Q6 AGENT | 114 | 23,15 GiB | no disponible | ~23 (smoke sin spec) |
| Unc Q6 LEAN | 116 | 20,37 GiB | no disponible | ~10 sin spec / ~28 con MTP n=4 |

Otras métricas publicadas por el autor (Super Roc 0.26.6 en Lemonade, Ryzen AI Max+ 395, 128 GiB, MTP con 4 borradores y prompt lookup):

| Metric | Value |
|---|---|
| Prompt processing (14.400-22.200 tokens) | 720 tok/s |
| Generación | 44,4 tok/s |
| Load time | 4 s |
| Prompt tok/s (p1k) | 610,8 |
| Prompt tok/s (p8k) | 626,0 |
| Generation tok/s (p1k) | 14,73 |
| Generation tok/s (p8k) | 14,06 |
| Code generation tok/s | 14,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |

Referencia del repo alineado publicada por el autor: STRIX 105 con MTP n=4 alcanza 30,30 tok/s; STRIX_LEAN 106 ocupa 13,59 GiB con perplejidad 5,8871.

## Requisitos de hardware
- VRAM/memoria: ROCmFP4 FAST 103 ocupa 13,33 GiB; STRIX_LEAN 106 ocupa 13,59 GiB; Q6 LEAN 116 ocupa 20,37 GiB; Q6 AGENT 114 ocupa 23,15 GiB. El repo completo ocupa 77,9 GB.
- GPU objetivo principal: iGPU Radeon 8060S (gfx1151) del Ryzen AI Max+ 395 con 128 GB de memoria unificada y ROCm 7.2.4.
- GPUs AMD adicionales (vista previa, sin velocidades publicadas): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante AMD Preview 1. Si la GPU tiene menos memoria que el modelo, algunas capas se mantienen en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no disponible; el repo está orientado a ROCm y llama.cpp/Super Roc.
- Despliegue: Super Roc (motor local para Strix Halo), llama.cpp/ggml, Lemonade (cliente con integración mediante `lemonade config set llamacpp.rocm_bin`). No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: carga en 4 s; prompt processing de 610,8-720 tok/s; generación de 14,06-44,4 tok/s según configuración y si se usa MTP; código a 42,70-42,80 tok/s con MTP n=4.
- Decodificación especulativa: requiere el drafter `mtp-Qwen3.8-27B-Q4_0.gguf` y `--spec-draft-n-max 4`; el valor por defecto de 16 reduce el throughput aproximadamente a la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF | ~27 B (26,9 B) | 131.072 tokens | 23-44 tok/s en Strix Halo con MTP; 610-720 tok/s de prompt | apache-2.0 | GGUF para ROCm/llama.cpp/Super Roc; 6.791 descargas |
| Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF (repo alineado del mismo autor) | ~27 B | 131.072 tokens | 30,30 tok/s con MTP n=4 (STRIX 105); PPL 5,8871 en STRIX_LEAN 106 | apache-2.0 | GGUF para ROCm/llama.cpp/Super Roc; recomendado como valor por defecto |
| Qwen/Qwen3.8-27B (modelo base) | ~27 B | no disponible | no disponible | apache-2.0 | Pesos originales en Hugging Face |

Los dos repos GGUF del mismo autor comparten pipeline de cuantización y hardware objetivo; la diferencia es la abliteración y, según el autor, FAST (103) está dominado en la familia alineada (misma velocidad, peor perplejidad), por lo que recomienda 106 salvo que se necesite el archivo más pequeño. No se dispone de comparativas con otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- La abliteración elimina el rechazo de contenido pero no añade capacidad; el autor lo declara explícitamente como artefacto de investigación y desaconseja usarlo como valor por defecto en producto.
- Riesgo de respuestas dañinas o inapropiadas: al eliminar los mecanismos de rechazo, el modelo puede generar contenido que el modelo base rechazaría.
- La build medida de Super Roc 0.20.0 no soporta visión, pese a que el repo incluye `mmproj-Qwen3.8-27B-Q8_0.gguf`; la capacidad multimodal no está verificada en esta build.
- Idiomas soportados no documentados en la información disponible.
- En la familia alineada, FAST (103) está dominado (misma velocidad, peor perplejidad); el autor recomienda 106.
- Q6 LEAN (ftype 116) no equivale al LEAN de la tarjeta; el LEAN de la tarjeta es 106.
- La decodificación especulativa con el valor por defecto `--spec-draft-n-max 16` reduce el throughput aproximadamente a la mitad; el punto óptimo documentado es n=4.
- Las velocidades publicadas corresponden a Strix Halo (gfx1151); para RDNA 3, 3.5 y 4 solo hay build de vista previa sin velocidades publicadas, y con menos memoria que el modelo algunas capas caen a memoria del sistema con penalización de velocidad.
- Licencia apache-2.0: permite uso comercial, pero la abliteración introduce riesgos de contenido que deben gestionarse con filtros y políticas propias.
- El tamaño del repo (77,9 GB) y las variantes Q6 (20-23 GiB) requieren memoria unificada o VRAM considerable.

## Enlaces
- Repo Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF
- Repo alineado del mismo autor: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad en GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Pipeline ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Vídeo de velocidad: https://huggingface.co/kingjones777/Qwen3.8-27B-Uncensored-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b-uncensored.mp4

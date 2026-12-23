# ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen

Este repositorio publica cuantizaciones GGUF no uniformes de Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text con 26.895.998.464 parámetros, desarrollado por ISTA-DASLab (Deep Algorithms and Systems Lab, Institute of Science and Technology Austria). El problema que resuelve es el de comprimir un modelo de 27B a entre 2,50 y 3,50 bits por peso sin degradar las capacidades de razonamiento, manteniendo la compatibilidad con el ecosistema GGUF estándar (`llama.cpp`, Ollama, LM Studio).

La aproximación técnica combina dos métodos propios: GSQ (Gumbel-Softmax Quantization), que aprende de forma conjunta las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, y RCO (Riemannian Constrained Optimization), que asigna un tipo de cuantización distinto a cada uno de los tensores bajo una restricción de presupuesto total de tamaño, reformulada como una variedad riemanniana suave en el espacio de logits.

Su relevancia actual radica en que la variante IQ3_S (3,50 bpw, 11,8 GB) iguala exactamente al modelo base BF16 en AIME25 (100,00) y LiveCodeBench v6 (85,71), y queda a 0,51 puntos en GPQA-Diamond, con algo más de una quinta parte del tamaño del BF16. Se distribuye además un proyector de visión (`mmproj`) en BF16 y builds opcionales con la cabeza de Multi-Token Prediction para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; cuantizaciones GGUF con asignación de tipo por tensor) |
| Parametros totales | 26.895.998.464 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible para esta release) |

Archivos publicados:

| Archivo | bpw | Tamano | Notas |
|---|---|---|---|
| `Qwen3.8-27B-GSQ-RCO-IQ2_XS.gguf` | 2,50 | 8,4 GB | El más pequeño; zero-shot por encima del baseline BF16 |
| `Qwen3.8-27B-GSQ-RCO-IQ2_S.gguf` | 2,75 | 9,3 GB | Iguala al modelo base en AIME25 |
| `Qwen3.8-27B-GSQ-RCO-IQ3_XXS.gguf` | 3,00 | 10,1 GB | Punto de operación sólido en general |
| `Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` | 3,50 | 11,8 GB | Recomendado; task-lossless |
| `mmproj-Qwen3.8-27B-BF16.gguf` | 16 | 0,9 GB | Codificador de visión y proyector, para uso multimodal |

Cada cuantización dispone además de una build opcional `-mtp` (unos 0,35 GB más grande) que incluye la cabeza de Multi-Token Prediction del modelo para decodificación especulativa en `llama.cpp`. Los pesos son idénticos en lo demás, por lo que la calidad no cambia.

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base Qwen3.8-27B, sino el procedimiento de cuantización aplicado. En lugar de la cuantización uniforme, que aplica un único tipo a todos los tensores de pesos, cada fichero asigna un tipo de cuantización distinto a cada tensor. La asignación se obtiene mediante una búsqueda basada en gradientes que reparte la precisión según la sensibilidad por tensor, sujeta a un presupuesto total de tamaño.

Los dos componentes del método son:

- **GSQ (Gumbel-Softmax Quantization)**: cuantización escalar de post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax. Según la model card, cierra la mayor parte de la brecha entre cuantización escalar y vectorial a 2-3 bits, manteniéndose desplegable en formatos escalares estándar como GGUF.
- **RCO (Riemannian Constrained Optimization)**: asigna uno de K tipos de cuantización a cada uno de los N tensores bajo un presupuesto total de tamaño. La restricción de presupuesto se reformula como una variedad riemanniana suave en el espacio de logits, lo que permite optimizar directamente sobre la pérdida de la tarea con gradientes, imponiendo el presupuesto de forma exacta y sin hiperparámetros específicos de la restricción.

No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. Sí se menciona el uso de `imatrix` (según los tags del Hub) y la existencia de una cabeza MTP para decodificación especulativa. Los ficheros resultantes son GGUF estándar y funcionan sin modificaciones en `llama.cpp`, Ollama y LM Studio.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), mediante el proyector de visión `mmproj-Qwen3.8-27B-BF16.gguf`.
- Razonamiento matemático: la variante IQ3_S iguala al BF16 en AIME25 con 100,00.
- Generación de código: LiveCodeBench v6 con 85,71 en IQ3_S, idéntico al BF16.
- Razonamiento científico: GPQA-Diamond a 0,51 puntos del BF16 en IQ3_S.
- Decodificación especulativa mediante la cabeza Multi-Token Prediction en las builds `-mtp`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Despliegue multimodal en hardware de gama media**: cargando `Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` (11,8 GB) junto con `mmproj-Qwen3.8-27B-BF16.gguf` (0,9 GB) en `llama.cpp` u Ollama, se obtiene un asistente imagen-texto con calidad prácticamente idéntica al BF16 en un equipo con 16 GB de VRAM.
- **Razonamiento matemático en producción con presupuesto de memoria ajustado**: la variante IQ3_S mantiene AIME25 en 100,00, por lo que es adecuada para pipelines de resolución de problemas matemáticos donde el BF16 no cabe en la GPU disponible.
- **Generación y revisión de código en CI/CD**: con LiveCodeBench v6 en 85,71 (idéntico al BF16), el modelo puede integrarse en pipelines de revisión automática de parches o generación de tests sin renunciar a la calidad del modelo completo.
- **Servidor de inferencia local con decodificación especulativa**: usando las builds `-mtp`, la cabeza Multi-Token Prediction permite acelerar la generación en `llama.cpp` manteniendo pesos idénticos y, por tanto, la misma calidad.
- **Evaluación de modelos en entornos con memoria limitada**: la variante IQ2_XS (8,4 GB) supera el baseline BF16 en el promedio zero-shot, lo que la hace útil para prototipado rápido y experimentación en máquinas de consumo.
- **Asistentes de documentación técnica con imágenes**: el pipeline `image-text-to-text` permite alimentar capturas de pantalla, diagramas o figuras de documentación junto con preguntas en texto para generar explicaciones.
- **Cuantización como referencia metodológica**: investigadores que necesiten reproducir o comparar GSQ y RCO pueden usar estos ficheros como punto de partida frente a las cuantizaciones Unsloth Dynamic (UD) del mismo modelo base.

## Benchmarks y rendimiento

La model card indica que todos los modelos se evalúan frente al modelo base BF16 y frente a las cuantizaciones Unsloth Dynamic (UD) del mismo modelo base, reportando perplejidad en wikitext2, C4 y FineWeb-Edu, el promedio de cinco tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, piqa), la recuperación (promedio zero-shot relativo al BF16) y tres benchmarks de razonamiento y generación: AIME25, GPQA-Diamond y LiveCodeBench v6.

Los únicos valores numéricos concretos presentes en la información proporcionada son los siguientes:

| Metrica | IQ3_S (3,50 bpw) | BF16 (base) |
|---|---|---|
| AIME25 | 100,00 | 100,00 |
| LiveCodeBench v6 | 85,71 | 85,71 |
| GPQA-Diamond | dentro de 0,51 puntos del BF16 | referencia |

Para IQ2_S se indica que iguala al modelo base en AIME25, y para IQ2_XS que supera el baseline BF16 en el promedio zero-shot. La tabla completa de resultados (perplejidades, promedio zero-shot, recuperación y comparación con UD) no está incluida en la información disponible; la model card remite a las gráficas `task_avg_vs_avg_bit_width` y `mtp_speculative_decoding` del repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo pesos, sin contar caché KV ni overhead):
  - IQ2_XS: 8,4 GB
  - IQ2_S: 9,3 GB
  - IQ3_XXS: 10,1 GB
  - IQ3_S: 11,8 GB
  - Proyector de visión BF16: 0,9 GB adicionales si se usa multimodal
  - Builds `-mtp`: unos 0,35 GB adicionales
- **GPU recomendadas**: no disponible en la información proporcionada (no se listan modelos concretos como A100, H100 o RTX 4090).
- **Cabe en GPU de consumo**: sí, las cuatro cuantizaciones caben en GPUs de consumo con 12-16 GB de VRAM; IQ2_XS e IQ2_S caben en tarjetas de 8-10 GB. La cifra exacta de VRAM necesaria con caché KV depende de la longitud de contexto, que no está disponible.
- **Opciones de despliegue**: `llama.cpp`, Ollama y LM Studio, sin modificaciones, al ser GGUF estándar. La decodificación especulativa con la cabeza MTP requiere `llama.cpp`.
- **Latencia y throughput**: no disponible. La model card incluye una gráfica de decodificación especulativa con la cabeza MTP, pero no se proporcionan cifras de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B GSQ-RCO (este repo) | 26,9B | no disponible | GGUF (2,50-3,50 bpw) | Apache 2.0 | Cuantización no uniforme con asignación por tensor vía GSQ + RCO; incluye `mmproj` y builds MTP |
| Qwen3.8-27B BF16 (base) | 26,9B | no disponible | BF16 | Apache 2.0 | Referencia de calidad; tamaño completo, no cabe en GPU de consumo |
| Qwen3.8-27B Unsloth Dynamic (UD) | 26,9B | no disponible | GGUF | Apache 2.0 | Cuantizaciones dinámicas del mismo base; usadas como comparación en la evaluación, sin cifras disponibles aquí |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa entre ellos.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible; la información proporcionada no describe sesgos del modelo base ni de las cuantizaciones.
- **Riesgo de alucinación**: no se reporta una evaluación específica de alucinación. Como todo modelo generativo, existe riesgo, y las cuantizaciones de 2 bits (IQ2_XS, IQ2_S) son las más expuestas a degradación en tareas no cubiertas por los benchmarks reportados.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada, lo que impide evaluar su idoneidad para casos de uso con ventanas largas o requisitos multilingües.
- **Restricciones de licencia**: Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia. No se indican restricciones adicionales específicas del modelo base en la información disponible.
- **Caveats para producción**:
  - La cuantización no uniforme asigna tipos distintos por tensor; el rendimiento real depende de que el runtime GGUF respete esa asignación (los ficheros son GGUF estándar y funcionan en `llama.cpp`, Ollama y LM Studio, pero no se garantiza compatibilidad con otros backends no mencionados).
  - La cabeza MTP solo está presente en las builds `-mtp`; sin ellas no hay decodificación especulativa.
  - El uso multimodal requiere cargar además el `mmproj` en BF16 (0,9 GB), que no está cuantizado.
  - La cuantización IQ3_S se describe como task-lossless en los benchmarks reportados (AIME25, LiveCodeBench v6, GPQA-Diamond), pero no se aportan datos de perplejidad ni de tareas zero-shot en la información disponible para verificar el resto de capacidades.
  - El repositorio tiene un tamaño total de 81,5 GB, por lo que la descarga completa de todas las variantes es considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
- Banner del repositorio: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/assets/banner.png
- Gráfica task average vs bit-width: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/assets/plots/Qwen3.8-27B-task_avg_vs_avg_bit_width.png
- Gráfica de decodificación especulativa con la cabeza MTP: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/assets/plots/Qwen3.8-27B-mtp_speculative_decoding.png

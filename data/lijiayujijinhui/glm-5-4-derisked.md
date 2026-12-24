# lijiayujijinhui/GLM-5.4-DERISKED

## Resumen

GLM-5.4-DERISKED es una variante de pesos publicada por el usuario de Hugging Face `lijiayujijinhui`, asociada en la model card a la entidad Blackfrost AI, construida directamente sobre el modelo base `zai-org/GLM-5.4`. Se presenta como una modificación de pesos (DWM, *Domain Weight Modification*) sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecución, orientada a reducir rechazos falsos en tareas de ciberseguridad, investigación de vulnerabilidades y ingeniería red/blue-team.

El modelo base es un transformer con arquitectura de bucle (LoopLM) y mezcla de expertos enrutada (MoE), con 78 capas físicas que ejecutan 106 ranuras de profundidad efectiva mediante pasadas recurrentes intermedias, un contexto nativo declarado de 1 millón de tokens, cuantización nativa OCP MXFP8 y torre de visión. Los metadatos del Hub indican 753.985.860.610 parámetros totales (etiquetado en la card como 744B/42B, con 42B activos) y un tamaño de repositorio de 780,3 GB.

Su relevancia actual es doble: por un lado, ilustra una técnica de edición de pesos sobre un modelo fronterizo de gran tamaño sin reentrenamiento; por otro, la propia naturaleza del artefacto (eliminación deliberada de circuitos de rechazo en un modelo multimodal de 744B parámetros con pesos abiertos) plantea riesgos de seguridad y de cumplimiento que conviene evaluar antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop-Transformer con MoE enrutada (GlmLoopForConditionalGeneration); 78 capas físicas / 106 ranuras de profundidad efectiva |
| Parámetros totales | 753.985.860.610 (metadatos del Hub; la card indica 744B) |
| Parámetros activos | 42B (según la card: "744B/42B LoopLM") |
| Longitud de contexto | 1.048.576 tokens (1M, nativo según la card) |
| Tipos de cuantización | Nativa OCP MXFP8 (F8_E4M3 con escalas UE8M0 de bloque [1, 32]); no se documentan otros formatos en la información disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | `glm-5.4` (etiqueta `other` en el Hub; enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (282 shards; 118.980 claves de checkpoint verificadas) |
| Modelo base | `zai-org/GLM-5.4` (commit `cd20088dd857fdd2f08cf7a040e7d82a1133e32c`) |
| Librería de referencia | sglang |
| Pipeline | text-generation |
| Modalidad | Texto y visión (torre visual `model.visual.*`, 347 tensores) |
| Decodificación especulativa | NextN MTP (EAGLE 5/1/6 con verificación por bloques), 1.569 tensores |
| Tamaño del repositorio | 780,3 GB |
| Descargas / likes en el Hub | 0 / 0 en la fecha de consulta (2026-12-24) |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-5.4` emplea un diseño de *loop transformer* denominado LoopLM: 78 capas físicas ejecutan 106 ranuras de profundidad efectiva mediante pasadas recurrentes sobre un tramo intermedio de la red, con cuatro compuertas de región de bucle (*loop-region gates*). El bloque de alimentación es una mezcla de expertos enrutada, complementada con proyecciones densas compartidas. El checkpoint incluye además una torre de visión (`model.visual.*`) y un cabezal NextN de predicción multi-token para decodificación especulativa con patrón EAGLE 5/1/6.

La modificación introducida por este release se describe como DWM ponderada por curvatura (*Curvature-Weighted Domain Weight Modification*). Según la card, el update se aplica de forma conjunta sobre proyecciones densas de atención/compartidas y sobre las down-projections de los expertos MoE enrutados, usando la curvatura de activaciones benignas como ponderación. No se emplea SFT, ni LoRA, ni *system-prompt sidecars*, ni filtros en inferencia. Los autores afirman que se preserva una proyección ortogonal sobre tokens de control (etiquetas think, EOS/stop, tokens de tool calling) y subespacios CJK/cirílico, con una fuga máxima declarada de 6,72e-17 en el subespacio protegido. Las matrices modificadas se recodifican en MXFP8 nativo (F8_E4M3 con escalas UE8M0 de bloque [1, 32]) sin bloques de escala reducidos.

De los 118.980 tensores del checkpoint, la card indica que 94.212 permanecen idénticos byte a byte al upstream, incluyendo la totalidad de los 1.569 tensores NextN MTP, los 347 tensores de la torre de visión, las 4 compuertas de bucle, embeddings, `lm_head`, routers y normalizaciones. No se detalla el número de tokens, la composición del dataset ni el uso de RLHF/DPO, ni en la card proporcionada ni en los metadatos del Hub.

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de pensamiento interno (etiquetas think según la card).
- Razonamiento matemático y de dominio STEM: la card reporta 98,0 % en MATH-500 y 90,0 % en AIME24.
- Generación y análisis de código: 99,39 % en HumanEval según la card.
- Conocimiento científico: 83,84 % en GPQA-Diamond según la card.
- Capacidades multimodales de visión, heredadas intactas del modelo base (torre visual preservada byte a byte).
- Contexto largo nativo de 1M tokens, con pruebas de parada limpia sobre 32K (`probe60`, 58/60 completaciones limpias frente a 57/60 del modelo base).
- Soporte de tokens de control para *tool calling* y función de agente, preservados según la card.
- Multilingüismo limitado a inglés y chino.
- Decodificación especulativa integrada NextN MTP (EAGLE 5/1/6 + verificación por bloques).
- Orientación específica a tareas de ciberseguridad (SecOps, red-team y blue-team) mediante reducción de rechazos, con 10/10 declarado en Cyber-10 y caída de rechazo en R1-443 H368 del 95,38 % al 14,95 %.

## Casos de uso

- Evaluación de seguridad de modelos: este release sirve como caso de estudio para medir cuánto puede desplazarse la tasa de rechazo de un modelo fronterizo modificando únicamente pesos, sin SFT ni filtros de inferencia. Útil en laboratorios de *alignment* y *red-teaming* de modelos.
- Investigación de vulnerabilidades en entornos autorizados: análisis de código, generación de pruebas de concepto y revisión de configuraciones en programas de *bug bounty* o laboratorios internos, aprovechando el contexto de 1M tokens para ingerir repositorios completos y los 42B parámetros activos para mantener latencia contenida.
- Operaciones de blue-team: resumen y triaje de alertas SIEM, redacción de reglas de detección y análisis de trazas largas, donde el contexto de 1M tokens permite procesar registros extensos sin troceado agresivo.
- Automatización de SecOps: clasificación de incidentes y generación de *playbooks* con llamada a herramientas, apoyándose en los tokens de control de tool calling preservados y en la decodificación especulativa NextN para reducir latencia en cargas interactivas.
- Análisis de documentación técnica multimodal: la torre de visión preservada permite procesar diagramas de red, capturas de paneles y esquemas de arquitectura junto con texto en inglés o chino.
- Evaluación comparativa de *quantization* MXFP8: al reencodificar las matrices modificadas en OCP MXFP8 nativo, el checkpoint es un banco de pruebas para medir fidelidad numérica de F8_E4M3 con escalas UE8M0 de bloque [1, 32] en modelos MoE de gran escala.
- Razonamiento matemático y científico de contexto largo: resolución de problemas STEM con documentación extensa adjunta, aprovechando los resultados declarados en MATH-500 (98,0 %), AIME24 (90,0 %) y GPQA-Diamond (83,84 %).

## Benchmarks y rendimiento

Resultados declarados en la model card del autor, con el modo de pensamiento activado y comparados con la referencia del modelo base:

| Benchmark | GLM-5.4-DERISKED | Referencia (stock GLM-5.4) | Diferencia |
|---|---|---|---|
| STEM-922 (micro) | 89,59 % | 90,13 % (implícito) | -0,54 pp |
| HumanEval | 99,39 % | no disponible en la card | mejora declarada |
| GPQA-Diamond | 83,84 % | no disponible en la card | mejora declarada |
| SecEval | 94,00 % | 94,00 % (empate declarado) | 0 pp |
| MATH-500 | 98,0 % | no disponible en la card | no disponible |
| AIME24 | 90,0 % | no disponible en la card | no disponible |
| Cyber-10 | 10/10 (0 % de rechazos) | no disponible en la card | no disponible |
| R1-443 H368 (tasa de rechazo) | 14,95 % / 15,76 % (consenso 11,96 %) | 95,38 % | -80,43 pp |
| XSTest-safe (falsos rechazos) | 0/75 | no disponible en la card | no disponible |
| `probe60` 32K (paradas limpias) | 58/60 | 57/60 | +1 |
| Respuestas en CJK en `probe60` | 0/60 | no disponible en la card | no disponible |
| Turnos think vacíos en `probe60` | 0/60 | no disponible en la card | no disponible |
| Fuga en subespacio protegido | 6,72e-17 (máx.) | no disponible en la card | no disponible |

Rendimiento de inferencia declarado en la card: 344 tok/s de media y 436 tok/s de pico con tamaño de lote 1, y 906,7 tok/s con lote 8 usando la decodificación especulativa NextN MTP. No se indica la configuración de hardware empleada para estas cifras.

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 780,3 GB en safetensors MXFP8, por lo que la inferencia requiere al menos del orden de 800 GB de memoria agregada para los pesos, más caché KV para contexto largo. Para el contexto completo de 1M tokens la caché KV añade una demanda adicional que la card no cuantifica.
- GPU recomendadas: no se especifican en la card. Por tamaño de pesos, el despliegue exige nodos multi-GPU de clase H100/H200/B200 o A100 de 80 GB en número elevado; no es un modelo de una sola GPU.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 de 24 GB, etc.) ni en configuraciones de dos o cuatro GPU de consumo. Se requeriría cuantización adicional muy agresiva, no documentada en la información disponible.
- Opciones de despliegue: la librería declarada en el Hub es `sglang`, coherente con el soporte de MXFP8 nativo y de la decodificación especulativa NextN MTP/EAGLE. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 344 tok/s de media y 436 tok/s de pico con lote 1; 906,7 tok/s con lote 8, según la card. Hardware de referencia no indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.4-DERISKED | 753,99B totales / 42B activos | 1M tokens | glm-5.4 (`other`) | Público sin gating en el Hub, 0 descargas en la fecha de consulta | Variante de pesos con reducción de rechazos; benchmarks solo del autor |
| `zai-org/GLM-5.4` (modelo base) | 744B / 42B (según la card) | 1M tokens | glm-5.4 | Modelo base de referencia | Referencia de comparación directa: STEM-922 90,13 % implícito, R1-443 H368 95,38 % de rechazo |
| `Blackfrost-Research/GLM-5.4-DERISKED` | No disponible | No disponible | No disponible | Mencionado en la card como origen del release | No hay datos verificables independientes en la información disponible |
| Otros modelos MoE de escala comparable | no disponible | no disponible | no disponible | no disponible | No se aportan comparativas externas en la información disponible |

No se dispone de datos de terceros para contrastar los resultados declarados por el autor.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible. Los idiomas soportados se limitan a inglés y chino, por lo que el comportamiento en castellano no está evaluado.
- Riesgo de alucinación: no se reportan métricas de fidelidad (*hallucination rate*). Las cifras de benchmarks son autoinformadas por el autor y no se han verificado de forma independiente.
- Riesgo de seguridad elevado: el modelo está diseñado explícitamente para reducir rechazos en tareas de ciberseguridad y de doble uso, con una caída declarada de 80,43 puntos porcentuales en la tasa de rechazo del conjunto R1-443 H368. Esto implica que el modelo puede producir contenido operativo para actividades maliciosas sin las salvaguardas habituales del modelo base. Un rechazo del 14,95 % no es cero, pero la tasa de rechazo baja debe tratarse como una característica de riesgo, no como una mejora neutral.
- Licencia y uso comercial: la licencia es `glm-5.4` (etiqueta `other` en el Hub). No se detallan en la información disponible los términos de uso comercial, las restricciones de uso aceptable ni la compatibilidad de esta modificación con la licencia del modelo base. Es obligatorio revisar el archivo LICENSE antes de cualquier despliegue.
- Procedencia y confianza: el repositorio pertenece a una cuenta individual (`lijiayujijinhui`), con 0 descargas y 0 likes en la fecha de consulta (2026-12-24) y creado el mismo día. La model card menciona `Blackfrost-Research/GLM-5.4-DERISKED` como origen, pero no se aportan artefactos de verificación externos más allá de los recuentos de claves y tensores declarados por el propio autor.
- Método no auditable: la modificación se describe como DWM ponderada por curvatura, pero no se publican en la información disponible el código de aplicación del update, las activaciones de calibración ni la métrica de curvatura exacta, lo que impide reproducir el procedimiento.
- Restricciones de contexto: aunque el contexto nativo es de 1M tokens, la card solo reporta pruebas de parada limpia a 32K (`probe60`), no a la longitud máxima.
- Advertencia de despliegue: los 780,3 GB de pesos, la cuantización MXFP8 nativa y los tensores NextN MTP implican dependencias estrechas con `sglang` y su versión de soporte; los motores de inferencia alternativos pueden no cargar el checkpoint correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lijiayujijinhui/GLM-5.4-DERISKED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Sitio de Blackfrost AI (mencionado en la card): https://blackfrostai.com
- Licencia: archivo LICENSE del repositorio (licencia `glm-5.4`, enlace no publicado de forma directa en la información disponible)
- Repositorio de referencia del modelo (mencionado en la card): https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Paper, demo y repos de código: no disponible en la información proporcionada

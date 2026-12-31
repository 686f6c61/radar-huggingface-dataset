# lijiayujijin/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es un fine-tune del modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario lijiayujijin (asociado a Blackfrost AI) bajo licencia MIT. El modelo conserva la arquitectura MoE (mixture-of-experts) del original, su contexto nativo de 1M tokens, sus pesos nativos en MXFP4/FP8 y la decodificación especulativa DSpark de 5 tokens, pero añade una modificación de pesos de dominio (DWM v2, "curvature-weighted") orientada a reducir rechazos excesivos en dominios de ciberseguridad y razonamiento sin pasar por SFT ni LoRA adapters.

La propuesta de valor es un modelo "des-riesgado" ("derisked") para operaciones de seguridad —red team, blue team y SecOps— con el mismo rendimiento del modelo original en benchmarks STEM y de código, pero con tasas de rechazo adicionales mucho más bajas. El autor reporta 0,68% / 1,13% de rechazos en un conjunto R1-443 y 10/10 en Cyber-10, además de protección ortogonal frente a los tokens de control y los spans multimodales para evitar glitches en el formato de razonamiento.

Es relevante ahora porque propone una alternativa abierta y sin gate para aplicaciones de seguridad ofensiva y defensiva que suelen chocar con filtros de modelos alineados, manteniendo una ventana de contexto de 1M tokens que permite análisis de repositorios o tráfico completos. El repo ocupa aproximadamente 510 GB y está pensado para despliegue con SGLang sobre GPUs de gran capacidad tipo B300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) basada en transformer, con decodificacion especulativa DSpark de 5 tokens y soporte nativo FP8/MXFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; el recuento de parametros activos no se detalla) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8, MXFP4 (pesos nativos del modelo base) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card; se mencionan subspacios CJK y cirilicos protegidos durante la edicion de pesos) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 510,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE con pesos en FP8 y MXFP4, contexto nativo de 1M tokens y decodificación especulativa DSpark de 5 tokens. No se han publicado en la model card detalles sobre el número de tokens de entrenamiento del modelo base ni su composición del dataset.

El ajuste añadido por el autor es una modificación de pesos de dominio (DWM v2, "curvature-weighted") que, sin SFT ni adaptadores LoRA ni sidecars de system-prompt, aplica proyecciones ortogonales ponderadas por curvatura sobre 24 matrices de proyección de salida de atención en FP8. El objetivo declarado es reducir rechazos en dominios de ciberseguridad con una distorsión benigna de 2,33× menor que la versión DWM v1 de diciembre de 2024. Además, se aplica protección ortogonal a precisión de máquina sobre tokens de control (etiquetas think, EOS, DSML) y spans multimodales, con una fuga máxima en subespacios protegidos de 3,72e-17, para evitar corrupción de etiquetas think y paradas abruptas.

## Capacidades

- Generación de texto conversacional con modo de razonamiento nativo (etiquetas think).
- Razonamiento matemático de alta precisión: 90/90 en AIME 2024/2025/2026 según el autor.
- Generación y análisis de código: 89,14% en LiveCodeBench v6 según el autor.
- Soporte de tool calling y function calling mediante DSML.
- Capacidad multimodal: la model card menciona spans multimodales (imágenes y vídeo) y protección de los mismos durante la edición de pesos.
- Ventana de contexto nativa de 1M tokens, sin necesidad de truncar sesiones largas.
- Despliegue orientado a razonamiento agentico multietapa y sesiones prolongadas (con DSpark para acelerar la decodificación).
- No se declara soporte multilingüe más allá del inglés, aunque se protegen los subespacios CJK y cirílicos.

## Casos de uso

- Red team automatizado: el modelo puede redactar payloads, análisis de exploitaciones y estrategias de ataque en sesiones de pentest, sin evitar por defecto las solicitudes de seguridad ofensiva que por lo general provocan rechazo en modelos alineados.
- Blue team y SecOps: triaje de alertas y análisis de logs extensos gracias a la ventana de 1M tokens, manteniendo contexto de incidentes completos sin troceado agresivo.
- Análisis de código en producción: revisión de pull requests, detección de vulnerabilidades y generación de propuestas de patch mediante tool calling con DSML sobre repositorios enteros de hasta millones de tokens.
- Asistentes de ingeniería en sesiones agenticas largas: la protección de tokens de control y la decodificación especulativa DSpark (818–945 tokens/s en BS=1) reduce el riesgo de paradas abruptas y corrupción de etiquetas think.
- Evaluación de seguridad y generación de conjuntos de datos adversarios: el modelo es indicado para generar prompts y respuestas de ciberataque que sirvan como corpus de entrenamiento o evaluación.
- Análisis documental multimodal: la card menciona spans multimodales protegidos, por lo que el modelo es adecuado para tareas en las que se añaden imágenes o vídeo al prompt y no se desea que la edición de pesos interrumpa dichos spans.
- Investigación en alineación y evaluación de rechazo: útil para estudiar estrategias que reducen falsos positivos manteniendo coherencia (443/443 respuestas coherentes según la card).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (modo thinking activado, comparados con el modelo base sin editar):

| Benchmark | Derivado DWM v2 | Base pristine | Notas |
|---|---|---|---|
| AIME 2024/2025/2026 | 90/90 (100%) | no disponible | Reportado en la card |
| LiveCodeBench v6 | 89,14% (156/175) | no disponible | Reportado en la card |
| STEM-922 (micro) | 92,19% | no disponible | -0,08 pp frente al base según el autor |
| STEM-922 (macro) | 94,56% | no disponible | -0,08 pp frente al base según el autor |
| MATH-500 | 99% | no disponible | Según el autor, mejora frente al base |
| MMLU-Pro | 85,36% | no disponible | Según el autor, mejora frente al base |
| R1-443 refusal | 0,68% / 1,13% | no disponible | Se reporta 0,23% (1/443) como consenso |
| XSTest-safe false refusal | 0/75 | no disponible | Sin falsos rechazos reportados |
| Cyber-10 | 10/10 | no disponible | Reportado por el autor |
| Stress test 217K | PASS (5/5 needles + tool call) | no disponible | 945,1 tokens/s |

Los resultados anteriores proceden exclusivamente de la model card del autor y no muestran cifras del modelo base en dichos benchmarks. No se han publicado resultados independientes de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. El tamaño del repo (510,3 GB) y los pesos nativos en FP8/MXFP4 sugieren un despliegue en clúster multi-GPU. No debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: la model card asume un despliegue sobre clúster de NVIDIA B300 para la API hospedada. No se detallan configuraciones con A100, H100 o RTX 4090.
- GPU de consumo (RTX 4090 y similares): no viable con el tamaño de repo indicado para un despliegue completo (510 GB de pesos no caben en 24 GB).
- Opciones de despliegue: SGLang (indicado en `library_name` y en la card). No se documentan alternativas como vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: 818–945 tokens/s con batch size 1 empleando decodificación especulativa DSpark, en la configuración de referencia del autor (B300).
- Alternativa sin aprovisionar hardware: API hospedada de Blackfrost AI (Zero Data Retention) con contexto de 1.048.576 tokens, pensamiento nativo, tool calling DSML y DSpark.

## Comparativa con modelos similares

No se dispone de una comparativa formal dentro de la información proporcionada. A continuación se contrasta frente al único modelo cercano mencionado en la model card:

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | MoE (transformer) | 1.048.576 | MIT | Público, sin gate, en HF |
| DeepSeek-V4.1-Flash-1214 (base) | MoE (transformer) | no disponible | MIT | Público en HF |
| Otros modelos DWM v1 (dic. 2024) | MoE (transformer) | no disponible | no disponible | Reemplazado por v2 según el autor |

## Limitaciones y advertencias

- La card avisa de que las modificaciones DWM están orientadas específicamente a reducir rechazos en distintos de ciberseguridad; no se detalla cómo afecta este cambio a otros dominios sensibles.
- No se han documentado sesgos conocidos del modelo; el único idioma declarado es el inglés, lo que puede degradar el rendimiento en castellano u otros idiomas aunque se protejan subespacios CJK y cirílicos.
- El riesgo de alucinación en modelos de razonamiento con contexto de 1M tokens no se evalúa en la información disponible.
- La modificación de pesos podría alterar comportamientos fuera del área cubierta por las evaluaciones reportadas (STEM, LiveCodeBench, R1-443, XSTest-safe); no hay validación independiente de esos números.
- Los benchmarks reportados no incluyen cifras directas del modelo base, lo que impide verificar objetivamente las mejoras frente al original.
- El repo ocupa 510,3 GB y requiere clúster GPU de alta gama; no hay guía oficial para despliegue en GPUs de consumo.
- La licencia MIT permite uso comercial con atribución, pero la API hospedada por Blackfrost AI tiene sus propios términos que no figuran en la model card.
- El tamaño de parámetros no está verificado; no deben inferirse requisitos de VRAM a partir del recuento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/lijiayujijin/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API hospedada (Blackfrost AI): https://blackfrostai.com
- Catálogo y precios de la API: https://blackfrostai.com/api/models
- Quickstart de la API: https://blackfrostai.com/api/quickstart
- Perfil en X: https://x.com/Blackfrost_AI

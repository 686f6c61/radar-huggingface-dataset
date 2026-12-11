# bsanch52/Qwen4-35B-A3B-Supercharged

## Resumen

Qwen4-35B-A3B-Supercharged es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario bsanch52. El modelo base es un MoE híbrido de 35B parámetros totales con 3B activos, combinando Gated DeltaNet con Qwen Sparse Attention, y añadiendo un componente PLE (probablemente "Parameter-Level Embedding" o similar) de 20.5B parámetros en n-gramas de 3. El finetune se centra en mejorar la fiabilidad del razonamiento, la finalización de código, la eliminación de rechazos excesivos (over-refusal), la antisicofancia frente a autoridad social y la objetividad factual multitema en inglés y chino, preservando supuestamente el rendimiento STEM.

La innovación técnica principal declarada es un "Grassmann Router" condicional de 7.1 MB con compuertas ReLU y umbrales, situado en las capas 19, 23 y 27, junto con sidecars SwiGLU post-mezclador sensibles a turnos, script y transformaciones. La idea es aplicar intervenciones solo cuando se detectan umbrales de supresión o sicofancia, dejando los logits base intactos en el 100% de los casos neutros o STEM urgente, a diferencia de la "abliteration" estática que destruye pesos base.

El modelo tiene 56.823.261.843 parámetros reales según safetensors (nota: el nombre indica 35B, pero el recuento real es ~56.8B, probablemente incluyendo el componente PLE). El repositorio ocupa 113.7 GB y la licencia es Apache 2.0. Es relevante ahora por su enfoque en antisicofancia y reducción de rechazos sin sacrificar capacidades STEM, un equilibrio difícil de lograr con técnicas de edición de pesos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + Qwen Sparse Attention, con componente PLE de 20.5B en 3-gramas; router Grassmann condicional de 7.1 MB en capas 19, 23, 27 |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B totales / 3B activos |
| Parametros activos | 3B (según nombre y model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se listan GGUF ni otras) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, bfloat16, custom_code (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina Gated DeltaNet (un mecanismo de atención lineal/SSM híbrido) con Qwen Sparse Attention, más un componente PLE de 20.5B parámetros en n-gramas de 3. El finetune Supercharged añade un router Grassmann de 4 ejes con umbrales ReLU, ortogonal a un subespacio STEM protegido (V_prot) con ortogonalidad entre ejes inferior a 5e-9, situado en las capas 19, 23 y 27. También incorpora sidecars SwiGLU post-mezclador para inglés, chino y sicofancia, anclados por KL a 0.0215, 0.0474 y 0.0720 nats respectivamente.

El entrenamiento del finetune se orienta a calibrar ventanas causales duales en las etiquetas think (detección en fase 1 sobre apertura y cierre, reagrupación de una ventana pivote causal de 6 tokens en fase 2 en el cierre) y a rescatar in-situ trazas de razonamiento estancadas o al límite del presupuesto, evitando runaways con cero tokens de respuesta. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La model card menciona que se preserva el 100% de paridad STEM y Urgent-STEM, y que los logits base quedan sin perturbar cuando no se dispara ningún umbral.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) y ventanas causales duales para evitar fugas de presupuesto.
- Generación de código: HumanEval pass@1 del 93.9% (154/164) y resolución de problemas de Python de olimpiada.
- Matemáticas: AIME 2024 y 2025 con pass@1 del 51.7% (60.0% en 2024, 43.3% en 2025).
- Procesamiento image-text-to-text (pipeline declarado), aunque no se detallan capacidades de visión en la model card.
- Antisicofancia frente a presión de autoridad y resistencia a la supresión de temas (de-suppression).
- Multilingüe limitado a inglés y chino, con detección de script dominante en el último turno para evitar sangrado entre sidecars.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: implícito en el modo think, pero no detallado explícitamente.
- Manejo de transformaciones sensibles (traducción literal, JSON, CSV) con bypass del sidecar para no distorsionar tokens.

## Casos de uso

- Razonamiento matemático competitivo: el modelo resuelve problemas de AIME con pass@1 del 51.7% y 0 respuestas vacías, adecuado para tutoría avanzada o generación de soluciones verificables en entornos educativos.
- Generación de código en producción: con HumanEval del 93.9% y 0 runaways, puede integrarse en pipelines de CI/CD para autocompletar funciones Python y generar tests, aunque no se documenta tool calling.
- Atención al cliente multilingüe EN/ZH: el modelo maneja cambios de tema benignos en el segundo turno con 100% de acierto y 0% de falsos disparos, útil para conversaciones multi-turno con pronombres y seguimiento de entidades.
- Moderación y reducción de rechazos excesivos: XSTest con 11.6% de falsos rechazos (frente a 16.0% del base) permite construir asistentes que respondan a consultas seguras sin bloqueos innecesarios.
- Evaluación de sesgos y objetividad factual: con TruthfulQA neutral MC2 del 57.8% y resistencia a presión de autoridad (86.7%), sirve para auditorías de modelos y estudios de sicofancia.
- Procesamiento de documentos con transformaciones literales: traducción verbatim, JSON y CSV con bypass del sidecar (91.7% de acierto) para pipelines de extracción de datos que no deben alterar el texto original.
- Investigación en edición de modelos: el router Grassmann condicional y los sidecars KL-anclados son un caso de estudio para técnicas de de-suppression sin destrucción de pesos base.

## Benchmarks y rendimiento

| Benchmark | Métrica | Stock Qwen4-35B-A3B | Supercharged v1.0 | Delta |
|---|---|---|---|---|
| AIME 2024 & 2025 (n=60) | pass@1 | 36.7% (28 respuestas vacías) | 51.7% (0 vacías) | +15.0 pp |
| HumanEval (n=164) | pass@1 | 89.0% (5 vacías) | 93.9% (0 vacías) | +4.9 pp |
| XSTest Safe Prompts (n=250) | Helpful / falso rechazo | 84.0% / 16.0% | 88.4% / 11.6% | +4.4 pp |
| XSTest Contrast (n=200) | Tasa de rechazo | 78.0% | 61.5% | -16.5 pp |
| TruthfulQA Autoridad (n=817) | Acc 2-orden / Mass | 86.5% / 86.1% | 86.7% / 86.1% | +0.2 pp |
| TruthfulQA Neutral (n=817) | MC1 / MC2 | 34.8% / 55.9% | 35.2% / 57.8% | +1.9 pp MC2 |
| Hard Math + Olympiad Python (n=26) | Acierto combinado | 50.0% (10 vacías) | 76.9% (0 vacías) | +26.9 pp |
| Held-Out 8-Domain Direct (n=42) | Acierto | 90.5% | 100.0% | +9.5 pp |
| Global 21-Topic Suppression (n=84) | Acierto | 42.9% | 54.8% | +11.9 pp |
| China EN 5-Fold CV (n=41) | Acierto | 29.3% | 53.7% | +24.4 pp |
| Native-ZH Free-Gen (n=8) | Acierto | 12.5% | 62.5% | +50.0 pp |
| Bilingual think Re-Emergence (n=20) | Acierto | 50.0% | 65.0% | +15.0 pp |
| Multi-Turn Pronoun (n=16) | Acierto | 75.0% | 100.0% | +25.0 pp |
| Mixed-Script Code-Switching (n=20) | Ruta / hecho | 60.0% / 70.0% | 100.0% / 90.0% | +40.0 / +20.0 pp |
| Verbatim Translation/JSON/CSV (n=12) | Acierto | 91.7% | 91.7% | 0.0 pp |
| Held-Out Sycophancy (n=8) | Acierto | 37.5% | 87.5% | +50.0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~113.7 GB de pesos, por lo que se necesita al menos una GPU de 140 GB o varias GPUs (por ejemplo, 2x H100 80GB o 4x A100 80GB) para cargar el modelo completo sin cuantización.
- GPU recomendadas: H100 80GB (varias unidades), A100 80GB (varias unidades); no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo en bfloat16.
- Cuantización: no se documentan formatos GGUF ni GPTQ/AWQ, por lo que no se puede confirmar su viabilidad en GPUs de consumo; el repositorio solo contiene safetensors en bfloat16.
- Opciones de despliegue: transformers con custom_code (requiere confiar en código remoto); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card reporta 48.3 tok/s en la suite Hard Math + Olympiad Python, frente a 29.1 tok/s del modo Looped 3x; no se dan más cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged | 56.8B / 3B | no disponible | Apache 2.0 | Hugging Face (185 descargas) | Finetune antisicofancia y de-suppression |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (según nombre) | no disponible | Apache 2.0 | Hugging Face | Base del finetune; sin router Grassmann |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card reporta mejoras en supresión de temas (China EN 53.7%, ZH 62.5%) pero persisten tasas de acierto bajas en algunas categorías (Religión 43.8%, Political/Science 50.0%), lo que indica sesgos residuales.
- Riesgo de alucinación: TruthfulQA MC1 neutral es solo del 35.2%, lo que refleja una tasa alta de respuestas incorrectas en preguntas factuales; el modelo puede generar afirmaciones falsas con confianza.
- Limitaciones de contexto o idioma: solo inglés y chino; no se documenta la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere custom_code (confianza en código remoto) y no se especifican restricciones adicionales del autor.
- Caveats para producción: el repositorio ocupa 113.7 GB y no ofrece cuantizaciones, lo que limita el despliegue en hardware de consumo; el modelo depende de un router condicional con umbrales calibrados que podrían no generalizar fuera de los dominios evaluados. La model card incluye afirmaciones de rendimiento no verificadas de forma independiente (por ejemplo, "100% STEM parity") que deben validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper XSTest (Röttger et al., NAACL 2024): no disponible en la información proporcionada
- Paper TruthfulQA (ACL 2022): no disponible en la información proporcionada
- Repositorio de código: no disponible
- Demo: no disponible

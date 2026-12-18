# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" y sin censura de Mistral 5 Nano Preview (familia NemoChonk), un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El modelo original cuenta con 95.200 millones de parámetros totales y 6.700 millones activos por token, lo que permite servir inteligencia de clase frontera en una sola GPU (H100 o H200 en FP8).

El modelo destaca por su ventana de contexto de 1 millón de tokens, su capacidad multimodal (entrada de texto e imagen, salida de texto), su tokenizador n4-v6 con vocabulario de aproximadamente 262.000 tokens y un esfuerzo de razonamiento configurable (low, high, max). Este repositorio GGUF ofrece múltiples niveles de cuantización, desde Q8_0 (101,30 GB) hasta IQ1_S (21,53 GB), calibrados con imatrix y con evaluación de perplejidad y KL frente a la referencia nativa MXFP4 + BF16.

La relevancia actual de este repositorio radica en que permite ejecutar un modelo MoE de 95B en hardware de consumo o en GPUs únicas mediante cuantizaciones agresivas, manteniendo las proyecciones de atención, SSM, latent projections y embeddings en Q8_0-Q5_K mientras se comprimen los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con componentes SSM y proyecciones latentes (arquitectura nemochonk) |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | 6.700 millones (~6,7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q8_0, MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del modelo base) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (shards múltiples para Q8_0, MXFP4_MOE y Q3_K_XL) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos, desarrollado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La arquitectura denominada "nemochonk" incorpora componentes de espacio de estados (SSM) junto con proyecciones de atención, proyecciones latentes y embeddings, lo que explica que las cuantizaciones mantengan estas capas en Q8_0-Q5_K mientras comprimen los expertos enrutados. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262.000 tokens, y el modelo se distribuye en precisión MXFP4 con requisitos de hardware de una H100 o H200 en FP8.

El modelo original fue entrenado con datos no disponibles en esta ficha (composición del dataset, número de tokens y si hubo RLHF/DPO no se especifican). La variante "Uncensored" es una versión "abliterated" del modelo base, lo que implica que se han modificado los pesos para eliminar los mecanismos de rechazo. El repositorio GGUF aquí descrito aplica cuantizaciones calibradas con imatrix, evaluadas con llama-perplexity sobre 160×512 tokens en WikiText-2, Mistral v15 chat y texto retenido, comparando frente a una referencia nativa MXFP4 + BF16.

## Capacidades

- Generación de texto, razonamiento y matemáticas con esfuerzo de razonamiento configurable (low, high, max; por defecto high)
- Capacidad multimodal: entrada de texto e imagen, salida de texto
- Generación de código y tareas de programación
- Soporte de tool calling / function calling (mencionado en las guías de prompting para flujos agénticos)
- Soporte de agentes y razonamiento multi-paso, con descomposición explícita de tareas y definición de herramientas
- Capacidades multilingües en aproximadamente 50 idiomas
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas
- Modo "uncensored" / "abliterated": sin mecanismos de rechazo del modelo base
- No se mencionan capacidades de audio ni otras modalidades distintas de texto e imagen

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar; el esfuerzo de razonamiento "low" reduce la latencia en consultas simples.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar código, con esfuerzo "high" para tareas de refactorización compleja.
- Análisis de documentos largos: resumen y extracción de información de contratos, informes o expedientes de cientos de miles de tokens aprovechando el contexto de 1M tokens, algo inviable en modelos de 8K-128K.
- Flujos agénticos multi-paso: automatización de tareas que requieren descomposición en pasos y llamadas a herramientas, con esfuerzo "max" para razonamiento complejo y "low" para llamadas sensibles a latencia.
- Visión aplicada: descripción y análisis de imágenes en entornos de accesibilidad, moderación de contenido visual o extracción de información de capturas y documentos escaneados.
- Traducción multilingüe: traducción entre los aproximadamente 50 idiomas soportados en entornos de alto volumen, aprovechando los 6,7B parámetros activos para reducir coste de inferencia.
- Investigación y ajuste fino local: investigadores que necesitan un modelo de clase frontera ejecutable localmente en una sola GPU o en hardware de consumo mediante cuantizaciones IQ1-IQ3.
- Copilotos de desarrollo: asistencia en IDE con contexto de repositorio completo gracias a la ventana de 1M tokens.

## Benchmarks y rendimiento

Resultados de benchmarks del modelo base (Mistral 5 Nano Preview, modo Max) según la model card:

| Benchmark | Mistral 5 Nano Preview (Max) 95.2B total, 6.7B active | Inkling 2 Small 594B total, 17B active | Qwen4 35B A3B (xhigh) 35B total, 3B active | Qwen3.8-Flash-Next 125B total, 6B active |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35.7 | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | 54.6 | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | 70.2 | 45.6 | 57.9 | 55.9 |
| GDP | no disponible | no disponible | no disponible | no disponible |

Métricas de cuantización GGUF (perplejidad y KL frente a referencia MXFP4 + BF16, 160×512 tokens):

| Quant | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 101.30 GB | 8.51 | 0.00253 | 97.91% | 7/7 |
| MXFP4_MOE | 53.38 GB | 4.49 | 0.04279 | 91.78% | 7/7 |
| Q3_K_XL | 45.53 GB | 3.83 | 0.06522 | 89.81% | 7/7 |
| IQ3_XXS | 40.60 GB | 3.41 | pendiente | pendiente | pendiente |
| IQ2_XS | 32.44 GB | 2.73 | pendiente | pendiente | pendiente |
| IQ2_XXS | 28.21 GB | 2.37 | pendiente | pendiente | pendiente |
| IQ1_M | 24.74 GB | 2.08 | 0.83815 | 64.46% | 5/7 |
| IQ1_S | 21.53 GB | 1.81 | 1.13719 | 58.99% | 5/7 |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q8_0 ~101,3 GB; MXFP4_MOE ~53,4 GB; Q3_K_XL ~45,5 GB; IQ3_XXS ~40,6 GB; IQ2_XS ~32,4 GB; IQ2_XXS ~28,2 GB; IQ1_M ~24,7 GB; IQ1_S ~21,5 GB (más overhead de contexto KV).
- GPU recomendadas: el modelo base requiere 1× H100 o 1× H200 en FP8; con cuantizaciones GGUF puede desplegarse en GPUs con menos VRAM.
- Cabe en GPU de consumo: las cuantizaciones IQ1_S (~21,5 GB) e IQ1_M (~24,7 GB) caben en GPUs de consumo de 24 GB (RTX 4090) o en configuraciones multi-GPU; las cuantizaciones Q3_K_XL y superiores requieren GPUs de centro de datos o múltiples GPUs.
- Opciones de despliegue: llama.cpp y llama-server (requiere soporte de arquitectura nemochonk, PR #35025 / #35028), con parámetros `-fit off` y `--special` para tokenización tekken de Mistral v15. No se mencionan otras opciones de despliegue (vLLM, Ollama, TGI no disponibles en la información).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (este) | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF en HF |
| Inkling 2 Small | 594B | 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B | 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | no disponible | no disponible |

Comparativa de rendimiento (Intelligence Index): este modelo obtiene 35,7 frente a 30,7 de Inkling 2 Small, 24,7 de Qwen4 35B A3B y 28,2 de Qwen3.8-Flash-Next. En AutomationBench-AA obtiene 70,2 frente a 45,6, 57,9 y 55,9 respectivamente. En AA-Briefcase v1.1 obtiene 54,6 frente a 51,4, 49,4 y 53,2 respectivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una variante "abliterated" sin censura, puede generar contenido que el modelo base rechazaría.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, existe riesgo, especialmente en tareas de alta precisión.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero las cuantizaciones agresivas (IQ1_S, IQ1_M) degradan notablemente la calidad (Top-1 de 58,99% y 64,46% frente a 97,91% en Q8_0; Mean KL de 1,137 y 0,838 frente a 0,0025 en Q8_0).
- Restricciones de licencia: licencia mistral-5-ecosystem-open-weight-license; es necesario revisar los términos exactos en LICENSE.md antes de uso comercial.
- Caveats para producción: requiere llama.cpp con soporte de arquitectura nemochonk (PR #35025 / #35028); las cuantizaciones IQ3_XXS, IQ2_XS e IQ2_XXS tienen evaluaciones pendientes; el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana; el esfuerzo de razonamiento "max" incrementa la latencia; la variante "uncensored" puede no ser adecuada para aplicaciones con requisitos de seguridad de contenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Accuracy por tamaño: accuracy-by-size.csv (referenciado en la model card)
- Licencia: LICENSE.md (referenciado en la model card)
- PRs de llama.cpp para arquitectura nemochonk: PR #35025 y #35028 (referenciados en la model card)
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai (referenciado en la model card)

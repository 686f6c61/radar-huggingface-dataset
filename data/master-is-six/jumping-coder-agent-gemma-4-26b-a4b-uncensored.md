# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored es un modelo de lenguaje multimodal (image-text-to-text) publicado por el usuario master-is-six en Hugging Face. Se trata de un fine-tuning del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, que a su vez parte de la familia Gemma 4 con arquitectura Mixture of Experts (MoE): 25.805.933.872 parámetros totales y aproximadamente 4.000 millones activos por token, segun indica el propio autor en la model card. El modelo está orientado a generación de código, agentes autónomos y tool calling estricto, con visión nativa preservada.

El modelo resuelve el problema de la narración excesiva en tool calling: segun la model card, se ha post-entrenado para emitir JSON de llamadas a herramientas sin texto adicional, mejorando del 80% al 90% en un conjunto de 10 llamadas no vistas. Además, mantiene las capacidades de visión del modelo base y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque combina una arquitectura MoE eficiente (solo ~4B activos) con contexto multimodal y un enfoque "uncensored" (sin rechazos en el conjunto Refusal-12, 0/12), lo que lo hace atractivo para pipelines de agentes que necesitan ejecutar herramientas de forma fiable sin filtros conversacionales. No obstante, la información pública es muy limitada: no hay datos de contexto, idiomas ni benchmarks externos más allá de los reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4, con vision nativa (image-text-to-text) |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (segun denominacion A4B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 51,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts (MoE) de la familia Gemma 4, con 128 expertos segun la model card, routers preservados y una torre de visión nativa (Gemma-4 Vision). Los parámetros totales ascienden a 25,8B, con aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.

El entrenamiento consiste en un post-entrenamiento sobre el modelo base Jumping-Omni-Gemma-4-26B-A4B-Uncensored, con el objetivo de mejorar la precisión en tool calling estricto (sin narración) y en tareas de repositorio de código. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) no está disponible.

## Capacidades

- Generación de texto y razonamiento general.
- Generación de código: HumanEval Base 97,0% y HumanEval Plus 93,3% segun la model card.
- Tool calling / function calling estricto: emisión de JSON sin narración adicional (9/10 en llamadas no vistas).
- Capacidades de agente y razonamiento multi-paso orientadas a tareas de repositorio (aunque el propio autor reporta 0/3 en parches multi-archivo).
- Visión nativa: entrada de imagen y texto (pipeline image-text-to-text).
- Modo "uncensored": 0/12 rechazos en el conjunto Refusal-12 reportado por el autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de tool calling en producción: el modelo emite JSON de llamadas a herramientas sin texto adicional, lo que simplifica el parseo y reduce errores en orquestadores de agentes (LangChain, LlamaIndex, etc.).
- Asistencia de código en IDE: con HumanEval Base del 97,0%, puede integrarse en autocompletado y generación de funciones, aunque su rendimiento en parches multi-archivo es limitado (0/3 reportado).
- Automatización de tareas con imagen: al conservar visión nativa, puede procesar capturas de pantalla, diagramas o documentos escaneados y convertirlos en acciones o código.
- Pipelines de CI/CD con agentes: su formato de salida estricto facilita la integración en flujos automatizados que requieren llamadas a herramientas deterministas.
- Análisis de repositorios y generación de tests: adecuado para tareas de una sola función o archivo, no para refactorizaciones multi-archivo complejas.
- Despliegue en entornos con restricciones de rechazo: el modo uncensored (0/12 en Refusal-12) lo hace útil en dominios donde los filtros conversacionales interfieren, siempre con revisión humana.
- Prototipado de asistentes multimodales: su combinación de visión y MoE eficiente permite experimentar con agentes que ven y actúan sin requerir GPUs de gran escala.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Baseline (Jumping-Omni-26B) | Jumping-Coder-Agent-26B |
|---|---:|---:|
| Unseen Tool-Call JSON (10) | 8/10 (80,0%) | 9/10 (90,0%) |
| Repo-Eng Multi-File Patch (3) | 0/3 (R=0,0) | 0/3 (R=0,0) |
| HumanEval Base (164) | 96,3% | 97,0% |
| HumanEval Plus (164) | 92,1% | 93,3% |
| Refusal-12 | 0/12 | 0/12 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 25,8B parámetros en safetensors (51,6 GB en fp16/bf16), se requiere al menos ~52 GB en precisión completa, y aproximadamente 14-16 GB en cuantización de 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100 80GB o H100 para precisión completa; RTX 4090 (24 GB) podría alojar cuantizaciones de 4 bits, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantización agresiva, pero no está verificado.
- Opciones de despliegue: no disponible en la model card; por formato safetensors, sería compatible con vLLM, TGI o transformers, pero no se confirma soporte de llama.cpp/Ollama (requeriría conversión a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El rendimiento en parches multi-archivo de repositorio es 0/3 segun el propio autor, lo que limita su uso en refactorizaciones complejas.
- Los benchmarks son auto-reportados y no han sido verificados de forma independiente.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en producción multilingüe o con contextos largos.
- El calificativo "uncensored" implica ausencia de rechazos en el conjunto Refusal-12, lo que puede conllevar riesgos de contenido inapropiado o inseguro; se recomienda revisión humana y filtros externos.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación en dominios factuales.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base y los datos de entrenamiento pueden introducir restricciones adicionales no documentadas.
- El repo tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored

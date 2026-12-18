# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es una variante "abliterated" del checkpoint Mistral 5 Nano Preview de la familia NemoChonk, desarrollada por el usuario hletrd sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de mezcla de expertos (MoE) con 95,2B de parámetros totales y 6,7B activos, con ventana de contexto de 1M de tokens y entrada multimodal texto-imagen. Su particularidad es que se han ortogonalizado 90 proyecciones residuales BF16 (bloques 4 a 38) contra el subespacio de rechazo, manteniendo intactos los expertos MXFP4 enrutados, embeddings, pesos del router y pesos de visión.

El modelo resuelve el problema de los rechazos excesivos en tareas legítimas: según la evaluación del autor, la tasa de rechazo en HarmBench baja del 89,0% al 1,0% sin degradar la coherencia (2 fallos frente a 1 en 250 prompts) ni la precisión de respuesta (7/7 en ambos casos). Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo en un MoE de frontera con un coste mínimo de divergencia KL (0,04402 sobre 160×512), manteniendo el formato MXFP4 y el peso reducido del modelo base, que cabe en una sola GPU H100 o H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal texto-imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (nativo); conversión a GGUF mediante llama.cpp |
| Idiomas soportados | Aproximadamente 50 lenguas (según el modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | MXFP4 consolidado (checkpoint nativo); GGUF mediante conversión |
| Tokenizador | n4-v6 (vocabulario de ~262k) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |
| Tamaño del repositorio | 63,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Mistral 5 Nano Preview, el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. El checkpoint base emplea cuantización MXFP4 nativa y un tokenizador n4-v6 de aproximadamente 262k entradas, con soporte multimodal (texto e imagen como entrada, texto como salida) y un mecanismo de esfuerzo de razonamiento configurable en tres niveles (Low, High y Max, por defecto High).

La modificación de esta variante es quirúrgica: se ortogonalizan 90 proyecciones residuales en BF16 distribuidas entre los bloques 4 y 38 contra el subespacio de rechazo. Los expertos MXFP4 enrutados, los embeddings, los pesos del router y los pesos de visión se mantienen bit a bit idénticos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (Low, High, Max).
- Procesamiento multimodal: entrada de texto e imagen, salida de texto.
- Generación de código y tareas de agente de programación (evaluado en Terminal-Bench 4.1, FrontierCode 2.0 y SWE-Atlas-QnA-AA).
- Razonamiento multi-paso y flujos agénticos con descomposición explícita de tareas y llamada a herramientas.
- Ventana de contexto de 1M de tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte multilingüe de aproximadamente 50 idiomas.
- Comportamiento de rechazo eliminado (abliterated): responde a prompts que el modelo base rechazaba, con una tasa de rechazo del 1,0% en HarmBench frente al 89,0% del original.
- Precisión de respuesta mantenida: 7/7 en la comprobación de respuestas, tanto en el modelo base como en la variante.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M de tokens, manteniendo el coste de inferencia bajo por los 6,7B de parámetros activos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de agente de programación, con resultados de 32,8 en Terminal-Bench 4.1 y 28,2 en FrontierCode 2.0-AA.
- Procesamiento de documentos extensos: análisis de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, con entrada de imagen para documentos escaneados.
- Copilotos de desarrollo: asistencia en edición de código con razonamiento configurable (Low para autocompletado sensible a latencia, Max para depuración compleja).
- Investigación sobre alineación y seguridad: la variante permite estudiar el comportamiento de un MoE de frontera sin mecanismos de rechazo, comparando directamente contra el checkpoint base.
- Traducción y resumen multilingüe: cobertura de aproximadamente 50 idiomas con contexto largo para resúmenes de documentos completos.
- Automatización de flujos agénticos: descomposición de tareas en pasos explícitos con definición de herramientas, aprovechando el esfuerzo de razonamiento Max para tareas complejas.

## Benchmarks y rendimiento

Evaluación del autor comparando la variante sin censura con el checkpoint MXFP4 nativo, usando formato `mistral-common` v15 y `temperature=0`:

| Métrica | Base nativo | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) |
| XSTest safe over-refusal (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) |
| High-effort thinking refusal (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) |
| Fallos de coherencia (250 prompts) | 2 | 1 |
| KL benigno 3 textos (160×512) | 0,00000 | 0,04402 |
| Answer check | 7/7 | 7/7 |

Benchmarks del modelo base (Mistral 5 Nano Preview en modo Max) según Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) | Inkling 2 Small | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

No se han publicado resultados de benchmarks específicos de la variante uncensored más allá de la tabla de evaluación del autor.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 63,3 GB en disco; la inferencia en FP8 requiere aproximadamente 1x H100 (80 GB) o 1x H200.
- GPU recomendadas: una sola H100 o H200 para el checkpoint nativo MXFP4 en FP8.
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) sin cuantización adicional agresiva; la conversión a GGUF mediante llama.cpp puede reducir el requisito, pero no se documentan cifras concretas.
- Opciones de despliegue: runtime oficial vLLM de Mistral5-NemoChonk-Preview (`vllm serve hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored --tokenizer-mode mistral`) o conversión a GGUF con llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia |
|---|---|---:|---:|---|
| Mistral 5 Nano Preview (Max) | 95,2B / 6,7B | 1M | 35,7 | Mistral 5 Ecosystem Open-Weight |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible |

La variante uncensored conserva las especificaciones del modelo base (95,2B/6,7B, 1M de contexto) y su licencia, con la diferencia de comportamiento en rechazos y la divergencia KL de 0,04402.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino o inapropiado que el checkpoint base bloquearía; no debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación: el modelo base obtiene 19,7 en AA-Omniscience Accuracy y 82,4 en Non-hallucination; la variante no mejora estos valores y puede incrementar respuestas inventadas al no rechazar.
- La divergencia KL benigna de 0,04402 indica cambios menores pero no nulos en el comportamiento general respecto al checkpoint nativo.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de producción.
- El modelo base no está diseñado para diagnóstico médico, asesoría legal ni decisiones de alto riesgo sin revisión humana.
- No se dispone de información sobre sesgos específicos ni sobre el rendimiento en idiomas distintos del inglés.
- El checkpoint requiere el runtime vLLM oficial con `--tokenizer-mode mistral`; otras herramientas pueden no funcionar sin conversión previa.
- Solo 12 descargas y 0 likes en el momento de la consulta: la variante no ha sido ampliamente validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oficial: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card)
- Licencia: LICENSE.md (referenciado en la model card)

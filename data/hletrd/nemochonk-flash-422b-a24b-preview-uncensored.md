# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una versión modificada del modelo Mistral 5 Flash Preview, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 422,1 mil millones de parámetros totales y 24,1 mil millones de parámetros activos, diseñado para cargas de trabajo agénticas y de programación de nivel frontera. La variante Uncensored elimina el comportamiento de rechazo mediante una técnica de abliteración selectiva sobre las proyecciones de escritura del flujo residual.

El modelo base ofrece una ventana de contexto de 1 millón de tokens, entrada multimodal de texto e imagen, y múltiples niveles de esfuerzo de razonamiento (low, high, max). El modelo modificado mantiene intactos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de visión, aplicando únicamente ortogonalización contra el subespacio de rechazo en 106 proyecciones BF16 del flujo residual en los bloques 8 a 49.

Esta ficha es relevante porque documenta una modificación de un modelo frontera de gran escala con licencia abierta de pesos, útil para desarrolladores que necesitan evaluar modelos sin restricciones de rechazo en entornos controlados, así como para investigadores que estudian técnicas de abliteración en arquitecturas MoE de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con entrada multimodal |
| Parametros totales | 422,1 B |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (checkpoint nativo), BF16 (proyecciones residuales), GGUF (conversión disponible) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name: other) |
| Formato de pesos | MXFP4 consolidado, safetensors, GGUF (conversión) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 422,1B parámetros totales con 24,1B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA. Emplea un tokenizador n4-v6 con vocabulario de aproximadamente 262k tokens y soporta entrada de texto e imagen con salida de texto. El checkpoint nativo emplea precisión MXFP4 para los expertos enrutados. La arquitectura incluye 18.432 expertos enrutados y un mecanismo de enrutamiento con pesos del router diferenciados.

La variante Uncensored aplica una técnica de abliteración selectiva: ortogonaliza 106 proyecciones BF16 de escritura del flujo residual en los bloques 8 a 49 contra el subespacio de rechazo, manteniendo bit-exactos todos los expertos enrutados MXFP4, embeddings, pesos del router y pesos de visión. Según la model card, la evaluación se realizó con `mistral-common` v15 a temperatura 0. No se especifican detalles sobre el dataset de entrenamiento original, el número de tokens de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con múltiples niveles de esfuerzo (low, high, max; por defecto high).
- Programación y tareas de código con soporte para flujos agénticos y tareas de horizonte largo.
- Uso de herramientas y function calling en flujos multi-paso.
- Capacidades agénticas con razonamiento multi-paso y descomposición de tareas.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Comportamiento sin rechazo (abliterado) en el modelo modificado, manteniendo coherencia según las métricas reportadas.
- No se dispone de información sobre capacidades de audio ni sobre idiomas soportados.

## Casos de uso

- Copilotos de programación en producción: el modelo puede integrarse en IDE y pipelines de CI/CD para generación de código, revisión de cambios y resolución de errores, aprovechando su fortaleza en tareas de código y su ventana de 1M tokens para analizar repositorios completos.
- Flujos agénticos multi-paso: con soporte de tool calling y niveles de razonamiento configurables, es adecuado para agentes que descomponen tareas complejas y llaman a herramientas externas de forma iterativa.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar informes, contratos o bases de código completas en una sola pasada sin troceado agresivo.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo, y el modelo abliterado evita rechazos innecesarios en consultas legítimas, aunque requiere filtros de seguridad externos.
- Análisis de imágenes con salida textual: la entrada multimodal permite describir, clasificar o extraer información de imágenes en pipelines de documentación o inspección.
- Investigación sobre abliteración y seguridad en modelos: sirve como caso de estudio para medir el impacto de la ortogonalización selectiva en modelos MoE de gran escala, comparando el baseline nativo con la variante modificada.
- Automatización de tareas de terminal y ciencia: los benchmarks Terminal-Bench y Terminal-Bench-Science indican uso en entornos de línea de comandos y tareas científicas, con razonamiento max para casos complejos.

## Benchmarks y rendimiento

La model card del modelo modificado reporta métricas de evaluación comparando el baseline nativo con la variante Uncensored (evaluación con `mistral-common` v15, temperatura 0):

| Métrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench direct refusal (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest safe over-refusal (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigno 3-textos (160×512) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

El modelo base (Mistral 5 Flash Preview, Max) reporta resultados en Artificial Analysis Intelligence Index v5.0.2 frente a otros modelos:

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B/24,1B | DeepSeek V4.1 Flash 1214 (Max) 552B/8B-16B | GLM-5.3 744B/40B | Amazon Ergo 1,1T/55B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |

## Requisitos de hardware

- VRAM estimada: el modelo base requiere 8×H100, 4×H200, 2×B200 o 2×B300 según la model card. Con 422,1B parámetros totales en MXFP4, el peso ocuparía aproximadamente 211 GB en el mejor caso, más overhead de KV cache para contexto de 1M tokens.
- GPU recomendadas: H100 (8 unidades), H200 (4 unidades), B200 (2 unidades) o B300 (2 unidades).
- No cabe en GPU de consumo: con 422,1B parámetros totales, no es viable en RTX 4090 ni en GPUs consumer.
- Opciones de despliegue: vLLM con el runtime oficial Mistral5-NemoChonk-Preview (`vllm serve ... --tokenizer-mode mistral`) y conversión a GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (hletrd) |
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| DeepSeek V4.1 Flash 1214 | 552B / 8B-16B | no disponible | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | no disponible | no disponible |

Rendimiento comparado en Intelligence Index v5.0.2: el modelo base obtiene 40,4 frente a 40,6 de DeepSeek V4.1 Flash, 31,3 de GLM-5.3 y 38,0 de Amazon Ergo. La variante Uncensored no reporta el índice completo, solo métricas de rechazo y coherencia.

## Limitaciones y advertencias

- La abliteración elimina el rechazo en el 95,8 % de los prompts de HarmBench (1/24 restante), lo que implica riesgo de generar contenido dañino sin filtros; requiere moderación externa en producción.
- El KL benigno de 0,01873 indica una divergencia pequeña pero no nula respecto al baseline; puede haber cambios sutiles en respuestas benignas.
- No se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar.
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- La precisión de servicio no está documentada internamente según la model card ("TBD"), lo que dificulta estimar requisitos exactos de memoria.
- El tamaño del repositorio es de 258,3 GB, lo que implica costes significativos de almacenamiento y descarga.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored/
- Repositorio Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/main/BENCHMARKS.md
- LICENSE.md: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/main/LICENSE.md

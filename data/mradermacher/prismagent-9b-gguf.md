# mradermacher/PrismAgent-9B-GGUF

## Resumen

PrismAgent-9B-GGUF es la versión cuantizada en formato GGUF del modelo PrismAgent-9B, desarrollado originalmente por flintglass y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 9.200 millones de parámetros (9.197.093.888 exactos), construido sobre la arquitectura Qwen 3.5, y especializado en tareas de agente: function calling, tool calling, salidas estructuradas y text-to-SQL. Su licencia Apache 2.0 lo hace atractivo para integración en producción sin las restricciones de otros modelos de pesos abiertos.

El modelo ha sido afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el dataset flintglass/PrismAgent-RLVR-Dataset, lo que sugiere un entrenamiento orientado a tareas con recompensa verificable, como la generación correcta de llamadas a herramientas o consultas SQL. Esto lo posiciona como una opción práctica para pipelines de agentes que requieren fiabilidad en la estructura de salida más que en la generación creativa.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece 13 cuantizaciones distintas (desde Q2_K hasta f16), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El repo ocupa 85,5 GB en total, aunque cada cuantización individual es mucho más manejable (la Q4_K_M pesa 5,9 GB). El modelo está etiquetado como multilingüe, aunque la model card solo declara inglés de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (tag `qwen3_5`) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5, un transformer decoder-only, según indica la etiqueta `qwen3_5` de la model card. No se especifican en la información disponible el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto nativa. Tampoco se detalla si emplea innovaciones como atención lineal, decodificación especulativa o arquitecturas híbridas SSM.

El entrenamiento se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, técnicas de aprendizaje por refuerzo que optimizan el modelo frente a recompensas comprobables automáticamente, como la validez sintáctica de una llamada a función o la corrección de una consulta SQL. El dataset utilizado es flintglass/PrismAgent-RLVR-Dataset. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT o DPO previas.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en tareas estructuradas.
- Function calling y tool calling: el modelo está entrenado para emitir llamadas a herramientas con formato estructurado.
- Salidas estructuradas (structured outputs): capacidad de generar JSON u otros formatos validables.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural.
- Generación de código en contextos de agente.
- Soporte multimodal: el repositorio incluye archivos `mmproj` (multi-modal supplement), lo que indica capacidad de procesamiento de visión, aunque no se detalla su alcance.
- Capacidades multilingües declaradas, aunque el inglés es el idioma principal documentado.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se menciona explícitamente un modo de razonamiento extendido (thinking mode) ni etiquetas think en la información disponible.

## Casos de uso

- Automatización de atención al cliente con agentes: el modelo puede gestionar conversaciones multi-turno e invocar herramientas internas (consultas a bases de datos, APIs de pedidos) gracias a su entrenamiento en function calling, lo que permite resolver incidencias sin intervención humana.
- Generación de consultas SQL en producción: integrado en un pipeline de analítica, el modelo traduce preguntas de negocio a SQL válido, y su entrenamiento con RLVR sobre recompensas verificables reduce la tasa de consultas sintácticamente incorrectas.
- Orquestación de agentes multi-paso: el modelo puede encadenar llamadas a herramientas y razonar sobre los resultados intermedios, adecuado para flujos de automatización de tareas (RPA inteligente).
- Extracción de datos estructurados: a partir de documentos o texto libre, genera JSON validable para ingestión en sistemas downstream, gracias a su capacidad de structured outputs.
- Asistente de desarrollo integrado en CI/CD: puede generar parches de código y llamadas a APIs de repositorio (GitHub, GitLab) mediante tool calling, integrándose en pipelines de revisión automática.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q4_K_M (5,9 GB) y Q5_K_M (6,8 GB) permiten ejecutar el modelo en GPUs de consumo, habilitando prototipos de agentes en estaciones de trabajo sin infraestructura dedicada.
- Enrutamiento de consultas en sistemas RAG: el modelo puede decidir qué herramienta de recuperación invocar y estructurar la respuesta, actuando como planificador dentro de un sistema de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,1 GB de pesos, ~5-6 GB de VRAM con overhead de contexto.
  - Q4_K_M: ~5,9 GB de pesos, ~7-8 GB de VRAM.
  - Q5_K_M: ~6,8 GB de pesos, ~8-9 GB de VRAM.
  - Q8_0: ~9,9 GB de pesos, ~11-12 GB de VRAM.
  - f16: ~18,5 GB de pesos, ~20-22 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4/Q5; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues de alta concurrencia con f16.
- Cabe en GPU de consumo: sí, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| PrismAgent-9B | ~9,2 B | no disponible | Apache 2.0 | Agentes, tool calling, SQL | GGUF y safetensors |
| Qwen2.5-7B-Instruct | ~7,6 B | 32K (típico) | Apache 2.0 | Generalista, tool calling | GGUF, safetensors, amplia adopción |
| Llama-3.1-8B-Instruct | ~8 B | 128K | Llama 3.1 Community | Generalista, tool calling | GGUF, safetensors |
| Mistral-7B-Instruct | ~7,2 B | 32K | Apache 2.0 | Generalista | GGUF, safetensors |

Nota: los datos de contexto de los modelos comparados son orientativos y pueden variar según la versión; no se dispone de benchmarks comparativos directos con PrismAgent-9B en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos establecidos es desconocido; se recomienda evaluar en el caso de uso concreto antes de adoptarlo en producción.
- La model card solo declara inglés de forma explícita; el soporte multilingüe está etiquetado pero no documentado, por lo que la calidad en castellano u otros idiomas es incierta.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con documentos largos o conversaciones extensas sin validación previa.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tool calling cuando los esquemas de herramientas son complejos o ambiguos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base podría heredar restricciones de Qwen 3.5 si esta tuviera una licencia distinta; conviene verificar la licencia del modelo base flintglass/PrismAgent-9B.
- El repositorio GGUF es una conversión de terceros (mradermacher); la calidad de las cuantizaciones de baja precisión (Q2_K, Q3_K_S) puede degradar notablemente la fiabilidad en tareas estructuradas.
- Los archivos `mmproj` indican capacidad multimodal, pero no se documenta su alcance ni calidad; no asumir un rendimiento de visión equiparable a modelos especializados.
- No se especifican sesgos conocidos ni datos de evaluación de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismAgent-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-9B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/PrismAgent-9B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#PrismAgent-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# mradermacher/gpt-oss-20b-plan-GGUF

## Resumen

gpt-oss-20b-plan-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo EpistemeAI/gpt-oss-20b-plan, publicada por el usuario mradermacher. El modelo base deriva de la familia gpt-oss de OpenAI (arquitectura MoE de 20.900 millones de parámetros totales) y ha sido ajustado por EpistemeAI sobre el dataset EpistemeAI/plan-reason-deep-reasoning, orientado a razonamiento profundo y planificación. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otros motores compatibles.

El repositorio ofrece once variantes de cuantización (desde Q2_K hasta Q8_0, incluyendo IQ4_XS), con tamaños que van de 12,2 GB a 22,4 GB. Está pensado para desarrolladores que quieran desplegar el modelo en local sin depender de GPUs de datacenter, manteniendo la licencia Apache 2.0 del modelo original.

La relevancia actual radica en la combinación de un modelo de razonamiento de 20B con cuantizaciones listas para producción y un formato ampliamente soportado por el ecosistema (Ollama, llama.cpp, LM Studio, TGI). El autor también publica cuantizaciones ponderadas/imatrix en un repositorio separado para quienes prioricen calidad sobre velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (gpt-oss, familia OpenAI) |
| Parámetros totales | 20.914.757.184 (~20,9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es gpt-oss-20b, un transformer con mezcla de expertos (MoE) de aproximadamente 20,9B parámetros totales. La variante "plan" ha sido ajustada por EpistemeAI sobre el dataset EpistemeAI/plan-reason-deep-reasoning, orientado a tareas de planificación y razonamiento en varios pasos. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las cuantizaciones de mradermacher se generan con el pipeline estándar de llama.cpp (convert_type hf, output_tensor_quantised 1). El autor mantiene además un repositorio paralelo con cuantizaciones ponderadas/imatrix (i1-GGUF) para quienes necesiten mayor fidelidad respecto al modelo original. No se documentan innovaciones técnicas adicionales específicas de esta versión cuantizada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento profundo y planificación multi-paso (objetivo del ajuste fino).
- Razonamiento matemático y resolución de problemas estructurados.
- Generación de código y asistencia en tareas de programación (heredado de gpt-oss).
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints de text-generation-inference.
- Capacidad de ejecución local en CPU/GPU mediante llama.cpp y motores compatibles con GGUF.
- No se documenta soporte explícito de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de planificación de proyectos: el ajuste sobre plan-reason-deep-reasoning permite descomponer objetivos complejos en subtareas y secuencias de acciones, útil en herramientas internas de gestión.
- Razonamiento en local para investigación: investigadores pueden ejecutar el modelo en una estación de trabajo con una sola GPU consumer (Q4_K_M, ~16 GB) sin enviar datos a la nube.
- Prototipado de agentes: la naturaleza conversacional y el enfoque en planificación lo hacen adecuado para construir bucles de agente con llama.cpp como backend.
- Generación de código asistida en entornos air-gapped: al ser GGUF y Apache 2.0, puede integrarse en IDEs o pipelines internos sin dependencia de APIs externas.
- Análisis y resumen de documentos técnicos en inglés con ventanas moderadas, aprovechando las cuantizaciones Q6_K/Q8_0 para mayor fidelidad.
- Educación y experimentación: variantes Q2_K/Q3_K permiten probar el modelo en hardware modesto (12 GB) antes de escalar a cuantizaciones mayores.
- Despliegue en edge o servidores sin GPU dedicada: las cuantizaciones Q4_K_S y Q4_K_M están marcadas como "fast, recommended" por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K/Q3_K_S ~12,2 GB; IQ4_XS ~12,3 GB; Q3_K_M ~13,0 GB; Q3_K_L ~13,4 GB; Q4_K_S ~14,8 GB; Q4_K_M ~15,9 GB; Q5_K_S ~16,0 GB; Q5_K_M ~17,0 GB; Q6_K ~22,3 GB; Q8_0 ~22,4 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M/Q5_K_S; RTX 4060 Ti 16 GB o GPUs de 12 GB para Q3_K/IQ4_XS.
- Cabe en GPU consumer: sí, desde 12 GB (Q2_K/Q3_K_S) hasta 24 GB (Q8_0). Las cuantizaciones bajas también pueden ejecutarse en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-plan-GGUF (este) | ~20,9B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| gpt-oss-20b (base OpenAI) | ~20,9B | no disponible | Apache 2.0 | safetensors/GGUF | Hugging Face |
| EpistemeAI/gpt-oss-20b-plan | ~20,9B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| mradermacher/gpt-oss-20b-plan-i1-GGUF | ~20,9B | no disponible | Apache 2.0 | GGUF (imatrix) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Al ser un ajuste fino sobre un dataset específico de planificación, puede degradar capacidades generales respecto al gpt-oss-20b original.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- No se han publicado evaluaciones de sesgos ni de seguridad para esta variante.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M para uso general.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de ajuste.
- No se documentan parámetros activos ni longitud de contexto, lo que dificulta estimar coste de inferencia y planificación de memoria KV.
- El repositorio ocupa 170,3 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gpt-oss-20b-plan-GGUF
- Modelo base: https://huggingface.co/EpistemeAI/gpt-oss-20b-plan
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gpt-oss-20b-plan-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gpt-oss-20b-plan-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de ajuste: https://huggingface.co/datasets/EpistemeAI/plan-reason-deep-reasoning

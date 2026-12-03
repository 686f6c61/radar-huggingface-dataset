# mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-12B-Nemo-Unslop-v1, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12,25 mil millones), construido sobre una arquitectura transformer tipo NeMo, orientado a tareas de agente, uso de herramientas (tool-use), generación de código y conversación. El calificador "Unslop" y las etiquetas "abliterated" y "uncensored" indican que el modelo ha sido ajustado para reducir comportamientos de rechazo y respuestas excesivamente cautelosas.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece un conjunto amplio de cuantizaciones con calibración imatrix, lo que permite ejecutar un modelo de 12B en hardware de consumo con pérdida de calidad controlada. El modelo base admite etiquetas de despliegue en vLLM y OpenRouter, y ha sido entrenado con técnicas de GRPO (Group Relative Policy Optimization) sobre datasets propios orientados a contraste, evaluación de arena y razonamiento SQL para incidentes.

La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades "uncensored" y "abliterated" exigen una evaluación de riesgos previa en producción. El contexto máximo, los idiomas exactos y los detalles completos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia NeMo, según el nombre del modelo); detalles no disponibles |
| Parámetros totales | 12.247.782.400 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de un fichero imatrix para generar cuantizaciones propias) |
| Idiomas soportados | en, zh, ru (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 12,25 mil millones de parámetros identificado en la nomenclatura como "Nemo", lo que sugiere la familia de arquitecturas NeMo, aunque la información proporcionada no detalla la configuración de capas, cabezas de atención ni el mecanismo de atención empleado. El repositorio GGUF es una conversión de los pesos safetensors del modelo base mediante cuantización con imatrix, un proceso que calibra los pesos cuantizados con estadísticas de activación para preservar mejor la calidad en tasas de bits bajas.

En cuanto al entrenamiento, las etiquetas y la model card indican el uso de GRPO (Group Relative Policy Optimization), una técnica de optimización de política con recompensas relativas por grupo, típicamente empleada en el ajuste de modelos para razonamiento y comportamiento agéntico. Los datasets citados son propios del autor del modelo base: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un entrenamiento orientado a contraste de respuestas, evaluación tipo arena y razonamiento SQL sobre incidentes. El número total de tokens de entrenamiento, la composición exacta del dataset y si hubo fases de RLHF o DPO adicionales no están disponibles. Las etiquetas "abliterated" y "uncensored" indican que se aplicaron técnicas de eliminación de direcciones de rechazo en el espacio de activaciones, si bien no se especifica el método concreto.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento agéntico y multi-step reasoning, según las etiquetas "agentic" y "tool-use".
- Uso de herramientas y function calling, con compatibilidad declarada con endpoints y despliegue en vLLM y OpenRouter.
- Generación de código, respaldada por la etiqueta "coding" y el dataset de razonamiento SQL.
- Razonamiento sobre SQL e incidentes, derivado del dataset Tenet-Incident-SQL-RLVR.
- Comportamiento "uncensored" y "abliterated": menor tendencia a rechazar peticiones, con las implicaciones de seguridad que ello conlleva.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh, ru); no se confirma soporte de otros idiomas.
- No se dispone de información sobre modo de pensamiento explícito, visión, audio ni otras modalidades.

## Casos de uso

- Agentes autónomos con uso de herramientas: el modelo puede integrarse en bucles de razonamiento multi-paso que invocan APIs externas mediante function calling, aprovechando su orientación agéntica y su despliegue compatible con vLLM.
- Asistencia en ingeniería de datos y SQL: dado su entrenamiento sobre Tenet-Incident-SQL-RLVR, resulta adecuado para generar, revisar y depurar consultas SQL en flujos de análisis de incidentes y monitorización.
- Generación de código en pipelines de CI/CD: puede emplearse para sugerir parches, generar tests o revisar diffs, con la ventaja de una licencia Apache 2.0 que permite integración comercial.
- Atención al cliente automatizada multilingüe: soporta conversaciones en inglés, chino y ruso, lo que permite desplegar un único modelo para mercados de esas tres lenguas.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (7,6 GB) e i1-Q5_K_M (8,8 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Investigación sobre alineación y rechazo: al ser un modelo "abliterated" y "uncensored", sirve como objeto de estudio para analizar cómo las técnicas de eliminación de rechazo afectan al comportamiento y a los sesgos del modelo.
- Prototipado rápido en entornos con recursos limitados: la cuantización i1-IQ2_M (4,5 GB) permite probar el modelo en hardware modesto antes de escalar a la versión completa en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: aproximadamente 3,1 GB (i1-IQ1_S) hasta 10,2 GB (i1-Q6_K); la recomendada i1-Q4_K_M ocupa 7,6 GB y la i1-Q5_K_M, 8,8 GB.
- GPU recomendadas: para la versión completa en safetensors (≈24,5 GB en fp16), se requieren GPU de 24 GB o más, como A100 40/80 GB, H100 o RTX 4090 (24 GB, con margen ajustado). Para cuantizaciones Q4-Q5, bastan RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 o superiores.
- Cabe en GPU de consumo: sí, con las cuantizaciones i1-Q4_K_M e inferiores en GPUs de 8-12 GB; las cuantizaciones IQ2 (≈4 GB) caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base admite vLLM y despliegue en OpenRouter según sus etiquetas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 (este) | 12,25 B | No disponible | Apache 2.0 | GGUF, safetensors | Orientado a agentes, tool-use, SQL; variante uncensored |
| Mistral Nemo 12B (referencia de familia) | 12 B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base de la familia NeMo; comparación directa no confirmada |
| Modelos de 12-14B con GGUF (p. ej., Qwen2.5-14B) | ≈14 B | No disponible en esta ficha | Apache 2.0 | GGUF, safetensors | Alternativa de tamaño similar; datos de rendimiento no disponibles |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa con aparente seguridad; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles; la naturaleza "uncensored" y "abliterated" puede aumentar la probabilidad de generar contenido sesgado, ofensivo o inseguro.
- Limitaciones de idioma: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas sin verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros de rechazo exige controles de seguridad adicionales y revisión legal según el sector.
- Caveat de producción: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso serio se recomienda i1-Q4_K_M o superior.
- El repositorio GGUF tiene 141,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No hay información sobre el proceso de alineación de seguridad del modelo base, lo que dificulta evaluar su robustez frente a jailbreaks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

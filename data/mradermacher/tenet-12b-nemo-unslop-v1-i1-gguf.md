# mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF

## Resumen

Tenet-12B-Nemo-Unslop-v1-i1-GGUF es la versión cuantizada en formato GGUF, generada por mradermacher, del modelo Tenet-12B-Nemo-Unslop-v1 desarrollado por mr-andrey-isachenko. Se trata de un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12,25 mil millones) orientado a tareas agénticas, uso de herramientas (tool calling), generación de código y conversación, con un enfoque declarado en la model card hacia el ajuste fino con GRPO y la reducción del "slop" (salida verbosa o de baja calidad) en las respuestas.

El modelo base se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés, chino y ruso, aunque los idiomas efectivamente soportados no están detallados en la información disponible. El repositorio GGUF ofrece un amplio abanico de cuantizaciones (desde IQ1_S de 3,1 GB hasta Q6_K de 10,2 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta ficha radica en que el paquete i1 (imatrix) de mradermacher facilita el uso práctico del modelo en entornos locales mediante llama.cpp u Ollama, mientras que el modelo original en safetensors está pensado para vLLM y despliegues en servidores. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que numerosos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como transformer; sin detalle de capas ni atención) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también existen cuantizaciones estáticas en el repo hermano |
| Idiomas soportados | en, zh, ru (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Tenet-12B-Nemo-Unslop-v1 en la documentación proporcionada. Las etiquetas indican que se trata de un transformer (librería transformers) y que el modelo fue sometido a un proceso de ajuste con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, así como a un pipeline denominado "Unslop" orientado a mejorar la calidad y concisión de las respuestas. También se mencionan los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que sugieren entrenamiento en contraste, evaluación tipo arena y refuerzo con SQL para incidentes, respectivamente.

La innovación principal del paquete aquí descrito no reside en el modelo en sí, sino en la cuantización con imatrix (importance matrix) realizada por mradermacher, que permite generar versiones de baja precisión con pérdida de calidad reducida. El autor incluye el fichero imatrix para que otros puedan crear sus propias cuantizaciones. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas de la model card que apuntan a un modo de conversación.
- Razonamiento agéntico y multi-paso (etiqueta "agentic").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Generación de código (etiqueta "coding").
- Capacidades multilingües limitadas a inglés, chino y ruso según las etiquetas declaradas.
- Entrenamiento específico en SQL para escenarios de incidentes (dataset Tenet-Incident-SQL-RLVR), lo que sugiere competencia en consultas SQL.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y despliegue en vLLM y OpenRouter según las etiquetas del modelo base.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de atención al cliente multi-turno: el modelo puede mantener conversaciones con historial gracias a su naturaleza conversacional, aunque la longitud de contexto no está documentada y conviene verificarla antes de desplegarlo en producción.
- Automatización de consultas SQL en operaciones: el entrenamiento específico con el dataset Tenet-Incident-SQL-RLVR lo hace adecuado para generar y depurar consultas SQL en flujos de respuesta a incidentes, integrándose en herramientas de observabilidad.
- Agente de código en pipelines de CI/CD: con soporte de tool calling y etiqueta "coding", puede emplearse para revisar parches, sugerir correcciones o invocar herramientas de build mediante function calling.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (6,8 GB) y Q4_K_M (7,6 GB) permiten ejecutarlo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, útil para prototipado sin conexión.
- Servicio de inferencia en servidor con vLLM: el modelo base en safetensors está etiquetado para vLLM y OpenRouter, por lo que puede servirse como API compatible con OpenAI en infraestructura propia.
- Generación de documentación técnica y resúmenes: su orientación "Unslop" busca respuestas concisas, lo que encaja en tareas de síntesis y redacción técnica donde la verbosidad es un problema.
- Evaluación comparativa de cuantizaciones: el fichero imatrix incluido permite a investigadores generar sus propias cuantizaciones y medir la degradación de calidad en tareas agénticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF): IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; IQ3_M ~5,8 GB; IQ4_XS ~6,8 GB; Q4_K_M ~7,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB. Añadir margen para el contexto KV cache (no documentado).
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB, RTX 4060 Ti 16 GB o RTX 4070/4080/4090 son suficientes; para Q6_K o FP8 se recomienda RTX 4090 (24 GB) o A100/H100 en entornos de servidor.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (IQ1 a Q5) con GPUs de 8-16 GB; Q6_K requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors está pensado para vLLM y TGI.
- Latencia y throughput estimados: no disponibles; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 (este) | 12,25 B | no disponible | Apache 2.0 | GGUF / safetensors | Orientado a agentes, tool use y SQL |
| Modelos de ~12-14 B de la familia Qwen (referencia genérica) | ~12-14 B | variable | Apache 2.0 en varias versiones | GGUF / safetensors | Ecosistema amplio y benchmarks públicos |
| Modelos de ~12-13 B de la familia Mistral (referencia genérica) | ~12-13 B | variable | Apache 2.0 en varias versiones | GGUF / safetensors | Buena disponibilidad de cuantizaciones |

No se dispone de datos de rendimiento comparativo del Tenet-12B frente a estas alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato. No se confirma la existencia de benchmarks públicos del modelo.

## Limitaciones y advertencias

- Ausencia de benchmarks públicos: no hay datos verificables de MMLU, HumanEval, GSM8K ni evaluaciones agénticas, lo que dificulta estimar su calidad real frente a alternativas.
- Idiomas limitados: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones o documentos largos sin pruebas propias.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación; el modelo base carece de una model card detallada en la información disponible.
- Cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datasets de entrenamiento por posibles restricciones adicionales.
- El repositorio tiene 0 likes y una fecha de creación futura (2026-11-19) en los metadatos, lo que sugiere posible inconsistencia en los datos de la ficha de Hugging Face; verificar antes de confiar en el modelo para producción.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- Repositorio GGUF estático: https://huggingface.co/mradermacher/Tenet-12B-Nemo-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-12B-Nemo-Unslop-v1-i1-GGUF
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

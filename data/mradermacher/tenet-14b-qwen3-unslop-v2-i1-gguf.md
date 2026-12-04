# mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2-i1-GGUF es una cuantización GGUF del modelo Tenet-14B-Qwen3-Unslop-v2, un ajuste fino de la familia Qwen3 con 14.768.307.200 parámetros (aproximadamente 14,8 mil millones), publicado por mr-andrey-isachenko y cuantizado por mradermacher. El modelo parte de Qwen3-14B y se ha especializado mediante un pipeline propio (denominado Tenet, con componentes Lancet y Unslop) que incluye entrenamiento con GRPO y datasets específicos de contraste, evaluación de "deslopización" del estilo y razonamiento SQL sobre incidentes. El resultado es un modelo conversacional orientado a razonamiento, uso de herramientas y generación de código, con la particularidad de estar "abliterated" (sin capa de rechazo) y presentarse como "uncensored".

La relevancia de esta ficha reside en que ofrece una alternativa de 14B parámetros con licencia Apache 2.0, pensada para despliegue local y en servidores compatibles con endpoints de OpenAI, con cuantizaciones que van desde 3,7 GB (IQ1_S) hasta 12,2 GB (Q6_K). Esto lo sitúa en el rango de modelos que caben en GPUs de consumo de 12-16 GB en cuantizaciones medias, lo que resulta atractivo para desarrolladores que quieren un modelo de razonamiento y tool calling sin depender de API externas.

La model card declara soporte para inglés, chino y ruso, y etiquetas como reasoning, thinking, agentic, tool-use, coding y fp8/vLLM. No obstante, la información publicada es escasa en cuanto a arquitectura detallada, composición del dataset y resultados de benchmarks, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3 (detalle exacto no disponible) |
| Parametros totales | 14.768.307.200 (14,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix) en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también existen cuantizaciones estáticas en el repo GGUF hermano |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que deriva de Qwen3, un transformer decoder-only con atención causal estándar. El modelo base se describe con etiquetas que apuntan a razonamiento (reasoning, thinking), uso de herramientas (tool-use, agentic) y código (coding), y se menciona el uso de GRPO (Group Relative Policy Optimization) en el pipeline de entrenamiento, lo que sugiere una fase de refuerzo sobre el modelo ajustado. También aparece la etiqueta "abliterated", que indica que se ha eliminado o atenuado la capa de rechazo del modelo original, y "uncensored", que refuerza esa orientación.

Los datasets citados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El primero parece orientado a contraste de respuestas, el segundo a evaluación de estilo ("unslop") y el tercero a razonamiento SQL sobre incidentes. No se especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases de SFT, DPO o RLHF más allá de la mención a GRPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas think para modos de razonamiento explícito (según tags reasoning y thinking).
- Razonamiento multi-paso y resolución de problemas, reforzado mediante GRPO según la model card.
- Generación de código y tareas de programación (tag coding).
- Tool calling y function calling, orientado a flujos agénticos (tags tool-use, agentic).
- Razonamiento sobre SQL e incidentes, derivado del dataset Tenet-Incident-SQL-RLVR.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Comportamiento "uncensored"/abliterated: menor tendencia a rechazar peticiones, lo que puede ser útil en entornos controlados pero incrementa riesgos.
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible) y con vLLM/fp8 según las etiquetas del repo.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para generar parches, explicar errores y proponer tests, aprovechando su especialización en coding y su formato GGUF para ejecución en estaciones de trabajo con GPU de consumo.
- Agente con tool calling: al soportar function calling y etiquetas agentic, puede conectarse a APIs internas (CRM, ticketing, bases de datos) y encadenar pasos para resolver tareas administrativas o de soporte.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere uso en entornos de operaciones (SRE, soporte técnico) para traducir descripciones de incidentes en consultas SQL y diagnosticar causas.
- Chatbot de atención al cliente multi-turno: su naturaleza conversacional y el modo de razonamiento permiten mantener diálogos con contexto, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Generación de documentación técnica en inglés, chino o ruso: útil para equipos multilingües que necesitan resúmenes, traducciones técnicas o notas de versión.
- Experimentación en investigación sobre alineación y modelos abliterated: al ser Apache 2.0 y estar disponible en GGUF, sirve para estudiar comportamiento sin rechazo, sesgos y robustez en entornos de laboratorio.
- Despliegue en edge o servidores pequeños: las cuantizaciones IQ2/IQ3 (4,4-7,0 GB) permiten ejecutar el modelo en GPUs de 8 GB o en CPU con llama.cpp para prototipos y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ~3,7 GB; IQ2_M ~5,4 GB; IQ3_M ~7,0 GB; IQ4_XS ~8,2 GB; Q4_K_M ~9,1 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB. Añadir entre 1 y 3 GB adicionales para KV cache y overhead según contexto y backend.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 24 GB para cuantizaciones altas; A100/H100 para despliegue en fp8/vLLM con mayor throughput.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ2-IQ4 en GPUs de 8-12 GB; Q5/Q6 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM (el modelo base se etiqueta como fp8/vLLM); endpoints compatibles con la API de OpenAI; también puede usarse con Transformers cargando el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 (este) | 14,8 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste Qwen3 con GRPO, abliterated, tool-use |
| Qwen3-14B (base de referencia) | ~14,8 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba, sin ajuste Tenet |
| Otros 14B de la familia Qwen3 | ~14 B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativas de la misma familia con distintos ajustes |

No se dispone de datos de benchmarks que permitan comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto, por lo que no debe asumirse una ventana concreta sin verificar el modelo base Qwen3.
- El modelo está marcado como abliterated/uncensored: puede generar contenido sensible, ofensivo o inseguro y no incorpora las salvaguardas habituales del modelo original.
- Riesgo de alucinación inherente a los modelos de 14B, especialmente en dominios especializados como SQL o diagnóstico de incidentes; requiere validación humana.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3 y de datasets propios, puede heredar sesgos de ambos.
- Idiomas limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El repo tiene 170,7 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo necesario.
- No hay garantías de soporte ni mantenimiento por parte del autor original ni del cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

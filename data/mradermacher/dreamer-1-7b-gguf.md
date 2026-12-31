# mradermacher/dreamer-1-7b-GGUF

## Resumen

Dreamer-1-7B es un modelo de lenguaje de 7.615.616.512 parámetros (unos 7,6 mil millones) publicado por atharvmantri y cuantizado en formato GGUF por mradermacher. La model card y las etiquetas del repositorio lo orientan a tres áreas concretas: memoria, agentes e información-extraction, con GRPO como técnica de entrenamiento declarada. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

El modelo resuelve el despliegue local de un LLM de tamaño medio especializado en tareas de agente y extracción de información, con versiones cuantizadas que van desde 3,1 GB (Q2_K) hasta 8,2 GB (Q8_0), lo que permite ejecutarlo en GPU de consumo. La información pública disponible es escasa: no se documentan arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio y de la model card.

Es relevante ahora por la combinación de licencia permisiva (Apache 2.0), tamaño manejable y disponibilidad inmediata en GGUF para llama.cpp y derivados, lo que facilita su evaluación en pipelines de agentes e información-extraction sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer, no confirmado en la información proporcionada) |
| Parametros totales | 7.615.616.512 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde los pesos base en transformers) |

Tamaños de los ficheros GGUF publicados: Q2_K 3,1 GB; Q3_K_S 3,6 GB; Q3_K_M 3,9 GB; Q3_K_L 4,2 GB; IQ4_XS 4,4 GB; Q4_K_S 4,6 GB; Q4_K_M 4,8 GB; Q5_K_S 5,4 GB; Q5_K_M 5,5 GB; Q6_K 6,4 GB; Q8_0 8,2 GB; f16 15,3 GB. El repositorio completo ocupa 68,1 GB.

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna (atención, capas, tipo de normalización ni si emplea técnicas como decodificación especulativa o atención lineal). El paquete de etiquetas de la model card incluye `transformers`, lo que indica compatibilidad con la librería de Hugging Face, y `grpo`, que apunta a Group Relative Policy Optimization como método de ajuste por refuerzo. No se documenta el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO adicionales.

Se trata de una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo base `atharvmantri/dreamer-1-7b`. El autor de la cuantización indica que no ha generado cuantizaciones ponderadas/imatrix en el momento de publicar y que estas podrían no llegar a estar disponibles. No se especifican innovaciones técnicas propias del modelo en la documentación disponible.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Orientación declarada a memoria: etiqueta `memory` de la model card.
- Soporte de agentes: etiqueta `agents`, sin detalles sobre protocolo ni formato de tool calling.
- Extracción de información: etiqueta `information-extraction`.
- Ajuste por refuerzo con GRPO según la etiqueta `grpo`.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni tool calling explícito.

## Casos de uso

- Extracción de información estructurada en documentos en inglés: el modelo puede usarse para convertir texto no estructurado en campos concretos (entidades, fechas, relaciones), aprovechando su orientación declarada a information-extraction y su tamaño de 7,6B parámetros para ejecución local.
- Agentes de automatización de tareas cortas: con la etiqueta `agents`, es candidato para bucles de decisión en un solo paso o cadenas breves en inglés, desplegado con llama.cpp en una estación de trabajo.
- Gestión de memoria en asistentes conversacionales: la etiqueta `memory` sugiere su uso para consolidar y recuperar información de conversaciones previas, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Prototipado de pipelines conversacionales en investigación: la licencia Apache 2.0 y el formato GGUF permiten experimentar con el modelo sin restricciones comerciales ni dependencia de API externas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes (de Q2_K a f16), útil para medir el impacto de la cuantización en tareas de extracción de información sobre el mismo modelo base.
- Despliegue en entornos con recursos limitados: con Q4_K_M (4,8 GB) cabe en GPU de consumo de 8 GB, lo que permite ejecutar el modelo en portátiles o equipos de escritorio para tareas de análisis de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de agentes o extracción de información, y no hay comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (los pesos deben caber en memoria, con margen para KV cache): Q2_K ≈ 3,1 GB; Q4_K_S ≈ 4,6 GB; Q4_K_M ≈ 4,8 GB; Q6_K ≈ 6,4 GB; Q8_0 ≈ 8,2 GB; f16 ≈ 15,3 GB.
- GPU recomendadas: no documentadas en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4 caben en GPU de consumo con 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070), mientras que Q8_0 requiere al menos 10-12 GB (RTX 3080, RTX 4070 Ti o superiores) y f16 requiere 24 GB o más (RTX 4090, A100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M con GPU de 8 GB o más; siempre que la longitud de contexto no consuma excesiva memoria, dato no disponible.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (llama-server, Ollama, LM Studio); la model card apunta a las instrucciones de TheBloke para el uso de ficheros GGUF y a la página hf.tst.eu del modelo para descargas. vLLM y TGI no están confirmados para GGUF en esta documentación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dreamer-1-7b-GGUF (mradermacher) | 7,6B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas de dreamer-1-7b; idioma inglés; etiquetas memory/agents/information-extraction |
| dreamer-1-7b (atharvmantri) | 7,6B | no disponible | Apache 2.0 | transformers (HF) | Modelo base sin cuantizar; misma orientación declarada |
| Alternativas de 7-8B en inglés | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

No se dispone de benchmarks ni de parámetros comparables de alternativas en la información suministrada, por lo que la comparación se limita al modelo base y su versión cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El entrenamiento de un modelo de 7,6B en inglés, sin detalle del dataset, arrastra sesgos del corpus de entrenamiento, pero no hay información específica.
- Riesgo de alucinación: no evaluado; no se publican benchmarks de fidelidad en extracción de información ni de agentes.
- Idiomas: solo inglés declarado; el uso en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar escenarios que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones estándar de incluir aviso de licencia y atribución en redistribuciones.
- Cuantizaciones: las versiones de menor calidad (Q2_K, Q3_K) degradan la calidad; la propia model card advierte de "lower quality" en Q3_K_M y recomienda Q4_K_S/Q4_K_M como opciones rápidas y recomendadas.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; el modelo base tampoco tiene documentación técnica detallada en la información disponible.
- Cuantizaciones ponderadas/imatrix no disponibles por parte del autor de la cuantización; pueden no publicarse, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/dreamer-1-7b-GGUF
- Modelo base: https://huggingface.co/atharvmantri/dreamer-1-7b
- Página de descargas y vista general del modelo: https://hf.tst.eu/model#dreamer-1-7b-GGUF
- Guía de uso de ficheros GGUF (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones de baja calidad (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/

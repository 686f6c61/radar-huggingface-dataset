# mradermacher/WellLogLLM-3.7B-GGUF

## Resumen

WellLogLLM-3.7B-GGUF es la versión cuantizada en formato GGUF del modelo WellLogLLM-3.7B, desarrollado originalmente por el usuario sambal y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en petrofísica y registros de pozo (well logs), un dominio tecnico muy concreto dentro de la ingenieria de petroleo y la geologia. El modelo parte de una arquitectura transformer de aproximadamente 3.700 millones de parametros (aunque el recuento real en safetensors asciende a 5.058.255.360 parametros, probablemente por incluir embeddings y cabezas adicionales) y ha sido afinado mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo.

La relevancia de este lanzamiento radica en su especializacion: frente a modelos generalistas, WellLogLLM esta disenado para interpretar y razonar sobre datos de registros geofisicos de pozos, una tarea que tradicionalmente requiere expertos humanos y software especializado. La cuantizacion GGUF realizada por mradermacher permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, democratizando el acceso a un modelo de dominio especifico.

El repositorio ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta f16), lo que facilita el despliegue en entornos con recursos limitados. La licencia CC-BY-4.0 permite uso comercial con atribucion, lo que lo hace atractivo para integraciones en productos de software industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferido del formato transformers/GGUF) |
| Parametros totales | 5.058.255.360 (segun safetensors); denominado comercialmente como 3.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base WellLogLLM-3.7B emplea una arquitectura transformer decoder-only estandar, segun se desprende de su compatibilidad con la libreria transformers y su conversion a GGUF. El tag "grpo" en la model card indica que el afinamiento se realizo mediante Group Relative Policy Optimization, una variante de aprendizaje por refuerzo con retroalimentacion que optimiza las respuestas del modelo frente a un grupo de referencia. Este tipo de entrenamiento se asocia habitualmente a la mejora de capacidades de razonamiento y adherencia a instrucciones.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del mencionado GRPO. El tag "petrophysics" y "welllogllm" sugiere que el corpus de entrenamiento o afinamiento incluye documentacion tecnica, datos de registros de pozo y literatura del dominio petrolifero. La cuantizacion realizada por mradermacher es de tipo estatico (sin imatrix), con la nota de que las cuantizaciones ponderadas no estan disponibles por el momento.

## Capacidades

- Generacion de texto especializada en el dominio de petrofisica y registros de pozo (well logs).
- Razonamiento tecnico sobre datos geofisicos y de ingenieria de yacimientos.
- Conversacion multi-turno (tag "conversational").
- Afinamiento mediante GRPO orientado a mejorar la calidad de las respuestas en tareas de dominio.
- Capacidades multilingues limitadas al ingles.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.

## Casos de uso

- Interpretacion asistida de registros de pozo: el modelo puede ayudar a analizar curvas de resistividad, porosidad y densidad, generando explicaciones en lenguaje natural sobre posibles interpretaciones litologicas, adecuado por su especializacion en petrofisica.
- Formacion de ingenieros junior: servir como tutor conversacional que responde preguntas sobre conceptos de registros geofisicos y practicas de evaluacion de formaciones, aprovechando el afinamiento GRPO para respuestas coherentes.
- Redaccion de informes tecnicos: generar borradores de secciones descriptivas en informes de evaluacion de pozos a partir de datos estructurados, reduciendo el tiempo de documentacion.
- Asistencia en control de calidad de datos: revisar y comentar anomalias en conjuntos de datos de well logs, sugiriendo posibles causas y verificaciones, gracias a su conocimiento del dominio.
- Chatbot interno para equipos de geociencias: desplegado en infraestructura local mediante llama.cpp u Ollama, ofrece respuestas sobre terminologia y procedimientos sin depender de servicios en la nube, relevante por la confidencialidad de los datos de yacimientos.
- Prototipado rapido de herramientas de analisis: integrado en pipelines de Python via llama-cpp-python para enriquecer datos de pozos con anotaciones textuales automaticas, facilitando la experimentacion en entornos de investigacion.
- Soporte a la docencia universitaria: como ejemplo practico de modelo de dominio especializado en cursos de ingenieria de petroleo o ciencia de datos aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (2.2 GB): ~3 GB de VRAM incluyendo overhead.
  - Q4_K_M (3.3 GB): ~4-4.5 GB de VRAM.
  - Q8_0 (5.5 GB): ~6.5 GB de VRAM.
  - f16 (10.2 GB): ~11-12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar cuantizaciones Q4/Q5; las Q2/Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF (endpoints_compatible segun tags). vLLM y TGI requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| WellLogLLM-3.7B-GGUF | ~5.06B (nominal 3.7B) | no disponible | Petrofisica / well logs | cc-by-4.0 | GGUF |
| Modelos generalistas ~3-4B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K | General | licencias variables | safetensors, GGUF |
| Modelos cientificos de dominio (p. ej. variantes ScienceBERT) | variables | variables | Ciencia general | variables | safetensors |

No se dispone de datos de rendimiento comparativo entre WellLogLLM y alternativas generalistas en tareas de petrofisica, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas sera limitado o degradado.
- Riesgo de alucinacion en la interpretacion de datos tecnicos: las respuestas deben ser validadas por expertos en petrofisica antes de cualquier decision operativa.
- No se ha documentado la longitud de contexto, lo que impide planificar tareas con documentos largos sin pruebas previas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia en tareas de razonamiento tecnico; se recomienda Q4_K_M o superior.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero requiere cumplir las condiciones de la licencia.
- No hay informacion sobre sesgos especificos del modelo ni sobre su robustez frente a entradas fuera de dominio.
- El modelo es una cuantizacion estatica; no hay versiones ponderadas (imatrix) que podrian ofrecer mejor relacion calidad/tamano.
- El tamano real de parametros (5.06B) difiere del nominal (3.7B), lo que puede afectar a estimaciones de recursos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/WellLogLLM-3.7B-GGUF
- Modelo base: https://huggingface.co/sambal/WellLogLLM-3.7B
- Pagina de descargas convenientes: https://hf.tst.eu/model#WellLogLLM-3.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

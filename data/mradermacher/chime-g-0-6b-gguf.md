# mradermacher/Chime-G-0.6B-GGUF

## Resumen

Chime-G-0.6B-GGUF es la version cuantizada en formato GGUF de Chime-G-0.6B, un modelo de 595.776.512 parametros (aproximadamente 0,6 mil millones) desarrollado por el usuario Rumilhz0 y etiquetado con los identificadores `chime`, `chimera-memory`, `reranker` y `agent-memory`. Las etiquetas de la model card indican que el modelo esta orientado a tareas de reordenacion (reranking) y gestion de memoria para agentes, con soporte de los idiomas chino (zh) e ingles (en) bajo licencia Apache 2.0.

La contribucion de esta ficha en concreto es la cuantizacion realizada por mradermacher, que transforma los pesos originales de Safetensors a una bateria de 12 ficheros GGUF con niveles de cuantizacion que van desde Q2_K (0,4 GB) hasta f16 (1,3 GB). El repositorio completo ocupa 5,7 GB y no registra descargas ni likes en el momento de su creacion.

Es relevante ahora porque el formato GGUF permite ejecutar un modelo de este tamano en hardware de consumo y en entornos de CPU, lo que facilita el despliegue de componentes de memoria o reordenacion dentro de arquitecturas de agentes sin depender de infraestructura de GPU dedicada. Ademas, la licencia Apache 2.0 no impone restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 595.776.512 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (originado en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Rumilhz0/Chime-G-0.6B: no se especifica si es un transformer denso, un modelo MoE, una arquitectura hibrida o un modelo basado en SSM, ni se indican el numero de capas, dimensiones de atencion o mecanismos de atencion empleados. Los metadatos del Hub unicamente confirman un total de 595.776.512 parametros de pesos completos.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas especificas. La model card de esta ficha corresponde a la cuantizacion, no al modelo original, y unicamente describe el proceso de conversion a GGUF, los tipos de cuantizacion generados y las recomendaciones de uso generales para ficheros GGUF.

## Capacidades

- Reordenacion (reranking): la etiqueta `reranker` sugiere capacidad de puntuar y ordenar candidatos, tipica en pipelines de recuperacion (RAG).
- Memoria para agentes: las etiquetas `agent-memory` y `chimera-memory` indican un proposito especifico de gestion de memoria en sistemas de agentes.
- Generacion de texto en chino e ingles.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (mas alla de las etiquetas de memoria de agente).
- Capacidades multilingues: limitadas a zh y en segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Reordenacion en pipelines RAG: el modelo puede recibir una consulta y un conjunto de documentos recuperados por un buscador vectorial y puntuarlos para seleccionar los mas relevantes antes de pasar el contexto al modelo generador. Su tamano de 0,6B y las cuantizaciones de 0,5 GB permiten ejecutarlo como paso intermedio en entornos con recursos limitados.
- Memoria de agentes conversacionales: la etiqueta `agent-memory` indica que puede emplearse para mantener y priorizar informacion relevante de conversaciones multi-turno, decidiendo que recuerdos son pertinentes en cada interaccion.
- Filtrado previo de resultados en motores de busqueda interna: al actuar como reranker ligero, puede ordenar resultados en chino o ingles antes de mostrarlos al usuario, con baja latencia en CPU o GPU de consumo.
- Despliegue en entornos con CPU: los ficheros GGUF (desde 0,4 GB en Q2_K) permiten ejecutar el modelo en servidores sin GPU o con GPU de gama baja, usando llama.cpp u Ollama.
- Componente de un sistema multi-agente: integrado como submodulo encargado de puntuar o seleccionar contexto para un agente principal de mayor tamano, reduciendo el coste computacional de esa tarea.
- Evaluacion y experimentacion academica: por su licencia Apache 2.0 y su reducido tamano, sirve como base para experimentos de reranking o memoria de agentes en entornos academicos sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para Q4_K_S/Q4_K_M, 0,4 GB para Q2_K/Q3_K_S, 0,6-0,7 GB para Q6_K/Q8_0 y 1,3 GB para f16 (tamanos de fichero; el consumo real anade overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y potencialmente otros runtimes compatibles con GGUF; los endpoints compatibles estan indicados en los tags (`endpoints_compatible`). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chime-G-0.6B-GGUF | 0,6B | no disponible | Apache 2.0 | GGUF | Reranker/memoria de agente, zh/en |
| Modelos comparables de reranking | no disponible | no disponible | no disponible | no disponible | No se especifican alternativas en la informacion proporcionada |

No se dispone de datos de modelos comparables en la informacion suministrada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al estar orientado a reranking y memoria, el riesgo principal seria una puntuacion incorrecta de candidatos, pero no se documenta.
- Limitaciones de contexto o idioma: los metadatos solo declaran soporte de chino e ingles; no se especifica la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y manteniendo el aviso de licencia; no se indican restricciones adicionales.
- Caveats para produccion: se trata de una cuantizacion no oficial realizada por un tercero (mradermacher); conviene validar la calidad frente al modelo original Rumilhz0/Chime-G-0.6B antes de producción. Ademas, las cuantizaciones Q2_K y Q3_K pierden calidad y la propia model card recomienda Q4_K_S/Q4_K_M como opciones rapidas y Q8_0/f16 para maxima calidad. No hay datos de benchmarks ni de rendimiento en producción.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/Chime-G-0.6B-GGUF
- Modelo base: https://huggingface.co/Rumilhz0/Chime-G-0.6B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Chime-G-0.6B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/

# mradermacher/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF

## Resumen

Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF es la version cuantizada en formato GGUF del modelo sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1, un modelo de lenguaje especializado en preguntas y respuestas sobre derecho turco. El modelo original es un fine-tuning mediante LoRA sobre una base de 4B de parametros (3.928.787.968 parametros reales segun los pesos safetensors), entrenado con el dataset sinanelms/hukukisorularV2 y orientado exclusivamente al idioma turco. Esta version GGUF la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, para facilitar su despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que se trata de un modelo de nicho: dominio legal turco, un solo idioma y un tamano compacto (4B). Esto lo hace util para despachos de abogados, herramientas de consulta juridica o sistemas de atencion legal en Turquia que necesiten ejecucion local sin depender de APIs en la nube. Al estar cuantizado en multiples variantes (desde Q2_K de 1,7 GB hasta f16 de 8,0 GB), puede ejecutarse en hardware de consumo.

No obstante, la informacion publicada es muy escasa: no hay datos sobre arquitectura interna, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja unicamente lo que consta en la model card y en los metadatos de Hugging Face, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 4B; detalles no publicados) |
| Parametros totales | 3.928.787.968 (3,93B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por los metadatos se sabe que parte de sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1, un modelo de aproximadamente 3,93B de parametros, y que el ajuste se realizo mediante LoRA (low-rank adaptation) sobre dicho modelo base. El resultado es un fine-tuning especializado en dominio legal turco, entrenado con el dataset sinanelms/hukukisorularV2 (preguntas legales en turco).

La model card del repositorio GGUF no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el entrenamiento incluyo etapas de alineacion adicionales. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco sobre materia legal (hukuk).
- Respuesta conversacional de tipo QA, segun la etiqueta conversational del repositorio.
- Especializacion en terminologia y conceptos del derecho turco, derivada del dataset hukukisorularV2.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al turco segun la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Consulta legal automatizada para ciudadanos: el modelo puede responder preguntas frecuentes sobre procedimientos legales turcos (por ejemplo, plazos, requisitos de documentacion o derechos basicos) en turco, actuando como primera linea de orientacion antes de derivar a un profesional.
- Asistencia a despachos de abogados: resumen y aclaracion de conceptos juridicos para abogados junior o personal administrativo que necesiten una referencia rapida en turco sobre terminologia legal.
- Chatbot de atencion en portales de servicios legales: integracion en un sitio web de un bufete o de una organizacion de ayuda juridica para responder consultas iniciales de forma conversacional y en el idioma del usuario.
- Generacion de borradores de respuestas informativas: redaccion de textos explicativos sobre derechos y obligaciones legales para guias o FAQs, siempre con revision humana posterior.
- Herramienta de formacion y estudio: apoyo a estudiantes de derecho turco mediante preguntas y respuestas sobre conceptos del temario, aprovechando su entrenamiento especifico en hukuk.
- Despliegue local en entornos con recursos limitados: al existir variantes GGUF desde 1,7 GB (Q2_K) hasta 4,3 GB (Q8_0), puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, lo que facilita prototipos y demos offline.
- Filtrado y clasificacion de consultas legales: uso del modelo como componente de un pipeline que reciba texto juridico en turco y genere respuestas o etiquetas preliminares antes de un procesamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 1,7 GB (Q2_K), 2,1-2,3 GB (Q3_K_M / Q3_K_L), 2,4-2,5 GB (Q4_K_S / Q4_K_M), 2,8-2,9 GB (Q5_K_S / Q5_K_M), 3,3 GB (Q6_K), 4,3 GB (Q8_0) y 8,0 GB (f16). Anadir margen para el contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: al ser un modelo de ~4B, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080 y RTX 4090; tambien en GPUs profesionales A100/H100 si se busca mayor throughput. Con cuantizaciones Q4 puede ejecutarse incluso en GPUs de 6-8 GB.
- Cabe en consumer GPU: si, en la mayoria de tarjetas con 6 GB o mas usando Q4_K_M o inferiores; en CPU con llama.cpp tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o servidores basados en llama.cpp). El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para runtimes GGUF.
- Latencia y throughput estimados: no disponibles (no publicados).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF (este) | 3,93B | no disponible | Apache 2.0 | GGUF | Cuantizado por mradermacher |
| sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1 (base) | 3,93B | no disponible | Apache 2.0 | safetensors | Modelo original con LoRA |
| Otros modelos legales turcos de ~4B | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un dataset legal turco concreto, puede reflejar sesgos de esa fuente.
- Riesgo de alucinacion: alto en un dominio juridico donde las respuestas erroneas pueden tener consecuencias legales; no debe usarse como asesoramiento legal sin revision profesional.
- Limitaciones de contexto o idioma: solo turco; la longitud de contexto no esta publicada, lo que impide planificar conversaciones largas con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de entrenamiento, ya que la licencia del fine-tuning no cubre necesariamente los derechos sobre los datos.
- Caveats para produccion: informacion tecnica muy escasa (sin benchmarks, sin contexto documentado, sin detalles de entrenamiento); cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real. No se han generado cuantizaciones ponderadas/imatrix por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo base: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests

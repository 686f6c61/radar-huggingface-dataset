# mradermacher/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo ZAYA1-8B, desarrollado por Zyphra y cuantizado por mradermacher. El modelo base ZAYA1-8B cuenta con 8.840.069.624 parametros y esta orientado a tareas conversacionales en ingles. Esta publicacion permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF, reduciendo el peso de 17,9 GB (f16) a tan solo 3,7 GB en Q2_K.

La relevancia de esta ficha radica en que ofrece alternativas de cuantizacion estaticas (sin imatrix) que abarcan desde Q2_K hasta f16, cubriendo un rango amplio de requisitos de VRAM. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion. La cuantizacion Q4_K_S y Q4_K_M se marcan como las opciones recomendadas por el autor por su equilibrio entre velocidad y calidad.

El modelo esta etiquetado como conversational y compatible con endpoints, y su model card no proporciona detalles sobre arquitectura interna, longitud de contexto ni datos de entrenamiento, por lo que varios campos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no incluye informacion sobre la arquitectura del modelo base ZAYA1-8B, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico dato estructural disponible es el recuento de parametros de los pesos completos en el Hub: 8.840.069.624 parametros.

El proceso de cuantizacion realizado por mradermacher genera cuantizaciones estaticas (quantize_version: 2, output_tensor_quantised: 1) a partir del modelo original en formato Hugging Face. No se han publicado cuantizaciones ponderadas con imatrix para esta version; el autor indica que, si no aparecen en una semana, probablemente no las tenga planificadas, aunque acepta solicitudes via Community Discussion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational de la model card.
- Compatibilidad con endpoints, lo que permite su despliegue detras de servidores compatibles con la API de OpenAI.
- Ejecucion local mediante llama.cpp y herramientas derivadas que consumen ficheros GGUF.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Chat local en estaciones de trabajo sin GPU dedicada: con la cuantizacion Q2_K (3,7 GB) o Q3_K_S (4,3 GB) el modelo cabe en RAM de un portatil convencional y permite conversaciones en ingles sin conexion.
- Asistente conversacional embebido en aplicaciones de escritorio: la cuantizacion Q4_K_S (5,4 GB) se marca como rapida y recomendada, adecuada para integrarse en clientes de chat con llama.cpp.
- Prototipado rapido de aplicaciones LLM: la disponibilidad de 12 niveles de cuantizacion permite ajustar el equilibrio entre calidad y recursos sin cambiar de modelo.
- Servicio de inferencia en servidor con GPU de consumo: Q8_0 (9,6 GB) o Q6_K (7,5 GB) caben en tarjetas de 12-16 GB y ofrecen calidad cercana al modelo original.
- Evaluacion comparativa de cuantizaciones: la tabla de cuantizaciones proporcionada por el autor facilita experimentos de perplexity y calidad entre niveles (Q2_K frente a Q4_K_M frente a Q8_0).
- Despliegue detras de una API compatible con OpenAI: la etiqueta endpoints_compatible permite sustituir modelos remotos por esta instancia local en entornos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K 3,7 GB; Q3_K_S 4,3 GB; Q3_K_M 4,7 GB; Q3_K_L 5,0 GB; IQ4_XS 5,2 GB; Q4_K_S 5,4 GB; Q4_K_M 5,7 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 17,9 GB.
- Cabe en GPU de consumo: las cuantizaciones Q2_K a Q5_K_M caben en tarjetas de 8 GB (RTX 3060, RTX 4060); Q6_K y Q8_0 requieren 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); f16 requiere 24 GB (RTX 4090, RTX 3090).
- GPU de datacenter recomendadas para f16 o Q8_0 con mayor margen: A100, H100, L40S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y endpoints compatibles con la API de OpenAI (segun la etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-8B-GGUF (este) | 8.840.069.624 | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas Q2_K a f16 |
| Zyphra/ZAYA1-8B | 8.840.069.624 | no disponible | apache-2.0 | safetensors (original) | Modelo base sin cuantizar |
| Alternativas de 8B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion |

Solo se dispone del modelo base como referencia directa; no se han proporcionado datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluar su incidencia.
- Riesgo de alucinacion estandar en modelos generativos conversacionales; no se aportan metricas de fidelidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor marca Q3_K_M como "lower quality".
- Las cuantizaciones son estaticas, sin imatrix ponderada; cuantizaciones ponderadas podrian ofrecer mejor calidad a igual tamano, pero no estan disponibles en esta publicacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base Zyphra/ZAYA1-8B por si anaden condiciones adicionales.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas sin verificar el modelo base.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Pagina de resumen del autor: https://hf.tst.eu/model#ZAYA1-8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss

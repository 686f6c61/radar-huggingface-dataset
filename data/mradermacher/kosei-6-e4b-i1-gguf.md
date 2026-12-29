# mradermacher/Kosei-6-E4B-i1-GGUF

## Resumen

Kosei-6-E4B-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir de Kosei-6-E4B, un modelo multimodal de la familia Kosei desarrollado por K-Ai-Official. El modelo original esta etiquetado con la arquitectura gemma4 y fue ajustado mediante QLoRA sobre el dataset Kosei-6-SFT, con soporte declarado para uso de herramientas y conversacion multilingue en indonesio, ingles y japones. Esta publicacion concreta ofrece unicamente los pesos cuantizados en formato GGUF con metodos i1/imatrix, no el modelo base en precision completa.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), reduciendo el peso de los ficheros desde el rango de decenas de GB del modelo original hasta aproximadamente 3,4 GB en las cuantizaciones mas agresivas y 6,3 GB en las de mayor fidelidad. El repositorio ocupa 111,7 GB en total e incluye 25 variantes de cuantizacion, el fichero imatrix y los enlaces a los cuantizados estaticos.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su redistribucion, y se distribuye con 5.561 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia gemma4 (etiqueta del autor); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL; K-quants: Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; clasicos: Q4_0, Q4_1 |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); los cuantizados estaticos estan en un repositorio separado |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna mas alla de las etiquetas gemma4, kosei, k-ai, multilingual y tool-use. El proceso de ajuste declarado es QLoRA sobre el dataset K-Ai-Official/Kosei-6-SFT, partiendo del modelo base K-Ai-Official/Kosei-6-E4B. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportacion tecnica de esta publicacion es la cuantizacion con imatrix (metodo i1), que calibra la cuantizacion usando estadisticas de activacion para reducir la perdida de calidad en bits bajos. El autor incluye un fichero imatrix de 0,1 GB para que terceros puedan generar sus propias cuantizaciones, y advierte de que el modelo original es multimodal, por lo que los ficheros mmproj necesarios para la parte de vision se encuentran en el repositorio de cuantizados estaticos, no en este.

## Capacidades

- Generacion de texto conversacional en indonesio, ingles y japones.
- Uso de herramientas y function calling, segun las etiquetas del autor (tool-use).
- Capacidades multimodales: la model card califica el modelo base como "vision model" y remite a los ficheros mmproj del repositorio estatico.
- Razonamiento multiturno en contexto conversacional, con soporte de cuantizacion de bajo rango (QLoRA) en el entrenamiento.
- Compatibilidad con endpoints y con la libreria transformers segun los metadatos.
- No se documentan capacidades de razonamiento extendido, audio ni generacion de imagenes.

## Casos de uso

- Despliegue local en portatiles y estaciones de trabajo sin GPU dedicada: las variantes Q4_K_M (5,4 GB) o IQ4_XS (5,2 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, ofreciendo una alternativa sin coste de API para tareas conversacionales.
- Atencion al cliente multilingue para mercados de Indonesia y Japon: el modelo cubre indonesio, ingles y japones, lo que permite atender consultas en los tres idiomas con un unico despliegue y contexto conversacional.
- Automatizacion con tool calling: las etiquetas tool-use indican soporte de function calling, util para orquestar acciones sobre APIs internas (consultas de pedidos, reservas, busqueda en bases de datos) en pipelines de agentes ligeros.
- Clasificacion y extraccion de informacion en texto asiatico: su dominio del indonesio y el japones lo hace adecuado para pipelines de extraccion de entidades o resumen sobre corpus en esos idiomas.
- Prototipado rapido en entornos con VRAM limitada: las variantes IQ3_M o Q3_K_M (aproximadamente 4,8 a 5,0 GB) caben en GPUs de 8 GB y permiten validar prompts y flujos antes de migrar a versiones mayores.
- Asistente conversacional embebido en aplicaciones de escritorio: al ser GGUF, se integra con LM Studio o KoboldCpp y puede distribuirse con la aplicacion sin dependencias de servidores externos.
- Investigacion sobre cuantizacion: la disponibilidad del fichero imatrix y de 25 variantes permite comparar calidad frente a tamano y validar tecnicas de cuantizacion con pesos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. IQ1_S ocupa 3,4 GB en disco; IQ2_M, 3,9 GB; IQ3_M, 4,8 GB; IQ4_XS, 5,2 GB; Q4_K_M, 5,4 GB; Q5_K_M, 5,9 GB; Q6_K, 6,3 GB. A estas cifras hay que sumar la memoria de la cache KV, que depende de la longitud de contexto (no disponible).
- GPUs recomendadas: no se especifican en la model card. Por tamano de pesos, las variantes Q4 a Q6 caben en GPUs de 8 GB (RTX 3070, RTX 4060), y las variantes IQ1 a IQ3 en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 8 GB o mas con las cuantizaciones Q4 o inferiores. Las cuantizaciones Q6_K (6,3 GB) requieren alrededor de 8 GB libres.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF. Para la parte de vision es necesario descargar los mmproj del repositorio de cuantizados estaticos.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kosei-6-E4B-i1-GGUF (esta publicacion) | No disponible | No disponible | Apache 2.0 | GGUF i1/imatrix y estaticos |
| K-Ai-Official/Kosei-6-E4B (modelo base) | No disponible | No disponible | Apache 2.0 | Pesos originales |
| mradermacher/Kosei-6-E4B-GGUF (cuantizados estaticos) | No disponible | No disponible | Apache 2.0 | GGUF estaticos y mmproj |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye los ficheros mmproj; para usar la parte multimodal hay que acudir al repositorio de cuantizados estaticos.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano del modelo ni el consumo de VRAM.
- La model card no documenta la longitud de contexto, los datos de entrenamiento ni evaluaciones de sesgo o alucinacion.
- Solo se declaran tres idiomas (indonesio, ingles y japones); no hay garantia de rendimiento en castellano.
- El autor advierte de que es un modelo de vision, pero no se detalla la resolucion de imagen ni el formato de entrada soportado.
- Aunque la licencia es Apache 2.0, las cuantizaciones no han sido validadas por el autor original del modelo; conviene comprobar el comportamiento frente a los pesos base antes de llevarlas a produccion.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/Kosei-6-E4B-i1-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-6-E4B
- Cuantizados estaticos (incluye mmproj): https://huggingface.co/mradermacher/Kosei-6-E4B-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/K-Ai-Official/Kosei-6-SFT
- Pagina overview del autor: https://hf.tst.eu/model#Kosei-6-E4B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests

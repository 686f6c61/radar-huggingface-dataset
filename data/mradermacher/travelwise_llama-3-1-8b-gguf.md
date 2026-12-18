# mradermacher/TravelWise_Llama-3.1-8B-GGUF

## Resumen

TravelWise_Llama-3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo TravelWise_Llama-3.1-8B, un ajuste fino (SFT) de Llama 3.1 8B desarrollado por jsandinoDev y cuantizado por mradermacher. El modelo base es Llama 3.1 8B de Meta, con 8.030.261.312 parametros, y ha sido especializado mediante instruction tuning orientado a tareas de viajes y turismo, segun sugiere el nombre del proyecto.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB), lo que permite ejecutar un modelo de 8B parametros en hardware de consumo como GPUs RTX o incluso en CPU mediante llama.cpp, Ollama o similares. Es una opcion practica para desarrolladores que quieren desplegar un asistente conversacional especializado en dominio turistico sin infraestructura de servidor dedicada.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado unicamente en ingles (`en`) y ha sido entrenado con las librerias unsloth, trl y sft, lo que indica un pipeline de ajuste fino supervisado estandar sobre el checkpoint base de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, ajuste fino SFT) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128K tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y 8.030 millones de parametros. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) mediante las librerias `unsloth`, `trl` y `sft`, tal como reflejan las etiquetas de la model card. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF, DPO u otros metodos de alineacion adicionales.

La innovacion tecnica destacable de esta publicacion es la cuantizacion GGUF realizada por mradermacher, que ofrece 12 variantes de cuantizacion estatica (no se han publicado cuantizaciones con imatrix/weighted en el momento de la ficha). Las cuantizaciones recomendadas por el autor son Q4_K_S y Q4_K_M (4,8 GB y 5,0 GB respectivamente), etiquetadas como "fast, recommended", y Q8_0 (8,6 GB) como "fast, best quality". El autor advierte que las cuantizaciones Q3_K_M son de "lower quality" y que f16 es "overkill" para uso general.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominio de viajes y turismo por el ajuste fino.
- Razonamiento y respuesta a preguntas dentro del ambito de planificacion de viajes (destinos, itinerarios, recomendaciones), segun el nombre del proyecto.
- Conversaciones multi-turno: el tag `conversational` indica soporte para dialogos.
- Compatibilidad con text-generation-inference y transformers, segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo `language: en`.

## Casos de uso

- Asistente de planificacion de viajes: el modelo puede mantener conversaciones multi-turno para recomendar destinos, itinerarios y actividades, aprovechando el ajuste fino especifico en dominio turistico.
- Chatbot de agencia de viajes en produccion: desplegable via llama.cpp u Ollama en una cuantizacion Q4_K_M (5,0 GB) para servir respuestas en tiempo real en un servidor modesto o incluso en un portatil con GPU consumer.
- Generacion de contenido turistico: redaccion de descripciones de destinos, guias breves y material promocional en ingles para agencias o blogs de viajes.
- Prototipado rapido de aplicaciones conversacionales: al estar en GGUF y ser compatible con text-generation-inference, permite integrarse en pipelines de desarrollo sin necesidad de GPUs de datacenter.
- Educacion y atencion al cliente: respuestas a preguntas frecuentes sobre viajes en un entorno controlado, con la ventaja de que el modelo cabe en una sola GPU consumer.
- Evaluacion comparativa de ajustes finos: util para investigadores que quieran comparar el rendimiento de un SFT de dominio especifico frente al Llama 3.1 8B base en tareas de viajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB, Q4_K_M ~5,0 GB, Q8_0 ~8,6 GB, f16 ~16,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4090; para Q8_0 requiere al menos 10-12 GB de VRAM (RTX 3080 12 GB, RTX 4070 Ti, RTX 4090); para f16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB con margen ajustado.
- Cabe en GPU consumer: si, en practicamente todas las RTX con 8 GB o mas usando cuantizaciones Q4 o inferiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), transformers con soporte GGUF; el autor enlaza a las guias de TheBloke para uso de GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TravelWise_Llama-3.1-8B-GGUF | 8,03B | no disponible | Apache 2.0 | GGUF | Ajuste fino en dominio viajes, solo ingles |
| Llama 3.1 8B (base) | 8,03B | 128K (segun documentacion de Meta) | Llama 3.1 Community License | safetensors, GGUF | Modelo generalista, multilingue |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar |
| Qwen 2.5 7B Instruct | 7,6B | 128K | Apache 2.0 (segun variante) | safetensors, GGUF | Buen rendimiento en codigo y multilingue |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de benchmarks del modelo TravelWise para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Llama 3.1 hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; especialmente relevante en recomendaciones de viajes (precios, horarios, disponibilidad) que deben verificarse contra fuentes externas.
- Limitaciones de idioma: el modelo esta etiquetado solo en ingles (`en`); el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no confirmada en la model card para este ajuste; no asumir 128K sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia de comunidad que puede imponer condiciones adicionales; conviene revisar ambas.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M o superiores. No hay cuantizaciones imatrix/weighted disponibles.
- El modelo tiene muy poca traccion (114 descargas, 0 likes) y no se han publicado evaluaciones independientes; su calidad real en tareas de viajes no esta verificada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TravelWise_Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/jsandinoDev/TravelWise_Llama-3.1-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#TravelWise_Llama-3.1-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests

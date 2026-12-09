# mradermacher/lr-experiment1-7B-GGUF

## Resumen

lr-experiment1-7B-GGUF es la version cuantizada en formato GGUF del modelo Locutusque/lr-experiment1-7B, un modelo conversacional de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) afinado a partir de una base de 7B. La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF de la comunidad, y esta pensada para su uso con llama.cpp, Ollama y otras herramientas compatibles con este formato. El modelo esta liberado bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

El modelo original fue afinado por Locutusque utilizando los datasets hercules-v2.0 y CollectiveCognition/chats-data-2023-09-22, lo que lo situa en la categoria de modelos conversacionales de proposito general de tamano medio. El repositorio GGUF incluye un amplio abanico de cuantizaciones estaticas, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite desplegarlo en un rango muy amplio de hardware, desde equipos de consumo hasta servidores.

La relevancia de esta ficha radica en que se trata de una cuantizacion practica de un modelo experimental: el nombre "lr-experiment1" sugiere que el modelo base es un experimento de ajuste fino, por lo que no debe esperarse un rendimiento de referencia de primer nivel. Aun asi, su licencia permisiva y su reducido tamano lo convierten en una opcion viable para pruebas de concepto, prototipado rapido y despliegues en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), segun el modelo base de 7B; detalles especificos no disponibles |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Locutusque/lr-experiment1-7B es un transformer decoder-only de aproximadamente 7,24 mil millones de parametros, afinado sobre una base de 7B (la model card no especifica cual). El ajuste fino utilizo dos datasets: Locutusque/hercules-v2.0, un conjunto de datos conversacionales de alta calidad orientado a instrucciones, y CollectiveCognition/chats-data-2023-09-22, un dataset de conversaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card del repositorio GGUF es una plantilla estandar de mradermacher y no aporta detalles adicionales sobre la arquitectura interna, la atencion (si es estandar o con variantes como GQA) ni innovaciones tecnicas. La cuantizacion se ha realizado con el formato GGUF version 2 (quantize_version: 2) y los tensores de salida estan cuantizados (output_tensor_quantised: 1). No se han publicado cuantizaciones ponderadas ni con imatrix para este modelo en el momento de la consulta.

## Capacidades

- Generacion de texto conversacional en ingles: el modelo esta afinado para mantener dialogos multi-turno, segun los datasets de ajuste.
- Respuesta a instrucciones: el uso de hercules-v2.0 sugiere capacidad para seguir instrucciones y responder a prompts de tipo asistente.
- Razonamiento basico y respuesta a preguntas: capacidades propias de un modelo de 7B afinado, sin datos especificos publicados.
- Soporte de tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: limitadas al ingles; el modelo declara unicamente el idioma en.
- Capacidades especiales (vision, audio, modo thinking): no disponible; no se documentan.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en ingles con un coste de inferencia bajo gracias a sus cuantizaciones de 4-5 GB, adecuado para validar ideas antes de pasar a modelos mayores.
- Despliegue en hardware de consumo: con la cuantizacion Q4_K_M (4,5 GB) cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un chatbot local en un portatil o en una estacion de trabajo sin GPU dedicada de gama alta.
- Generacion de texto en pipelines por lotes: al ser un modelo pequeno y con licencia Apache 2.0, puede integrarse en procesos de generacion de descripciones, resumenes o respuestas automatizadas en ingles sin coste de licencia.
- Experimentacion academica: util como linea base en estudios de ajuste fino, cuantizacion o evaluacion de modelos conversacionales de 7B, dado su origen experimental y su licencia permisiva.
- Educacion y demos: permite montar demostraciones de inferencia local con llama.cpp u Ollama en entornos docentes con recursos limitados.
- Filtrado y clasificacion de texto en ingles: puede emplearse para tareas de etiquetado o generacion de respuestas cortas en ingles dentro de flujos automatizados, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 2,8 GB
  - Q3_K_M: 3,6 GB
  - Q4_K_M: 4,5 GB
  - Q5_K_M: 5,2 GB
  - Q6_K: 6,0 GB
  - Q8_0: 7,8 GB
  - f16: 14,6 GB
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 se recomienda una RTX 4070 Ti o superior; para f16, una RTX 4090 (24 GB) o GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q6_K caben en GPUs de 8-12 GB; Q8_0 requiere 12 GB o mas; f16 requiere 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida. La model card califica Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lr-experiment1-7B-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF en HF | Modelo experimental, solo ingles |
| Mistral-7B-Instruct (GGUF) | 7,24B | 32k (v0.2) | Apache 2.0 | GGUF en HF | Referencia consolidada de 7B, multilingue |
| Llama-3.1-8B-Instruct (GGUF) | 8,03B | 128k | Llama 3.1 Community | GGUF en HF | Mayor contexto y rendimiento, licencia restrictiva |
| Qwen2.5-7B-Instruct (GGUF) | 7,62B | 32k | Apache 2.0 | GGUF en HF | Multilingue, buen rendimiento en codigo y matematicas |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo experimental: el nombre "lr-experiment1" indica que es un experimento de ajuste fino; no hay garantias de calidad ni benchmarks publicados.
- Solo ingles: no soporta otros idiomas de forma declarada, por lo que su uso en castellano producira resultados deficientes.
- Riesgo de alucinacion: como todo modelo generativo de 7B sin evaluacion publicada, puede inventar datos con facilidad; requiere validacion en produccion.
- Sesgos conocidos: no documentados; los datasets de conversacion pueden introducir sesgos no evaluados.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener sus propias condiciones; conviene revisar las licencias de hercules-v2.0 y chats-data-2023-09-22 antes de un despliegue comercial.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M degradan notablemente la calidad segun la propia model card (Q3_K_M marcada como "lower quality").
- Sin cuantizaciones imatrix: no hay versiones ponderadas disponibles, lo que limita la calidad en tamanos pequenos frente a otros modelos.
- Fecha de actualizacion futura: el repositorio muestra una fecha de actualizacion de 2026-12-08, lo que puede indicar cambios no reflejados en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lr-experiment1-7B-GGUF
- Modelo base: https://huggingface.co/Locutusque/lr-experiment1-7B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#lr-experiment1-7B-GGUF
- Dataset hercules-v2.0: https://huggingface.co/datasets/Locutusque/hercules-v2.0
- Dataset chats-data-2023-09-22: https://huggingface.co/datasets/CollectiveCognition/chats-data-2023-09-22
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos a mradermacher: https://huggingface.co/mradermacher/model_requests

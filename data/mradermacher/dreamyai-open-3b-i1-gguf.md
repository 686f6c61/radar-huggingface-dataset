# mradermacher/DreamyAI-Open-3B-i1-GGUF

## Resumen

DreamyAI-Open-3B-i1-GGUF es la distribucion en formato GGUF del modelo DreamyAI-Open-3B, un modelo de lenguaje de 3.212.749.888 parametros (aproximadamente 3,2 mil millones) desarrollado originalmente por el usuario Sepeix y cuantizado por mradermacher. Esta version esta pensada para su uso con llama.cpp y herramientas compatibles, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de gama alta. El modelo se presenta con capacidades declaradas de conversacion, razonamiento, tool calling y generacion de codigo.

La relevancia de esta ficha radica en que se trata de una cuantizacion con imatrix (importance matrix) que ofrece un amplio abanico de niveles de compresion, desde IQ1_S (~1 GB) hasta Q6_K (~2,7 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. El modelo base esta etiquetado con licencia cc-by-sa-4.0 y solo soporta ingles segun la model card.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados en el modelo original; la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y los ficheros disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como llama en los tags) |
| Parametros totales | 3.212.749.888 (~3,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DreamyAI-Open-3B en la documentacion proporcionada. Los tags del repositorio incluyen "llama", lo que sugiere una arquitectura de tipo transformer basada en la familia Llama, pero no se confirma explicitamente ni se detallan capas, dimensiones ocultas, mecanismos de atencion ni tipo de activacion. Tampoco se especifica si emplea atencion completa o variantes como GQA.

Respecto al entrenamiento, no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La unica informacion tecnica relevante es el proceso de cuantizacion: mradermacher ha generado cuantizaciones i1 (con importance matrix) a partir del modelo original, usando un fichero imatrix de 0,1 GB. Se ofrece tambien un conjunto de cuantizaciones estaticas en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento (etiquetado como "reasoning" en los tags del repositorio).
- Tool calling / function calling (segun los tags).
- Generacion de codigo (segun los tags).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa gracias a sus cuantizaciones de 2 GB o menos, adecuadas para ejecucion en CPU o GPU de gama media.
- Prototipado de agentes con tool calling: al declarar soporte de function calling, puede integrarse en flujos donde el modelo decida que herramienta invocar, aunque la falta de documentacion sobre el formato exacto requiere validacion previa.
- Generacion de codigo en entornos con recursos limitados: util para autocompletar o sugerir fragmentos en editores locales sin conexion, ejecutando la cuantizacion Q4_K_M (~2,1 GB).
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto de distintas cuantizaciones (IQ1 a Q6_K) sobre la calidad de salida en tareas de razonamiento.
- Despliegue en dispositivos edge: las cuantizaciones IQ2 e IQ3 (~1,1-1,7 GB) permiten ejecutar el modelo en Raspberry Pi o mini-PC con poca RAM, para tareas de clasificacion o generacion breve.
- Filtrado y resumen de texto en ingles: puede emplearse en pipelines de preprocesamiento donde se requiera un modelo pequeno que quepa en memoria junto con otras herramientas.
- Chatbot de soporte basico en ingles: con la cuantizacion Q5_K_M (~2,4 GB) se obtiene un equilibrio razonable entre calidad y velocidad para respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,0 GB (IQ1_S) y ~2,7 GB (Q6_K) solo para los pesos; anadir overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o superiores (GTX 1650, RTX 3050, RTX 4060). Para IQ1/IQ2 puede bastar con 2 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio incluye el tag "endpoints_compatible".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DreamyAI-Open-3B-i1-GGUF | ~3,2 B | no disponible | cc-by-sa-4.0 | GGUF | Hugging Face |
| Alternativas de ~3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. Se recomienda consultar las fichas de modelos como Llama 3.2 3B, Qwen2.5 3B o Phi-3-mini para contrastar, aunque sus datos no se incluyen aqui por no formar parte de la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- No se documentan sesgos conocidos, pero al ser un modelo de 3 B entrenado sin informacion publica sobre el dataset, existe riesgo de sesgos no identificados.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de razonamiento complejo o datos factuales.
- La licencia cc-by-sa-4.0 exige compartir bajo la misma licencia las obras derivadas y permite uso comercial con atribucion; es necesario revisar las condiciones exactas antes de produccion.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (30 de noviembre de 2026), lo que sugiere poca validacion por parte de la comunidad.
- El tamano del repo (38,9 GB) incluye todas las cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DreamyAI-Open-3B-i1-GGUF
- Modelo base: https://huggingface.co/Sepeix/DreamyAI-Open-3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DreamyAI-Open-3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#DreamyAI-Open-3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

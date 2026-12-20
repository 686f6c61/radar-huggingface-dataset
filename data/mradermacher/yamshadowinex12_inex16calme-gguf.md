# mradermacher/YamshadowInex12_Inex16Calme-GGUF

## Resumen

YamshadowInex12_Inex16Calme-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base MaziyarPanahi/YamshadowInex12_Inex16Calme, un modelo de lenguaje de tipo merge (fusion de pesos) de aproximadamente 7.241 millones de parametros, publicado por el usuario mradermacher el 4 de enero de 2025. El modelo base fue creado por MaziyarPanahi mediante tecnicas de model merging, una practica habitual en la comunidad open source para combinar las capacidades de varios modelos fine-tuned sin necesidad de un nuevo entrenamiento completo.

El repositorio ofrece 12 variantes cuantizadas que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite desplegar el modelo en un rango amplio de hardware, desde GPUs de consumo con 4-6 GB de VRAM hasta estaciones de trabajo con GPUs profesionales. El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

Su relevancia actual radica en que proporciona una via sencilla para ejecutar un modelo de 7B en hardware modesto mediante llama.cpp, Ollama o motores compatibles con GGUF, con la flexibilidad de elegir el nivel de cuantizacion segun las restricciones de memoria y calidad del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de tipo merge; detalles de arquitectura interna no disponibles) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base YamshadowInex12_Inex16Calme es el resultado de un proceso de merge de modelos, segun indican las etiquetas del repositorio (`merge`, `base_model:MaziyarPanahi/YamshadowInex12_Inex16Calme`). No se dispone de informacion detallada sobre la arquitectura interna concreta (numero de capas, dimensiones de atencion, tipo de atencion, etc.) ni sobre el proceso de entrenamiento original: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

La contribucion de mradermacher consiste exclusivamente en la cuantizacion del modelo base a formato GGUF mediante herramientas de la familia llama.cpp. La model card indica que las cuantizaciones son estaticas ("static quants") y que las variantes ponderadas o con imatrix no estaban disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente con el idioma `en`, por lo que su uso principal es la generacion de texto en ese idioma.
- Razonamiento y conversacion: al ser un modelo de 7B de tipo merge, se espera que soporte tareas de generacion de texto general y conversacion, aunque no se documentan capacidades especificas.
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de texto en ingles en local: el modelo puede ejecutarse en un portatil o estacion de trabajo con una GPU de consumo usando la cuantizacion Q4_K_M (4,5 GB), lo que permite generar texto sin depender de APIs externas ni de conexion a internet.
- Prototipado rapido de aplicaciones de chat: gracias a su tamano manejable y a la disponibilidad de cuantizaciones ligeras (Q2_K de 2,8 GB), es adecuado para probar ideas de asistentes conversacionales en entornos de desarrollo con recursos limitados.
- Integracion en pipelines de inferencia con llama.cpp: el formato GGUF permite cargar el modelo directamente en llama.cpp, Ollama o servidores compatibles, facilitando su inclusion en flujos de procesamiento de texto por lotes.
- Despliegue en entornos con restricciones de memoria: la variedad de cuantizaciones permite ajustar el modelo a GPUs con 4 GB (Q3_K_S o Q4_K_S), 6 GB (Q5_K_M) u 8 GB (Q8_0), adaptandose a diferentes presupuestos de hardware.
- Experimentacion con tecnicas de merge de modelos: al ser un modelo de tipo merge, puede servir como punto de partida para investigaciones sobre el efecto de la fusion de pesos en el rendimiento de modelos de 7B.
- Uso como base para fine-tuning ligero: el modelo base en Safetensors (MaziyarPanahi/YamshadowInex12_Inex16Calme) puede emplearse como punto de partida para ajustes con LoRA o QLoRA en tareas especificas en ingles, aunque no se documenta su calidad para este fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,8 GB (Q2_K) y 14,6 GB (f16), segun la cuantizacion elegida. Para Q4_K_M, la opcion recomendada por el autor, se estiman unos 4,5 GB de VRAM mas el overhead de contexto.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con cualquier cuantizacion; en GPUs profesionales como A100 o H100 se puede ejecutar en f16 sin problemas.
- Cabe en consumer GPU: si, en GPUs con al menos 4 GB de VRAM usando cuantizaciones Q3 o Q4; con 8 GB se puede usar Q8_0 con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun los tags del repositorio), y cualquier motor compatible con GGUF. El modelo base en Safetensors puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_Inex16Calme-GGUF | 7,24B | No disponible | Apache 2.0 | GGUF, Safetensors | Merge cuantizado, solo ingles |
| Mistral-7B-Instruct (GGUF) | 7,24B | 32K (segun version) | Apache 2.0 | GGUF, Safetensors | Modelo de referencia de 7B, multilingue |
| Llama 3.1 8B (GGUF) | 8B | 128K | Llama 3.1 Community License | GGUF, Safetensors | Mayor contexto, licencia mas restrictiva |
| Qwen2.5 7B (GGUF) | 7,6B | 128K | Apache 2.0 | GGUF, Safetensors | Multilingue, contexto largo |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo de tipo merge sin informacion sobre su dataset de entrenamiento, no se puede garantizar la ausencia de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 7B, es probable que alucine en tareas que requieran conocimiento factual preciso.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles y no se especifica la longitud de contexto, lo que limita su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge cuyos componentes originales no se detallan, por lo que conviene verificar las licencias de los modelos fusionados antes de un uso comercial en produccion.
- Caveats para produccion: no hay benchmarks publicados, la model card no documenta el proceso de entrenamiento ni la calidad del modelo, y las cuantizaciones son estaticas (sin imatrix), lo que puede implicar una perdida de calidad mayor en cuantizaciones bajas (Q2_K, Q3_K_S) en comparacion con cuantizaciones ponderadas.
- El repositorio tiene 0 likes y 372 descargas, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/YamshadowInex12_Inex16Calme-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Inex16Calme
- Pagina de descargas del autor: https://hf.tst.eu/model#YamshadowInex12_Inex16Calme-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

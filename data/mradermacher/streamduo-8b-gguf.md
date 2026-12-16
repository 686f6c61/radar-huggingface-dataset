# mradermacher/StreamDuo-8B-GGUF

## Resumen

StreamDuo-8B-GGUF es la version cuantizada en formato GGUF de StreamDuo-8B, un modelo multimodal de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) orientado a comprension de video en streaming y respuesta a preguntas sobre video (video-question-answering). El modelo original, VCLab-PolyU/StreamDuo-8B, esta construido sobre la familia Qwen3-VL (segun las etiquetas qwen3-vl y qwen3_vl de la model card) y fue entrenado con el conjunto de datos VCLab-PolyU/StreamDuo-56K. La version GGUF ha sido generada por mradermacher, un cuantizador habitual del ecosistema Hugging Face.

La relevancia de esta ficha radica en que ofrece variantes GGUF listas para ejecucion local con llama.cpp y derivados, lo que permite desplegar un modelo de video-question-answering de 8B en hardware de consumo. La model card proporciona una tabla completa de cuantizaciones estaticas con tamanos desde 3,4 GB (Q2_K) hasta 16,5 GB (f16), ademas de dos ficheros mmproj (proyector multimodal) necesarios para el procesamiento de imagen y video.

No se dispone de informacion sobre la licencia, la longitud de contexto, los idiomas soportados mas alla del ingles ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas indican qwen3-vl / qwen3_vl, modelo multimodal de vision-lenguaje) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

StreamDuo-8B se presenta como un modelo multimodal de vision-lenguaje basado en Qwen3-VL, segun las etiquetas de la model card (qwen3-vl, qwen3_vl). Su proposito declarado es el procesamiento de video en streaming y la respuesta a preguntas sobre video (streaming-video, video-question-answering). Al tratarse de una cuantizacion GGUF, la arquitectura subyacente es la del modelo base VCLab-PolyU/StreamDuo-8B; la model card de esta version no detalla el tipo de transformer, el mecanismo de atencion ni innovaciones especificas.

El entrenamiento se asocia al conjunto de datos VCLab-PolyU/StreamDuo-56K, referenciado en los metadatos del modelo. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Comprension de video en streaming y respuesta a preguntas sobre video (video-question-answering), segun las etiquetas del modelo.
- Procesamiento multimodal de imagen y video mediante los ficheros mmproj incluidos (mmproj-Q8_0 y mmproj-f16).
- Generacion de texto conversacional (etiqueta conversational).
- Capacidad multilingue limitada al ingles segun el campo language.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Analisis de video en directo o grabaciones: el modelo puede recibir fotogramas de un flujo de video y responder preguntas sobre el contenido, aprovechando su naturaleza de streaming-video y video-question-answering.
- Moderacion de contenido audiovisual: integrado en un pipeline que extrae fotogramas periodicamente, el modelo puede describir y clasificar escenas para detectar contenido inapropiado.
- Indexacion y busqueda semantica de archivos de video: generar descripciones y respuestas sobre segmentos concretos para construir un indice consultable.
- Asistencia a personas con discapacidad visual: describir en tiempo real lo que ocurre en una camara o video, con la ventaja de ejecucion local en GGUF.
- Analisis de grabaciones de vigilancia o deportivas: responder preguntas sobre eventos concretos en secuencias de video sin enviar datos a la nube.
- Prototipado de asistentes conversacionales multimodales: el formato GGUF permite probar rapidamente el modelo en llama.cpp y derivados antes de pasar a un despliegue mayor.
- Investigacion academica en comprension de video: servir como linea base reproducible en entornos con GPU de consumo gracias a las cuantizaciones Q4_K_S y Q4_K_M de 4,9 y 5,1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB (Q4_K_S) o 5,1 GB (Q4_K_M) para los pesos, mas 0,9 GB (mmproj-Q8_0) o 1,3 GB (mmproj-f16) para el proyector multimodal, mas el espacio de contexto y activaciones.
- Cuantizaciones minimas: Q2_K (3,4 GB) y Q3_K_S (3,9 GB) para entornos muy limitados, con perdida de calidad.
- Cuantizaciones recomendadas por el autor: Q4_K_S y Q4_K_M ("fast, recommended"); Q6_K (6,8 GB) para "very good quality"; Q8_0 (8,8 GB) para "fast, best quality"; f16 (16,5 GB) calificada como "overkill".
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones Q4 caben en GPU de consumo con 8 GB o mas de VRAM; las Q8_0 y f16 requieren GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (la model card remite a las guias de TheBloke para el uso de ficheros GGUF, incluida la concatenacion de ficheros multiparte); el modelo base usa la libreria transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| StreamDuo-8B-GGUF | 8,2B | No disponible | No disponible | GGUF | Cuantizacion de VCLab-PolyU/StreamDuo-8B, video-question-answering |
| VCLab-PolyU/StreamDuo-8B | 8,2B | No disponible | No disponible | safetensors (transformers) | Modelo base sin cuantizar |
| Alternativas Qwen3-VL de ~8B | No disponible | No disponible | No disponible | No disponible | Mencionadas solo como etiqueta; sin datos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial sin consultar la model card del modelo base VCLab-PolyU/StreamDuo-8B.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide estimar cuantos fotogramas o segundos de video puede procesar en una sola pasada.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; el autor marca Q3_K_M como "lower quality".
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de vision-lenguaje de 8B, debe validarse en el dominio concreto antes de produccion.
- Los cuantizados ponderados/imatrix no estaban disponibles en el momento de la publicacion de la model card.
- El repositorio ocupa 75,3 GB en total por incluir todas las variantes; conviene descargar solo la cuantizacion y el mmproj necesarios.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamDuo-8B-GGUF
- Modelo base: https://huggingface.co/VCLab-PolyU/StreamDuo-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/VCLab-PolyU/StreamDuo-56K
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#StreamDuo-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

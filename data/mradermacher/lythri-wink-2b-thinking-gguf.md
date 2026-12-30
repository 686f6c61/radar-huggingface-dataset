# mradermacher/Lythri-Wink-2B-Thinking-GGUF

## Resumen

Lythri-Wink-2B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo Lythri/Lythri-Wink-2B-Thinking, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 2.500 millones de parametros, disenado por Lythri para tareas de apoyo emocional, compania conversacional, escritura creativa y procesamiento de emociones, con capacidad de razonamiento en modo "thinking" (etiquetas think). El modelo base esta etiquetado como compatible con la libreria transformers y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion reside en que mradermacher ofrece 12 variantes de cuantizacion estatica (desde Q2_K hasta f16) para ejecutar el modelo en hardware de consumo, algo clave para un caso de uso "on-device" como es un asistente emocional o de acompanamiento. El repositorio ocupa 32,6 GB en total, aunque cada cuantizacion individual pesa entre 2,4 y 5,2 GB. El modelo solo soporta ingles.

No se dispone de informacion sobre arquitectura detallada, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.522.816.415 (~2,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas), modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la informacion disponible. Los metadatos del Hub indican que el modelo base (Lythri/Lythri-Wink-2B-Thinking) usa la libreria transformers y tiene aproximadamente 2,5 mil millones de parametros de pesos completos. La etiqueta "thinking" y la capacidad de modo razonamiento sugieren un entrenamiento orientado a cadenas de pensamiento, pero no se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

En cuanto al proceso de cuantizacion, mradermacher indica que estas son cuantizaciones estaticas generadas con quantize_version 2 y output_tensor_quantised 1, convertidas desde formato Hugging Face. El autor senala que las cuantizaciones con imatrix (weighted) estan disponibles en un repositorio separado (Lythri-Wink-2B-Thinking-i1-GGUF) y que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento "thinking" mediante etiquetas think, segun las etiquetas y el nombre del modelo.
- Apoyo emocional y conversacion de acompanamiento (emotional-support, companion).
- Escritura creativa (creative-writing).
- Procesamiento y expresion de emociones (emotion).
- Ejecucion "on-device" gracias a las cuantizaciones GGUF de bajo peso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de apoyo emocional en local: el modelo puede mantener conversaciones multi-turno centradas en acompanamiento afectivo; su naturaleza "on-device" y sus cuantizaciones de 2,4-2,8 GB permiten ejecutarlo en portatiles sin enviar datos sensibles a la nube.
- Aplicaciones de bienestar en movil o escritorio: su tamano (~2,5B) y las versiones Q4_K_S/Q4_K_M (2,6 GB) permiten integraciones ligeras en apps de bienestar o diarios emocionales que procesan texto del usuario localmente.
- Generacion creativa asistida: el tag "creative-writing" lo hace adecuado para herramientas de escritura que generan borradores, ideas o continuaciones narrativas con tono empatico.
- Prototipado de chats de compania en investigacion: investigadores en interaccion humano-IA pueden desplegar el modelo con llama.cpp u Ollama para estudiar respuestas emocionales en entornos controlados y sin coste de API.
- Sistemas de primera linea en atencion al cliente con enfoque empatico: para entornos de bajo riesgo, el modelo puede redactar respuestas con tono comprensivo antes de derivar a un humano.
- Educacion y practica de habilidades socioemocionales: simulaciones de conversacion para entrenar comunicación empatica, ejecutadas en local por su ligereza.
- Purga y ahorro en despliegues aislados: al ser Apache 2.0 y GGUF, puede incrustarse en entornos sin conexion o air-gapped donde no se admite enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: desde ~2,4 GB (Q2_K) hasta ~5,2 GB (f16); las cuantizaciones recomendadas Q4_K_S y Q4_K_M ocupan 2,6 GB de archivo.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamano, el modelo cabe en GPUs de consumo como RTX 3060/4060 o superiores en las cuantizaciones Q4-Q6, y en GPUs de mayor capacidad (A100, H100) sin problema.
- Cabe en GPU de consumo: si, en GPUs con 4-8 GB de VRAM para cuantizaciones Q4-Q8; las variantes de 2,4-2,8 GB incluso pueden ejecutarse en CPU con llama.cpp en equipos con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; tambien es posible usar bindings compatibles con GGUF (por ejemplo, llama-cpp-python). El modelo base se puede cargar con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Lythri-Wink-2B-Thinking-GGUF | ~2,5B | no disponible | Apache 2.0 | Si (12 cuantizaciones) | Enfoque apoyo emocional y creatividad, solo ingles |
| Lythri-Wink-2B-Thinking (base) | ~2,5B | no disponible | Apache 2.0 | No | Modelo original en formato transformers |
| Alternativas de ~2-3B (no especificadas) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos publicados |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; un modelo entrenado en ingles para tematicas emocionales puede reflejar sesgos culturales del corpus.
- Riesgo de alucinacion: inherente a modelos de ~2,5B; en contextos de apoyo emocional y de salud mental conviene evitar respuestas presentadas como consejo clinico.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y los datos de entrenamiento no impongan restricciones adicionales no recogidas en los metadatos.
- Advertencias para produccion: el modelo no esta pensado como sustituto de profesionales de salud mental; las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notoriamente la salida; el repositorio ocupa 32,6 GB en total, por lo que conviene descargar solo la cuantizacion necesaria; no hay resultados de benchmarks que respalden su calidad frente a alternativas.
- Nota: el modelo se ha publicado en la fecha indicada por el Hub y tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria en el momento de redactar la ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lythri-Wink-2B-Thinking-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Lythri-Wink-2B-Thinking-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Lythri-Wink-2B-Thinking-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests

# mradermacher/Capt-Eris-Diogenes-v0.420-Dark-Science-12B-GGUF

## Resumen

Capt-Eris-Diogenes-v0.420-Dark-Science-12B es un modelo de lenguaje de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) publicado por el usuario ftamas y cuantizado a formato GGUF por mradermacher. Se trata de un merge de modelos generado con mergekit, segun las etiquetas de la model card, orientado a conversacion y con soporte declarado unicamente para ingles. El repositorio aqui descrito no contiene los pesos originales, sino las versiones cuantizadas estaticas en GGUF listas para su uso con llama.cpp y herramientas derivadas.

La relevancia practica del repositorio reside en que ofrece un abanico de cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), lo que permite ejecutar un modelo de 12B en GPUs de consumo con distintos compromisos de calidad y memoria. Existe ademas un repositorio hermano con cuantizaciones con imatrix (i1-GGUF), que el autor recomienda para obtener mejor calidad a igual tamano. No se dispone de informacion sobre la arquitectura interna, el contexto, los datos de entrenamiento ni la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer segun la libreria transformers; merge generado con mergekit) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1 con imatrix en repositorio separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |
| Modelo base | ftamas/Capt-Eris-Diogenes-v0.420-Dark-Science-12B |
| Tamano del repositorio | 84,7 GB (todas las cuantizaciones) |
| Etiquetas | transformers, gguf, mergekit, merge, en, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No se han publicado datos sobre la arquitectura interna del modelo base en la informacion disponible. Las etiquetas indican que se trata de un merge realizado con mergekit a partir de otros modelos, pero no se especifican los modelos de origen, la tecnica de fusion empleada (por ejemplo, SLERP, TIES o DARE) ni los hiperparametros del merge. Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de ajuste como RLHF, DPO o SFT.

El repositorio de mradermacher corresponde exclusivamente a la conversion y cuantizacion del modelo base a GGUF. Segun la model card, las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se ofrece un repositorio adicional con cuantizaciones ponderadas con imatrix (i1-GGUF), que el autor senala como preferibles frente a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" y el pipeline asociado.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere uso mediante APIs de inferencia tipo Hugging Face Endpoints o servidores compatibles.
- Ejecucion local mediante llama.cpp y derivados al distribuirse en formato GGUF.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: gracias a las cuantizaciones Q4_K_M (7,6 GB) o Q4_K_S (7,2 GB), el modelo puede ejecutarse en GPUs con 8-10 GB de VRAM mediante llama.cpp, Ollama o LM Studio, permitiendo experimentar con un modelo de 12B sin infraestructura de servidor.
- Prototipado de chatbots conversacionales en ingles: la etiqueta "conversational" y el formato GGUF facilitan montar un asistente de chat local para pruebas de concepto y evaluacion cualitativa antes de pasar a modelos mayores.
- Evaluacion de merges comunitarios: investigadores interesados en el ecosistema de mergekit pueden comparar el comportamiento de este merge frente a sus modelos de origen usando las distintas cuantizaciones como variable controlada de calidad.
- Despliegue en entornos con restricciones de memoria: la disponibilidad de cuantizaciones desde Q2_K (4,9 GB) permite ejecutar el modelo en portatiles o mini-PC con 8 GB de RAM, a costa de una perdida de calidad notable.
- Servidores de inferencia compatibles con OpenAI: al ser un GGUF, puede servirse con llama.cpp server o vLLM (con soporte GGUF) para exponer una API compatible con clientes existentes en flujos de prueba internos.
- Filtrado y generacion de texto en pipelines sin GPU dedicada: las variantes Q4 y Q5 pueden correr en CPU con throughput moderado, utiles para tareas por lotes de generacion de texto en ingles donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K unos 5-6 GB; Q3_K_M unos 6-7 GB; IQ4_XS unos 7-8 GB; Q4_K_M unos 8-9 GB; Q5_K_M unos 9-10 GB; Q6_K unos 11 GB; Q8_0 unos 14 GB (incluyendo overhead de contexto y KV cache, que depende de la longitud de contexto no disponible).
- GPU recomendadas: para Q8_0, GPUs con 16 GB o mas (RTX 4080, RTX 4090, A10, L4); para Q4_K_M, GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); para cuantizaciones Q2/Q3, GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas desde 6-8 GB con cuantizaciones bajas y en 12-16 GB con cuantizaciones de mayor calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; tambien transformers cargando el modelo base en formato HF.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. Como referencia estructural, el modelo comparte categoria (12B, GGUF, ingles) con otros modelos de ~12B cuantizados por el mismo autor, pero no hay informacion en la fuente que permita comparar rendimiento, licencia ni contexto.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Capt-Eris-Diogenes-v0.420-Dark-Science-12B-GGUF | 12,2B | no disponible | no disponible | GGUF | no disponible |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar el repositorio del modelo base (ftamas/Capt-Eris-Diogenes-v0.420-Dark-Science-12B) antes de cualquier despliegue en produccion.
- Modelo unicamente en ingles: no hay soporte declarado para castellano ni otros idiomas.
- Procedencia de merge comunitario: al ser un merge con mergekit sin documentacion de los modelos de origen ni del proceso, el comportamiento puede ser irregular y los sesgos heredados son dificiles de auditar.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual del modelo.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Cuantizaciones bajas (Q2_K, Q3_K_S): el propio autor advierte de menor calidad en algunas variantes; para uso serio se recomienda Q4_K_M o superior, o las variantes i1 con imatrix.
- Repositorio de 84,7 GB: descargar el repositorio completo es costoso; conviene descargar solo el archivo GGUF de la cuantizacion deseada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos de referencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Capt-Eris-Diogenes-v0.420-Dark-Science-12B-GGUF
- Modelo base: https://huggingface.co/ftamas/Capt-Eris-Diogenes-v0.420-Dark-Science-12B
- Cuantizaciones con imatrix (i1-GGUF): https://huggingface.co/mradermacher/Capt-Eris-Diogenes-v0.420-Dark-Science-12B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Capt-Eris-Diogenes-v0.420-Dark-Science-12B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

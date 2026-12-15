# mradermacher/New-Order-24B-GGUF

## Resumen

New-Order-24B-GGUF es la version cuantizada en formato GGUF del modelo New-Order-24B, un modelo de lenguaje de aproximadamente 23.570 millones de parametros publicado por el usuario Sorihon y cuantizado por mradermacher. Segun las etiquetas de la model card, el modelo original se ha generado mediante mergekit, es decir, es el resultado de la fusion de otros modelos, y esta orientado a conversacion en ingles.

El repositorio proporciona cuantizaciones estaticas en diversos niveles de precision (desde Q2_K hasta Q8_0, ademas de variantes IQ disponibles en un repositorio hermano), lo que facilita la ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles. La informacion publicada es escasa: no se detallan la arquitectura interna, la longitud de contexto, la licencia ni datos de entrenamiento o benchmarks.

Su relevancia es limitada pero practica: permite a desarrolladores e investigadores probar un modelo de ~24B en equipos locales con cuantizaciones de entre 9 y 25 GB, aunque la ausencia de documentacion tecnica y de licencia explicita exige precaucion antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer segun la libreria transformers; fusion via mergekit) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes IQ (imatrix) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Las etiquetas del repositorio indican que el modelo base (Sorihon/New-Order-24B) fue creado con mergekit, una herramienta de fusion de modelos, y que se distribuye mediante la libreria transformers. No se especifica si la arquitectura es un transformer denso estandar u otra variante, ni el numero de capas, dimensiones o cabezas de atencion.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion disponible sobre el proceso de cuantizacion es que mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) a partir del modelo base, con una version adicional de cuantizaciones ponderadas/imatrix en el repositorio New-Order-24B-i1-GGUF.

## Capacidades

- Generacion de texto y conversacion en ingles (etiqueta "conversational").
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documentan capacidades especificas de razonamiento, codigo, matematicas o vision.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Experimentacion local con modelos de ~24B: gracias a las cuantizaciones Q4_K_M (14,4 GB) y Q5_K_M (16,9 GB), el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM o en configuraciones con offload a CPU, lo que permite evaluar su calidad sin infraestructura de datacenter.
- Prototipado de chatbots conversacionales en ingles: la etiqueta "conversational" sugiere un ajuste orientado a dialogo, adecuado para pruebas de concepto de asistentes antes de invertir en modelos con documentacion completa.
- Evaluacion comparativa de modelos fusionados: al ser un merge via mergekit, puede usarse en estudios sobre el efecto de la fusion de modelos en la calidad de la generacion, comparando sus respuestas con las de los modelos originales.
- Inferencia en entornos con memoria limitada: la cuantizacion Q2_K (9,0 GB) permite ejecutar el modelo en GPUs de 12 GB o incluso en CPU con suficiente RAM, util para pruebas de viabilidad en portatiles o estaciones de trabajo modestas.
- Servidores de inferencia ligeros: al ser compatible con llama.cpp y formatos GGUF, puede desplegarse en servicios internos de bajo trafico donde no se requiere maxima calidad sino disponibilidad y coste reducido.
- Generacion de texto en pipelines de investigacion: util como modelo de referencia en experimentos de prompting o evaluacion de tecnicas de decodificacion, siempre que se asuma la falta de documentacion sobre su entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de archivo indicados en la model card):
  - Q2_K: 9,0 GB
  - Q3_K_S: 10,5 GB
  - Q3_K_M: 11,6 GB
  - Q3_K_L: 12,5 GB
  - Q4_K_S: 13,6 GB
  - Q4_K_M: 14,4 GB
  - Q5_K_S: 16,4 GB
  - Q5_K_M: 16,9 GB
  - Q6_K: 19,4 GB
  - Q8_0: 25,2 GB
- GPU recomendadas: no disponibles de forma especifica; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090, A5000), mientras que Q8_0 requiere ~25,2 GB y puede necesitar offload parcial o GPUs de 32 GB o superiores (A100 40GB, H100).
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 12 GB con Q2_K o Q3_K_S, posiblemente con offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp); el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se compara con modelos de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| New-Order-24B-GGUF | ~23,6B | no disponible | no disponible | GGUF (varias cuantizaciones) |
| Modelos de ~24B comparables | no disponible | no disponible | no disponible | no disponible |

No hay informacion suficiente para comparar rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo fusionado sin model card detallada, no hay analisis de sesgos disponible.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion de entrenamiento, el riesgo es desconocido.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles; la longitud de contexto no esta especificada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe contactarse con el autor del modelo base antes de cualquier despliegue en produccion.
- Caveats para produccion: la ausencia de documentacion sobre arquitectura, entrenamiento y evaluacion, junto con el origen via mergekit, hace recomendable tratar el modelo como experimental y validar su comportamiento en el caso de uso concreto antes de integrarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/New-Order-24B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Order-24B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/New-Order-24B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#New-Order-24B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

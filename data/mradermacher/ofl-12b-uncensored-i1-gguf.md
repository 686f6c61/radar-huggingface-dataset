# mradermacher/OFL-12B-Uncensored-i1-GGUF

## Resumen

OFL-12B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo OpenferenceLabs/OFL-12B-Uncensored, realizada por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parametros, derivado de la familia Gemma 4 segun las etiquetas del autor, y sometido a un proceso de "abliteration" o eliminacion de rechazos (refusal-removed) que busca reducir las negativas del modelo ante peticiones que un modelo alineado convencional rechazaria.

El modelo base lo desarrolla Openference Labs y se distribuye bajo licencia Apache 2.0. Esta version concreta no es un modelo nuevo, sino un conjunto de cuantizaciones con imatrix (importancia matricial) que permiten ejecutar el modelo en hardware de consumo, desde ficheros de 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K). El repositorio ocupa 140,4 GB en total por acumular todas las variantes.

Es relevante para desarrolladores que necesitan desplegar un modelo de 12B en local con llama.cpp u Ollama, manteniendo el comportamiento sin censura del modelo original, y que quieren elegir el equilibrio tamano/calidad segun su VRAM disponible. La model card menciona que se trata de un modelo con capacidad de vision, aunque los ficheros mmproj residen en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, segun etiquetas del autor); detalles no disponibles |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo base en safetensors |
| Tamano del repositorio | 140,4 GB (todas las variantes) |
| Cuantizacion mas pequena | 3,1 GB (i1-IQ1_S) |
| Cuantizacion mas grande | 9,9 GB (i1-Q6_K) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base OpenferenceLabs/OFL-12B-Uncensored mas alla de las etiquetas que lo vinculan a la familia Gemma 4 y a tecnicas de abliteration ("uncensored", "refusal-removed", "abliterated"). No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Tampoco se documentan procesos de RLHF o DPO en la informacion proporcionada.

Lo que si esta documentado es el proceso de cuantizacion: mradermacher genera cuantizaciones i1 (version 2 del formato de cuantizacion) con ficheros imatrix, que calibran la perdida de precision por capa usando datos de importancia. El autor indica que las cuantizaciones IQ suelen ser preferibles a las K de tamano similar, y que Q4_K_S ofrece el equilibrio optimo entre tamano, velocidad y calidad, mientras que Q4_K_M se marca como "rapida, recomendada". Se incluye tambien un fichero imatrix.gguf de 0,1 GB para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Comportamiento sin censura: el modelo ha sido sometido a abliteration para eliminar rechazos ante peticiones que un modelo alineado rechazaria.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico hermano (no incluidos en este repositorio i1).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones de 7,1-7,5 GB (Q4_K_S, Q4_K_M), el modelo cabe en GPUs con 8-12 GB de VRAM y se ejecuta con llama.cpp u Ollama, permitiendo prototipado sin coste de API.
- Generacion creativa sin restricciones tematicas: el proceso de abliteration elimina los rechazos, lo que resulta util en escritura de ficcion, guiones o narrativa que abordan temas sensibles y que modelos alineados bloquearian.
- Investigacion sobre alineacion y seguridad: comparar las respuestas de este modelo con las de su contrapartida alineada permite estudiar el efecto de la abliteration en la calidad y el comportamiento del modelo.
- Procesamiento de imagenes en local (si se descargan los mmproj del repositorio estatico): tareas de descripcion de imagenes o VQA en entornos sin conectividad, aprovechando la capacidad de vision indicada por el autor.
- Fine-tuning posterior sobre las cuantizaciones de mayor precision: la variante Q6_K (9,9 GB) o el modelo base en safetensors sirven como punto de partida para ajuste con LoRA en dominios especializados en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir empiricamente la degradacion de perplejidad y calidad entre IQ1_S y Q6_K en un mismo hardware.
- Chatbot de asistencia en ingles para entornos controlados: con Q4_K_M y una ventana de contexto (no documentada) se puede montar un servicio conversacional interno sin dependencia de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni metricas de perplejidad para las distintas cuantizaciones; solo se referencia un grafico externo comparativo de tipos de cuantizacion de baja calidad (ikawrakow) sin valores numericos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto y cache KV. Orientativamente: 4-5 GB para IQ2, 6-7 GB para IQ3, 7-8 GB para Q4, 9-10 GB para Q5, 10-11 GB para Q6_K.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para las variantes Q4-Q6; A100 o H100 no son necesarias para un modelo de 12B y solo aportarian throughput adicional en serving concurrente.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3 hasta 12 GB para Q6_K. Las variantes IQ1 (3,1-3,3 GB) permiten incluso GPUs de 4 GB, con degradacion de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para serving de alto throughput, llama.cpp con servidor integrado; vLLM y TGI no consumen GGUF directamente de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-12B-Uncensored-i1-GGUF (este) | 11,9B | no disponible | Apache 2.0 | GGUF (24 cuantizaciones) | Sin censura, vision, solo ingles |
| OpenferenceLabs/OFL-12B-Uncensored (base) | 11,9B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/OFL-12B-Uncensored-GGUF | 11,9B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas y mmproj de vision |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria (por ejemplo, otras variantes abliterated de 12B); la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede degradar la coherencia, aumentar la probabilidad de contenido danino y reducir la calidad en tareas que requieren matices de seguridad. No se han publicado evaluaciones de seguridad.
- Riesgo de alucinacion: como cualquier LLM de 12B, puede generar afirmaciones falsas con seguridad; no se documentan tasas de alucinacion.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto no documentado: se desconoce la longitud de ventana del modelo base, lo que impide planificar aplicaciones con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado por un modelo sin censura; conviene revisar las obligaciones de atribucion.
- Cuantizaciones de baja calidad: las variantes IQ1_S, IQ1_M y Q2_K_S se marcan en la propia model card como "for the desperate", "mostly desperate" o "very low quality"; no deben usarse en produccion.
- Vision no incluida en este repositorio: los ficheros mmproj estan en el repositorio estatico, por lo que la capacidad multimodal requiere una descarga adicional.
- Fecha de creacion futura (2026-12-01): dato del repositorio que conviene verificar antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OFL-12B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-12B-Uncensored
- Cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/OFL-12B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#OFL-12B-Uncensored-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/

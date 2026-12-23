# mradermacher/Amuse-Glummer-30B-v1-i1-GGUF

## Resumen

Amuse-Glummer-30B-v1-i1-GGUF es una version cuantizada en formato GGUF del modelo TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario mradermacher. Se trata de una conversion con cuantizacion basada en imatrix (quants ponderados con matriz de importancia) pensada para ejecutar el modelo original en entornos con llama.cpp y derivados, reduciendo el consumo de memoria frente a los pesos completos en safetensors.

El modelo base es un modelo de 30B de parametros orientado a tareas de vision y lenguaje (la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, se alojan en el repositorio estatico). El repositorio i1-GGUF incluye unicamente el fichero imatrix de 0,1 GB para generar cuantizaciones propias; los quants listos para usar estan en el repositorio estatico del mismo autor.

La relevancia practica de esta publicacion es limitada por ahora: el repositorio no contiene pesos descargables (tamano 0,0 GB), no declara licencia y no incluye resultados de evaluacion. Su interes es como punto de partida para generar quants personalizados a partir del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun nombre del modelo); metadatos del Hub: 6.661.408 parametros de pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (fichero de matriz de importancia); el autor lista tipos disponibles en el repo estatico: Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (este repo: imatrix; quants estaticos en repositorio aparte) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base TheDrummer/Amuse-Glummer-30B-v1 en la documentacion proporcionada. La model card de esta publicacion no describe el tipo de transformer, si emplea mezcla de expertos, ni detalles de atencion o decodificacion. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: mradermacher ha generado un fichero imatrix (matriz de importancia) de 0,1 GB a partir del modelo base, destinado a producir cuantizaciones ponderadas de mayor calidad que las cuantizaciones estaticas. La model card menciona que el modelo es de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico (Amuse-Glummer-30B-v1-GGUF).

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en los metadatos).
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: usar los quants GGUF del repositorio estatico con llama.cpp u Ollama para ejecutar un modelo de 30B en GPU consumer con cuantizacion Q4_K_M o inferior, reduciendo el requisito de VRAM frente a los pesos completos.
- Creacion de cuantizaciones personalizadas: el fichero imatrix incluido en este repositorio permite generar quants propios con llama.cpp (herramienta de cuantizacion con imatrix) ajustados a un presupuesto de memoria concreto.
- Prototipado de aplicaciones de vision y lenguaje: si se dispone del mmproj del repositorio estatico, el modelo puede emplearse para tareas de descripcion de imagenes y preguntas visuales en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: el imatrix permite reproducir el proceso de cuantizacion y medir la degradacion de perplejidad entre tipos de quant (Q2_K frente a Q4_K_M, por ejemplo).
- Integracion en pipelines de inferencia con endpoints compatibles: los metadatos indican endpoints_compatible, por lo que los quants pueden servirse a traves de servidores compatibles con la API de OpenAI.
- Investigacion sobre modelos de 30B en ingles: util como base para experimentos de ajuste fino o evaluacion en tareas de lenguaje y vision, siempre que se resuelva la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia general para un modelo de 30B en GGUF, los quants Q4_K_M suelen requerir del orden de 18-20 GB de VRAM, y los Q2_K alrededor de 10-12 GB; estos valores son estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, un modelo de 30B cuantizado a 4 bits encaja en GPU de 24 GB (RTX 3090/4090) y en GPUs de datacenter como A100 40/80 GB o H100.
- GPU consumer: no confirmado; previsiblemente cabe en RTX 3090/4090 con quants de 4 bits o inferiores, y en GPUs de 16 GB solo con quants de 2-3 bits.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (los metadatos marcan endpoints_compatible). vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos descargables: solo incluye el fichero imatrix de 0,1 GB. Los quants utilizables estan en el repositorio estatico Amuse-Glummer-30B-v1-GGUF.
- Licencia no declarada: no se puede confirmar el uso comercial del modelo base ni de las cuantizaciones. Es imprescindible consultar la licencia de TheDrummer/Amuse-Glummer-30B-v1 antes de usarlo en produccion.
- Idioma limitado al ingles; no hay soporte multilingue declarado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad de las respuestas.
- Los metadatos del Hub indican 6.661.408 parametros de pesos completos, cifra incompatible con el nombre "30B"; conviene verificar el modelo base antes de asumir el tamano real.
- Las cuantizaciones de baja precision (Q2, IQ1, IQ2) degradan la calidad; la model card recomienda preferir quants IQ de tamano similar.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se ha publicado informacion sobre contexto maximo, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-i1-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Repositorio de quants estaticos: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Amuse-Glummer-30B-v1-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/

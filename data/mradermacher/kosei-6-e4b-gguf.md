# mradermacher/Kosei-6-E4B-GGUF

## Resumen

Kosei-6-E4B-GGUF es la version cuantizada en formato GGUF del modelo Kosei-6-E4B, publicado por el usuario mradermacher a partir del modelo base K-Ai-Official/Kosei-6-E4B. Se trata de un modelo conversacional multimodal de la familia Kosei, etiquetado con la arquitectura gemma4 y afinado mediante QLoRA sobre el dataset Kosei-6-SFT. Su proposito principal es ofrecer inferencia local eficiente en equipos de consumo mediante cuantizacion de precision reducida, manteniendo capacidades multilingues (indonesio, ingles y japones) y de uso de herramientas (tool-use).

La relevancia de esta publicacion radica en que facilita el despliegue del modelo base en entornos sin GPUs de datacenter: los ficheros GGUF varian desde 4,5 GB (Q2_K) hasta 15,1 GB (f16), permitiendo ejecutar el modelo en GPUs de consumo y en CPU con llama.cpp u Ollama. El repositorio incluye tambien ficheros mmproj (proyeccion multimodal) en Q8_0 y f16, lo que confirma que el modelo base conserva capacidades de vision.

El modelo esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y el repositorio acumula 2114 descargas desde su creacion el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia: gemma4), multimodal |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el sufijo E4B sugiere una configuracion tipo Mixture of Experts con 4B activos, pero no se confirma en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); modelo base en formato Hugging Face transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. La model card etiqueta el modelo como perteneciente a la familia gemma4, conversacional y multimodal (los ficheros mmproj indican soporte de entrada de imagenes). El sufijo E4B y la presencia de ficheros mmproj sugieren una arquitectura de tipo Mixture of Experts con proyeccion multimodal, coherente con el linaje Gemma 4, aunque estos extremos no estan confirmados de forma explicita en los datos disponibles.

El afinamiento se realizo mediante QLoRA (cuantizacion de bajo rango) sobre el dataset K-Ai-Official/Kosei-6-SFT, segun las etiquetas de la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Esta publicacion concreta es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) del modelo base K-Ai-Official/Kosei-6-E4B, generada por mradermacher con las herramientas estandar de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Soporte de tool calling y function calling (etiqueta tool-use).
- Capacidades multilingues en indonesio, ingles y japones.
- Procesamiento multimodal de imagenes mediante los ficheros mmproj incluidos.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se dispone de informacion sobre modo de razonamiento explicito, agentes multi-paso, matematicas avanzadas ni generacion de codigo especializada en la informacion disponible.

## Casos de uso

- Asistente conversacional en indonesio y japones: el modelo esta entrenado especificamente para estos idiomas, lo que lo hace adecuado para atencion al cliente regional en Indonesia y Japon sin necesidad de traduccion intermedia.
- Chatbot con soporte de herramientas en produccion: la etiqueta tool-use indica que puede invocar funciones externas, por lo que encaja en pipelines de automatizacion con APIs (consultas a bases de datos, reservas, busquedas).
- Analisis de imagenes en local: los ficheros mmproj permiten el uso del modelo como asistente visual de bajo coste, por ejemplo para clasificar o describir imagenes en aplicaciones de escritorio sin conexion a la nube.
- Despliegue en equipos sin GPU dedicada: las cuantizaciones Q4_K_S (5,3 GB) y Q3_K_M (5,0 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, util para pruebas de concepto y prototipado.
- Educacion e investigacion en idiomas del sudeste asiatico: el modelo puede servir como base para experimentos de NLP en indonesio, un idioma con pocos modelos de codigo abierto de calidad.
- Aplicaciones de escritorio embebidas: el formato GGUF y la licencia Apache 2.0 facilitan la integracion en aplicaciones locales distribuidas comercialmente, con inferencia offline y privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, con overhead de contexto variable): aproximadamente 5-6 GB para Q4_K_S/Q4_K_M, 6-7 GB para Q5/Q6, 8-9 GB para Q8_0 y 15-16 GB para f16.
- Para el modo multimodal, sumar aproximadamente 0,7-1,1 GB correspondientes a los ficheros mmproj segun la cuantizacion elegida.
- GPU recomendadas: RTX 3060 12 GB o superiores para cuantizaciones Q4-Q8; RTX 4090, A100 o H100 para f16 y mayor concurrencia.
- Cabe en GPUs de consumo: si, desde cuantizaciones Q2_K/Q3_K en GPUs de 6-8 GB hasta Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base admite el ecosistema transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni modelos comparables verificables.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo; dado el limitado conjunto de idiomas (indonesio, ingles, japones), el rendimiento fuera de esos idiomas sera previsiblemente degradado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen en la informacion disponible.
- Los sufijos del repositorio y el nombre del modelo sugieren una arquitectura MoE, pero el recuento de parametros no esta verificado; no utilizar el tamano del repo (76,7 GB) para inferir requisitos de VRAM, ya que incluye todas las cuantizaciones.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_S, Q4_K_M u Q8_0 segun tolerancia a perdida de calidad.
- Licencia Apache 2.0 sin restricciones comerciales significativas, pero las condiciones de uso del modelo base deben verificarse en el repositorio de K-Ai-Official/Kosei-6-E4B.
- La model card no detalla el contexto maximo; esto puede limitar casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kosei-6-E4B-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-6-E4B
- Dataset de SFT: https://huggingface.co/datasets/K-Ai-Official/Kosei-6-SFT
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kosei-6-E4B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Kosei-6-E4B-GGUF
- Grafica de perplexidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

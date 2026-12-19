# mradermacher/Sage-Decision-1.5-27B-GGUF

## Resumen

Sage-Decision-1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-27B, un modelo de 26.895.998.464 parametros (aproximadamente 26,9 mil millones) orientado a toma de decisiones, prediccion estructurada y tareas multimodales, desarrollado por InternLM y cuantizado por mradermacher. La ficha corresponde al repositorio de cuantizaciones estaticas publicado el 16 de diciembre de 2026, con licencia Apache 2.0 y un total de 1685 descargas.

El modelo base esta etiquetado con las categorias decision-making, multimodal y structured-prediction, y su model card declara unicamente el idioma ingles. La relevancia de esta publicacion radica en que ofrece versiones GGUF listas para ejecucion local con llama.cpp y herramientas compatibles, incluyendo un suplemento multimodal (mmproj) en precisiones Q8_0 y f16, lo que permite desplegar un modelo de casi 27B en hardware de consumo mediante cuantizacion de 2 a 8 bits.

No obstante, la informacion disponible es limitada: no se publican detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha indican explicitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer presumiblemente; no confirmado en la informacion) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base internlm/Sage-Decision-1.5-27B: no se confirma si es un transformer denso, un MoE o una arquitectura hibrida, ni se especifican mecanismos de atencion, numero de capas o dimensiones de las cabezas. El recuento de parametros (26.895.998.464) corresponde al modelo base antes de cuantizar, y el repositorio GGUF incluye un suplemento multimodal (mmproj) que sugiere capacidad de procesamiento de imagenes junto con texto.

Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y el autor indica que no ha publicado cuantizaciones ponderadas o con imatrix en el momento de la publicacion, aunque ofrece solicitarlas mediante una discusion de la comunidad.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (etiqueta conversational).
- Toma de decisiones y prediccion estructurada, segun las etiquetas decision-making y structured-prediction del modelo base.
- Procesamiento multimodal: el repositorio incluye archivos mmproj (Q8_0 y f16) que habilitan entrada de imagenes junto con texto.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles; no disponible para otros idiomas.
- Modo de razonamiento explicito (thinking mode), audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Sistemas de apoyo a la decision estructurada: el modelo esta etiquetado como decision-making y structured-prediction, por lo que puede emplearse para clasificar opciones, priorizar alternativas o generar salidas con formato estructurado en flujos de negocio donde se requiere consistencia en la respuesta.
- Analisis de documentos con imagenes: gracias al suplemento multimodal mmproj, puede procesar capturas, formularios escaneados o diagramas junto con texto para extraer informacion y responder preguntas sobre el contenido visual.
- Asistentes conversacionales en ingles: la etiqueta conversational y la compatibilidad con endpoints permiten integrarlo en interfaces de chat multi-turno para atencion al usuario en ingles.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,5 GB) permiten ejecutar el modelo en GPU de consumo con 24 GB de VRAM, util para prototipado y entornos con requisitos de privacidad de datos.
- Evaluacion de modelos en investigacion: al estar disponible en GGUF con multiples niveles de cuantizacion, es adecuado para estudiar el impacto de la cuantizacion en tareas de decision y prediccion estructurada.
- Pipelines de inferencia con llama.cpp u Ollama: el formato GGUF y la disponibilidad de archivos separados por nivel de calidad facilitan la integracion en herramientas de inferencia local y la seleccion de un compromiso entre tamano y calidad.
- Clasificacion y enrutamiento de solicitudes: la orientacion a structured-prediction sugiere su uso para asignar categorias o etiquetas a entradas de texto dentro de sistemas de gestion de tickets o flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el archivo GGUF elegido): Q2_K aproximadamente 11,2 GB; Q3_K_S 12,2 GB; Q3_K_M 13,6 GB; Q3_K_L 14,9 GB; IQ4_XS 15,6 GB; Q4_K_S 15,7 GB; Q4_K_M 16,9 GB; Q5_K_S 18,8 GB; Q5_K_M 19,5 GB; Q6_K 22,2 GB; Q8_0 28,7 GB. A estas cifras hay que sumar el mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) si se usa la capacidad multimodal y el espacio de contexto en memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los archivos, las cuantizaciones Q4 y Q5 encajan en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) y las cuantizaciones Q8_0 o f16 requieren GPUs de 32 GB o superiores (A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, con cuantizaciones de Q2_K a Q5_K_M en tarjetas de 16 a 24 GB; Q6_K y Q8_0 requieren 24 GB o mas y Q8_0 probablemente excede 24 GB.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras); la etiqueta endpoints_compatible indica compatibilidad con endpoints de inferencia. No se detallan opciones como vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo generativo de 26,9B sin benchmarks publicados en esta ficha, debe validarse en el caso de uso concreto antes de produccion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base internlm/Sage-Decision-1.5-27B, ya que la informacion proporcionada no detalla si existen terminos adicionales.
- Caveats para produccion: las cuantizaciones son estaticas y el autor no ha publicado versiones ponderadas o con imatrix, lo que puede afectar a la calidad en niveles bajos (Q2_K, Q3_K_M marcada como "lower quality"); las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" y Q8_0 como "fast, best quality". El repositorio ocupa 189,8 GB en total, por lo que conviene descargar solo el archivo necesario. No se dispone de informacion sobre arquitectura, entrenamiento ni benchmarks, lo que limita la evaluacion tecnica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sage-Decision-1.5-27B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-27B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Sage-Decision-1.5-27B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

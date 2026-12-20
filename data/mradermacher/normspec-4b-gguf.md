# mradermacher/normspec-4b-GGUF

## Resumen

`mradermacher/normspec-4b-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `pkaniska3000/normspec-4b`, un modelo de 4.205.751.296 parametros (~4,2 mil millones) afinado para extraccion de informacion normativa a partir de documentos RFC e IETF, con enfasis en los niveles de exigencia definidos en RFC 2119, RFC 8174 y BCP 14 (terminos como MUST, SHOULD, MAY). El modelo deriva de la familia Qwen 3.5, segun las etiquetas de la model card, y esta orientado a producir salidas estructuradas en JSON a partir de texto normativo en ingles.

El trabajo de cuantizacion lo realiza mradermacher, mientras que el modelo base y el dataset de evaluacion (`pkaniska3000/normspec-rfc-eval`) pertenecen a pkaniska3000. El interes practico de esta ficha reside en que permite ejecutar un modelo especializado en extraccion de requisitos normativos en hardware de consumo, gracias a las versiones GGUF de entre 2,1 GB (Q2_K) y 8,5 GB (f16), lo que facilita su integracion en pipelines locales de analisis de especificaciones y cumplimiento.

La licencia es Apache 2.0 y el idioma declarado es unicamente ingles. No se dispone de informacion publicada sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3.5` en la model card; no se detalla la arquitectura interna) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas derivadas del modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `pkaniska3000/normspec-4b`. Las etiquetas indican que pertenece a la familia Qwen 3.5 y que se ha realizado una "adaption" (adaptacion o ajuste fino) sobre ese modelo base para la tarea de extraccion de informacion normativa, con etiquetas especificas de IETF, RFC, RFC 2119, RFC 8174, BCP 14 y JSON. Tambien aparece la etiqueta `autoscientist`, sin mas detalle sobre el proceso de entrenamiento.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT. El unico dataset referenciado es `pkaniska3000/normspec-rfc-eval`, que por su nombre parece orientado a evaluacion de extraccion de normas en RFC. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) en la informacion disponible.

## Capacidades

- Extraccion de informacion normativa de documentos RFC e IETF, en particular la identificacion de requisitos y niveles de exigencia (MUST, SHOULD, MAY y equivalentes de RFC 2119/8174/BCP 14).
- Generacion de salidas estructuradas en JSON, segun las etiquetas `information-extraction` y `json`.
- Procesamiento de texto en ingles, unico idioma declarado.
- Modelo de tipo conversacional (etiqueta `conversational`), apto para interacciones de tipo chat.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis automatizado de RFC para equipos de redes y protocolos: el modelo puede recibir el texto de un RFC y devolver en JSON los requisitos clasificados por nivel de exigencia (MUST/SHOULD/MAY), lo que acelera la revision de conformidad de implementaciones.
- Generacion de listas de comprobacion de cumplimiento: a partir de un RFC, extraer los requisitos obligatorios y producir una checklist estructurada para auditorias de interoperabilidad.
- Integracion en pipelines de documentacion tecnica: procesar lotes de RFC en local con llama.cpp u Ollama para construir indices de requisitos normativos consultables.
- Revision de conformidad en desarrollo de protocolos: comparar las clausulas normativas extraidas con las pruebas de una implementacion, usando la salida JSON como entrada de herramientas de validacion.
- Asistencia a equipos de estandares: resumir y clasificar las obligaciones de un borrador de especificacion antes de su publicacion, reduciendo el trabajo manual de lectura.
- Analisis de contratos o politicas con lenguaje normativo en ingles: aunque entrenado sobre RFC, la tarea de extraccion de niveles de exigencia es transferible a otros documentos que usen terminologia BCP 14.
- Ejecucion local en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,8 GB) permiten desplegar el modelo en portatiles o estaciones sin GPU dedicada para tareas de extraccion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): aproximadamente 2,5-3 GB para Q2_K/Q3_K_S; 3-3,5 GB para Q4_K_S/IQ4_XS/Q4_K_M; 3,5-4 GB para Q5_K_S/Q5_K_M; 4-4,5 GB para Q6_K; 5-5,5 GB para Q8_0; 8,5-9 GB para f16, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano. Para f16 se recomienda al menos 10 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.) usando Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; la model card menciona `endpoints_compatible` en las etiquetas del Hub. No se indica soporte especifico de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 39,2 GB porque incluye todas las cuantizaciones; solo es necesario descargar el archivo GGUF deseado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen 3.5 con ~4,2 mil millones de parametros, pero no hay cifras publicadas que permitan compararlo con alternativas como Qwen 2.5 3B/7B, Llama 3.2 3B o Phi-3.5-mini en la tarea de extraccion normativa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Datos de rendimiento |
|---|---|---|---|---|---|
| normspec-4b-GGUF | ~4,2 B | No disponible | Apache 2.0 | Si | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado sobre RFC en ingles, puede presentar sesgo hacia la terminologia y estructura de documentos IETF.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas de extraccion de requisitos normativos, una clasificacion incorrecta de MUST/SHOULD puede tener consecuencias de cumplimiento, por lo que se recomienda validacion humana.
- Limitaciones de contexto o idioma: solo se declara ingles; no hay informacion sobre la longitud de contexto soportada, lo que es relevante para procesar RFC extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base `pkaniska3000/normspec-4b` y de Qwen 3.5, ya que la model card solo declara Apache 2.0 para este repositorio.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; se recomienda Q4_K_M o superior para uso en produccion. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. El modelo tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- El modelo es una cuantizacion de terceros (mradermacher), no el modelo original; para usos que requieran maxima fidelidad conviene evaluar el modelo base `pkaniska3000/normspec-4b`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/normspec-4b-GGUF
- Modelo base: https://huggingface.co/pkaniska3000/normspec-4b
- Dataset de evaluacion: https://huggingface.co/datasets/pkaniska3000/normspec-rfc-eval
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#normspec-4b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

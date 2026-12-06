# mradermacher/John1604-GGUF

## Resumen

John1604-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo John1604, publicada por el usuario mradermacher, conocido en Hugging Face por convertir modelos a formatos ligeros para inferencia local. El modelo base, John1604/John1604, es un modelo de lenguaje conversacional de aproximadamente 8.190 millones de parametros, ajustado sobre el dataset John1604/security-qa, lo que sugiere una especializacion en preguntas y respuestas sobre seguridad. La licencia declarada es Apache 2.0 y el unico idioma documentado es el ingles.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van desde 3,4 GB (Q2_K) hasta 16,5 GB (f16), pasando por opciones intermedias como Q4_K_M (5,1 GB) o Q8_0 (8,8 GB). El repositorio ocupa 73,4 GB en total e incluye 12 variantes de cuantizacion estaticas.

No se dispone de informacion sobre la arquitectura interna del modelo base, su ventana de contexto, el proceso de entrenamiento ni resultados de benchmarks. La model card del cuantizador se limita a describir el proceso de conversion y a listar los ficheros disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye presumiblemente en safetensors segun el campo de parametros reales |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base John1604/John1604: se desconoce si emplea un transformer denso, una mezcla de expertos u otra variante, asi como el numero de capas, dimensiones ocultas o mecanismo de atencion. El dato disponible es el recuento de parametros (8.190.735.360), que situa al modelo en la categoria de 8B.

Respecto al entrenamiento, la unica referencia es el dataset John1604/security-qa, lo que apunta a un ajuste fino orientado a dominios de seguridad. Se desconoce el volumen de tokens, la composicion del corpus, si hubo fases de RLHF o DPO, y cualquier innovacion tecnica como decodificacion especulativa o atencion lineal. El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Respuesta a preguntas sobre seguridad, dado el dataset de ajuste security-qa.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente de consultas de seguridad: el modelo puede responder preguntas frecuentes sobre politicas, procedimientos o conceptos de seguridad gracias a su ajuste sobre security-qa, desplegado en local con llama.cpp u Ollama.
- Clasificacion y triaje de incidencias: integrado en un pipeline que recibe descripciones de incidentes y genera una primera categorizacion o resumen en ingles, con la ventaja de ejecutarse en una GPU de consumo.
- Generacion de documentacion tecnica de seguridad: redaccion de borradores de guias y checklists a partir de notas internas, usando la cuantizacion Q8_0 para maxima fidelidad.
- Chatbot de soporte interno: conversaciones multi-turno en ingles sobre normativas y buenas practicas, desplegado con vLLM o TGI si se dispone de GPU de datacenter, o con llama.cpp en estaciones de trabajo.
- Prototipado rapido en entornos sin conectividad: al caber en 3,4-5,1 GB, permite experimentar en portatiles con GPU modesta o incluso en CPU, sin depender de APIs externas.
- Filtrado y enriquecimiento de datasets: uso del modelo para etiquetar o resumir grandes volumenes de texto en ingles en procesos batch, aprovechando la cuantizacion Q4_K_M por su equilibrio tamano/calidad.
- Educacion y formacion: simulacion de escenarios de preguntas y respuestas sobre seguridad para material didactico, con la salvedad de revisar las respuestas por riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con Q4_K_M, 8-9 GB con Q8_0 y 16-17 GB con f16, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q8_0; RTX 4090 o A100/H100 para f16 y para mayor throughput con contextos largos.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas para cuantizaciones Q4; las variantes Q2_K y Q3_K_S permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| John1604-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF | Ajustado a security-qa, solo ingles |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community | safetensors, GGUF | Multilingue, ampliamente benchmarkeado |
| Mistral 7B | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue, ecosistema maduro |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, buenas capacidades de codigo |

La comparacion se limita a parametros y licencia, ya que no hay datos de rendimiento del modelo John1604. Frente a las alternativas citadas, la principal desventaja es la ausencia de benchmarks publicados y el soporte exclusivo de ingles; la ventaja es su especializacion declarada en seguridad.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad, lo que desaconseja su uso en produccion sin evaluacion previa.
- Riesgo de alucinacion: como cualquier modelo de 8B sin datos de evaluacion, puede generar respuestas plausibles pero incorrectas, especialmente en un dominio sensible como seguridad.
- Idioma: solo documenta ingles; su uso en castellano no esta respaldado por la model card.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar aplicaciones con documentos largos.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos ni sobre el proceso de alineacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene verificar la procedencia del modelo base y del dataset security-qa.
- Cuantizaciones sin imatrix: el cuantizador indica que las versiones ponderadas por imatrix no estan disponibles, por lo que las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar mas la calidad de lo habitual.
- Repositorio de 73,4 GB: descargar el conjunto completo no es necesario; conviene elegir una sola cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/John1604-GGUF
- Modelo base: https://huggingface.co/John1604/John1604
- Dataset de ajuste: https://huggingface.co/datasets/John1604/security-qa
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#John1604-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

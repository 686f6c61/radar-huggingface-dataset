# mradermacher/Hajj-Umrah-Guide-12B-GGUF

## Resumen

Hajj-Umrah-Guide-12B-GGUF es la version cuantizada en formato GGUF del modelo muhammaduxair/Hajj-Umrah-Guide-12B, un ajuste fino de 11.907.350.576 parametros orientado a la guia de peregrinos en los ritos del Hajj y la Umrah. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, y esta pensado para su uso con llama.cpp y herramientas compatibles con GGUF. El modelo base se distribuye bajo licencia Apache 2.0 y esta especializado en un dominio muy concreto: asistencia religiosa y practica para peregrinos, con soporte para ingles, urdu y arabe.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso de nicho donde el ajuste fino aporta valor real (guia paso a paso de rituales, respuestas en varios idiomas, contexto RAG). Por otro, sirve como ejemplo de como un modelo de ~12B puede cuantizarse a tamanos de 4,9-12,8 GB y desplegarse en hardware de consumo. La model card del autor incluye etiquetas que apuntan a un uso conversacional y a integracion con pipelines de recuperacion aumentada (RAG).

Conviene senalar desde el principio que la informacion publica disponible es escasa: la model card del cuantizador es fundamentalmente tecnica (lista de cuantizaciones) y no incluye detalles sobre arquitectura, datos de entrenamiento ni benchmarks. Esta ficha refleja esa limitacion y marca explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun tags de transformers; detalles no publicados) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en (ingles), ur (urdu), ar (arabe); tags adicionales mencionan roman-urdu |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4, lo que genera ambiguedad; ver limitaciones) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base muhammaduxair/Hajj-Umrah-Guide-12B mas alla de que se distribuye con la libreria transformers y que el cuantizador la procesa como un modelo de tipo transformer. El numero de parametros (11.907.350.576) situa al modelo en la franja de ~12B, un tamano habitual en ajustes finos de modelos abiertos de gama media. La presencia de ficheros mmproj (suplemento multimodal) sugiere que el modelo base podria tener capacidad de vision, aunque no se detalla en la informacion disponible.

Tampoco constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas de la model card (hajj, umrah, pilgrims, urdu, roman-urdu, arabic, rag) indican que el ajuste fino se centro en el dominio del Hajj y la Umrah, con soporte multilingue y vocacion de integrarse en sistemas RAG. El cuantizador indica que las cuantizaciones son "estaticas" y que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, urdu y arabe, con etiquetas que sugieren soporte de roman-urdu.
- Guia especializada en los ritos del Hajj y la Umrah (etiquetas hajj, umrah, pilgrims).
- Orientado a integracion en sistemas RAG (etiqueta rag), es decir, respuesta aumentada con recuperacion de documentos.
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj-f16 y mmproj-Q8_0, suplementos multimodales para llama.cpp, aunque no se detalla que modalidad cubren.
- Uso conversacional (tag conversational).
- No consta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No consta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Asistente de guia para peregrinos: el modelo puede responder preguntas paso a paso sobre los rituales del Hajj y la Umrah (ihram, tawaf, sa'i, etc.) en ingles, urdu y arabe, aprovechando su ajuste fino de dominio.
- Atencion multilingue en portales de agencias de peregrinacion: gestion de consultas de usuarios en urdu y arabe sin necesidad de traduccion intermedia, con respuestas en el idioma del peregrino.
- Base para un sistema RAG sobre textos religiosos y normativa: combinado con un indice vectorial de fatwas, guias oficiales y manuales, el modelo puede generar respuestas fundamentadas y citar fuentes.
- Despliegue en hardware de consumo para ONGs y mezquitas: las cuantizaciones Q4_K_S (7,1 GB) y Q4_K_M (7,5 GB) permiten ejecutar el modelo en GPUs consumer de 8-12 GB o incluso en CPU con llama.cpp, abaratando el despliegue.
- Chatbot de soporte en movil o edge: la cuantizacion Q2_K (4,9 GB) o Q3_K_S (5,6 GB) posibilita inferencia en dispositivos con recursos limitados, a costa de calidad.
- Prototipado rapido de asistentes de nicho: al estar en GGUF, se integra facilmente con Ollama, llama.cpp y LM Studio para validar ideas antes de invertir en infraestructura.
- Traduccion y adaptacion cultural de material informativo: el modelo puede reformular guias de peregrinacion entre ingles, urdu y arabe manteniendo terminologia especifica del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del fichero GGUF y el overhead de contexto):
  - Q2_K: ~5-6 GB
  - Q3_K_S: ~6-7 GB
  - Q3_K_M: ~7-8 GB
  - Q3_K_L: ~7-8 GB
  - IQ4_XS: ~7-8 GB
  - Q4_K_S: ~8-9 GB
  - Q4_K_M: ~8-9 GB
  - Q5_K_S: ~9-10 GB
  - Q5_K_M: ~9-10 GB
  - Q6_K: ~11-12 GB
  - Q8_0: ~14-15 GB
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) o A100/H100; para Q4_K_M, una RTX 3060 12 GB, RTX 4070 o superior.
- Cabe en GPU consumer: si, desde Q4_K_S en adelante en GPUs de 8-12 GB; las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). No consta soporte nativo en vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y disponibilidad. Se comparan alternativas de tamano similar (~12B) y de codigo abierto, aunque ninguna esta especializada en el dominio Hajj/Umrah.

| Modelo | Parametros | Contexto | Licencia | Especializacion | Formato |
|---|---|---|---|---|---|
| Hajj-Umrah-Guide-12B (este) | ~11,9B | no disponible | apache-2.0 (con caveat Gemma) | Hajj/Umrah, en/ur/ar | GGUF, safetensors |
| Mistral-Nemo-12B | ~12B | 128K (segun su model card publica) | Apache 2.0 | Generalista | safetensors, GGUF |
| Gemma-2-9B | ~9B | 8K (segun su model card publica) | Gemma license | Generalista | safetensors, GGUF |
| Qwen2.5-14B | ~14B | 32K (segun su model card publica) | Apache 2.0 | Generalista, multilingue | safetensors, GGUF |

Nota: los datos de contexto y licencia de los modelos comparados provienen de sus model cards publicas y no de la informacion proporcionada para este modelo; se incluyen como referencia de categoria. No se dispone de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Ambiguedad de licencia: la model card declara apache-2.0 pero incluye un license_link a la licencia de Gemma 4, lo que puede imponer restricciones adicionales. Conviene verificar la licencia del modelo base antes de un uso comercial.
- Sesgos y precision religiosa: al ser un ajuste fino de dominio, existe riesgo de que el modelo genere respuestas incorrectas o incompletas sobre rituales, con implicaciones religiosas y practicas para los peregrinos. No debe usarse como unica fuente de autoridad.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad; en dominios especializados el riesgo de inventar detalles normativos es relevante.
- Cobertura limitada de idiomas: solo constan en, ur y ar (mas roman-urdu en tags); no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos en RAG.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Sin datos de entrenamiento ni evaluacion: la ausencia de informacion sobre el dataset y de benchmarks dificulta la evaluacion rigurosa.
- Fecha de creacion futura en los metadatos (2026-12-03): conviene tratar las fechas con cautela.
- El modelo base no es de mradermacher; este solo cuantiza. Los problemas del modelo original se heredan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hajj-Umrah-Guide-12B-GGUF
- Modelo base: https://huggingface.co/muhammaduxair/Hajj-Umrah-Guide-12B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Hajj-Umrah-Guide-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia enlazada en la model card: https://ai.google.dev/gemma/docs/gemma_4_license
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png

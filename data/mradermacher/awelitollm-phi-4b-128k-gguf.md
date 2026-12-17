# mradermacher/awelitoLLM-phi-4b-128k-GGUF

## Resumen

awelitoLLM-phi-4b-128k-GGUF es la version cuantizada en formato GGUF del modelo awelitoLLM-phi-4b-128k, un modelo de lenguaje de 3.821.079.648 parametros (aproximadamente 3,82 mil millones) desarrollado originalmente por el usuario fbeawels y cuantizado por mradermacher. El modelo se distribuye bajo la libreria transformers y esta orientado a tareas conversacionales en ingles, con una ventana de contexto que, segun el nombre del modelo, alcanza los 128.000 tokens.

El modelo base parece estar construido sobre la arquitectura Phi (probablemente Phi-3 o Phi-4, dado el sufijo "phi-4b" y el tamano de 3,82B parametros), aunque la model card proporcionada no detalla la arquitectura exacta ni los datos de entrenamiento. La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF listas para usar en herramientas de inferencia local como llama.cpp u Ollama, con 12 variantes de cuantizacion que van desde Q2_K (1,5 GB) hasta f16 (7,7 GB), lo que facilita el despliegue en hardware consumer.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del cuantizador. No se dispone de informacion sobre benchmarks, licencia, datos de entrenamiento ni capacidades detalladas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere familia Phi, sin confirmar) |
| Parametros totales | 3.821.079.648 (aproximadamente 3,82B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 128.000 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, IQ4_XS, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |
| Tamano del repo | 34,1 GB |
| Modelo base | fbeawels/awelitoLLM-phi-4b-128k |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "phi-4b-128k" sugiere que deriva de la familia Phi de Microsoft, con aproximadamente 4.000 millones de parametros y una ventana de contexto extendida a 128.000 tokens, pero estos extremos no estan confirmados en la model card del cuantizador. La model card de mradermacher solo indica que se trata de cuantizaciones estaticas del modelo fbeawels/awelitoLLM-phi-4b-128k, sin aportar informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

El proceso de cuantizacion utilizado es el estandar de mradermacher con convert_type hf y quantize_version 2. La model card indica que no hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, aunque el autor sugiere solicitarlas mediante una discusion comunitaria. Los archivos GGUF incluidos cubren un rango amplio de precisiones, desde Q2_K (1,5 GB) hasta f16 (7,7 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" y el pipeline declarado.
- Ventana de contexto de 128.000 tokens segun el nombre del modelo, adecuada para conversaciones largas y documentos extensos (no confirmado en la model card).
- Compatibilidad con endpoints de Hugging Face (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte para otros idiomas.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Conversacion multi-turno en ingles: el modelo esta etiquetado como conversacional y, si se confirma la ventana de 128.000 tokens, puede mantener dialogos extensos con historial largo sin truncamiento agresivo.
- Procesamiento de documentos largos en ingles: con 128.000 tokens de contexto, seria adecuado para resumen o extraccion de informacion sobre articulos, informes o contratos extensos, siempre que se valide la calidad real del modelo base.
- Inferencia local en equipos con GPU consumer: las cuantizaciones Q4_K_M (2,5 GB) y Q4_K_S (2,3 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, lo que lo hace accesible para prototipado en portatiles con RTX 3060 o superiores.
- Despliegue en entornos con memoria limitada: las variantes Q2_K (1,5 GB) y Q3_K_S (1,8 GB) permiten ejecutar el modelo en CPU o en GPUs de gama baja, a costa de una perdida de calidad significativa.
- Chatbot de proposito general en ingles para aplicaciones internas: al ser un modelo de ~3,8B parametros, puede servir como asistente conversacional ligero en entornos donde no se requiere un modelo de mayor tamano.
- Evaluacion e investigacion de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion del mismo modelo, lo que resulta util para estudiar el impacto de la cuantizacion en la calidad de salida en un modelo de ~4B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,5 GB; Q4_K_M aproximadamente 2,5 GB; Q8_0 aproximadamente 4,2 GB; f16 aproximadamente 7,7 GB (sin contar overhead de contexto KV cache, que con 128.000 tokens puede ser considerable).
- GPU recomendadas: para Q4_K_M, una RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) es suficiente; para f16, se recomienda una RTX 4090 (24 GB) o superior. En entornos de servidor, A100 o H100 permitirian contextos largos con mayor comodidad.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (Q2_K a Q8_0) cabe en GPUs con 4-8 GB de VRAM; f16 requiere al menos 8 GB solo para pesos, mas el overhead del contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| awelitoLLM-phi-4b-128k-GGUF | ~3,82B | 128.000 (segun nombre) | No disponible | Hugging Face (GGUF) |
| Phi-3-mini-4k-instruct (referencia) | ~3,8B | 4.096 | MIT | Hugging Face |
| Phi-3.5-mini-instruct (referencia) | ~3,8B | 128.000 | MIT | Hugging Face |
| Qwen2.5-3B-Instruct (referencia) | ~3,1B | 32.768 | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoria (modelos de ~3-4B parametros), pero no se dispone de datos de rendimiento del modelo awelitoLLM que permitan una comparacion cuantitativa. La licencia del modelo awelitoLLM no esta disponible, lo que impide confirmar si su uso comercial es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial, modificacion o redistribucion. Es imprescindible consultar el repositorio del modelo base (fbeawels/awelitoLLM-phi-4b-128k) antes de usarlo en produccion.
- Solo ingles declarado: no hay evidencia de soporte multilingue; el uso en castellano u otros idiomas puede degradar gravemente la calidad.
- Riesgo de alucinacion: al no haber benchmarks ni documentacion sobre alineacion, no se puede evaluar la fiabilidad factual del modelo.
- Contexto de 128.000 tokens no confirmado en la model card: el dato proviene unicamente del nombre del modelo; conviene verificar en el repositorio base.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y equilibradas.
- No hay cuantizaciones imatrix ni ponderadas disponibles, lo que limita la calidad maxima alcanzable en cuantizaciones pequenas.
- El modelo tiene solo 67 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy baja.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin validacion previa.
- El tamano del repo (34,1 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/awelitoLLM-phi-4b-128k-GGUF
- Modelo base: https://huggingface.co/fbeawels/awelitoLLM-phi-4b-128k
- Pagina de descarga de cuantizaciones: https://hf.tst.eu/model#awelitoLLM-phi-4b-128k-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

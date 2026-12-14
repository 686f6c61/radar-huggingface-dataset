# mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-GGUF es la version cuantizada en formato GGUF del modelo luvette/ZAYA1.5-8B-Diffusion-abliterated, un modelo de lenguaje de aproximadamente 8.840 millones de parametros segun los metadatos del Hub. La cuantizacion la ha realizado mradermacher, un autor habitual de conversiones GGUF en Hugging Face, y esta pensada para su uso con llama.cpp y herramientas compatibles. El modelo base incorpora las etiquetas "abliterated" y "uncensored", lo que indica que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) sobre un modelo previo.

El modelo declara la etiqueta "diffusion" y "mixture-of-experts" en sus metadatos, aunque no se dispone de informacion tecnica detallada en la model card proporcionada sobre como se combinan ambas caracteristicas. El repositorio incluye un conjunto de cuantizaciones estaticas que van desde Q2_K (3,7 GB) hasta f16 (17,9 GB), lo que permite desplegar el modelo en un rango amplio de hardware, desde equipos de consumo hasta servidores.

La relevancia de esta ficha radica en que permite evaluar rapidamente si este modelo cuantizado encaja en un flujo de trabajo local. La licencia Apache 2.0 facilita el uso comercial, y la disponibilidad de cuantizaciones de distintos tamanos lo hace accesible a desarrolladores que trabajan con GPU de gama media o incluso con CPU. No obstante, la ausencia de benchmarks y de documentacion tecnica detallada en la model card limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: diffusion, mixture-of-experts) |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card del repositorio no proporciona informacion sobre la arquitectura interna del modelo base. Las etiquetas incluyen "diffusion" y "mixture-of-experts", lo que sugiere que el modelo podria emplear tecnicas de difusion y una estructura de mezcla de expertos, pero no se detalla como se integran ni que implica esto en terminos de computo o calidad. Tampoco se especifica el numero de parametros activos, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion sobre el proceso de creacion es que se trata de una cuantizacion estatica del modelo luvette/ZAYA1.5-8B-Diffusion-abliterated, realizada con herramientas de conversion a GGUF (se menciona convert_type: hf y quantize_version: 2). El modelo base incorpora abliteration, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, lo que produce un modelo "uncensored". No se dispone de mas detalles sobre el entrenamiento original ni sobre el proceso de abliteration aplicado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Modelo "uncensored" y "abliterated": no aplica los filtros de rechazo tipicos de modelos alineados, por lo que responde a peticiones que otros modelos rechazarian.
- Posible soporte de razonamiento y generacion de codigo, aunque no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con modelos sin censura: el modelo permite investigar el comportamiento de modelos abliterated en tareas de generacion libre, util para estudiar sesgos y alineamiento en entornos controlados.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen rechazar la peticion.
- Despliegue local en hardware de consumo: con cuantizaciones desde Q2_K (3,7 GB) hasta Q4_K_M (5,7 GB), puede ejecutarse en GPU consumer como RTX 3060, 4060 o 4090, o en CPU con llama.cpp.
- Prototipado rapido de chatbots conversacionales en ingles: la etiqueta "conversational" y el formato GGUF permiten integrarlo en aplicaciones de chat locales con Ollama o llama.cpp sin infraestructura de servidor.
- Investigacion sobre abliteration: comparar el comportamiento del modelo abliterated con su version original (si existe) para medir el impacto de la tecnica en calidad y sesgos.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es ideal para entrenamiento, las versiones f16 o Q8_0 pueden servir como base para experimentos de adaptacion con LoRA en entornos con recursos limitados.
- Evaluacion de modelos con arquitectura hibrida diffusion/MoE: si la etiqueta "diffusion" implica un paradigma de generacion no autoregresivo, el modelo puede usarse para estudiar este tipo de arquitecturas en la practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 3,7 GB (Q2_K) hasta 17,9 GB (f16). Las cuantizaciones recomendadas Q4_K_M (5,7 GB) y Q5_K_M (6,6 GB) requieren entre 6 y 7 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para f16 y despliegues de produccion.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas para cuantizaciones Q4 y Q5; las cuantizaciones Q2_K y Q3_K pueden caber en GPU de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated-GGUF | 8,84 B | no disponible | Apache 2.0 | GGUF | Abliterated, uncensored, etiquetas diffusion/MoE |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community | safetensors, GGUF | Alineado, multilingue, ampliamente soportado |
| Mistral 7B Instruct | 7,2 B | 32 K | Apache 2.0 | safetensors, GGUF | Alineado, licencia permisiva, muy extendido |
| Qwen2.5 7B Instruct | 7,6 B | 128 K | Apache 2.0 | safetensors, GGUF | Multilingue, buen rendimiento en codigo y matematicas |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento del modelo ZAYA para comparar calidad de forma objetiva. La principal diferencia es la naturaleza abliterated/uncensored del ZAYA, que lo orienta a casos de uso donde los modelos alineados no son adecuados.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no se dispone de benchmarks que confirmen la calidad del modelo base, y la abliteration puede degradar capacidades de razonamiento y factualidad.
- Soporte unicamente en ingles segun los metadatos; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar experimentalmente el limite real.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las condiciones de uso de las plataformas donde se despliegue.
- La model card no documenta sesgos conocidos, pero los modelos abliterated suelen amplificar sesgos presentes en los datos de entrenamiento originales.
- El repositorio tiene 0 likes y 1507 descargas, lo que indica una adopcion limitada y poca validacion por parte de la comunidad.
- El tamano del repo (80,7 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- No se dispone de informacion sobre la fiabilidad de las etiquetas "diffusion" y "mixture-of-experts"; conviene verificar la arquitectura real antes de integrarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Modelo base: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

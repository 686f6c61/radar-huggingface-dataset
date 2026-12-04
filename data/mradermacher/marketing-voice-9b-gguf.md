# mradermacher/marketing-voice-9b-GGUF

## Resumen

marketing-voice-9b-GGUF es la distribucion en formato GGUF del modelo Canonry/marketing-voice-9b, una especializacion de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) orientada a generacion de textos de marketing y copywriting. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, y el resultado se distribuye bajo licencia Apache 2.0. El modelo base esta etiquetado como derivado de la familia Qwen 3.5 y ha sido entrenado mediante destilacion, segun los tags de la model card.

El interes principal de esta ficha reside en su naturaleza de modelo pequeno y especializado: 9B parametros permiten ejecucion en GPU de consumo, y el conjunto de cuantizaciones publicadas (desde Q2_K de 4,1 GB hasta f16 de 18,5 GB) facilita el despliegue en entornos con recursos limitados. La model card menciona ademas ficheros mmproj (Q8_0 y f16), lo que sugiere capacidad multimodal en el modelo base, aunque no se detalla su alcance.

No obstante, la informacion publicada es escasa: no hay datos de benchmarks, no se especifica la longitud de contexto, no se detalla la composicion del dataset de entrenamiento y el unico idioma declarado es el ingles. Esta ficha refleja fielmente esa limitacion y marca como "no disponible" todo aquello que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de la familia Qwen 3.5, segun tags); detalles no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones publicadas); el modelo base Canonry/marketing-voice-9b se distribuye presumiblemente en safetensors, aunque no se confirma en la informacion disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de los tags, que apuntan a un transformer derivado de la familia Qwen 3.5. El tag "distillation" indica que el modelo se ha obtenido mediante destilacion, probablemente a partir de un modelo mayor de la misma familia, aunque no se especifica el profesor, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se documenta si hubo fases de RLHF o DPO.

La presencia de ficheros mmproj en el repositorio GGUF sugiere que el modelo base incorpora un proyector multimodal, lo que permitiria entrada de imagenes junto con texto. Sin embargo, la model card no detalla que modalidades cubre ni como se entreno esa parte. La cuantizacion la ha realizado mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1), y se indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de publicacion.

## Capacidades

- Generacion de texto especializada en marketing y copywriting, segun los tags del modelo.
- Destilacion orientada a mantener calidad de redaccion con un tamano reducido (9B).
- Posible capacidad multimodal (imagen + texto) por la presencia de ficheros mmproj, aunque no se detalla su alcance.
- Conversacional: el tag "conversational" y la categoria de pipeline implican uso en dialogos multi-turno.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras tipo TGI o servidores compatibles.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de copies publicitarios: el modelo puede producir variantes de anuncios, eslóganes y textos de landing page a partir de un briefing, aprovechando su especializacion en marketing.
- Redaccion de emails de prospeccion y newsletters: adecuado para generar secuencias de correo con tono de marca consistente, dado su entrenamiento orientado a copywriting.
- Descripciones de producto en ecommerce: genera fichas y descripciones a partir de atributos tecnicos, con la ventaja de ejecutarse en GPU de consumo.
- Creacion de contenido para redes sociales: produce posts y variaciones de mensaje para distintas plataformas, con la posibilidad de ajustar tono mediante prompting.
- A/B testing de mensajes: al ser un modelo pequeno y rapido en cuantizaciones Q4, permite generar muchas variantes en poco tiempo para experimentacion.
- Asistencia interna a equipos de marketing: despliegue on-premise en una estacion de trabajo con GPU consumer para que el equipo redacte y refine textos sin enviar datos a la nube.
- Prototipado de asistentes conversacionales de marca: util para validar flujos de atencion al cliente o ventas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 4,1 GB; Q4_K_M aproximadamente 5,9 GB; Q5_K_M aproximadamente 6,8 GB; Q8_0 aproximadamente 9,9 GB; f16 aproximadamente 18,5 GB. A estas cifras hay que sumar el overhead de contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4/Q5; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100 o H100 para despliegues concurrentes de alta throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_S/Q4_K_M, y en 12-16 GB para Q5/Q6 con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en infraestructuras tipo TGI o similares.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| marketing-voice-9b-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF en HF | Especializado en marketing, destilado de Qwen 3.5 |
| Qwen2.5-7B-Instruct (GGUF) | 7,6B | 32K (tipico en la familia) | Apache 2.0 | GGUF en HF | Referencia generalista de tamano similar |
| Llama 3.1 8B Instruct (GGUF) | 8B | 128K | Llama 3.1 Community | GGUF en HF | Generalista, ecosistema amplio |
| Mistral 7B Instruct (GGUF) | 7,2B | 32K | Apache 2.0 | GGUF en HF | Generalista, muy extendido |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado frente a estas alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo especializado en marketing en ingles, es probable que herede sesgos del corpus de entrenamiento y del modelo profesor, pero no se cuantifican.
- Riesgo de alucinacion: no evaluado; en tareas de copywriting el riesgo principal es la invencion de claims o datos de producto.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Canonry/marketing-voice-9b por si anade restricciones adicionales.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha; las cuantizaciones estaticas pueden perder algo de calidad en tipos bajos (Q2_K, Q3_K_S).
- El tag "qwen3.5" sugiere dependencia de una familia concreta; verificar compatibilidad de tokenizer y plantilla de chat antes de integrar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/marketing-voice-9b-GGUF
- Modelo base: https://huggingface.co/Canonry/marketing-voice-9b
- Pagina de descargas del autor: https://hf.tst.eu/model#marketing-voice-9b-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

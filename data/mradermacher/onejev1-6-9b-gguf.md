# mradermacher/OneJev1.6-9B-GGUF

## Resumen

OneJev1.6-9B-GGUF es la version cuantizada en formato GGUF del modelo OmniJev/OneJev1.6-9B, publicada por mradermacher. Se trata de un modelo de decision y calibracion ("system-one") orientado a tareas de agente sobre interfaces graficas y analisis de video, con capacidades multimodales. El repositorio ofrece 13 cuantizaciones estaticas en GGUF mas dos ficheros mmproj (proyector multimodal) para su uso con llama.cpp y derivados.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B), lo que lo situa en la gama de modelos que caben en GPUs de consumo con cuantizaciones de 4 bits. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El idioma declarado es unicamente ingles.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo multimodal mediante llama.cpp, sin necesidad de infraestructura de servidor, manteniendo el proyector multimodal en cuantizaciones Q8_0 y f16. El repo completo ocupa 83 GB, aunque cada cuantizacion individual ocupa entre 3.9 y 18 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con proyector mmproj) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base OmniJev/OneJev1.6-9B. Los tags de la model card indican que se trata de un modelo multimodal con capacidades de agente GUI, video y calibracion, y que sigue un enfoque denominado "system-one" y "decision-model". La presencia de ficheros mmproj confirma que incorpora un proyector multimodal para procesar entradas visuales junto con texto.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Esta publicacion es unicamente una conversion a GGUF del modelo base; el trabajo de cuantizacion lo realiza mradermacher con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se ofrecen cuantizaciones ponderadas ni imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal: el proyector mmproj permite combinar entradas de imagen o video con texto.
- Agente sobre interfaces graficas (GUI-agent): el modelo esta etiquetado para interaccion con entornos visuales.
- Analisis de video segun los tags del modelo.
- Modelo de decision y calibracion ("decision-model", "calibration"), orientado a tareas de seleccion y ajuste de confianza.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de razonamiento multi-paso explicito: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible.

## Casos de uso

- Agente de automatizacion de escritorio: el modelo puede interpretar capturas de pantalla e interactuar con elementos de interfaz gracias a su proyector multimodal, adecuado para tareas de RPA sobre aplicaciones nativas.
- Analisis de video para monitorizacion: al estar etiquetado para video, puede procesar fotogramas y generar descripciones o decisiones sobre el contenido visual.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (5.7 GB) cabe en GPUs de consumo, lo que permite ejecutar el modelo sin conexion para tareas de decision sobre imagenes.
- Clasificacion y calibracion de confianza: su orientacion como modelo de decision y calibracion lo hace util para seleccionar entre opciones o estimar incertidumbre en pipelines automatizados.
- Prototipado de agentes GUI en investigacion: la disponibilidad de GGUF y mmproj facilita experimentar con llama.cpp en entornos academicos sin infraestructura dedicada.
- Asistente conversacional en ingles con entrada visual: integrable en aplicaciones que requieran describir imagenes o responder preguntas sobre contenido grafico, usando el fichero mmproj-Q8_0 para minimizar VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 y 6 GB con Q2_K (3.9 GB) y Q4_K_M (5.7 GB); en torno a 7-10 GB con Q6_K y Q8_0; aproximadamente 18 GB con f16. Hay que anadir el proyector multimodal: 0.7 GB (mmproj-Q8_0) o 1.0 GB (mmproj-f16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, con cuantizaciones de Q2_K a Q8_0 en GPUs de 8 GB o mas; Q4_K_M es la opcion recomendada por el autor por equilibrio entre velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y mmproj; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OneJev1.6-9B-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF | Multimodal, agente GUI, video |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre alternativas equivalentes en la busqueda realizada |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: no especificada, lo que impide planificar tareas con contexto largo sin validacion previa.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Ausencia de cuantizaciones ponderadas o imatrix: el autor indica que no estan disponibles y que podrian no publicarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El modelo base no documenta en esta ficha detalles de arquitectura ni de entrenamiento, lo que limita la evaluacion de su idoneidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev1.6-9B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-9B
- Pagina de descargas del autor: https://hf.tst.eu/model#OneJev1.6-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Patrocinador del autor: https://www.nethype.de/

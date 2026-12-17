# mradermacher/RolmOCR-GGUF

## Resumen

RolmOCR-GGUF es la version cuantizada en formato GGUF del modelo reducto/RolmOCR, un modelo multimodal de tipo vision-lenguaje orientado a tareas de OCR y comprension de documentos. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas derivadas.

El modelo base cuenta con aproximadamente 7.615 millones de parametros y esta entrenado sobre el dataset allenai/olmOCR-mix-0225, lo que lo vincula al ecosistema de herramientas de procesamiento de documentos de AllenAI. Su relevancia radica en que permite ejecutar un modelo de OCR multimodal de ~7,6B en hardware de consumo gracias a las cuantizaciones de 2 a 8 bits, con pesos que van desde 3,1 GB hasta 15,3 GB.

La licencia Apache 2.0 y la disponibilidad de pesos en GGUF lo convierten en una opcion practica para pipelines de extraccion de texto de documentos en entornos con recursos limitados, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje, base reducto/RolmOCR) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivos mmproj separados para el componente multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base reducto/RolmOCR en la informacion proporcionada. Los metadatos indican que es un modelo multimodal (vision-lenguaje) con aproximadamente 7,6B de parametros, y que se ha entrenado con el dataset allenai/olmOCR-mix-0225. La presencia de archivos mmproj (proyector multimodal) en la cuantizacion confirma que el modelo procesa imagenes ademas de texto.

La cuantizacion GGUF ha sido generada por mradermacher con quantize_version 2 y output_tensor_quantised 1, con conversion de tipo hf. Se ofrece tambien una variante con cuantizaciones ponderadas/imatrix en el repositorio hermano mradermacher/RolmOCR-i1-GGUF. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Procesamiento multimodal de imagenes y documentos (OCR, extraccion de texto).
- Generacion de texto condicionada a imagenes, orientada a comprension de documentos.
- Conversacion multi-turno (etiqueta conversational en los metadatos).
- Compatible con endpoints (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede recibir imagenes de paginas y generar texto transcrito, util para archivos historicos o facturas en papel donde no existe capa de texto.
- Extraccion de datos estructurados de formularios: a partir de la imagen de un formulario, el modelo puede generar una representacion textual de los campos, integrándose en pipelines de ingestion de datos.
- Procesamiento de PDFs en entornos sin GPU dedicada: gracias a las cuantizaciones Q4_K_S (4,6 GB) o Q4_K_M (4,8 GB), puede ejecutarse en GPUs de consumo o incluso en CPU con llama.cpp, abaratando el coste frente a APIs de OCR en la nube.
- Pipelines de RAG sobre documentos: combinado con un modelo de embeddings, permite convertir documentos escaneados en texto indexable para sistemas de recuperacion aumentada.
- Automatizacion de back-office: extraccion de texto de contratos, albaranes o recibos en procesos internos donde la privacidad exige ejecucion local.
- Investigacion en OCR multimodal: como punto de partida para evaluar o hacer fine-tuning sobre tareas de comprension de documentos en ingles, aprovechando la licencia Apache 2.0.
- Clasificacion y enrutado de documentos: analisis del contenido visual de un documento para decidir su flujo posterior (factura, contrato, identificacion) dentro de un sistema de gestion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar el proyector multimodal ni el contexto):
  - Q2_K: ~3,1 GB
  - Q4_K_S / Q4_K_M: ~4,6-4,8 GB (recomendados por el autor)
  - Q6_K: ~6,4 GB
  - Q8_0: ~8,2 GB
  - f16: ~15,3 GB
- Proyector multimodal adicional: 1,0 GB (mmproj-Q8_0) o 1,5 GB (mmproj-f16).
- GPU recomendadas: no hay datos especificos del autor; por tamano, las cuantizaciones Q4 caben en GPUs de consumo con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070), y las variantes Q8_0/f16 requieren GPUs de 12-16 GB o superiores (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2 a Q6 segun VRAM disponible.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF y soporte multimodal (por ejemplo, llama.cpp con mmproj). vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RolmOCR-GGUF (este) | ~7,6B | no disponible | Apache 2.0 | GGUF | Cuantizado por mradermacher, multimodal, ingles |
| reducto/RolmOCR (base) | ~7,6B | no disponible | Apache 2.0 | safetensors (transformers) | Modelo original sin cuantizar |
| mradermacher/RolmOCR-i1-GGUF | ~7,6B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo aplicado a OCR, puede producir texto plausible pero incorrecto en documentos de baja calidad, manuscritos o layouts complejos; se recomienda validacion en produccion.
- Sesgos conocidos: no disponible en la informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base reducto/RolmOCR por si anade terminos adicionales.
- La cuantizacion introduce perdida de calidad frente al modelo base en f16; el autor recomienda Q4_K_S/Q4_K_M como equilibrio y advierte que Q3_K_M es de menor calidad.
- El uso de cuantizaciones muy bajas (Q2_K) puede degradar notablemente la precision en tareas de OCR.
- Es necesario descargar y emparejar correctamente el archivo mmproj con el GGUF del modelo para que funcione el componente multimodal.
- No hay informacion sobre longitud de contexto maxima, por lo que documentos muy largos pueden requerir segmentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RolmOCR-GGUF
- Modelo base: https://huggingface.co/reducto/RolmOCR
- Variante imatrix: https://huggingface.co/mradermacher/RolmOCR-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#RolmOCR-GGUF
- Dataset de entrenamiento: allenai/olmOCR-mix-0225 (referenciado en los metadatos)
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests

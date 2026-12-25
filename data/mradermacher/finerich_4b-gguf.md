# mradermacher/finerich_4B-GGUF

## Resumen

finerich_4B es un modelo multimodal de 4.022.468.096 parametros desarrollado por inclusionAI, orientado a la comprension de documentos. Combina capacidades de reconocimiento optico de caracteres (OCR), grounding visual y respuesta a preguntas sobre imagenes (VQA), lo que lo situa en la categoria de modelos vision-language especializados en documentos densos.

La version aqui documentada es una cuantizacion GGUF estatica producida por mradermacher a partir del modelo original inclusionAI/finerich_4B. El repositorio ofrece un abanico amplio de cuantizaciones (desde Q2_K de 1,8 GB hasta f16 de 8,2 GB), ademas de ficheros mmproj del proyector multimodal, lo que permite desplegar el modelo en hardware muy variado, incluidos equipos de consumo.

Resulta relevante porque reduce a un tamano de 4B parametros tareas tradicionalmente reservadas a modelos mucho mayores: extraccion estructurada de informacion de documentos, OCR con localizacion visual y VQA sobre paginas escaneadas. La disponibilidad en GGUF facilita su uso con llama.cpp y entornos locales, algo apreciado por desarrolladores que procesan documentos sensibles sin salir de su infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language multimodal con proyector mmproj) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica del original en transformers/safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base inclusionAI/finerich_4B: no se especifica si emplea un transformer estandar, atencion lineal, arquitectura hibrida ni el tipo de vision encoder. Lo que si puede afirmarse es que se trata de un modelo multimodal de aproximadamente 4B de parametros con un proyector multimodal separado, distribuido como fichero mmproj en la cuantizacion (0,6 GB en Q8_0 y 0,9 GB en f16), lo que confirma una arquitectura vision-language con encoder visual acoplado a un modelo de lenguaje.

En cuanto al entrenamiento, la model card cita la etiqueta "grpo", lo que indica el uso de Group Relative Policy Optimization, una tecnica de aprendizaje por refuerzo aplicada tipicamente en la fase de post-entrenamiento para mejorar el razonamiento y la calidad de las respuestas. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon otras tecnicas como DPO o RLHF clasico.

## Capacidades

- Comprension de documentos: extraccion de texto e informacion estructurada a partir de imagenes de documentos.
- Reconocimiento optico de caracteres (OCR) integrado en el pipeline multimodal.
- Grounding visual: localizacion de elementos dentro de la imagen y relacion de respuestas con regiones concretas.
- Respuesta a preguntas visuales (visual question answering) en formato conversacional multi-turno.
- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Post-entrenamiento con GRPO orientado a mejorar el razonamiento en tareas de comprension documental.
- Soporte multilingue: unicamente ingles segun los metadatos disponibles.
- No consta soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede recibir la imagen de una factura y devolver campos estructurados (importes, fechas, emisor) combinando OCR y grounding visual, util en pipelines contables automatizados.
- Extraccion de datos de formularios escaneados: clasificacion y volcado de campos de formularios administrativos sin necesidad de plantillas fijas, al soportar preguntas abiertas sobre la imagen.
- Atencion al cliente con envio de capturas: un asistente que interprete pantallazos o documentos aportados por el usuario y responda preguntas sobre su contenido en conversaciones multi-turno.
- Revision documental en compliance: verificacion automatica de clausulas o datos en contratos escaneados, con localizacion visual de las regiones relevantes para auditoria.
- Accesibilidad: generacion de descripciones y respuestas sobre imagenes de documentos para usuarios con discapacidad visual.
- Procesamiento local de documentos sensibles: al disponer de cuantizaciones GGUF de 1,8 a 4,4 GB, puede ejecutarse en estaciones de trabajo sin GPU de gran formato y sin enviar documentos a la nube.
- Indexacion y busqueda sobre archivos documentales: alimentar un pipeline RAG con descripciones y extracciones generadas por el modelo a partir de imagenes de paginas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB con cuantizaciones Q4_K, incluyendo el proyector mmproj; en torno a 4,5 a 5,5 GB con Q8_0; y 9 a 10 GB con f16 mas mmproj.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4-Q5; RTX 3060 12 GB, RTX 4070 o superiores para Q8_0 y f16; A100/H100 solo tendrian sentido en despliegues por lotes de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando Q4_K_S, Q4_K_M o cuantizaciones inferiores; incluso Q2_K (1,8 GB) puede ejecutarse en GPUs de gama baja o en CPU.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) al estar en formato GGUF; el original inclusionAI/finerich_4B puede servirse con transformers y frameworks comparables.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finerich_4B (esta ficha) | 4,02B | no disponible | Documentos, OCR, VQA, grounding | no disponible | GGUF + original en HF |
| inclusionAI/finerich_4B | 4,02B | no disponible | Identico (modelo base) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; antes de un uso comercial es imprescindible consultar la licencia del modelo base inclusionAI/finerich_4B.
- El soporte de idiomas se limita al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos multimodales: las extracciones de documentos pueden contener errores y requieren validacion en entornos de produccion.
- La cuantizacion degrada la calidad, especialmente en Q2_K y Q3_K_S; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- El proyector multimodal debe descargarse por separado (mmproj) para que la inferencia visual funcione correctamente.
- No hay informacion sobre la longitud de contexto, lo que limita planificar el procesamiento de documentos muy extensos.
- Al ser una cuantizacion de terceros, la reproducibilidad de los resultados frente al modelo original no esta garantizada.
- No consta soporte de tool calling ni de agentes, lo que limita su integracion directa en pipelines agenticos.

## Enlaces

- Modelo cuantizado GGUF: https://huggingface.co/mradermacher/finerich_4B-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/finerich_4B
- Cuantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/finerich_4B-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#finerich_4B-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Sitio de nethype GmbH: https://www.nethype.de/

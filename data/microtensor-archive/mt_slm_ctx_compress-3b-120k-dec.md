# microtensor-archive/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino (finetune) del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, publicado por la organizacion `microtensor-archive` en Hugging Face. Su nombre y etiquetas indican que esta especializado en compresion y compactacion de contexto ("context-compression", "compaction") dentro de conversaciones y tareas de codigo, con un entrenamiento sobre el dataset `microtensor-io/ctx-compress-3b-120k`.

El modelo tiene 3.191.396.096 parametros segun los metadatos del Hub y emplea la arquitectura `granitemoehybrid`, una arquitectura hibrida con mezcla de expertos (MoE) derivada de la familia Granite 4.0 de IBM. Su proposito practico es reducir el consumo de ventana de contexto en agentes y asistentes conversacionales, resumiendo o compactando historiales largos antes de reenviarlos al modelo principal.

Es relevante porque la gestion de contexto es hoy uno de los cuellos de botella economicos y tecnicos en despliegues de agentes: un modelo pequeno y especializado en compactar contexto permite mantener sesiones largas con menor coste de tokens. La ficha se redacta con la informacion disponible en el Hub; muchos detalles tecnicos no estan publicados y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer hibrido con MoE, derivado de Granite 4.0) |
| Parametros totales | 3.191.396.096 (~3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre indica "120k", no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 6,4 GB |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Dataset de entrenamiento | microtensor-io/ctx-compress-3b-120k |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del base `ibm-granite/granite-4.0-h-micro`. Se trata de una arquitectura hibrida con componentes de mezcla de expertos, si bien no se han publicado en la informacion disponible el numero de expertos, los parametros activos por token ni la configuracion exacta de atencion (lineal, completa o mixta).

El ajuste fino se ha realizado sobre el dataset `microtensor-io/ctx-compress-3b-120k`, orientado a compresion y compactacion de contexto. No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. El sufijo "dec" del nombre sugiere una variante de decodificacion, pero no hay documentacion que lo confirme. No se han publicado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y tareas conversacionales.
- Compresion y compactacion de contexto: resumir o condensar historiales largos para reducir el numero de tokens en sesiones multi-turno.
- Procesamiento de codigo, segun las etiquetas del Hub ("code").
- Uso en pipeline `text-generation` con la libreria `transformers`.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no confirmadas; el caso de uso declarado es la compactacion de contexto para agentes.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Compactacion de historial en agentes conversacionales: el modelo resume turnos previos de una sesion larga antes de reenviarlos al modelo principal, reduciendo el coste de tokens y permitiendo sesiones mas largas sin superar la ventana de contexto.
- Gestion de memoria en asistentes de codigo: en un asistente que mantiene contexto de un repositorio durante horas, el modelo condensa fragmentos de conversacion y decisiones tecnicas en un resumen compacto que se inyecta en el prompt del modelo principal.
- Reduccion de coste en pipelines RAG: tras recuperar muchos documentos, el modelo compacta los fragmentos relevantes en un resumen unico antes de la generacion final, disminuyendo el numero de tokens de entrada.
- Preprocesado de logs y trazas de soporte: en atencion al cliente automatizada, el modelo condensa transcripciones largas en un resumen estructurado que se pasa al sistema de ticketing o al agente de respuesta.
- Limpieza de contexto en sistemas multi-agente: cuando varios agentes intercambian mensajes, este modelo actua como capa intermedia que compacta el estado compartido para evitar la explosion de tokens en cada ronda.
- Generacion de resumenes de codigo y diffs: dado un historial de cambios o una conversacion sobre un parche, el modelo produce una descripcion compacta util para revisiones o changelogs.
- Experimentacion en investigacion sobre compresion de contexto: al estar basado en Granite 4.0 y entrenado sobre un dataset especifico de compactacion, sirve como punto de partida para estudiar tecnicas de reduccion de contexto en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,19 mil millones de parametros, en precision completa (fp32) se necesitarian aproximadamente 12,8 GB solo para pesos; en bf16/fp16, unos 6,4 GB; en cuantizacion de 8 bits, alrededor de 3,2 GB; en 4 bits, en torno a 1,6-2 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponibles de forma oficial. Por tamano, el modelo cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) en bf16, y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090/4090 en bf16 y en GPUs con 8-12 GB en cuantizacion de 4-8 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: al usar `transformers` y safetensors, es compatible con vLLM, TGI y llama.cpp si se generan pesos GGUF; no se ha publicado soporte explicito para Ollama ni otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | no disponible (nombre sugiere 120k) | apache-2.0 | Compactacion de contexto, ingles | Gated en Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B (micro de Granite 4.0) | no disponible | apache-2.0 | Modelo generalista hibrido MoE | Publico en Hugging Face |
| Modelos especializados en resumen de contexto de ~3 B | no disponible | no disponible | no disponible | Resumen/compactacion | no disponible |

La comparativa se limita al modelo base, del que este finetune hereda arquitectura y licencia. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un modelo de compactacion, puede omitir o distorsionar informacion critica del contexto original; en produccion conviene validar los resumenes o mantener un mecanismo de trazabilidad.
- La longitud de contexto real no esta confirmada; el sufijo "120k" del nombre no debe tomarse como especificacion oficial sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el acceso al modelo es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El modelo es un finetune de un base de IBM; conviene revisar las limitaciones y la model card de `ibm-granite/granite-4.0-h-micro` antes de usarlo en produccion.
- No se ha confirmado soporte de tool calling, agentes ni modos de razonamiento; no asumir estas capacidades sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microtensor-archive/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Organizacion en Hugging Face: https://huggingface.co/microtensor-archive

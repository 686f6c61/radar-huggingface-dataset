# kmyildiz/Yultuz-Bilge-9B-Instruct-v1-GGUF

## Resumen

Yultuz-Bilge-9B-Instruct-v1-GGUF es un ajuste fino supervisado del modelo base turco Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y publicado abiertamente. El autor del ajuste, kmyildiz, lo distribuye en formato GGUF con cuantizacion Q8_0, pensado para inferencia local mediante llama.cpp. El modelo resuelve el problema de disponer de un asistente conversacional en turco con capacidad de responder de forma fundamentada y citada cuando se le proporcionan fuentes numeradas.

El ajuste se realizo mediante LoRA con rango 16 en precision bf16 sobre aproximadamente 102.000 ejemplos de conversacion en turco, procedentes de pares pregunta-respuesta con fuentes, preguntas generadas a partir de libros de texto y textos legales, conversacion general y matematicas. El entrenamiento cubrio 3.210 pasos y redujo la perdida de validacion de 1,393 a 1,098. El resultado es un modelo de 9.031.693.312 parametros (unos 9,03 mil millones) orientado a uso conversacional y a tareas de respuesta con citas.

Es relevante ahora porque representa uno de los pocos ajustes conversacionales publicos sobre la familia Bilge, un modelo base turco de nueva generacion, y porque su distribucion en GGUF facilita el despliegue en hardware de consumo. No obstante, es una version intermedia (v1) con limitaciones conocidas, entre ellas la necesidad de desactivar la penalizacion por repeticion y la dependencia de un PR no fusionado en llama.cpp para cargar el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bilge-9B-base; detalles de capas y atencion no disponibles) |
| Parametros totales | 9.031.693.312 (~9,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-license (licencia propia, con archivo NOTICE incluido en el repo) |
| Formato de pesos | GGUF |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Metodo de ajuste | LoRA r=16, bf16, 3.210 pasos |
| Tamano del repo | 9,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Bilge-9B-base de TÜBİTAK BİLGEM, cuyos detalles internos (numero de capas, tipo de atencion, dimensiones ocultas) no se especifican en la informacion disponible. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16 en precision bf16, sin que la model card mencione fases de RLHF o DPO. El conjunto de entrenamiento consta de aproximadamente 102.000 ejemplos en turco, con una composicion que combina pares de pregunta-respuesta con fuentes citables, preguntas derivadas de libros de texto y textos legales, conversacion general y problemas matematicos.

Una innovacion destacable es el entrenamiento especifico para uso con fuentes: cuando se le proporcionan fuentes numeradas, el modelo aprende a fundamentar la respuesta en ellas y a emitir citas en formato `[n]`, y a indicar explicitamente cuando la informacion no aparece en las fuentes. El formato de chat utiliza un unico token `<|im_start|>` al inicio y, por cada mensaje, la secuencia `<|start_header_id|>{rol}<|end_header_id|>\n\n{contenido}<|eot_id|>`. La plantilla de chat queda embebida en el GGUF mediante `tokenizer.chat_template`. El tokenizador previo de Bilge requiere el PR #34397 de llama.cpp, aun no fusionado, para poder cargar el archivo.

## Capacidades

- Generacion de texto conversacional en turco, con soporte de dialogos multi-turno.
- Respuesta fundamentada con citas: cuando recibe fuentes numeradas, cita en formato `[n]` y declara la ausencia de informacion si no esta en las fuentes.
- Razonamiento basico y resolucion de problemas matematicos, segun la composicion del dataset de entrenamiento.
- Manejo de preguntas sobre textos legales y material de tipo academico o de libro de texto.
- Formato de chat estructurado con roles mediante la plantilla embebida en el GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo gestiona dialogos multi-turno con la plantilla de chat embebida, adecuado para entornos donde el idioma principal de los usuarios es el turco.
- Respuesta documental con citas: en un sistema RAG que recupere fragmentos numerados de una base documental, el modelo puede generar respuestas que referencien cada afirmacion a su fuente mediante `[n]`, lo que facilita la verificacion.
- Consulta sobre normativa y textos legales: dado que parte del entrenamiento proviene de textos juridicos, puede emplearse como primer nivel de orientacion en preguntas sobre legislacion turca, siempre con revision humana.
- Apoyo educativo: las preguntas generadas a partir de libros de texto permiten su uso en tutoria o generacion de material de estudio en turco.
- Despliegue local en hardware de consumo: al distribuirse en GGUF Q8_0, puede ejecutarse con llama.cpp en equipos con suficiente memoria, sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones en turco: su integracion con llama.cpp y su compatibilidad con endpoints permiten montar demos conversacionales con pocos recursos.
- Generacion de resumenes y respuestas sobre documentacion tecnica en turco: el modo con fuentes permite sintetizar informacion acotada al material proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de validacion del ajuste (1,098 final frente a 1,393 inicial) y menciona que los resultados comparativos de examenes tipo KPSS/YGS se reportan por separado, sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0 y 9,03 mil millones de parametros, los pesos ocupan aproximadamente 9,6 GB; se recomienda reservar al menos 11-12 GB de memoria para pesos, cache KV y overhead.
- GPU recomendadas: RTX 4090 (24 GB) o superior para Q8_0 con comodidad; A100 y H100 para despliegues de mayor concurrencia.
- GPU de consumo: cabe en tarjetas con 12 GB o mas (por ejemplo, RTX 3060 de 12 GB o RTX 4070 Ti), aunque con margen ajustado; no cabe en GPUs de 8 GB en Q8_0.
- Opciones de despliegue: llama.cpp es la via documentada, con la advertencia de que se requiere el PR #34397 para cargar el tokenizador de Bilge. No se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Ajuste critico en produccion: mantener `repetition_penalty` / `repeat_penalty` en 1.0, ya que valores superiores penalizan el token `<|eot_id|>` y el modelo no termina las respuestas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. A continuacion se comparan caracteristicas estructurales con otros modelos de tamano similar, indicando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yultuz-Bilge-9B-Instruct-v1 | ~9,03 mil millones | No disponible | bilge-license | GGUF Q8_0 | Ajuste LoRA sobre Bilge-9B-base; solo turco |
| BILGEM-AI/Bilge-9B-base | ~9 mil millones | No disponible | Bilge (segun repositorio base) | No disponible | Modelo base sin ajuste conversacional |
| Alternativas de ~9B en turco | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Es una version intermedia (v1): el autor advierte que puede cometer errores, especialmente ante preguntas detalladas sin fuentes proporcionadas, donde puede afirmar datos incorrectos.
- La penalizacion por repeticion debe fijarse en 1.0; los logits del modelo son muy grandes (~200) y cualquier valor superior impide que termine la respuesta y degrada el final del texto.
- Requiere el PR #34397 de llama.cpp (no fusionado) para cargar el tokenizador previo de Bilge; sin el, el archivo no se carga.
- Cobertura linguistica limitada al turco; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar con garantias casos de contexto largo.
- Licencia propia (bilge-license) con archivo NOTICE: es necesario revisar sus condiciones antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- El modelo no esta desarrollado, aprobado ni respaldado por TÜBİTAK, segun indica la propia model card.
- Riesgo de sesgo derivado de la composicion del dataset (textos legales, libros de texto y conversacion general en turco), sin evaluacion de sesgos publicada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kmyildiz/Yultuz-Bilge-9B-Instruct-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- PR de llama.cpp para el tokenizador de Bilge: PR #34397 (referenciado en la model card, sin URL directa en la informacion disponible)

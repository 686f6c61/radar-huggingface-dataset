# dgAI202/Apex-1.2

## Resumen

Apex 1.2: Lion es un modelo de lenguaje causal de proposito general desarrollado por dgAI bajo el ecosistema dgAI, publicado en diciembre de 2026. Esta afinado mediante supervision (SFT) a partir del modelo base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`, heredando la arquitectura de la serie Qwen3.5 (etiqueta `qwen3_5` en el Hub) y un peso total de aproximadamente 9,41 mil millones de parametros en pesos de 16 bits fusionados.

Su principal rasgo diferencial es una configuracion de contexto extendido de hasta 1.048.576 tokens mediante escalado RoPE con YaRN, orientada a inferencia sobre secuencias largas. El modelo se dirige a tareas conversacionales, seguimiento de instrucciones, razonamiento de varios pasos, generacion de contenido y asistencia en programacion, con el ingles como unico idioma declarado.

Es relevante ahora porque introduce una ventana de contexto de un millon de tokens en un tamano de ~9B, un rango accesible para despliegues en una sola GPU de gama alta con cuantizacion. No obstante, el autor advierte explicitamente de que el contexto configurado no equivale a calidad sostenida en toda la ventana ni a la longitud de entrenamiento, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, familia Qwen3.5, con escalado RoPE mediante YaRN |
| Parametros totales | 9.409.813.744 (aproximadamente 9B), segun metadatos del Hub |
| Parametros activos | No disponible (no se declara que sea un modelo MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados; longitud de secuencia de entrenamiento (fine-tuning) de 2.048 tokens |
| Tipos de cuantizacion | No disponible como artefactos publicados; el checkpoint distribuido es de 16 bits fusionado. No se listan GGUF ni AWQ/GPTQ |
| Idiomas soportados | Ingles |
| Licencia | other (licencia no estandar; no se detallan terminos en la model card) |
| Formato de pesos | safetensors (16 bits fusionado), repositorio de 18,8 GB |
| Pipeline declarado | image-text-to-text (segun metadatos del Hub) |
| Libreria | transformers |
| Descargas / likes | 145 descargas, 1 like |

## Arquitectura y entrenamiento

Apex 1.2 es un modelo de lenguaje causal decoder-only construido sobre la base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`, a la que se aplico un proceso de fine-tuning supervisado y exportacion de pesos. La configuracion incorpora escalado YaRN sobre RoPE para extender la longitud de contexto hasta 1.048.576 tokens, una tecnicamente de interpolacion posicional que evita reentrenar completamente el mecanismo de atencion.

El ajuste se realizo durante 3 epocas con 57 lotes totales. La perdida de entrenamiento partio de 1,7614 y termino en 0,3842, una reduccion aproximada del 78,2 %. Las metricas de entrenamiento empleadas son exclusivamente de perdida supervisada; no se documenta RLHF, DPO, RLVR ni ninguna fase de alineacion por preferencias. La secuencia de entrenamiento fue de 2.048 tokens, muy por debajo de la ventana de un millon de tokens que se configura en inferencia: se trata de una extension posicional aplicada tras el ajuste, no de un entrenamiento con secuencias largas reales. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles.

## Capacidades

- Generacion de texto en ingles: respuestas conversacionales multi-turno, explicaciones, resumenes y contenido creativo.
- Seguimiento de instrucciones estructuradas y prompts con formato.
- Razonamiento orientado a tareas y problemas de varios pasos (sin modo de pensamiento explicito documentado).
- Asistencia en programacion: preguntas sobre codigo y explicaciones de fragmentos.
- Procesamiento de contexto largo configurado hasta 1.048.576 tokens con YaRN.
- Pipeline `image-text-to-text` declarado en los metadatos del Hub, aunque la model card no describe capacidades de vision.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- No se documenta soporte de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso, aprovechando la ventana configurada de 1M tokens para incluir transcripciones o tickets anteriores sin segmentar.
- Procesamiento de documentos largos: analisis, resumen y preguntas sobre informes, normativas o libros completos que no caben en ventanas de 8K-32K, con la advertencia de validar la recall real en ventanas superiores a 2.048 tokens.
- Asistencia en programacion en entornos de desarrollo: integracion mediante la libreria transformers para explicar codigo, sugerir refactorizaciones y responder dudas sobre APIs en un unico contexto con varios ficheros.
- Generacion de contenido editorial: redaccion de articulos, notas y material divulgativo con instrucciones de tono y formato, tareas para las que una ventana amplia permite incluir guias de estilo completas.
- Revisión de contratos y documentos tecnicos en ingles: extraccion de clausulas, deteccion de inconsistencias y resumenes estructurados sobre ficheros extensos, con revision humana obligatoria por riesgo de alucinacion.
- Chat interno de asistencia al conocimiento: despliegue en una sola GPU de gama alta en 16 bits o en gama media con cuantizacion, sirviendo consultas de empleados sobre una base documental extensa precargada en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la capacidad declarada no debe interpretarse como una superioridad en benchmarks y recomienda evaluar sobre tareas representativas antes de hacer comparaciones de rendimiento. Los unicos datos cifrados son la perdida de entrenamiento (1,7614 inicial frente a 0,3842 final) y la reduccion de aproximadamente el 78,2 %.

## Requisitos de hardware

- VRAM estimada en 16 bits: el checkpoint ocupa 18,8 GB en el repositorio; con cache KV y overhead de ejecucion se recomienda contar con 24 GB o mas de memoria de acelerador.
- En cuantizacion de 8 bits: aproximadamente 10-12 GB de VRAM; en 4 bits: aproximadamente 6-8 GB, siempre que se generen los pesos cuantizados, ya que el repositorio no los publica.
- GPU recomendadas: A100 40/80 GB o H100 para contexto muy extendido; RTX 4090 (24 GB) para el checkpoint de 16 bits con contextos moderados; RTX 3090/4080 (16-24 GB) con cuantizacion.
- Cabe en GPU de consumo: si, en 16 bits en tarjetas de 24 GB como la RTX 4090; en 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers (ruta documentada por el autor con `trust_remote_code=True`), accelerate con `device_map="auto"`; vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo, y los formatos GGUF no se publican.
- Latencia y throughput: no disponibles. La atencion sobre 1M tokens implicara costes de memoria del cache KV muy elevados; el autor advierte de que el contexto usable depende del motor de inferencia y de la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex 1.2: Lion (dgAI) | ~9,41B | 1.048.576 configurados (entrenado en 2.048) | Sin benchmarks publicados | other | Hugging Face, safetensors 16 bits |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9B (modelo base) | 1.048.576 segun la denominacion del repositorio | No disponible | No disponible | Hugging Face |
| Familias Qwen3.5 de ~9B | ~9B | No disponible | No disponible | No disponible | Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 131.072 (128K) | Sin datos comparativos recogidos en esta ficha | Llama 3.1 Community License | Hugging Face |

La comparativa de rendimiento no esta disponible porque Apex 1.2 no publica resultados de evaluacion. Frente a alternativas de tamano similar, su diferencia principal es la ventana de 1M tokens configurados mediante YaRN, pero no hay evidencia publicada de que el model supere a los modelos de la misma clase en tareas estandar.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor reconoce que puede generar informacion inexacta o desactualizada y sugerencias de programacion incorrectas.
- Recall en contexto largo: el contexto de 1M tokens es una configuracion de inferencia; el fine-tuning se hizo con 2.048 tokens, por lo que la calidad mas alla de esa longitud no esta garantizada.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Licencia `other`: los terminos no se detallan en la model card, por lo que debe revisarse el texto de licencia antes de cualquier uso comercial.
- Sin fases de alineacion documentadas: no consta RLHF ni DPO, lo que incrementa el riesgo de respuestas mal calibradas o sin rechazo de peticiones problematicas.
- Discrepancia de pipeline: el Hub declara `image-text-to-text` pero la model card no describe capacidades multimodales, por lo que la vision no debe assumed como funcional.
- `trust_remote_code=True` es necesario segun la documentacion del autor, lo que implica ejecutar codigo del repositorio.
- La perdida de entrenamiento baja (0,3842) no es una medida de calidad del modelo; es una metrica de ajuste supervisado.
- Uso en produccion: se recomienda revision humana en aplicaciones sensibles y evaluacion propia antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgAI202/Apex-1.2
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Referencia alternativa al modelo (enlace de la model card): https://huggingface.co/dgAI202/apex-1.2-lion
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

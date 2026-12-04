# mradermacher/Ziyo-4B-GGUF

## Resumen

Ziyo-4B-GGUF es la version cuantizada en formato GGUF del modelo Ziyo-4B, desarrollado originalmente por Saidakmal. Se trata de un modelo conversacional de aproximadamente 4.200 millones de parametros (4.205.751.296 segun los pesos en safetensors del modelo base), orientado a tareas de generacion de texto y dialogo, con soporte declarado para uzbeko (uz) e ingles (en). Esta publicacion concreta la firma mradermacher, especialista en producir cuantizaciones estaticas de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que el modelo base tiene un enfoque linguistico poco habitual: el uzbeko es un idioma de bajos recursos en el ecosistema de modelos abiertos, y disponer de un modelo de 4B con licencia Apache 2.0 facilita su adopcion en entornos con recursos limitados. La version GGUF permite ejecutar el modelo en hardware de consumo, algo imposible con los pesos completos en precision nativa.

La informacion publicada por el autor de la cuantizacion es escasa: no se detallan arquitectura interna, datos de entrenamiento ni resultados de benchmarks. La model card se limita a listar los ficheros GGUF disponibles, sus tamanos y recomendaciones genericas de uso. Cualquier dato no confirmado se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer decoder-only, inferido del pipeline conversacional; no confirmado) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base Saidakmal/Ziyo-4B. Por el tamano (4.200 millones de parametros) y la etiqueta de pipeline conversacional, se trata con alta probabilidad de un transformer decoder-only, pero el autor no documenta la configuracion de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante como GQA o atencion lineal. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni el proceso de alineacion.

La unica informacion tecnica concreta procede de la cuantizacion: mradermacher indica que se han generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion. El repositorio ocupa 39,2 GB, lo que incluye todos los ficheros GGUF generados (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB).

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Soporte de los idiomas uzbeko e ingles, declarado en la model card.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades especificas de generacion de codigo o matematicas.

## Casos de uso

- Atencion al cliente en uzbeko: el modelo puede gestionar conversaciones multi-turno en un idioma con poca cobertura en modelos abiertos, desplegado en local con cuantizacion Q4_K_M (2,8 GB) sobre hardware modesto.
- Traduccion asistida uzbeko-ingles: al ser bilingue declarado, puede emplearse como base para tareas de traduccion o reformulacion entre ambos idiomas, aunque sin garantias de calidad sin evaluacion previa.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso, algo util para validar ideas antes de invertir en modelos mayores.
- Despliegue en entornos sin conectividad: el formato GGUF y los tamanos reducidos (desde 2,1 GB en Q2_K) permiten ejecutar el modelo en portatiles o dispositivos de borde para aplicaciones offline.
- Investigacion linguistica sobre uzbeko: util para experimentos de procesamiento de lenguaje natural en un idioma de bajos recursos, comparando comportamiento entre cuantizaciones.
- Educacion y demos interactivas: el modelo cabe en GPU de consumo, lo que facilita montar demostraciones docentes de inferencia local con llama.cpp u Ollama sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M (2,8 GB de pesos mas overhead de contexto), 4-5 GB con Q8_0 (4,6 GB) y 9-10 GB con f16 (8,5 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060 o superiores para Q5/Q6; RTX 4090 o A100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 6 GB o mas puede ejecutar las cuantizaciones recomendadas (Q4_K_S, Q4_K_M).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ziyo-4B-GGUF | 4.200 M | no disponible | uz, en | Apache 2.0 | GGUF |
| Qwen2.5-3B | 3.100 M | 32.768 tokens | multilingue (incluye ingles) | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B | 3.200 M | 128.000 tokens | multilingue (8 idiomas oficiales) | Llama 3.2 Community License | safetensors, GGUF |
| Gemma-2-2B | 2.600 M | 8.192 tokens | multilingue | Gemma Terms of Use | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento de Ziyo-4B que permitan una comparacion cuantitativa. La principal diferencia frente a las alternativas es el soporte declarado de uzbeko, ausente en la mayoria de modelos de su tamano, y su licencia Apache 2.0, mas permisiva que las licencias comunitarias de Llama o Gemma.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en ninguna tarea, lo que desaconseja su uso en produccion sin evaluacion propia.
- Riesgo de alucinacion no caracterizado: al no documentarse el proceso de alineacion, se desconoce el grado de fiabilidad factual.
- Cobertura linguistica limitada: solo se declaran uzbeko e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto desconocido: sin dato de ventana de contexto, no se puede planificar su uso en tareas de documentos largos.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior.
- Sin cuantizaciones imatrix: el autor indica que no estan disponibles, lo que limita la calidad de las cuantizaciones pequenas frente a alternativas ponderadas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de evaluar sesgos y calidad antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema practicamente sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/Ziyo-4B-GGUF
- Modelo base: https://huggingface.co/Saidakmal/Ziyo-4B
- Pagina de resumen y descargas de mradermacher: https://hf.tst.eu/model#Ziyo-4B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

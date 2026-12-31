# chibubu/rhino

## Resumen

Rhino es un modelo de lenguaje multimodal de extremo a extremo con 9.371.787.666 parámetros (aproximadamente 9,4 mil millones), desarrollado por el usuario chibubu y publicado en Hugging Face bajo el identificador `chibubu/rhino`. Su rasgo diferencial es el soporte de streaming multimodal full-duplex: procesa de forma continua flujos de vídeo y audio mientras genera texto y voz de manera concurrente, lo que lo orienta a investigación sobre sincronización temporal entre modalidades (cross-modal temporal grounding) y comprensión audio-visual.

El modelo se distribuye con la librería `transformers` y código personalizado (`custom_code`), con pesos en `safetensors` y también en formato `onnx`; el repositorio ocupa 20,0 GB. Acepta entradas de texto, imagen, audio y vídeo, y produce salidas de texto y audio, por lo que su pipeline declarado en el Hub es `any-to-any`.

Es relevante ahora porque la mayoría de los modelos multimodales abiertos operan en modo por turnos (una entrada completa, una salida completa), mientras que Rhino apuesta por la inferencia continua en tiempo real, un patrón necesario para asistentes interactivos, robótica y análisis de vídeo en directo. La licencia Apache 2.0 facilita su reutilización, aunque el autor restringe explícitamente el uso previsto a investigación académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Minicpmo (etiqueta `minicpmo` en el Hub; modelo multimodal de extremo a extremo con codificadores de visión y audio y componente de streaming full-duplex) |
| Parametros totales | 9.371.787.666 (~9,4 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Rhino sigue la familia arquitectónica `minicpmo`, un diseño multimodal de extremo a extremo en el que un modelo de lenguaje actúa como núcleo y se combina con codificadores específicos de modalidad para visión, audio y vídeo. La model card destaca una capacidad poco común: streaming multimodal full-duplex, es decir, la entrada (vídeo y audio continuos) y la salida (texto y voz) se procesan y generan simultáneamente en lugar de seguir un esquema estrictamente secuencial por turnos.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones concretas en el mecanismo de atención o en el decodificador de audio. Tampoco se especifica el mecanismo exacto que permite el full-duplex (por ejemplo, si emplea un esquema de atención causal por bloques o una separación de canales de entrada y salida). Cualquier afirmación sobre estas cuestiones sería especulativa.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen, vídeo y audio.
- Salida de voz además de texto (generación de audio como modalidad de salida).
- Streaming multimodal full-duplex: procesamiento continuo de vídeo y audio con generación concurrente de texto y habla.
- Comprensión audio-visual: integración conjunta de pistas visuales y sonoras para razonamiento temporal y de contenido.
- Extracción de características multimodales (`feature-extraction` como una de las tareas declaradas).
- Sincronización temporal entre modalidades (cross-modal temporal grounding), según la descripción del autor.
- Soporte de `tool calling` / `function calling`: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- **Análisis de vídeo en directo para investigación:** al aceptar vídeo como entrada continua y emitir texto sincronizado en el tiempo, Rhino sirve para estudiar alineamiento temporal entre eventos visuales y descripciones generadas. Es adecuado porque combina ingesta de vídeo con generación simultánea, algo poco común en modelos abiertos.
- **Asistentes de conversación por voz full-duplex:** el modelo puede recibir audio y emitir voz y texto al mismo tiempo, lo que permite experimentar con interacción hablada de baja latencia en la que no hay que esperar a que termine el turno del usuario. Es adecuado para prototipos de asistente en investigación.
- **Investigación en grounding audio-visual:** para tareas de localización temporal de objetos, sonidos o eventos en vídeo, la arquitectura multimodal de extremo a extremo permite entrenar y evaluar modelos que relacionan marcas de tiempo visuales con pistas sonoras.
- **Análisis de contenido audiovisual para etiquetado académico:** dado que acepta vídeo y audio conjuntamente, puede emplearse en estudios de clasificación y descripción de contenido con contexto auditivo, algo que modelos solo de texto o solo de imagen no cubren.
- **Pipelines de extracción de características multimodales:** la tarea `feature-extraction` declarada permite usar Rhino como extractor de embeddings sobre vídeo, audio e imagen para indexación o clustering en proyectos de investigación.
- **Experimentos de streaming continuo en robótica o entornos simulados:** el modo full-duplex lo hace candidato para escenarios en los que un agente debe reaccionar a flujos sensoriales continuos mientras produce salida textual o hablada, siempre que el proyecto se encuadre en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** con ~9,4 mil millones de parámetros, en `bfloat16`/`fp16` se requiere del orden de 18-19 GB solo para pesos, más memoria para el codificador de visión, el codificador y decodificador de audio, el búfer de streaming y las cachés de atención. En cuantización de 8 bits se estima ~9-10 GB de pesos; en 4 bits, ~5-6 GB. Estas cifras son estimaciones razonadas a partir del tamaño declarado, no datos oficiales.
- **GPU recomendadas:** una A100 40 GB o H100 garantizan margen para streaming full-duplex con vídeo y audio concurrentes; una A100 80 GB permite mayor longitud de contexto y lotes mayores.
- **GPU de consumo:** el modelo probablemente no cabe en VRAM con precisión original en tarjetas de 24 GB (RTX 4090) una vez añadidos los codificadores y los búferes de streaming; con cuantización de 8 o 4 bits y carga secuencial de modalidades sería viable, aunque no hay confirmación oficial.
- **Opciones de despliegue:** `transformers` con `trust_remote_code` (requerido por `custom_code`); existe distribución en ONNX, lo que abre la puerta a ONNX Runtime. No hay información sobre soporte en vLLM, TGI, llama.cpp u Ollama.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de alternativas concretas que permitan una comparación rigurosa. Los modelos de la misma familia (`minicpmo`) y las propuestas de streaming multimodal full-duplex no están identificados con nombre ni cifras en el material disponible, por lo que la comparativa se declara no disponible.

## Limitaciones y advertencias

- **Uso previsto restringido a investigación:** la model card indica explícitamente que el modelo está destinado a investigación académica sobre razonamiento temporal multimodal, análisis de atención entre modalidades y modelado de lenguaje audio-visual. Aunque la licencia es Apache 2.0, el autor no declara aptitud para uso en producción.
- **Riesgo de alucinación:** no hay evaluación publicada; los modelos multimodales de este tamaño tienden a generar descripciones plausibles pero incorrectas, especialmente con audio y vídeo de baja calidad o ante contenido ambiguo.
- **Sesgos conocidos:** no disponibles; no se documentan sesgos ni evaluación de robustez.
- **Idiomas:** el campo de idiomas del Hub está vacío y la model card no especifica cobertura lingüística, lo que impide asumir soporte de castellano.
- **Longitud de contexto:** no disponible, lo que dificulta planificar cargas de trabajo con flujos de vídeo o audio largos.
- **Dependencia de código personalizado:** requiere `trust_remote_code` y la librería `transformers`, con el riesgo de ejecución de código remoto en entornos de producción.
- **Numeración de versionado y mantenimiento:** el modelo tiene 53 descargas y 1 "like", fue creado el 28 de octubre de 2026 y actualizado el 29 de diciembre de 2026; es un artefacto de investigación con trazabilidad escasa y sin garantías de mantenimiento.
- **Cuantizaciones no oficiales:** al no publicarse variantes cuantizadas, cualquier GGUF o GPTQ disponible procedería de terceros y sin validación documentada.

## Enlaces

- Hugging Face: https://huggingface.co/chibubu/rhino
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.

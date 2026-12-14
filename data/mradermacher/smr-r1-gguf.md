# mradermacher/SMR-R1-GGUF

## Resumen

SMR-R1-GGUF es la version cuantizada en formato GGUF del modelo SMR-R1, desarrollado originalmente por el usuario mrlijun y publicado en el Hub como `mrlijun/SMR-R1`. Esta variante la ha generado mradermacher, un conocido creador de cuantizaciones estaticas para la comunidad de llama.cpp y Ollama. El modelo esta etiquetado para tareas medicas, extraccion de informacion, aprendizaje por refuerzo y respuesta visual a preguntas (VQA), y esta entrenado exclusivamente en ingles.

El modelo base cuenta con aproximadamente 7.610 millones de parametros (7,6 B), lo que lo situa en la categoria de modelos de tamano medio aptos para inferencia en hardware de consumo. La informacion disponible no detalla la arquitectura interna ni la longitud de contexto del modelo original, aunque por el tamano y la nomenclatura (sufijo R1) es plausible que se trate de un transformer derivado de la familia Qwen2.5, si bien esto no esta confirmado en la documentacion proporcionada.

La relevancia de esta ficha radica en que ofrece una via practica de ejecutar un modelo especializado en dominio medico y razonamiento sobre hardware modesto, gracias a la disponibilidad de cuantizaciones desde Q2_K (3,1 GB) hasta f16 (15,3 GB). El repositorio acumula 280 descargas y no tiene likes, lo que sugiere un modelo de nicho con adopcion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun metadatos de transformers) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo base `mrlijun/SMR-R1`. Los metadatos del Hub lo etiquetan como `transformers` y las etiquetas de la model card mencionan "Reinforcement Learning", lo que sugiere que el entrenamiento incluyo tecnicas de aprendizaje por refuerzo (posiblemente RLHF o variantes de RL para razonamiento), aunque no se detalla el algoritmo ni la composicion del dataset. Tampoco se indica el numero de tokens de entrenamiento ni si hubo fases de DPO o SFT.

Las etiquetas "medical", "Information Extraction" y "Visual Question Answering" apuntan a un modelo afinado para tareas de dominio sanitario y extraccion estructurada de informacion, potencialmente con capacidades multimodales para VQA. No obstante, al tratarse de una cuantizacion GGUF de un modelo de 7,6 B, es probable que las capacidades de vision no esten preservadas en este formato, ya que las cuantizaciones GGUF estandar de llama.cpp se centran en el decodificador de texto. Esta es una inferencia razonable pero no confirmada por la documentacion.

La cuantizacion la ha realizado mradermacher con su pipeline habitual (convert_type: hf, quantize_version: 2), e incluye variantes estaticas. Existe una version con cuantizacion ponderada/imatrix en el repositorio `mradermacher/SMR-R1-i1-GGUF`, que el autor recomienda para mayor calidad a igual tamano.

## Capacidades

- Generacion de texto en ingles, con enfasis en dominio medico y extraccion de informacion.
- Razonamiento multi-paso, presumiblemente derivado del entrenamiento con refuerzo (sufijo R1).
- Extraccion de informacion estructurada (entidades, relaciones, datos clinicos) segun la etiqueta "Information Extraction".
- Respuesta visual a preguntas (VQA) segun la etiqueta del modelo base; su disponibilidad en formato GGUF no esta confirmada.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no confirmado; no se mencionan etiquetas think en la documentacion.

## Casos de uso

- Extraccion de informacion clinica: procesar notas de alta hospitalaria o informes en ingles para extraer diagnosticos, medicaciones y procedimientos en formato estructurado, aprovechando la etiqueta "Information Extraction" y el enfasis medico del modelo.
- Asistente de documentacion medica: resumir articulos o guias clinicas en ingles y responder preguntas de seguimiento en conversaciones multi-turno, gracias a la tag `conversational`.
- Prototipado de pipelines de NLP sanitario en local: ejecutar el modelo en una estacion de trabajo con GPU de consumo usando la cuantizacion Q4_K_M (4,8 GB) para validar flujos de extraccion antes de escalar a modelos mayores.
- Educacion y formacion medica: generar explicaciones y preguntas de repaso sobre conceptos clinicos en ingles, con la advertencia de que no sustituye la supervision profesional.
- Investigacion en RL aplicado a dominio medico: servir como punto de partida o baseline para estudiar el efecto del entrenamiento con refuerzo en tareas de extraccion de informacion, dado que el modelo base se etiqueta con "Reinforcement Learning".
- Despliegue en entornos con recursos limitados: usar Q2_K (3,1 GB) o Q3_K_S (3,6 GB) en CPUs o GPUs con poca VRAM para tareas de clasificacion y extraccion por lotes donde la latencia no es critica.
- Analisis de cuestionarios visuales medicos: si la capacidad VQA se conserva en el modelo base, podria emplearse para responder preguntas sobre imagenes medicas; conviene verificar esta capacidad en la version GGUF antes de integrarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 7,6 B en GGUF):
  - Q2_K: ~3,1 GB de pesos, ~4 GB de VRAM total con overhead.
  - Q4_K_M: ~4,8 GB de pesos, ~6 GB de VRAM total; recomendado por el autor como rapido y de buena calidad.
  - Q6_K: ~6,4 GB de pesos, ~7,5 GB de VRAM total.
  - Q8_0: ~8,2 GB de pesos, ~9,5 GB de VRAM total.
  - f16: ~15,3 GB de pesos, ~16 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (con Q4_K_S) hasta una RTX 4090 (con f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMR-R1-GGUF (este) | ~7,6 B | no disponible | apache-2.0 | GGUF | Enfocado en dominio medico y extraccion de informacion; solo ingles |
| Qwen2.5-7B-Instruct | ~7,6 B | 32 K (segun documentacion publica de Qwen) | apache-2.0 | safetensors, GGUF | Proposito general, multilingue, ampliamente soportado |
| Mistral-7B-Instruct | ~7,2 B | 32 K (segun documentacion publica de Mistral) | apache-2.0 | safetensors, GGUF | Proposito general, buena comunidad y tooling |
| Llama-3.1-8B-Instruct | ~8 B | 128 K (segun documentacion publica de Meta) | Llama 3.1 Community License | safetensors, GGUF | Proposito general, contexto largo, licencia con restricciones |

Nota: los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. No hay datos de rendimiento comparativo para SMR-R1.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Dominio medico: riesgo elevado de alucinacion en contenido clinico; no debe usarse como sustituto de criterio profesional ni para decisiones diagnosticas sin supervision humana.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- La capacidad VQA puede no estar disponible en el formato GGUF; conviene verificarla empiricamente.
- Adopcion muy baja (280 descargas, 0 likes) y documentacion escasa: no hay informacion sobre sesgos, dataset de entrenamiento ni evaluaciones de seguridad.
- Licencia apache-2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas; conviene revisar `mrlijun/SMR-R1` antes de desplegar en produccion.
- El repositorio ocupa 68,1 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el razonamiento y la extraccion de informacion; se recomienda Q4_K_M o superior para tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SMR-R1-GGUF
- Modelo base: https://huggingface.co/mrlijun/SMR-R1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/SMR-R1-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#SMR-R1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

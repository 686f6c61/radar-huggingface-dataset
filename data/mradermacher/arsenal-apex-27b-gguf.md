# mradermacher/Arsenal-Apex-27B-GGUF

## Resumen

Arsenal-Apex-27B-GGUF es la distribucion en formato GGUF del modelo Arsenal-Apex-27B, un modelo de lenguaje de aproximadamente 26.900 millones de parametros publicado por dframes44 y cuantizado por mradermacher. El modelo esta etiquetado por sus autores como especializado en ciberseguridad y como "abliterated", termino que designa modelos a los que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante peticiones sensibles. Esta orientado a conversacion en ingles y se distribuye bajo licencia Apache 2.0.

El repositorio contiene unicamente pesos cuantizados estaticos en formato GGUF, en once variantes que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), pensadas para su uso con llama.cpp y derivados como Ollama o LM Studio. No se incluyen pesos en safetensors ni informacion sobre la arquitectura interna, el dataset de entrenamiento, la longitud de contexto o los resultados de evaluacion, mas alla de los metadatos basicos de Hugging Face.

Su relevancia practica es limitada pero concreta: ofrece una via de despliegue local de un modelo de ~27B con enfoque en seguridad ofensiva y defensiva, sin las restricciones de rechazo habituales de los modelos alineados de forma convencional. Es un modelo de nicho, sin traccion en la comunidad (cero descargas en el momento de la consulta), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base dframes44/Arsenal-Apex-27B; no documentada) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizaciones estaticas; sin safetensors en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base dframes44/Arsenal-Apex-27B: la model card del repositorio GGUF no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de capas, dimensiones ocultas o mecanismo de atencion. El recuento de parametros (26,9B) es coherente con un transformer denso de escala ~27B, pero es una inferencia, no un dato confirmado.

Tampoco se documentan los datos de entrenamiento: no hay cifras de tokens, composicion del dataset, ni confirmacion de si se aplicaron etapas de RLHF, DPO o ajuste supervisado. La unica informacion tecnica relevante es la etiqueta "abliterated", que implica que el modelo base fue modificado mediante ablacion de direcciones en el espacio de activaciones para eliminar comportamientos de rechazo, y la etiqueta "cybersecurity", que sugiere un ajuste fino orientado a tareas de seguridad. Las cuantizaciones son estaticas (sin imatrix), segun indica el propio cuantizador.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Enfoque declarado en ciberseguridad: el autor lo etiqueta para tareas de seguridad, aunque no se detalla que tipo de tareas concretas cubre.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que los modelos alineados de forma estandar, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Analisis de superficies de ataque en laboratorio: el modelo puede ayudar a redactar y revisar informes de reconocimiento, enumeracion de servicios y correlacion de hallazgos en entornos controlados, aprovechando su ajuste orientado a ciberseguridad.
- Formacion y concienciacion en seguridad: generacion de escenarios de phishing simulado y material didactico para ejercicios internos de red team, con la ventaja de que el comportamiento abliterated reduce las negativas ante contenido sensible formativo.
- Redaccion de reglas de deteccion: apoyo en la creacion de reglas Sigma, YARA o Suricata a partir de descripciones de tecnicas MITRE ATT&CK, tarea para la que un modelo con sesgo hacia seguridad suele responder con mayor especificidad.
- Asistente local de analisis de logs: despliegue en una maquina aislada (air-gapped) mediante llama.cpp u Ollama con la cuantizacion Q4_K_M (16,8 GB), procesando extractos de logs y proponiendo hipotesis de incidente sin enviar datos a la nube.
- Pentesting asistido en entornos autorizados: generacion de borradores de comandos y explicaciones de tecnicas ofensivas para profesionales con autorizacion expresa, aprovechando la ausencia de rechazos del ajuste abliterated.
- Investigacion sobre alineacion y seguridad de modelos: uso del modelo como caso de estudio de las tecnicas de ablacion, comparando su tasa de rechazo y calidad de respuesta frente al modelo base sin abliterar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF y overhead de contexto):
  - Q2_K: ~12 GB
  - Q3_K_M: ~14-15 GB
  - IQ4_XS / Q4_K_S: ~16-17 GB
  - Q4_K_M: ~17-18 GB
  - Q5_K_M: ~20 GB
  - Q6_K: ~23 GB
  - Q8_0: ~29-30 GB
- GPU recomendadas: para Q8_0 o Q6_K, una A100 40 GB, H100 o RTX 6000 Ada; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 deja margen suficiente para contexto amplio.
- Cabe en GPU de consumo: si. Las cuantizaciones Q4_K_S y Q4_K_M (15,7 y 16,8 GB) caben en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, justo) y en graficas de 24 GB con holgura. Q2_K y Q3_K_S caben en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para este repositorio (no incluye safetensors), aunque podrian usarse cargando el modelo base.
- Latencia y throughput: no disponibles. Como referencia orientativa, un modelo denso de ~27B en Q4_K_M sobre una RTX 4090 suele moverse en el orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arsenal-Apex-27B-GGUF | ~26,9B | no disponible | Ciberseguridad, abliterated | Apache 2.0 | GGUF en HF |
| Modelos abliterated de ~27B (p. ej. variantes de Qwen o Gemma abliteradas) | ~27B | variable segun base | Sin rechazos, uso general | variable (a menudo Apache 2.0 o similar) | GGUF y safetensors en HF |
| Modelos de ciberseguridad de ~7-13B (p. ej. WhiteRabbitNeo y similares) | 7-13B | variable | Seguridad ofensiva/defensiva | variable | GGUF en HF |

No se dispone de datos de rendimiento del modelo ni de comparaciones directas publicadas, por lo que la comparativa se limita a parametros, licencia y formato. La ventaja principal frente a alternativas de 7-13B es el mayor tamano, que suele traducirse en mejor calidad de razonamiento; la desventaja es el coste de hardware y la falta total de documentacion y evaluacion.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay datos de arquitectura, contexto, entrenamiento ni evaluacion, lo que impide estimar su calidad de forma fundamentada.
- Comportamiento abliterated: el modelo ha sido modificado para reducir rechazos, lo que implica que puede generar contenido danino, instrucciones de ataque o material sensible sin filtros. No es apto para despliegues orientados al publico sin moderacion externa.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no hay evidencia de su fiabilidad; en tareas de seguridad, una alucinacion puede traducirse en comandos o reglas incorrectas con impacto real.
- Solo ingles declarado: el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni asume responsabilidad por el uso del modelo; el cumplimiento legal del uso ofensivo recae en el usuario.
- Sin traccion en la comunidad (cero descargas, un like): no hay retroalimentacion, issues ni casos de exito documentados.
- Cuantizaciones estaticas sin imatrix: la calidad en las variantes de baja precision (Q2_K, Q3_K_S) puede degradarse mas que en cuantizaciones ponderadas.
- Fecha de creacion futura en los metadatos (2026-12-03): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arsenal-Apex-27B-GGUF
- Modelo base: https://huggingface.co/dframes44/Arsenal-Apex-27B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Arsenal-Apex-27B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests

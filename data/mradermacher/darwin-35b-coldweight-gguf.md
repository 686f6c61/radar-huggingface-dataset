# mradermacher/Darwin-35B-ColdWeight-GGUF

## Resumen

Darwin-35B-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench, orientado a razonamiento, modo thinking y despliegue on-premise en entornos de IA soberana. Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo y en infraestructuras locales sin GPU de datacenter. El modelo base cuenta con 34.660.610.688 parametros totales (aproximadamente 35B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicacion radica en la combinacion de tres factores: una arquitectura MoE que reduce el coste computacional por token al activar solo una fraccion de los expertos, un conjunto amplio de cuantizaciones GGUF (desde Q2_K hasta Q8_0) que cubren desde 13 GB hasta 37 GB de peso en disco, y un enfoque declarado de retrieval-augmented y sovereign-ai pensado para despliegues controlados por la organizacion. El modelo esta etiquetado para ingles y multilingue, con coreano mencionado explicitamente en los metadatos de idioma.

Esta ficha documenta exclusivamente la version GGUF cuantizada por mradermacher a partir del modelo base FINAL-Bench/Darwin-35B-ColdWeight. No se dispone de informacion publica sobre el proceso de entrenamiento, la composicion del dataset ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts, segun las etiquetas declaradas en la model card (moe, mixture-of-experts). No se especifica en la informacion disponible el numero de expertos, el numero de expertos activos por token, el numero de capas, la dimension oculta ni el mecanismo de enrutamiento. Tampoco se detalla la longitud de contexto nativa ni el esquema de atencion (si emplea atencion lineal, sliding window o atencion completa).

En cuanto al entrenamiento, la model card no proporciona datos sobre el volumen de tokens, la composicion del corpus, el uso de RLHF, DPO u otras tecnicas de alineacion. Las etiquetas indican un enfasis en razonamiento (reasoning, thinking), retrieval-augmented y despliegue on-prem, pero no se aportan detalles tecnicos sobre como se implementan estas capacidades. La cuantizacion GGUF ha sido realizada por mradermacher con la herramienta estandar de conversion a partir del modelo en transformers, y existe una variante con imatrix en el repositorio mradermacher/Darwin-35B-ColdWeight-i1-GGUF para quienes necesiten cuantizaciones ponderadas de mayor calidad.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas, con soporte declarado de multilingue y mencion explicita de coreano.
- Razonamiento y modo thinking: el modelo esta etiquetado para reasoning y thinking, lo que sugiere la presencia de etiquetas think en las respuestas, aunque no se documenta el formato exacto.
- Arquitectura MoE: activa solo una parte de los parametros por token, lo que reduce el coste de inferencia respecto a un modelo denso de 35B.
- Orientacion a retrieval-augmented: etiqueta que indica un diseno o entrenamiento orientado a integrarse con pipelines de recuperacion de informacion.
- Despliegue on-premise y sovereign-ai: pensado para ejecucion local controlada por la organizacion, sin dependencia de APIs externas.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con APIs compatibles con el estandar de Hugging Face.
- Capacidades de tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en local para equipos de investigacion: el modelo puede desplegarse en infraestructura propia mediante llama.cpp u Ollama, permitiendo a investigadores experimentar con un MoE de 35B sin enviar datos a servicios externos, lo que encaja con la etiqueta sovereign-ai.
- Generacion de codigo y analisis tecnico en entornos air-gapped: al distribuirse en GGUF y con licencia Apache 2.0, puede integrarse en estaciones de trabajo sin conexion para tareas de generacion y revision de codigo, siempre que se valide su calidad en el dominio concreto.
- Procesamiento de documentacion multilingue: con soporte declarado de ingles, coreano y multilingue, resulta adecuado para resumir y extraer informacion de corpus que combinen estos idiomas en organizaciones con presencia en Asia Oriental.
- Pipeline de retrieval-augmented generation (RAG): la etiqueta retrieval-augmented sugiere que el modelo esta pensado para combinarse con un recuperador; se usaria como generador final en un sistema RAG on-premise sobre bases documentales internas.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (20,0 GB) y Q4_K_M (21,3 GB) caben en GPUs con 24 GB de VRAM, como la RTX 4090, permitiendo prototipado local de asistentes conversacionales.
- Evaluacion comparativa de modelos MoE: util para investigadores que necesiten comparar el comportamiento de un MoE de 35B frente a modelos densos de tamano similar en tareas de razonamiento, usando las distintas cuantizaciones para estudiar el impacto de la precision en la calidad.
- Servicio de atencion al cliente con contexto controlado: si se confirma una ventana de contexto suficiente (dato no disponible), podria gestionar conversaciones multi-turno en ingles en entornos donde la soberania del dato sea requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (peso en disco, mas overhead de contexto y KV cache):
  - Q2_K: 13,0 GB
  - Q3_K_S: 15,3 GB
  - Q3_K_M: 16,9 GB
  - Q3_K_L: 18,2 GB
  - IQ4_XS: 19,0 GB
  - Q4_K_S: 20,0 GB (recomendada por el autor como rapida)
  - Q4_K_M: 21,3 GB (recomendada por el autor como rapida)
  - Q5_K_S: 24,1 GB
  - Q5_K_M: 24,8 GB
  - Q6_K: 28,6 GB
  - Q8_0: 37,0 GB
- GPU recomendadas: para Q4_K_M y Q4_K_S, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en VRAM para los pesos, aunque el contexto adicional puede requerir offloading. Para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en el rango Q2_K a Q4_K_M para GPUs de 16-24 GB; las cuantizaciones Q5 y superiores requieren 24 GB o mas y pueden necesitar offloading parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Tambien puede servirse mediante vLLM o TGI si se convierte o se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Al ser un MoE, el throughput depende del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Darwin-35B-ColdWeight (este) | ~35B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque reasoning, on-prem, sovereign-ai |
| Modelos MoE de ~30-40B de la familia Mixtral | ~47B (MoE) | 32k (tipico) | Apache 2.0 | safetensors, GGUF | Referencia habitual en MoE abiertos; datos de contexto y benchmarks no verificados en esta ficha |
| Modelos densos de ~30-35B | ~30-35B | variable | variable | safetensors, GGUF | Mayor coste por token al activar todos los parametros |

No se dispone de datos de benchmarks del modelo en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato. No se confirma el numero de parametros activos ni la longitud de contexto, lo que impide una comparacion cuantitativa rigurosa con alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible verificar la calidad del modelo en tareas de razonamiento, codigo o matematicas.
- No se documenta el numero de parametros activos ni el esquema de enrutamiento del MoE, lo que impide estimar con precision el coste real de inferencia.
- La longitud de contexto no esta disponible; no debe asumirse una ventana larga sin verificacion previa.
- Los idiomas declarados son ingles, coreano y multilingue, pero no se especifica el nivel de competencia en castellano ni en otros idiomas; se recomienda evaluacion previa.
- Riesgo de alucinacion inherente a los modelos generativos; no hay informacion sobre el proceso de alineacion (RLHF/DPO) que permita calibrar este riesgo.
- La cuantizacion Q3_K_M esta marcada por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base es de FINAL-Bench y no se detallan posibles restricciones adicionales en la model card original, que no esta incluida en la informacion proporcionada.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026, lo que sugiere una adopcion comunitaria limitada y poca validacion externa.
- No se confirma soporte de tool calling, agentes o vision; no deben asumirse estas capacidades sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Darwin-35B-ColdWeight-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

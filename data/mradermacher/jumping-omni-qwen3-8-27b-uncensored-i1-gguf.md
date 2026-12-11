# mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, publicada por el usuario mradermacher. El modelo base, alojado por master-is-six, es una variante "uncensored" (sin los habituales filtros de rechazo alineados) construida presumiblemente sobre una arquitectura de la familia Qwen3, con 27.320.697.856 parametros totales segun los datos de safetensors. El repositorio ocupa 40,2 GB e incluye un conjunto amplio de cuantizaciones generadas con el metodo de imatrix (importance matrix).

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de cuantizacion, no de un modelo original, y su proposito es permitir la ejecucion del modelo base en hardware con menos memoria mediante llama.cpp y derivados. El autor no aporta model card descriptiva propia: el README solo contiene metadatos tecnicos del proceso de cuantizacion (version de quantize, tipo de conversion, lista de quants generados). No hay informacion publicada sobre datos de entrenamiento, licencia, idiomas o evaluaciones.

Por tanto, esta ficha documenta lo que se puede verificar objetivamente (parametros, formatos de cuantizacion disponibles, tamano del repo) y marca explicitamente como "no disponible" todo lo demas. Cualquier evaluacion de capacidades, sesgos o rendimiento debe remitirse al modelo base original, cuya model card no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer de la familia Qwen3, sin confirmar) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 40,2 GB |
| Metodo de cuantizacion | imatrix (importance matrix), quantize_version 2 |
| Conversion | hf (convert_type: hf) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre ("Qwen3.8-27B") cabe inferir una base de la familia Qwen3 con aproximadamente 27 000 millones de parametros, pero no se confirma el tipo de atencion, la presencia de capas MoE, ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF, DPO u otras tecnicas de alineacion. El calificativo "Uncensored" sugiere que el autor del modelo base elimino o redujo los mecanismos de rechazo, pero el procedimiento concreto no se detalla.

Lo unico verificable es el proceso de cuantizacion aplicado por mradermacher: se generaron cuantizaciones ponderadas con importance matrix (imatrix) a partir del modelo en safetensors del autor master-is-six, usando la version 2 del pipeline de quantize y el tipo de conversion "hf". El repositorio incluye un espectro muy amplio de niveles, desde IQ1_S e IQ1_M (los mas agresivos, con perdida notable de calidad) hasta Q6_K (practicamente sin perdida perceptible). No se indica si se excluyo el proyector multimodal (skip_mmproj), por lo que no se puede confirmar si el modelo conserva capacidades de vision.

## Capacidades

- Generacion de texto conversacional: la unica capacidad confirmada por los tags del repositorio ("conversational", "endpoints_compatible").
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el artefacto puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Razonamiento, codigo y matematicas: no disponible (no documentado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Vision, audio u otras modalidades: no disponible; el nombre "Omni" sugiere multimodalidad, pero no se confirma ni se detalla.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~27B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos completos en fp16.
- Experimentacion con modelos sin filtros de rechazo: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar estas cuantizaciones para iterar rapidamente sin necesidad de infraestructura de datacenter.
- Prototipado de asistentes conversacionales: el tag "conversational" y la compatibilidad con endpoints permiten montar un servidor de chat local (por ejemplo, con llama-server) para pruebas de UX antes de invertir en inferencia a gran escala.
- Evaluacion comparativa de niveles de cuantizacion: al ofrecer desde IQ1 hasta Q6_K, el repositorio sirve para medir el impacto de la cuantizacion en la calidad de salida sobre una misma base, util en trabajos de compresion de modelos.
- Entornos con memoria muy limitada: las variantes IQ2 e IQ3 permiten cargar el modelo en equipos con 8-12 GB de VRAM, a costa de una degradacion de calidad que debe validarse por caso de uso.
- Pipelines de generacion de texto por lotes en CPU: las cuantizaciones Q4_0 y Q4_K_S son adecuadas para inferencia en CPU con llama.cpp cuando no hay GPU disponible y el throughput no es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun nivel de cuantizacion y overhead de contexto): IQ1/IQ2 en torno a 7-9 GB; IQ3/Q3_K en torno a 11-13 GB; Q4_K_M en torno a 15-17 GB; Q5_K_M en torno a 18-20 GB; Q6_K en torno a 21-23 GB. Son estimaciones derivadas del numero de parametros y del tamano del repo; no las publica el autor.
- GPU recomendadas: para Q4_K_M y superiores, RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB). Para IQ2/IQ3, GPUs de 12-16 GB como RTX 4070 Ti Super o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para cuantizaciones medias y altas, y en GPUs de 12-16 GB para las bajas.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no consumen GGUF de forma nativa para este tipo de artefacto, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware, del nivel de cuantizacion y de la longitud de contexto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base (master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored) antes de cualquier despliegue en produccion.
- Modelo "uncensored": la ausencia de filtros de rechazo implica mayor riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion externa en aplicaciones de cara al publico.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no hay evidencia sobre la fiabilidad factual.
- Cuantizaciones agresivas (IQ1, IQ2): degradacion de calidad significativa; no recomendadas para tareas que exijan precision (codigo, matematicas, extraccion de datos).
- Idiomas y contexto: no documentados; no asumir soporte multilingue ni una ventana de contexto concreta sin verificar el modelo base.
- Artefacto de cuantizacion: los posibles errores introducidos por el proceso de cuantizacion no son responsabilidad del autor original; conviene validar contra el modelo en safetensors.
- Repositorio sin descargas ni likes en el momento de la consulta: sin validacion comunitaria, la calidad del artefacto no esta contrastada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.8-27B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher

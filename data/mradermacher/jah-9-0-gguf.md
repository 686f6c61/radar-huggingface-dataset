# mradermacher/Jah-9.0-GGUF

## Resumen

Jah-9.0 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por RMDWLLC, orientado especificamente a ciberseguridad, generacion de codigo, uso de herramientas (tool-use) y flujos agenticos. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher a partir de los pesos originales publicados en RMDWLLC/Jah-9.0, lo que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 26.070 millones de parametros totales (segun los pesos en safetensors del repositorio), lo que lo situa en la categoria de modelos de ~26B. Al tratarse de una arquitectura MoE, solo una fraccion de esos parametros se activa por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. La informacion disponible no detalla el numero exacto de parametros activos ni la longitud de contexto.

La relevancia de esta ficha radica en que la cuantizacion GGUF abre el modelo a despliegues locales y en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo base, que permite uso comercial sin restricciones adicionales. No obstante, la documentacion publicada es muy escasa: no se han publicado benchmarks, detalles de entrenamiento ni especificaciones completas de arquitectura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 26.070.385.152 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que Jah-9.0 emplea una arquitectura de tipo Mixture of Experts (MoE), segun las etiquetas de la model card. No se especifican el numero de expertos, el numero de parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. Tampoco se documenta si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La model card del repositorio de cuantizacion (mradermacher/Jah-9.0-GGUF) no incluye informacion sobre el proceso de entrenamiento del modelo base RMDWLLC/Jah-9.0. Los metadatos de la cuantizacion indican que se genero con quantize_version 2 y convert_type hf, y que se ofrecen cuantizaciones estaticas (sin imatrix/weighted). No se dispone de datos sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Especializacion declarada en ciberseguridad (analisis, asistencia en tareas de seguridad).
- Generacion y asistencia en codigo (etiqueta "coding").
- Soporte de tool calling / function calling (etiqueta "tool-use").
- Capacidades agenticas y razonamiento multi-paso (etiqueta "agentic").
- Soporte multimodal: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que sugiere capacidad de procesamiento de imagenes, aunque no se detalla el alcance.
- Capacidades multilingues limitadas al ingles segun los metadatos; no se confirma soporte de otros idiomas.

## Casos de uso

- Asistente de analisis de seguridad: el modelo puede ayudar a interpretar hallazgos de escaneos, redactar informes de vulnerabilidades y sugerir mitigaciones, aprovechando su especializacion declarada en ciberseguridad.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de CI/CD para autocompletar funciones, generar tests o revisar parches, gracias a su soporte de tool calling y su enfoque en coding.
- Agentes automatizados de respuesta a incidentes: su capacidad agentica y de uso de herramientas permite encadenar pasos (consulta de logs, ejecucion de comandos controlados, resumen de resultados) en entornos de operaciones de seguridad.
- Analisis de codigo y deteccion de patrones inseguros: puede revisar fragmentos de codigo y senalar practicas de riesgo, como parte de una revision estatica asistida.
- Asistencia en entornos de desarrollo local: al disponer de cuantizaciones GGUF desde 11 GB (Q2_K) hasta 27,9 GB (Q8_0), puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de autocompletado y chat tecnico.
- Automatizacion de tareas de documentacion tecnica: generacion de documentacion de APIs, runbooks de seguridad y guias operativas en ingles, con contexto conversacional multi-turno.
- Prototipado de agentes con tool-use: util para experimentar con arquitecturas de agentes que requieren llamadas a funciones externas, dada su orientacion explicita a tool-use y flujos agenticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB; Q3_K_M: ~13,8 GB; Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB; Q4_K_S: ~16,2 GB; Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB; Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - Suplementos multimodales: mmproj-Q8_0 (~0,4 GB), mmproj-f16 (~0,7 GB)
- GPU recomendadas: no disponible de forma oficial. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090, A10G); Q8_0 requiere ~28 GB y encaja en A100 40 GB, L40S o H100. Las cuantizaciones Q2_K a Q3_K_L pueden caber en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM para cuantizaciones Q4/Q5; las cuantizaciones Q2/Q3 pueden ejecutarse en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF. El repositorio esta etiquetado como "endpoints_compatible". Para el modelo base en safetensors se podria usar transformers o vLLM, aunque no se confirma soporte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (parametros activos, contexto) que permitan una comparacion rigurosa con alternativas. Se indica "no disponible" para evitar comparaciones sin base.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jah-9.0 (esta ficha) | ~26,07B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en ciberseguridad, coding y agentes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican modelos equivalentes con datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Documentacion muy escasa: no se publican benchmarks, detalles de entrenamiento, numero de parametros activos ni longitud de contexto, lo que dificulta evaluar su calidad real.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en ingles, puede presentar sesgos linguisticos y culturales propios de ese corpus.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir informacion incorrecta, especialmente en dominios tecnicos como ciberseguridad, donde los errores pueden tener consecuencias graves.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se recomienda verificar la licencia del modelo base RMDWLLC/Jah-9.0 por si difiere.
- Cuantizaciones estaticas: las versiones GGUF ofrecidas no incluyen imatrix/weighted quants, lo que puede suponer una perdida de calidad algo mayor en cuantizaciones bajas (Q2, Q3) frente a alternativas con imatrix.
- Uso en produccion: sin datos de benchmarks ni de robustez, no se recomienda su despliegue en produccion critica sin una evaluacion previa propia.
- Capacidad multimodal: la presencia de ficheros mmproj sugiere vision, pero no se documenta el alcance ni la calidad de esta capacidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jah-9.0-GGUF
- Modelo base: https://huggingface.co/RMDWLLC/Jah-9.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Jah-9.0-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

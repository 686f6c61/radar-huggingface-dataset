# mradermacher/Lunar-Memories-26B-A4B-GGUF

## Resumen

Lunar-Memories-26B-A4B-GGUF es la distribucion en formato GGUF del modelo Lunar-Memories-26B-A4B, un merge de modelos creado por el usuario Sorihon mediante mergekit. Esta version concreta ha sido generada por mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local, y esta pensada para su uso con llama.cpp, Ollama y otros runners compatibles con este formato.

El modelo base tiene 25.971.339.550 parametros totales segun los datos de safetensors, lo que lo situa en la categoria de 26B. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos, aunque esta informacion no se confirma de forma explicita en la model card disponible. Al tratarse de un merge, su comportamiento depende de los modelos originales combinados, que no se detallan en la informacion proporcionada.

La relevancia de esta publicacion radica en que ofrece el modelo en hasta once cuantizaciones distintas (desde Q2_K hasta Q8_0), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales. El repositorio acumula 1177 descargas, lo que indica un uso moderado dentro de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (merge de modelos via mergekit; nomenclatura A4B sugiere MoE con ~4B activos) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (probablemente ~4B segun la nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que es un merge creado con mergekit (etiquetas `mergekit` y `merge` en el repositorio), una herramienta que combina los pesos de varios modelos mediante tecnicas como SLERP, TIES o DARE. El sufijo "A4B" en el nombre es la convencion habitual para indicar modelos de mezcla de expertos con un numero determinado de parametros activos, lo que apunta a una arquitectura MoE con aproximadamente 4.000 millones de parametros activos por token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Al ser un merge, el modelo hereda las caracteristicas de sus componentes originales, pero estos no se especifican en la model card. Esta version GGUF es una conversion estatica del modelo original de Sorihon, realizada por mradermacher, sin informacion adicional sobre el proceso de cuantizacion mas alla de los tipos ofrecidos.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Compatible con endpoints de inferencia (`endpoints_compatible`), lo que facilita su despliegue en servicios gestionados.
- Al ser un modelo de 26B con presumible arquitectura MoE, se espera capacidad de razonamiento y generacion de codigo de nivel medio-alto, aunque no hay datos que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, gestionando conversaciones multi-turno gracias a su naturaleza conversacional y a las cuantizaciones ligeras (Q4_K_M, 17,3 GB).
- Prototipado rapido de aplicaciones de chat: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM, ideales para entornos de desarrollo y pruebas.
- Generacion de texto en pipelines offline: al ser un GGUF estatico, puede integrarse en flujos por lotes sin dependencia de APIs externas, procesando documentos en ingles con coste marginal cero.
- Experimentacion con merges de modelos: investigadores interesados en el efecto de las tecnicas de mergekit pueden comparar esta cuantizacion con el modelo base en safetensors para evaluar la degradacion por cuantizacion.
- Despliegue en entornos con restricciones de red: al poder ejecutarse completamente en local, es adecuado para organizaciones que no pueden enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes, lo que permite medir el impacto de cada tipo de cuantizacion en la calidad de salida para una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~11 GB, Q3_K_S ~13 GB, Q4_K_M ~17,5 GB, Q5_K_M ~20 GB, Q6_K ~23,5 GB, Q8_0 ~28 GB.
- GPU de consumo: las cuantizaciones Q2_K a Q4_K_S caben en tarjetas con 12-16 GB de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4080). Q4_K_M y Q5_K_S requieren 20-24 GB (RTX 3090, RTX 4090).
- GPU profesionales: A100 40GB, H100 80GB y L40S pueden ejecutar cualquier cuantizacion, incluida Q8_0, con margen para contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM (este ultimo con soporte GGUF limitado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lunar-Memories-26B-A4B-GGUF | ~26B (MoE, ~4B activos) | no disponible | no disponible | GGUF | Merge via mergekit, solo ingles |
| Modelos MoE de ~30B con ~3-4B activos | ~30B | variable | variable | safetensors/GGUF | Categoria similar, pero no se dispone de datos concretos del modelo comparable en la informacion proporcionada |
| Modelos densos de ~24-27B | ~24-27B | variable | variable | safetensors/GGUF | Mayor coste de inferencia por token al no ser MoE |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor del modelo base (Sorihon) antes de utilizarlo en produccion.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un merge sin documentacion detallada, se desconoce la composicion exacta de los modelos originales y los sesgos heredados.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La cuantizacion Q2_K y Q3_K_M pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar tareas que requieran ventanas largas.
- El repositorio tiene solo 1 like y 1177 descargas, lo que indica escasa validacion por parte de la comunidad.
- No se han publicado resultados de benchmarks que permitan verificar el rendimiento real del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lunar-Memories-26B-A4B-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

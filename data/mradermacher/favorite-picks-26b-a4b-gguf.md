# mradermacher/Favorite-Picks-26B-A4B-GGUF

## Resumen

Favorite-Picks-26B-A4B-GGUF es la coleccion de cuantizaciones GGUF estaticas del modelo Sorihon/Favorite-Picks-26B-A4B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 25.971.339.550 parametros totales, publicado por el usuario mradermacher. El modelo original se ha generado mediante tecnicas de fusion (merge) con mergekit, segun las etiquetas del repositorio, y esta orientado a conversacion en ingles.

La relevancia de esta ficha radica en que ofrece el modelo en formato GGUF listo para su ejecucion en llama.cpp, Ollama y otros motores compatibles, con once variantes de cuantizacion que cubren desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB). El sufijo A4B sugiere una arquitectura MoE con aproximadamente 4.000 millones de parametros activos, lo que permite un razonamiento de calidad cercana a un modelo denso de 26.000 millones con un coste computacional por token mucho menor.

El repositorio acumula 2.377 descargas y no dispone de licencia declarada ni de model card tecnica detallada en la informacion disponible, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo A4B y de los parametros totales; detalles de capas y atencion no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | Aproximadamente 4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (tambien existe el modelo base en formato transformers/Hugging Face) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Sorihon/Favorite-Picks-26B-A4B se ha creado mediante mergekit, una herramienta de fusion de modelos que combina pesos de varios modelos origen. El repositorio etiqueta el resultado como "merge" y "mergekit", pero no documenta que modelos se fusionaron, con que metodo (SLERP, TIES, DARE, passthrough, etc.) ni con que hiperparametros.

El nombre y el recuento de parametros apuntan a una arquitectura MoE con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, aunque la model card no aporta detalles sobre numero de expertos, top-k de enrutamiento, dimension del estado oculto ni longitud de contexto. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. No consta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta "endpoints_compatible".

## Casos de uso

- Asistente conversacional en ingles autoalojado: el modelo puede desplegarse con llama.cpp u Ollama en servidores propios para atender conversaciones en ingles sin depender de APIs externas, aprovechando su naturaleza MoE para reducir el coste por token.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,3 GB) permiten ejecutar el modelo en GPU de consumo de gama alta (24 GB de VRAM) para pruebas de concepto y evaluacion de calidad antes de invertir en infraestructura mayor.
- Generacion de texto por lotes en entornos con VRAM limitada: la variante Q2_K (10,9 GB) o Q3_K_S (12,6 GB) hace viable la inferencia en GPUs de 12-16 GB, aunque con perdida de calidad, para tareas de clasificacion, resumen o generacion de borradores.
- Fine-tuning y evaluacion de fusiones: al tratarse de un modelo resultante de mergekit, sirve como punto de partida para experimentar con nuevas fusiones o para comparar el efecto de distintas tecnicas de merge sobre el rendimiento.
- Servicio de chat con requisitos de privacidad: al ejecutarse localmente en formato GGUF, permite procesar conversaciones en ingles sin salida de datos a terceros, adecuado para entornos con requisitos de confidencialidad.
- Integracion en pipelines de inferencia compatibles con GGUF: el formato y las etiquetas de compatibilidad con endpoints facilitan su carga en motores como llama.cpp, Ollama o servidores compatibles con la API de OpenAI, lo que simplifica la sustitucion de backends en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,9 GB (Q2_K) y 27,7 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M (17,3 GB) se necesita una GPU de al menos 24 GB, como RTX 3090, RTX 4090, A6000 o L40S; para Q8_0 (27,7 GB) se recomienda A100 40 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_S, Q4_K_M o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles; al ser un MoE con aproximadamente 4B activos, se espera un throughput por token mas cercano a un modelo de 4B que a uno denso de 26B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base que permitan una comparativa rigurosa. A continuacion se comparan solo los datos verificables de disponibilidad y formato.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Favorite-Picks-26B-A4B-GGUF | ~26B totales (MoE, ~4B activos inferidos) | No disponible | No disponible | GGUF | Fusion mergekit, solo ingles |
| Sorihon/Favorite-Picks-26B-A4B | ~26B totales | No disponible | No disponible | Transformers/HF | Modelo base del anterior |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes para identificar comparables fiables |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, por lo que el uso comercial no puede darse por permitido sin consultar al autor del modelo base.
- Modelo resultante de una fusion: los merges con mergekit pueden heredar sesgos y comportamientos inconsistentes de los modelos origen, y no hay documentacion sobre que modelos se combinaron.
- Solo ingles: la etiqueta de idioma indica exclusivamente ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, por lo que debe asumirse el riesgo habitual de los modelos de lenguaje sin datos de benchmark.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar primero la configuracion del modelo base.
- Sin model card tecnica: faltan datos de entrenamiento, arquitectura detallada y evaluaciones, lo que dificulta la reproducibilidad y la auditoria.
- Cuantizaciones de baja precision: Q2_K y Q3_K degradan notablemente la calidad; la propia model card recomienda Q4_K_S o Q4_K_M como opciones rapidas y Q6_K/Q8_0 para maxima calidad.
- Repositorio de gran tamano (187,7 GB): la descarga de todas las variantes es costosa; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Favorite-Picks-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/

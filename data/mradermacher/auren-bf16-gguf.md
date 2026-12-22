# mradermacher/Auren-BF16-GGUF

## Resumen

Auren es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Zapdev-Labs, orientado a tareas de revision de seguridad (security-review) y conversacion general en ingles. El repositorio analizado, `mradermacher/Auren-BF16-GGUF`, es una coleccion de cuantizaciones GGUF derivadas del modelo base `Zapdev-Labs/Auren-BF16`, publicada por el usuario mradermacher para facilitar su ejecucion en entornos con llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 26.070.385.152 parametros totales segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~26B. La model card menciona etiquetas como `inkling-2`, `inkling2_loop` y `mixture-of-experts`, lo que sugiere una arquitectura MoE con algun mecanismo de bucle iterativo, aunque no se detallan parametros activos ni longitud de contexto. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de este repositorio radica en que ofrece cuantizaciones desde Q2_K (11 GB) hasta Q8_0 (27.9 GB), permitiendo desplegar un modelo de ~26B en GPUs de consumo con cuantizaciones agresivas, y en hardware profesional con cuantizaciones de mayor precision. Ademas, incluye ficheros mmproj (multi-modal supplement), lo que apunta a capacidades multimodales aunque no se especifican en detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) segun etiquetas; detalles no disponibles |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en BF16 |

## Arquitectura y entrenamiento

La informacion disponible indica que Auren es un modelo de tipo mixture-of-experts, con etiquetas que referencian `inkling-2` e `inkling2_loop`. No se proporcionan detalles sobre el numero de expertos, la dimension del modelo, el numero de capas, ni si el mecanismo `loop` implica un proceso iterativo de refinamiento o decodificacion. Tampoco se especifica la longitud de contexto nativa ni la ventana efectiva.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card del repositorio GGUF es una ficha de cuantizacion generada por mradermacher y no incluye detalles del entrenamiento del modelo original. La presencia de ficheros `mmproj` sugiere que el modelo base podria tener un componente multimodal (proyeccion de vision), pero no se documenta en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Revision de seguridad (etiqueta `security-review`), lo que sugiere uso en analisis de codigo o configuraciones desde una perspectiva de seguridad.
- Capacidades multimodales probables: el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16` como "multi-modal supplement", aunque no se detalla que modalidades cubre.
- Razonamiento multi-paso: la etiqueta `inkling2_loop` podria indicar soporte de razonamiento iterativo, pero no se confirma en la documentacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible.

## Casos de uso

- Revision de seguridad de codigo en pipelines CI/CD: el modelo esta etiquetado explicitamente para `security-review`, por lo que puede integrarse en flujos de analisis estatico asistido por LLM para detectar patrones inseguros en pull requests, usando la cuantizacion Q4_K_M (17.6 GB) en una GPU de 24 GB.
- Asistente conversacional en ingles para desarrolladores: con la etiqueta `conversational` y licencia Apache 2.0, puede desplegarse como chatbot interno en entornos corporativos sin restricciones de licencia comercial.
- Analisis de configuraciones y ficheros de infraestructura: el enfoque en security-review lo hace adecuado para revisar Dockerfiles, manifiestos de Kubernetes o ficheros de IaC en busca de malas practicas.
- Despliegue en hardware de consumo con cuantizacion Q2_K o Q3_K_S: con 11-12.7 GB, puede ejecutarse en GPUs como RTX 4080/4090 o incluso en equipos con 16 GB de VRAM usando offloading parcial, para tareas de revision de seguridad de baja latencia.
- Evaluacion de modelos MoE en investigacion: al ser un MoE de ~26B con cuantizaciones disponibles, sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE.
- Procesamiento multimodal (si se confirma el componente mmproj): analisis de capturas de pantalla o diagramas de arquitectura en contextos de revision de seguridad, cargando el fichero mmproj junto con el modelo principal en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~11 GB de pesos; ~12-13 GB de VRAM total con overhead de contexto.
  - Q3_K_S: ~12.7 GB; ~14 GB de VRAM.
  - Q4_K_M: ~17.6 GB; ~19-20 GB de VRAM.
  - Q5_K_M: ~20 GB; ~22 GB de VRAM.
  - Q6_K: ~23.6 GB; ~25-26 GB de VRAM.
  - Q8_0: ~27.9 GB; ~30 GB de VRAM.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB) para cuantizaciones hasta Q5_K_M; RTX 4080/4070 Ti (16 GB) para Q3_K_S o Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o Q5_K_S; en GPUs de 16 GB con Q3_K_S o Q2_K; en GPUs de 12 GB solo con Q2_K y contexto muy limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base (BF16) es compatible con transformers y, presumiblemente, vLLM/TGI aunque no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Auren que permitan una comparativa cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas MoE de tamano similar, marcando los datos no disponibles.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Auren (Zapdev-Labs) | ~26B | no disponible | no disponible | Apache 2.0 | BF16, GGUF |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen2-57B-A14B | ~57B | ~14B | 32K+ | Apache 2.0 (segun variante) | safetensors, GGUF |
| DeepSeek-MoE-16B | ~16.4B | ~2.8B | 4K | MIT/custom | safetensors |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks de Auren en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documentan parametros activos ni contexto, lo que dificulta estimar coste de inferencia y adecuacion a tareas de contexto largo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas de security-review, las falsas alarmas o los falsos negativos pueden tener consecuencias graves, por lo que se recomienda usar el modelo como asistente y no como unico filtro.
- La model card del repositorio GGUF es una ficha de cuantizacion generada automaticamente por mradermacher; no contiene informacion sobre sesgos, datos de entrenamiento ni evaluaciones.
- Aunque la licencia es Apache 2.0, el modelo base `Zapdev-Labs/Auren-BF16` deberia verificarse por separado para confirmar que no impone restricciones adicionales.
- El repositorio tiene 281 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad; para tareas de seguridad se recomienda Q4_K_M o superior.
- No se confirma el soporte de tool calling ni de modo thinking, por lo que no debe asumirse en integraciones de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Auren-BF16-GGUF
- Modelo base: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Auren-BF16-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Auren-BF16-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

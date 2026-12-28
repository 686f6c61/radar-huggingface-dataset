# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q3 es una cuantizacion comunitaria generada con el motor doit sobre el checkpoint base HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native, que a su vez deriva de un checkpoint de Mistral. Se trata de un modelo de tipo mixture-of-experts (MoE) con 95B parametros totales y 7B parametros activos por token, orientado a inferencia eficiente en hardware de gama alta.

La innovacion principal de esta variante es la cuantizacion Q3 de los pesos enrutados: solo se recuantizan W1 y W2 de las 14.336 FFN enrutadas principales, usando indices de 3 bits, un selector de paleta de 4 bits por cada 16 pesos y la escala E8M0 original por cada 32 pesos. El resultado ocupa 3,50 bits por peso incluyendo metadatos y reduce el repositorio completo a 54,88 GB, lo que facilita su despliegue frente al modelo nativo.

Es relevante ahora porque permite ejecutar un modelo MoE de 95B en GPUs de consumo o estaciones de trabajo con ROCm, manteniendo intactos el core nativo (expertos compartidos, atencion, enrutamiento, pesos comunes de MTP y tokenizador) y el codificador de vision. No se realizo ningun fine-tuning: se trata exclusivamente de una transformacion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con expertos compartidos y enrutados, atencion y MTP (multi-token prediction) |
| Parametros totales | 95B (segun nomenclatura del modelo) |
| Parametros activos | 7B (segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3: indices de peso de 3 bits, selector de paleta de 4 bits cada 16 pesos, escala E8M0 cada 32 pesos (3,50 bits por peso con metadatos); draft experts originales en MXFP4; KV cache soporta BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponibles (los tests de humo ejercitaron coreano, ingles, aritmetica y Python) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | doit (.dt): nano-core.dt, nano-experts.dt, nano-vision.dt |

## Arquitectura y entrenamiento

El modelo es un MoE de 95B parametros totales y 7B activos por token. La capa core contiene expertos compartidos, atencion, enrutamiento, pesos comunes de MTP y el tokenizador. Los expertos enrutados principales son 14.336 FFNs; en esta variante Q3 solo se recuantizan sus matrices W1 y W2. Ademas, el modelo incluye 512 expertos draft originales en MXFP4 destinados a decodificacion especulativa mediante MTP, y un codificador de vision con su adaptador cargado bajo demanda.

En cuanto al entrenamiento, no hay informacion sobre tokens, composicion del dataset ni etapas de RLHF o DPO en la documentacion disponible. Esta variante no fue reentrenada ni ajustada: es una cuantizacion comunitaria derivada del release Native verificado, a su vez derivado de un checkpoint de Mistral. La cuantizacion usa un esquema personalizado de 3 bits con paleta de 4 bits y escala E8M0, mas los expertos draft en MXFP4. El soporte de MTP permite plantear decodificacion especulativa con caches KV independientes para el modelo principal y para el MTP, configurables en BF16, FP8 o FP4.

## Capacidades

- Generacion de texto y razonamiento mediante arquitectura MoE de 95B con 7B activos.
- Capacidad multimodal: incluye codificador de vision y adaptador nativos, cargados bajo demanda.
- Decodificacion especulativa mediante MTP y 512 expertos draft en MXFP4.
- Gestion de caches KV del modelo principal y del MTP con precision configurable (BF16, FP8 E4M3FN, FP4 E2M1).
- Tests de humo que ejercitaron coreano, ingles, aritmetica y generacion de codigo Python, aunque sin garantia de calidad general.
- Soporte de tool calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Modo thinking: no disponible en la documentacion.
- Audio: no disponible en la documentacion.

## Casos de uso

- Servicio de generacion de texto con MoE de 95B en estaciones de trabajo ROCm: al ocupar 54,88 GB los tres ficheros .dt, el modelo puede servirse en GPU AMD de gama alta con el servidor de doit exponiendo la API bajo el ID `doit-nano-q3`.
- Prototipado y validacion de cuantizacion Q3: estan incluidos scripts de verificacion (`verify_quant.py` y `checksums nano-q3.json`) y tests de humo (`smoke-q3.json`), utiles para evaluar el impacto de la cuantizacion antes de adoptarla.
- Decodificacion especulativa experimental: los expertos draft MXFP4 junto con MTP y caches KV en FP8/FP4 permiten medir latencia y throughput en configuraciones de baja precision sin tocar los pesos nativos.
- Aplicaciones multimodales ligeras: el codificador de vision se carga bajo demanda, de modo que se puede habilitar solo cuando la tarea lo requiera y ahorrar recursos en el resto de peticiones.
- Chat interactivo local: el servidor incluye interfaz de chat y monitor en localhost, adecuado para pruebas de escritorio con modelos de gran tamano cuantizados.
- Experimentacion con expertos compartidos y enrutamiento en contexto de investigacion: al mantener el core nativo byte a byte identico entre perfiles, se pueden comparar directamente los efectos de distintas cuantizaciones de los expertos enrutados.
- Evaluacion de codigo en Python en pipelines de prueba: los tests de humo incluyeron generacion en Python con MTP3, lo que sirve como punto de partida para validar decodificacion greedy en entornos de CI con ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo menciona tests de humo cortos (coreano, aritmetica, ingles y Python con MTP3 sobre Radeon 8060S en Windows, con decodificacion greedy y almacenamiento de K/V de draft de 16, 8 y 4 bits). El propio autor advierte que estas pruebas no demuestran calidad general, precision de vision ni paridad en contexto largo. Los tiempos de ejecucion incluyeron actividad concurrente de disco.

## Requisitos de hardware

- VRAM estimada: los tres ficheros .dt suman 54,88 GB, por lo que la inferencia requiere al menos ese espacio en memoria, mas los caches KV (BF16 por defecto, o FP8/FP4 para reducir). La carga es de 3,50 bits por peso en los expertos principales.
- GPU recomendadas: el unico entorno documentado es ROCm (AMD), con pruebas realizadas sobre una Radeon 8060S; no se documentan GPU NVIDIA como A100, H100 o RTX 4090.
- GPU de consumo: cabria en GPUs de consumo con 64 GB o mas de VRAM; no se documentan pruebas en GPUs con menos memoria.
- Despliegue: el motor doit (servidor `server.py`) con entorno ROCm y HIP RTC, dependencias del repositorio doit. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo existen tiempos de los tests de humo, sin cifras publicadas y afectados por actividad de disco concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3 | 95B totales / 7B activos | no disponible | Q3 (3,50 bits/peso) | mistral-5-ecosystem-open-weight-license | doit (.dt), 54,88 GB |
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / 7B activos | no disponible | nativa (MXFP4 en draft) | mistral-5-ecosystem-open-weight-license | doit (.dt) |
| Checkpoint Mistral original (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | no disponible | sin recuantizar | condiciones del release Mistral | no disponible para esta ficha |

La comparativa se limita a los tres eslabones de la cadena de derivacion; no se dispone de datos de modelos de terceros para esta ficha.

## Limitaciones y advertencias

- La cuantizacion es con perdidas: puede producir salidas incorrectas o repetitivas; el autor recomienda conservar el modelo Native para recuperacion sin perdidas.
- No hay benchmarks publicados; los tests de humo no establecen calidad general, precision de vision ni paridad en contexto largo.
- Idiomas oficialmente soportados no disponibles; solo se han ejercitado coreano, ingles, aritmetica y Python.
- Longitud de contexto no disponible en la documentacion.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license con condiciones propias; es necesario revisar LICENSE.md y las condiciones de licencia comercial antes de usar en produccion.
- Entorno muy especifico: requiere ROCm, HIP RTC y el motor doit; no se documenta compatibilidad con stacks CUDA, vLLM ni llama.cpp.
- Restriccion de formato: modelo distribuido exclusivamente en ficheros .dt del motor doit, lo que limita la portabilidad.
- Riesgo de alucinacion propio de los LLM; no consta ningun benchmark de veracidad para esta variante.
- Sin afiliacion con Mistral: el autor indica explicitamente que no se implica ninguna afiliacion con Mistral.
- Repositorio recien creado (0 descargas, 0 likes a fecha de redaccion), lo que implica poca validacion externa acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3
- Modelo base Native: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Checkpoint original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Motor doit: https://github.com/hanchangha1127/doit
- Configuracion de doit: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion de cuantizacion de doit: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Ficheros del repositorio: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3/tree/main
- Checksums: nano-q3.json en el repositorio del modelo
- Tests de humo: smoke-q3.json en el repositorio del modelo

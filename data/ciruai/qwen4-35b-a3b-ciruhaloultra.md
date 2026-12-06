# ciruai/Qwen4-35B-A3B-CiruHaloUltra

## Resumen

Qwen4-35B-A3B-CiruHaloUltra es una cuantización GGUF del checkpoint base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai y optimizada específicamente para ejecutarse en hardware AMD Strix Halo (APU Ryzen AI Max+ 395 con memoria unificada de 128 GB). El modelo conserva la arquitectura Mixture-of-Experts del original (35B parámetros nominales, A3B indica aproximadamente 3B parámetros activos por token) y emplea expertos y pesos densos en Q8_0, embeddings PLE en Q8_0 exacto y hiperconexiones en BF16, lo que según el autor eleva la concordancia top-1 con el modelo BF16 de referencia hasta el 94,455 %.

La relevancia de esta ficha radica en que el paquete no es solo un archivo de pesos: incluye un runtime propio (hrx-loom 0.3.0), un draft model de 2,02 GB para decodificación especulativa MTP con tres tokens, un proyector de visión BF16 de 0,90 GB y presets de servido que configuran 262.144 tokens de contexto por petición dentro de la ventana nativa de 1M del modelo base. El resultado es una pila completa lista para servir una API compatible con OpenAI sobre una GPU integrada AMD gfx1151.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 62,3 GB y 55.518.065.792 parámetros totales en safetensors. La información pública disponible no incluye datos sobre composición del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que esta ficha se limita a los datos verificables del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda la de Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 1M tokens nativos; 262.144 tokens por peticion en el preset Ciru |
| Tipos de cuantizacion | Q8_0 en expertos y pesos densos, Q8_0 exacto en embeddings PLE, BF16 en hiperconexiones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano objetivo 59,40 GB en decimal); safetensors en el checkpoint base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B, que emplea una arquitectura Mixture-of-Experts con aproximadamente 3B parametros activos por token sobre un total de 55,5B. La intervencion de ciruai no reentrena el modelo: aplica una receta de cuantizacion selectiva orientada a preservar la fidelidad numerica respecto al BF16 original, manteniendo los expertos y los pesos densos en Q8_0, los embeddings PLE en Q8_0 exacto y las hiperconexiones en BF16. Esta combinacion busca minimizar la divergencia KL y la perplejidad en lugar de priorizar el tamano final del archivo.

El paquete incorpora ademas un draft model de 2,02 GB (presumiblemente en Q8) para decodificacion especulativa multi-token prediction (MTP) con tres tokens, y un proyector de vision BF16 de 0,90 GB, lo que indica que el modelo base conserva capacidades multimodales. El runtime hrx-loom 0.3.0 gestiona conjuntamente modelo, draft, proyector y programas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con preset de cuatro slots concurrentes y techo de salida de 65.536 tokens por peticion.
- Procesamiento de contexto largo: 262.144 tokens por peticion dentro de la ventana nativa de 1M del modelo base.
- Capacidades de vision a traves del proyector BF16 incluido en el paquete (0,90 GB).
- Decodificacion especulativa MTP con tres tokens, soportada por el draft model de 2,02 GB.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Razonamiento y codigo: no disponible en la informacion proporcionada; se heredan las capacidades del checkpoint Qwen4-35B-A3B, no documentadas aqui.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en estacion de trabajo AMD Strix Halo: el paquete esta disenado para ejecutarse en una APU Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo servir una API compatible con OpenAI sin GPU discreta. El preset de 262.144 tokens de contexto encaja en escenarios de conversacion con documentos largos.
- Analisis de documentos extensos: con 262.144 tokens por peticion y hasta 1M nativos, el modelo puede ingerir informes, expedientes o bases de codigo completas en una sola pasada, util para resumen y extraccion estructurada.
- Procesamiento multimodal en local: el proyector de vision BF16 incluido permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin salir del equipo, adecuado para entornos con requisitos de privacidad.
- Despliegue en laboratorio o investigacion: la licencia Apache 2.0 y el formato GGUF facilitan la experimentacion y la comparacion de recetas de cuantizacion (Ultra frente a Fast102 y Loom default) sobre el mismo hardware.
- Atencion al cliente automatizada en infraestructura propia: el servidor hrx-loom expone un endpoint compatible con OpenAI y admite cuatro slots concurrentes, lo que permite atender varias conversaciones simultaneas con un throughput agregado medido de 132,4 tok/s en cuatro flujos.
- Generacion de codigo en pipelines internos: aunque no se documenta tool calling, el modelo puede integrarse como backend de un asistente de codigo mediante la API compatible, siempre que el orquestador gestione las herramientas externas.
- Prototipado de agentes con contexto largo: la ventana de 262.144 tokens por peticion permite mantener historiales de razonamiento multi-paso extensos, util para agentes que acumulan observaciones de herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de fidelidad y throughput sobre un GMKtec EVO-X2 (Ryzen AI Max+ 395, Radeon 8060S, 128 GB de memoria unificada) con hrx-loom 0.3.0, cuatro slots y MTP de tres tokens. La calidad se midio contra logits BF16 compartidos en dos fragmentos de WikiText-2 de 4.096 tokens.

| Metrica (mismo sistema Strix Halo) | Fast102 | Ultra | Loom default |
|---|---:|---:|---:|
| Concordancia top-1 con BF16 | 89,497 % | **94,455 %** | 88,056 % |
| Divergencia KL media | 0,060319 | **0,016871** | 0,080361 |
| Perplejidad (BF16: 7,245450) | 7,300323 | **7,250937** | 7,391541 |
| PP con 8.173 tokens de entrada (tok/s) | **2.709,2** | 2.674,7 | 2.445,1 |
| PP con 16.607 tokens de entrada (tok/s) | 2.550,7 | **2.674,2** | 2.674,0 |
| PP con 33.401 tokens de entrada (tok/s) | 2.451,6 | 2.573,1 | **2.574,4** |
| TG corto, 300 tokens de salida (tok/s) | **93,83** | 64,52 | 84,87 |
| TG tras ~2K de entrada (tok/s) | 88,63 | 59,06 | **92,59** |
| TG tras ~32K de entrada (tok/s) | 78,29 | 64,71 | **79,23** |
| TG agregado en cuatro flujos (tok/s) | **207,2** | 132,4 | 194,6 |
| Tamano objetivo del GGUF (GB decimales) | 42,84 | 59,40 | 36,01 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete Ultra requiere 59,40 GB de pesos objetivo mas 2,02 GB de draft y 0,90 GB de proyector de vision; el preset de servido reserva 84.000.000.000 bytes (84 GB) con `--pool_backing=elastic`.
- GPU objetivo: AMD Strix Halo (gfx1151), probado en un GMKtec EVO-X2 con Ryzen AI Max+ 395, Radeon 8060S y 128 GB de memoria unificada.
- GPU discretas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el runtime hrx-loom 0.3.0 esta orientado a `amdgpu://` y gfx1151.
- Cabe en GPU de consumo: si, en APUs Strix Halo con 128 GB de memoria unificada; no se documenta su ejecucion en GPUs de consumo con VRAM discreta.
- Sistema operativo y software: Linux x86-64, glibc 2.39 o superior (por ejemplo Ubuntu 24.04 LTS), Python 3.12 o superior y `hrx-loom[hf]==0.3.0`.
- Despliegue: `loom-serve` con `model.json`, API compatible con OpenAI en `127.0.0.1:8080`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 64,52 tok/s en generacion corta de un flujo, 132,4 tok/s agregados en cuatro flujos, y 2.674,2 tok/s de prefill con 16.607 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CiruHaloUltra | 55,5B totales, ~3B activos | 1M nativo, 262.144 por peticion | GGUF Q8_0 | Apache 2.0 | AMD Strix Halo |
| Qwen4-35B-A3B-CiruHalo-Fast102 | 55,5B totales, ~3B activos | Mismo preset Ciru | GGUF (42,84 GB) | Apache 2.0 | AMD Strix Halo |
| Qwen-Qwen4-35B-A3B-loom (default) | 55,5B totales, ~3B activos | Mismo preset Ciru | GGUF (36,01 GB) | Apache 2.0 | AMD Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | 1M nativo | safetensors BF16 | Apache 2.0 | GPU con VRAM suficiente |

Las tres variantes Ciru comparten el mismo modelo base y se diferencian en la receta de cuantizacion y en el equilibrio entre fidelidad y velocidad: Fast102 prioriza throughput (207,2 tok/s en cuatro flujos) con menor concordancia top-1 (89,497 %), Ultra maximiza fidelidad (94,455 %) a costa de velocidad (132,4 tok/s), y Loom default ocupa menos espacio (36,01 GB) con un rendimiento intermedio.

## Limitaciones y advertencias

- Modelo cuantizado: la fidelidad respecto al BF16 original es del 94,455 % en concordancia top-1, no del 100 %; puede haber degradacion en tareas sensibles a precision numerica.
- Hardware muy especifico: el paquete esta optimizado para AMD Strix Halo (gfx1151) con hrx-loom 0.3.0; no se documenta su funcionamiento en otras GPUs ni con runtimes estandar.
- Dependencia de un runtime propietario del autor: hrx-loom no es un runtime ampliamente adoptado, lo que reduce la portabilidad y el soporte comunitario.
- Benchmarks limitados: las mediciones de calidad se basan en dos fragmentos de WikiText-2 de 4.096 tokens; no hay evaluaciones en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Sin datos de sesgos, alucinacion ni idiomas: la model card no documenta evaluaciones de sesgo, tasas de alucinacion ni cobertura linguistica.
- Tool calling y agentes no documentados: aunque la API es compatible con OpenAI, no se especifica soporte nativo de function calling.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica publicada para esta variante.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del checkpoint base Qwen4-35B-A3B y del runtime hrx-loom por separado.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra
- Checkpoint base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Benchmark completo en AMD: https://llm.ciru.ai/research/qwen4-35b-ciru-ultra/
- Datos medidos (results.json): https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra/blob/main/results.json
- Edicion Ciru Fast102: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102
- Paquete Loom default: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom/tree/4ef7fcac558deaac63cc4f259f904dd5e8be29a7
- Runtime hrx-loom 0.3.0 en PyPI: https://pypi.org/project/hrx-loom/0.3.0/

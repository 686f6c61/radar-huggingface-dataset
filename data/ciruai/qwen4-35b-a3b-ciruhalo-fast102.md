# ciruai/Qwen4-35B-A3B-CiruHalo-Fast102

## Resumen

Qwen4-35B-A3B-CiruHalo-Fast102 es una cuantizacion GGUF del checkpoint Qwen4-35B-A3B de Qwen, publicada por ciruai y optimizada especificamente para el APU AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. El paquete emplea pesos de expertos en formato IQ4_NL transformados con H32 y embeddings PLE exactos en Q8_0, junto con un draft model Q8 de 2,02 GB y un proyector de vision BF16 de 0,90 GB. Su proposito es ofrecer una inferencia de alta velocidad y calidad controlada sobre hardware consumer AMD, un nicho tradicionalmente dominado por CUDA.

El modelo base es un MoE de Qwen con 55.518.065.792 parametros totales (segun safetensors) y, por el nombre, 3B parametros activos por token. La distribucion Fast102 prioriza el throughput frente a la fidelidad frente a BF16: alcanza 93,83 tok/s en generacion corta y 207,2 tok/s agregados en cuatro streams, a costa de una divergencia KL de 0,060319 y un 89,497% de acuerdo top-1 con BF16. Frente a la edicion Ultra del mismo autor, Fast102 es mas rapido pero menos fiel, y frente al paquete Loom por defecto es ligeramente mas rapido en generacion corta pero algo peor en calidad.

La relevancia actual radica en que demuestra que un MoE de ~55B puede servirse a velocidades interactivas en un APU de memoria unificada mediante cuantizacion selectiva por tipo de tensor (expertos en IQ4_NL, embeddings PLE en Q8_0) y decodificacion especulativa con MTP de tres tokens. El paquete expone una API compatible con OpenAI a traves del runtime hrx-loom 0.3.0 y configura 262.144 tokens de contexto por peticion con cuatro slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B); pesos de expertos en IQ4_NL con transformacion H32, embeddings PLE en Q8_0 |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens por peticion (preset del paquete); benchmark hasta 33.401 tokens de entrada |
| Tipos de cuantizacion | IQ4_NL (expertos, con transformacion H32), Q8_0 (embeddings PLE y draft model), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado con model.json para el runtime Loom); repo de 45,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de aproximadamente 55.518 millones de parametros totales y 3B activos por token, segun la nomenclatura del checkpoint. La edicion Fast102 no reentrena el modelo: es una receta de cuantizacion que aplica una transformacion H32 a los pesos de los expertos antes de cuantizarlos a IQ4_NL, y mantiene los embeddings PLE en Q8_0 exacto para preservar calidad en esa componente. El paquete incluye ademas un draft model Q8 de 2,02 GB para decodificacion especulativa y un proyector de vision BF16 de 0,90 GB, lo que indica soporte multimodal en el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es la receta de cuantizacion por tipo de tensor combinada con MTP de tres tokens y cuatro slots en el runtime hrx-loom 0.3.0, que permite servir el modelo en un APU con memoria unificada. La calidad se midio contra logits BF16 compartidos en dos fragmentos de 4.096 tokens de WikiText-2, con perplejidad de 7,300323 frente a 7,245450 en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens por peticion.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificado de forma independiente en esta cuantizacion).
- Soporte de vision mediante el proyector BF16 incluido en el paquete (0,90 GB).
- Decodificacion especulativa con MTP de tres tokens para acelerar la generacion.
- Servicio concurrente con cuatro slots y hasta 65.536 tokens de salida por peticion.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete se sirve con `loom-serve` en un Ryzen AI Max+ 395 y expone una API compatible con OpenAI, adecuada para prototipos y uso personal sin GPU dedicada.
- Procesamiento de documentos largos: el preset configura 262.144 tokens de contexto por peticion, lo que permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con el proyector de vision incluido: el paquete incorpora un proyector BF16 que habilita tareas de descripcion de imagenes y extraccion de informacion de capturas o diagramas.
- Servicio multiusuario ligero: con cuatro slots y 207,2 tok/s agregados en cuatro streams, puede atender a varios usuarios concurrentes en un solo equipo.
- Generacion de codigo en flujos de desarrollo: el modelo base Qwen4 esta orientado a codigo; la cuantizacion permite integrarlo en editores o pipelines locales sin depender de la nube.
- Evaluacion de recetas de cuantizacion: los datos de calidad (acuerdo top-1, KL, perplejidad) y rendimiento publicados en `results.json` permiten comparar estrategias de cuantizacion sobre hardware AMD.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local, evita enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor en un GMKtec EVO-X2 (Ryzen AI Max+ 395, Radeon 8060S, 128 GB de memoria unificada) con hrx-loom 0.3.0, cuatro slots y MTP de tres tokens:

| Metrica | Fast102 | Ultra | Loom default |
|---|---:|---:|---:|
| Acuerdo top-1 con BF16 (%) | 89,497 | 94,455 | 88,056 |
| Divergencia KL media | 0,060319 | 0,016871 | 0,080361 |
| Perplejidad (BF16: 7,245450) | 7,300323 | 7,250937 | 7,391541 |
| PP a 8.173 tokens de entrada (tok/s) | 2.709,2 | 2.674,7 | 2.445,1 |
| PP a 16.607 tokens de entrada (tok/s) | 2.550,7 | 2.674,2 | 2.674,0 |
| PP a 33.401 tokens de entrada (tok/s) | 2.451,6 | 2.573,1 | 2.574,4 |
| TG corta, 300 tokens de salida (tok/s) | 93,83 | 64,52 | 84,87 |
| TG tras ~2K de entrada (tok/s) | 88,63 | 59,06 | 92,59 |
| TG tras ~32K de entrada (tok/s) | 78,29 | 64,71 | 79,23 |
| TG agregada en cuatro streams (tok/s) | 207,2 | 132,4 | 194,6 |
| Tamano GGUF objetivo (GB decimales) | 42,84 | 59,40 | 36,01 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete completo descarga 45,8 GB; el preset de servicio reserva `--memory_bytes=68000000000` (68 GB) con `--pool_backing=elastic`. El sistema de referencia dispone de 128 GB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); es el unico hardware validado en la informacion disponible.
- GPU consumer: no cabe en GPUs consumer de VRAM discreta convencional (RTX 4090 de 24 GB) por el tamano del paquete; esta disenado para APUs con memoria unificada grande.
- Sistema operativo y software: Linux x86-64, glibc 2.39 o superior (por ejemplo Ubuntu 24.04 LTS), Python 3.12 o superior, `hrx-loom[hf]==0.3.0`.
- Opciones de despliegue: `loom-serve` con backend `amdgpu://`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 93,83 tok/s en generacion corta, 78,29 tok/s tras ~32K de entrada y 207,2 tok/s agregados en cuatro streams; prefill de 2.451,6 a 2.709,2 tok/s segun longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | TG corta (tok/s) | Tamano | Licencia |
|---|---|---:|---|---:|---:|---|
| Qwen4-35B-A3B-CiruHalo-Fast102 | 55,5B totales / 3B activos | 262.144 | 89,497% top-1, KL 0,060319 | 93,83 | 42,84 GB | Apache 2.0 |
| Qwen4-35B-A3B-CiruHaloUltra | 55,5B totales / 3B activos | no disponible | 94,455% top-1, KL 0,016871 | 64,52 | 59,40 GB | Apache 2.0 |
| Qwen-Qwen4-35B-A3B-loom (default) | 55,5B totales / 3B activos | no disponible | 88,056% top-1, KL 0,080361 | 84,87 | 36,01 GB | Apache 2.0 |

Las tres variantes comparten modelo base y sistema de referencia; las diferencias son de receta de cuantizacion y equilibrio calidad/velocidad. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente a BF16: 89,497% de acuerdo top-1 y divergencia KL de 0,060319, superior a la edicion Ultra (0,016871). Para tareas sensibles a la precision conviene valorar Ultra.
- Perplejidad superior a BF16: 7,300323 frente a 7,245450 en WikiText-2.
- Dependencia de hardware y software muy especificos: requiere GPU AMD gfx1151, Linux x86-64 con glibc 2.39+, Python 3.12+ y el runtime hrx-loom 0.3.0; no se documenta soporte para CUDA, vLLM, llama.cpp u Ollama.
- Memoria: el preset reserva 68 GB; no cabe en GPUs consumer de VRAM discreta.
- Idiomas soportados no documentados; el comportamiento multilingue no se ha verificado en esta cuantizacion.
- Tool calling y capacidades de agente no documentadas en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre hardware distinto al validado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102
- Benchmark completo en AMD: https://llm.ciru.ai/research/qwen4-35b-ciru-ultra/
- Datos medidos (`results.json`): https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHalo-Fast102/blob/main/results.json
- Edicion Ciru Ultra: https://huggingface.co/ciruai/Qwen4-35B-A3B-CiruHaloUltra
- Checkpoint base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Paquete Loom por defecto: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom/tree/4ef7fcac558deaac63cc4f259f904dd5e8be29a7
- Runtime hrx-loom 0.3.0: https://pypi.org/project/hrx-loom/0.3.0/

# abdulaziz-almalki/Qwen4-35B-A3B-INT4-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-INT4-W4A16-AutoRound es una compilacion cuantizada a INT4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario abdulaziz-almalki. El objetivo es hacer viable la inferencia del modelo original en dos GPU consumer de 24 GB (RTX 3090) mediante vLLM, manteniendo capacidades multimodales (image-text-to-text), tool calling y decodificacion especulativa MTP. Solo se cuantizan los expertos enrutados de la arquitectura MoE; el resto de componentes (atencion, Gated DeltaNet, routers, torre de vision, embeddings) permanece en BF16.

El modelo base es un MoE con 40 capas y 256 expertos por capa, contexto nativo de 1M de tokens y capacidades multimodales. Esta build verifica 262K de contexto en 2x RTX 3090 con KV en BF16, y segun el autor pruebas con FP8 KV alcanzan ~491K. La cuantizacion se realizo con AutoRound (SignRound, 200 iteraciones, 128 muestras de calibracion de 2048 tokens) en lugar de round-to-nearest, lo que segun la model card mejora la fidelidad distribucional frente al modelo FP8 oficial.

Es relevante ahora porque demuestra que un modelo MoE multimodal de gran contexto puede servirse en hardware consumer Ampere sin NVLink, con velocidades de decodificacion de 157-185 tok/s en un solo stream y 435 tok/s agregados en cuatro streams. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, QSA indexer, MTP y tabla n-gram PLE/Engram |
| Parametros totales | 8.305.149.843 segun safetensors; el nombre comercial indica 35B con 3B activos (no verificable con los datos disponibles) |
| Parametros activos | 3B segun el nombre del modelo (no verificado en los datos) |
| Longitud de contexto | 1M nativo; 262K verificado en 2x RTX 3090 con BF16 KV; ~491K con FP8 KV segun el autor |
| Tipos de cuantizacion | INT4 W4A16 grupo 32 simetrico (expertos enrutados y expertos draft MTP); FP8 E4M3 para la tabla n-gram; BF16 para el resto |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors, compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, junto con componentes de atencion lineal Gated DeltaNet, un indexador QSA y un modulo de decodificacion especulativa MTP (multi-token prediction). Incluye ademas una tabla n-gram PLE/Engram de 20.5B parametros que funciona como tabla de busqueda (lookup) y no como multiplicacion matricial, por lo que el autor reutiliza los bytes FP8 E4M3 de la release oficial en lugar de recuantizarla.

La cuantizacion de esta build aplica AutoRound SignRound sobre los expertos enrutados con 200 iteraciones y 128 muestras de calibracion de 2048 tokens, en grupo 32 simetrico. Los expertos draft del modulo MTP se toman de otra build INT4 Apache 2.0 publicada del mismo modelo. El resto de pesos (atencion, Gated DeltaNet, indexador QSA, experto compartido, routers, hiperconexiones, normas, embeddings, lm_head, torre de vision y pesos no-experto del MTP) se mantienen en BF16 sin cambios respecto al release de Qwen. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens ni proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (`reasoning_effort: "high"`, desactivable con `"none"`).
- Procesamiento de imagen y texto (pipeline image-text-to-text); verificado con imagenes sinteticas (circulo rojo, cuadrado azul, numero 43).
- Tool calling / function calling con parser dedicado (`--tool-call-parser qwen4`); verificado con `get_weather` en Tokio y grados Celsius.
- Razonamiento multi-paso y soporte de agentes mediante parser de razonamiento (`--reasoning-parser qwen4`).
- Decodificacion especulativa MTP funcional, con longitud media de aceptacion 2.00 a k=1.
- Recuperacion en contexto largo (needle recall): 3/3 a 64K tokens y 3/3 a 250K tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte multimodal limitado a imagen (`"image":4,"video":0` en la configuracion de despliegue).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262K tokens verificados en 2x RTX 3090, suficiente para historiales largos y documentacion de producto adjunta, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: el soporte de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y llamadas a APIs externas de build.
- Analisis de documentos extensos con imagenes: la ventana de contexto larga y la entrada multimodal permiten procesar informes con graficos y tablas en una sola pasada, con recuperacion fiable verificada a 250K tokens.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP y el modo thinking habilitan bucles de razonamiento con latencia reducida (TTFT de 0.63 s con prompt de 2.3K tokens) adecuados para orquestacion de tareas.
- Asistente de investigacion bilingue ingles-chino: el soporte nativo de ambos idiomas permite resumir y comparar literatura tecnica en las dos lenguas.
- Despliegue on-premise con hardware consumer: al caber en 2x RTX 3090 con ~12 GiB de pesos por GPU, es viable para equipos con presupuesto limitado que necesitan un modelo multimodal de contexto largo sin depender de la nube.
- Servicio de inferencia multi-usuario: con 435 tok/s agregados en cuatro streams, puede atender varias sesiones concurrentes en un solo par de GPU.

## Benchmarks y rendimiento

Calidad frente al modelo FP8 oficial (mismo motor y GPU, corpus wikitext-2 de 8192 tokens, ventana 1024, stride 512, 15 ventanas, 15.345 posiciones):

| Build | PPL | Delta vs FP8 | Acuerdo top-1 | Delta logprob medio abs | KL media (top-20 truncada) |
|---|---|---|---|---|---|
| RTN g32 solo expertos (baseline publicado) | 2.1058 | +7.70% | 88.70% | 0.1629 | 0.2085 |
| AutoRound g32 solo expertos (esta build) | 2.1059 | +7.70% | 89.14% | 0.1614 | 0.2006 |

NLL sobre harness fijo de 6 textos / 885 tokens:

| Checkpoint | NLL media |
|---|---|
| Esta build (2x3090, MTP=1) | 0.9816 |
| RTN g32 solo expertos (publicado, mismo harness) | 0.979 |
| Qwen FP8 oficial (publicado, servido con SGLang) | 0.987 |

Velocidad (2x RTX 3090, PCIe sin NVLink, MTP=1, KV BF16, contexto 262K):

| Metrica | Valor |
|---|---|
| Decodificacion, 1 stream (3 ejecuciones) | 185.6 / 170.2 / 157.2 tok/s |
| Decodificacion, 4 streams agregados | 435 tok/s (120 tok/s por stream) |
| TTFT con prompt de 2.3K tokens | 0.63 s |
| TTFT con prompt de 9.1K tokens | 2.57 s |
| Pesos por GPU | ~12 GiB (21.4 GiB de uso total con util 0.94) |

## Requisitos de hardware

- VRAM: ~12 GiB de pesos por GPU en 2 GPU; 21.4 GiB de uso total por GPU bajo carga con `gpu-memory-utilization 0.94`.
- GPU recomendadas: 2x NVIDIA Ampere de 24 GB (probado en RTX 3090); otras Ampere o superiores deberian funcionar segun el autor.
- Cabe en GPU consumer: si, en 2x RTX 3090. No cabe en una sola GPU consumer de 24 GB.
- Almacenamiento: el checkpoint debe residir en NVMe, ya que la tabla n-gram FP8 se lee de disco en cada paso.
- RAM de host: ~31 GB suficientes; la tabla se descarga a disco, no se fija en RAM.
- Despliegue: vLLM con la imagen day-0 `vllm/vllm-openai:qwen4` (el soporte de Qwen4 aun no esta en una release numerada de vLLM), tensor-parallel-size 2, `--disable-custom-all-reduce`, `NCCL_P2P_DISABLE=1`, `NCCL_CUMEM_ENABLE=0` y `VLLM_USE_RUST_FRONTEND=1`.
- Latencia y throughput: TTFT de 0.63 s (2.3K tokens) y 2.57 s (9.1K tokens); decodificacion de 157-185 tok/s en un stream y 435 tok/s agregados en cuatro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (INT4 AutoRound) | 8.3B en safetensors (35B/3B activos nominales) | 262K verificado, 1M nativo | PPL 2.1059, acuerdo top-1 89.14% vs FP8 | Apache 2.0 | Hugging Face, requiere vLLM day-0 |
| Qwen4-35B-A3B RTN g32 solo expertos | Mismo layout | Mismo layout | PPL 2.1058, acuerdo top-1 88.70% | Apache 2.0 | Publicado |
| Qwen4-35B-A3B-FP8 oficial | Modelo completo en FP8 | 1M nativo | PPL 1.9553 (referencia) | Apache 2.0 | Hugging Face, servible con SGLang/vLLM |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida de calidad medible: +7.70% de perplejidad frente al modelo FP8 oficial en el corpus evaluado.
- El enrutamiento MoE no es bit-determinista entre ejecuciones, por lo que las metricas de NLL cortas varian entre runs.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- El soporte de video esta desactivado en la configuracion de referencia (`"video":0`).
- Requiere la imagen day-0 de vLLM, no una release estable numerada; esto implica riesgo de cambios incompatibles y menor soporte.
- Depende de almacenamiento NVMe para la tabla n-gram FP8 leida en cada paso; un disco lento degradara el throughput.
- El nombre comercial (35B/3B) no coincide con el recuento de safetensors (8.3B), lo que puede generar confusion sobre el tamano real desplegado.
- Sin datos publicados de sesgos, alucinacion o evaluaciones de seguridad en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abdulaziz-almalki/Qwen4-35B-A3B-INT4-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

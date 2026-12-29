# Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax

## Resumen

Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax es un checkpoint pre-empaquetado en formato `.rax` v1 del modelo Mistral Large 5 95B-A7B, distribuido por el usuario Inferrax y pensado para ejecutarse en Apple Silicon mediante el motor de inferencia Inferrax, escrito en Rust y basado en Metal. El modelo subyacente es un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, 40 capas, `hidden_size=3072` y vocabulario de 262.144 tokens, con una ventana de contexto maxima de 1 millon de posiciones.

La particularidad de este checkpoint no es el modelo en si, sino el empaquetado: 203 proyecciones compartidas bidimensionales se pre-cuantizan en MXFP4 con alineacion de 256 bytes, mientras que los expertos enrutados tridimensionales, las cabezas MTP, los routers, los indexadores dispersos, los embeddings y el `lm_head` se conservan en precision nativa. El resultado es un repositorio de 44,93 GiB (48,2 GB) que puede servirse en aproximadamente 23 GiB de RAM en Macs de 32-36 GiB, algo relevante porque permite ejecutar un MoE de 95B en hardware de consumo con memoria unificada, sin swap del sistema operativo.

El checkpoint incluye metadatos de vision (`preprocessor_config.json`), decodificacion especulativa nativa mediante Multi-Token Prediction de Mistral 5 y soporte de modo thinking. Su licencia es la `mistral-5-ecosystem-open-weight-license`, que no es una licencia open source estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral_large5` (MoE, 40 capas, GDP hibrido + MQA con indexador disperso, MTP integrado) |
| Parametros totales | 95B (denominacion del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M posiciones maximas segun metadatos; en la guia de despliegue se recomienda `--max-model-len 131k` o `65k` segun RAM |
| Tipos de cuantizacion | MXFP4 (3-bit) en 203 proyecciones 2D compartidas; BF16/F32/U32/U8 en el resto de tensores; KV cache soporta `int8` |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | `.rax` v1 (alineacion de 256 bytes, SHA-256 por shard, 12 shards + `manifest.rax.json`) |

Datos adicionales del checkpoint: `hidden_size=3072`, `vocab=262,144`, 512 expertos enrutados por capa con 10 activos por token, 1.353 tensores en total (203 `rax:mxfp4`, 735 BF16, 338 F32, 75 U32, 2 U8), tamano de repo 44,93 GiB en disco (48,2 GB reportados por Hugging Face), `quant_lm_head = false`.

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de 40 capas con 512 expertos enrutados por capa y 10 expertos activos por token, lo que da la relacion 95B totales / 7B activos. El autor describe el bloque de atencion como "GDP hibrido + sparse-indexer MQA", es decir, atencion multi-query con un indexador disperso que selecciona que posiciones atender, lo que hace viable la ventana de 1M de tokens sin coste cuadratico completo. Ademas incorpora Multi-Token Prediction (MTP) nativo de Mistral 5 como mecanismo de decodificacion especulativa, con `lookahead=3` por defecto y soporte de `--lookahead 4`.

El checkpoint es una redistribucion cuantizada, no un entrenamiento nuevo: no hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. La innovacion tecnica documentada es exclusivamente de despliegue: la politica de pre-empaquetado selecciona las 203 proyecciones 2D compartidas (las que se aplican a todos los tokens, no las de los expertos enrutados) y las convierte a MXFP4 en tiempo de conversion, de modo que el arranque en frio no requiere recuantizar nada y se completa en 3,58 s. Los tensores tridimensionales de expertos se dejan a precision nativa porque comprimirlos degradaria mas la calidad por byte ahorrado.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: `image-text-to-text`).
- Razonamiento con modo thinking configurable (`--thinking low` en el CLI de chat).
- Procesamiento de imagen y texto combinados: el repo incluye `preprocessor_config.json`, por lo que el checkpoint esta preparado para entrada multimodal imagen-texto.
- Contexto largo: ventana declarada de hasta 1M posiciones, con `--max-model-len 131k` como ajuste operativo recomendado y prefill plano documentado hasta 104K.
- Decodificacion especulativa integrada via MTP, con tasas de aceptacion del 61,3% al 66,4% segun configuracion.
- Integracion con agentes y CLIs de terceros: el motor Inferrax ofrece lanzadores de una linea para `claude`, `opencode`, `codex`, `xerxes` y `hermes`.
- Servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`), lo que facilita el uso con clientes existentes.
- Cache de prefijos persistente en SSD (`--prefix-cache-disk-size 32g`), util para sesiones de agente con prompts repetidos.
- Soporte multiidioma: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede servir como backend de CLIs de agente (`inferrax launch claude`, `codex`, `opencode`) en una maquina Apple Silicon de 32-36 GiB, con 91 tok/s de decodificacion y cache de prefijos en SSD para reutilizar el contexto del repositorio entre turnos.
- Analisis de repositorios grandes: con prefill plano de 1.437-1.585 tok/s hasta 104K de contexto, es viable cargar ficheros completos o varios modulos en una sola peticion sin trocear, algo poco habitual en modelos que caben en memoria de consumo.
- Procesamiento de documentos con imagen: al declarar pipeline `image-text-to-text` e incluir `preprocessor_config.json`, puede usarse para extraer y resumir informacion de capturas, diagramas o PDF renderizado junto con texto, aunque la calidad multimodal no esta cuantificada en la informacion disponible.
- Agentes multi-paso con tool calling: el modelo se expone mediante API compatible con OpenAI, por lo que puede conectarse a frameworks de agentes que esperan ese contrato; el modo thinking permite separar razonamiento de respuesta final en tareas de planificacion.
- Prototipado de investigacion sobre MoE y cuantizacion: el checkpoint sirve como banco de pruebas para estudiar el efecto de MXFP4 en proyecciones compartidas frente a expertos en precision nativa, con `inferrax inspect --verify` para auditar el layout de tensores.
- Servicio de chat privado on-premise: al ejecutarse integramente en local con 0 B de swap y sin llamadas externas, encaja en escenarios donde el texto no puede salir de la maquina, como borradores internos o analisis de codigo propietario.
- Evaluacion de decodificacion especulativa: las metricas de aceptacion MTP (61-66%) y el soporte de `--lookahead 4` permiten medir ganancias reales de speculative decoding en hardware Metal.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de inferencia en Apple M5 Max (GPU de 40 nucleos, CPU de 18 nucleos, 64 GiB de memoria unificada, macOS 27.3, Metal 4.1 NAX), con decodificacion greedy:

| Configuracion | Decode (tok/s) | Aceptacion MTP | RAM pico | Swap |
|---|---:|---:|---:|---:|
| `--expert-cap 12g` (24 GiB Mac) | 25,5 | 61,4% | 16,08 GiB | 0 B |
| `--expert-cap 19g` (32-36 GiB Mac) | 91,1 | 66,4% | 23,2 GiB | 0 B |
| `--expert-cap 28g` (48-128 GiB Mac) | 160,1 | 61,3% | 24,95 GiB | 0 B |

Comparativas declaradas por el autor en el mismo hardware: Apple MLX alcanza 58,8 tok/s (2,72x menos) con 42,62 GiB de pico y 5,20 GiB de swap; LM Studio rechaza cargar el modelo al 55% porque 48,88 GB supera su techo de 37,02 GB. El prefill se mantiene en 1.437-1.585 tok/s de forma plana hasta 104K de contexto con `--expert-cap 19g`. El arranque en frio es de 3,58 s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 16,1 GiB de pico con `--expert-cap 12g`; 23,2 GiB con `--expert-cap 19g`; 25,0 GiB con `--expert-cap 28g`. El checkpoint en disco ocupa 44,93 GiB.
- Hardware soportado: exclusivamente Apple Silicon con Metal (M2-M5). El motor Inferrax se compila con `cargo build --release --locked` en macOS.
- Cabe en GPU de consumo Apple: si, en Mac de 24 GiB (M2-M5), 32-36 GiB (Pro/Max) y 48-128 GiB (Max/Ultra). No hay soporte documentado para GPU NVIDIA o AMD en esta ficha.
- Opciones de despliegue: servidor propio de Inferrax (`inferrax serve`, puerto 8085, API compatible con OpenAI), chat interactivo (`inferrax chat`) y lanzadores de agentes (`inferrax launch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.rax` v1 es propietario del motor.
- Latencia y throughput: decodificacion de 25,5 a 160,1 tok/s segun configuracion; prefill de 1.437-1.585 tok/s hasta 104K; arranque en frio de 3,58 s.
- Flags recomendados por RAM: `--kv-cache int8` en todos los perfiles; `--cc 1` en 24 GiB y `--cc 4` en 32 GiB o mas; `--max-model-len 65k` en 24 GiB y `131k` en el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en M5 Max | Licencia | Formato |
|---|---|---|---|---|---|
| Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax | 95B totales / 7B activos | 1M declarado (131k operativo) | 160,1 tok/s, 24,95 GiB pico | `mistral-5-ecosystem-open-weight-license` | `.rax` v1 |
| Mistral Large 5 95B-A7B (pesos originales) | 95B / 7B activos | 1M | no disponible en esta ficha | `mistral-5-ecosystem-open-weight-license` | no disponible |
| Apple MLX (carga completa del mismo modelo) | 95B / 7B activos | no disponible | 58,8 tok/s, 42,62 GiB pico, 5,20 GiB swap | depende del checkpoint | MLX |
| LM Studio (mismo modelo) | 95B / 7B activos | no disponible | no carga (48,88 GB > 37,02 GB) | depende del checkpoint | GGUF u otro |

La comparativa se limita a distintas formas de ejecutar el mismo modelo base, porque la informacion proporcionada no incluye datos de modelos competidores de otros fabricantes. Cualquier comparacion con alternativas como Qwen, DeepSeek o Llama requeriria datos que no estan en esta ficha.

## Limitaciones y advertencias

- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` esta etiquetada como `other`, no como Apache 2.0 ni MIT. Es obligatorio revisar sus terminos antes de uso comercial, redistribucion o despliegue como servicio.
- Dependencia total del motor Inferrax: el formato `.rax` v1 no es portable a vLLM, llama.cpp, Ollama ni TGI. Si el repositorio de Inferrax es privado (la propia model card menciona que puede serlo), el acceso al runtime requiere token de Hugging Face y autorizacion.
- Solo Apple Silicon: no hay soporte documentado para CUDA ni ROCm, lo que excluye servidores con GPU NVIDIA o AMD.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion. El autor solo publica metricas de velocidad y memoria.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo de lenguaje sin evaluacion publicada, debe tratarse con cautela en dominios facticos.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Cuantizacion MXFP4 en proyecciones compartidas: aunque los expertos se mantienen en precision nativa, la cuantizacion a 3 bits de las 203 proyecciones 2D introduce perdida de calidad no medida en la model card.
- Capacidad multimodal declarada pero no evaluada: el pipeline `image-text-to-text` y el `preprocessor_config.json` sugieren soporte de vision, pero no hay ejemplos, metricas ni documentacion de uso multimodal.
- Contexto maximo declarado de 1M pero no verificado: las mediciones de prefill solo llegan a 104K y las configuraciones recomendadas limitan a 131K o 65K. Usar 1M en 23 GiB de RAM no esta respaldado por datos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente del checkpoint.
- Fecha de creacion del repositorio: 28 de diciembre de 2026, lo que indica un artefacto muy reciente y sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax
- Repositorio del motor Inferrax: https://github.com/erfanzar/inferrax
- Logo del proyecto: https://huggingface.co/Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax/resolve/main/assets/logo-dark.png
- Resumen animado de benchmarks: https://huggingface.co/Inferrax/Mistral-Large-5-95B-A7B-mxfp4-rax/resolve/main/assets/bench-mistral5.gif

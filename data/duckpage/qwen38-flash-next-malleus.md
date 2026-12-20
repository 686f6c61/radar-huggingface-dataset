# duckpage/qwen38-flash-next-malleus

## Resumen

Qwen3.8-Flash-Next Malleus es una conversion del modelo multimodal Qwen/Qwen3.8-Flash-Next (image-text-to-text) al formato MLS4 del motor de inferencia Malleus, desarrollado por duckpage para APUs AMD RDNA 3.5 (gfx1150/gfx1151). El repositorio contiene exclusivamente la variante para gfx1151 (Strix Halo) y empaqueta tanto el pipeline de texto como la torre de vision del checkpoint original.

El modelo emplea una arquitectura `qwen4_exp` de 48 capas con mezcla de capas DeltaNet y atencion completa, un MoE de 512 expertos con top-10 y un cabezal MTP de una capa para decodificacion especulativa. Los pesos cuantizados ocupan unos 71 GB en dispositivo, de los cuales unos 64 GB corresponden a los 123 B parametros de expertos en MLS4, con una sola copia de pesos compartida entre prefill y decode (W4A8 sobre los mismos pesos de 4 bits).

Su relevancia radica en que demuestra inferencia de un MoE de 123 B parametros activos (~6 B por token) sobre hardware de consumo AMD con memoria unificada, alcanzando ~58 tok/s en modo greedy con MTP activo y manteniendo exactitud verificada frente a la referencia bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp`, 48 capas `[lin, lin, lin, full] × 12` (DeltaNet + atencion completa), MoE con hyper-connections |
| Parametros totales | ~179.5 B (123.3 B expertos + 51.2 B tabla n-gram + ~5 B resto) |
| Parametros activos | ~6 B por token |
| Longitud de contexto | 262144 tokens (configurado con `--ctx 262144`); budget de indexer QSA de 2048 tokens (512 bloques) |
| Tipos de cuantizacion | MLS4 (4-bit, group size 128, rotacion Hadamard aleatorizada + calibracion GPTQ) para expertos; MLS8 para tensores no-expertos, proyecciones PLE y `lm_head`; torre de vision en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Community License 1.0 del modelo original; motor Apache-2.0) |
| Formato de pesos | `.malleus` (contenedor GGUF v3) |

## Arquitectura y entrenamiento

La arquitectura `qwen4_exp` combina capas DeltaNet (16 cabezas QK, 48 cabezas V, dimension 128, convolucion de 4, puerta de salida sigmoide) con capas de atencion completa (24 cabezas Q, 2 cabezas KV, `head_dim` 256, RoPE parcial de 64, M-RoPE `[11, 11, 10]`) en un patron de tres capas lineales por cada capa completa. El MoE consta de 512 expertos con top-10, intermedio de 640 y un experto compartido con puerta sigmoide. Incluye hyper-connections de 4 flujos de dimension H con rango 320, y un modulo PLE en la capa 1 con n-gramas de orden 2 y 3 (8 cabezas por orden, 16 × 160 = 2560 dimensiones). El vocabulario es de 248320 tokens con `tie_word_embeddings: false`, y el hidden size es 2560.

El checkpoint incorpora un cabezal MTP de una capa (atencion + indexer + MoE + hyper-connections) que propone borradores para decodificacion especulativa; la verificacion es exacta a temperatura 0 (`malleus spec-exact`). La tabla de n-gramas de 52.5 GB permanece en disco y se lee por pagina desde el fichero (16 filas de 164 bytes por token), dequantizandose en host. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; esta publicacion es una conversion de formato y precision, no un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante la torre de vision incluida (333 tensores `model.visual.*` en bf16).
- Aceptacion de imagenes como `data:` URL en el endpoint compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento multi-paso y agentes: el modelo base Qwen3.8-Flash-Next esta orientado a tareas de agente, aunque la model card no detalla tool calling explicitamente.
- Contexto largo de hasta 262144 tokens con indexer QSA de presupuesto 2048 tokens.
- Decodificacion especulativa con MTP integrado (hasta ~58 tok/s greedy en servicio).
- Capacidades multilingues: no disponible (idiomas no declarados en la ficha).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo Strix Halo: el modelo acepta imagenes y texto en el mismo endpoint OpenAI-compatible, permitiendo analisis de capturas, diagramas o documentos escaneados sin salir del dispositivo.
- Procesamiento de documentos largos: con 262144 tokens de contexto, se pueden ingerir contratos, informes o bases de codigo completas y hacer preguntas sobre ellos en una sola sesion.
- Generacion de codigo asistida en local: el modelo activa ~6 B parametros por token, lo que permite mantener sesiones interactivas de programacion con latencia aceptable (~36 tok/s serial) sobre una APU sin GPU dedicada.
- Agentes autonomos de varios pasos: el contexto largo y el soporte de razonamiento multi-paso lo hacen adecuado para tareas que requieren planificacion y ejecucion iterativa con herramientas.
- Analisis de imagenes en flujos de trabajo tecnicos: inspeccion de esquemas, graficos o fotos de componentes con la torre de vision integrada, sin necesidad de un segundo modelo.
- Servicio de chat interno con API compatible OpenAI: el motor expone `/v1/chat/completions`, `/v1/models` y `/health` en el puerto 8090, facilitando la integracion con clientes existentes.
- Evaluacion de cuantizacion en produccion: el repositorio publica blobs de referencia (`duckpage/malleus-golden`) para re-ejecutar la puerta de calidad (top-1, argmax por posicion, KL) frente al bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de inferencia y calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Throughput serial (decode) | ~36 tok/s |
| Throughput greedy en servicio (con MTP) | ~58 tok/s |
| Techo teorico sin MTP | ~56 tok/s (4.09 GB/token a ~231 GB/s) |
| Mejora por hyper-connections a 4-bit GPTQ | +7.3 % (36.15 vs 33.68 tok/s) |
| Peso vivo en dispositivo | ~71 GB (~64 GB expertos en MLS4) |
| Tabla n-gram en disco | 52.5 GB |

## Requisitos de hardware

- GPU/APU: exclusivamente gfx1151 (AMD Strix Halo, RDNA 3.5). El fichero no esta construido para gfx1150.
- VRAM/memoria unificada: ~71 GB de pesos vivos, mas el estado KV/DeltaNet dimensionado por `MALLEUS_CTX`; el motor realiza una comprobacion previa y rechaza la carga si no cabe.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano de pesos; requiere una APU con memoria unificada de al menos ~96 GB o superior.
- Despliegue: motor Malleus (contenedor via Podman o binario de la imagen), API OpenAI-compatible en el puerto 8090.
- No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato `.malleus`.
- Latencia y throughput: ~36 tok/s serial y ~58 tok/s greedy con MTP en servicio, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Malleus (este) | ~179.5 B totales, ~6 B activos | 262144 | ~58 tok/s greedy en Strix Halo | Qwen Community License 1.0 | Hugging Face, formato `.malleus` |
| Qwen/Qwen3.8-Flash-Next (bf16) | mismos parametros | 262144 | no disponible | Qwen Community License 1.0 | Hugging Face, 336 GB bf16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hardware restringido: solo funciona en gfx1151 (Strix Halo); no es portable a gfx1150 ni a GPU NVIDIA/AMD de escritorio.
- Requiere ~71 GB de memoria viva mas el estado de contexto; no es viable en equipos con menos memoria unificada.
- La cuantizacion MLS4 introduce perdida de precision frente al bf16; la model card reporta calidad "slightly better" solo para hyper-connections, pero no publica benchmarks estandar (MMLU, HumanEval, GSM8K).
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de produccion.
- El modelo base puede presentar sesgos y alucinaciones propios de un LLM; no se documentan mitigaciones especificas.
- Idiomas soportados no declarados en la ficha; no se garantiza cobertura multilingue.
- La tabla de n-gramas de 52.5 GB debe permanecer accesible en disco; su ausencia degrada el rendimiento o impide la carga.
- El ecosistema de herramientas es limitado: solo Malleus soporta el formato `.malleus`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/qwen38-flash-next-malleus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Malleus: https://github.com/duckpage/malleus
- Documentacion de modelos y metricas: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Blobs de referencia golden: https://huggingface.co/datasets/duckpage/malleus-golden
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile

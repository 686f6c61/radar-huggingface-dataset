# FastFlowLM/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es una cuantizacion del modelo Qwen/Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud) preparada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 (Ryzen AI). El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, con 40 capas organizadas en 10 grupos de 3 capas Gated DeltaNet y 1 capa de atencion dispersa, 256 expertos enrutados (8 activos mas uno compartido) y 4 flujos de hiperconexion.

La relevancia de este paquete es que lleva un modelo de 35B con ventana de contexto de 128K por defecto (hasta 1M en `flm bench`) a silicio consumer AMD sin GPU dedicada, con un peso cargado en memoria de 22,2 GB y un total de 45 GB en disco. Los archivos estan en formato propietario `q4nx` de FLM y no son cargables por otros runtimes, por lo que el modelo queda ligado al ecosistema FastFlowLM. Soporta entrada de texto e imagen y salida de texto, ademas de tool calling y niveles de esfuerzo de razonamiento configurables por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Gated DeltaNet y atencion dispersa (40 capas en 10 grupos de 3 Gated DeltaNet + 1 sparse attention), 4 flujos hyper-connection, mas torre de vision de 27 capas y 1.152 de ancho |
| Parametros totales | 35B (35.000 millones), mas una tabla de embedding n-gram de 10M filas |
| Parametros activos | Aproximadamente 3B por token (256 expertos enrutados, 8 activos, mas 1 experto compartido) |
| Longitud de contexto | 128K tokens por defecto; `flm bench` documenta hasta 1M (1024K) |
| Tipos de cuantizacion | Q4_K en expertos enrutados (4,5 bits por peso), Q8_0 en atencion, proyecciones Gated DeltaNet, mixers hyper-connection, experto compartido y lm_head, Q5_K en embedding de tokens, BF16 en indexer, mixer n-gram y normas, BF16 sin cuantizar en torre de vision, tabla n-gram en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | `q4nx` (propietario de FastFlowLM, no cargable por otros runtimes); algunos artefactos auxiliares en GGUF |
| Libreria / runtime | `flm` (FastFlowLM) >= v1.0.15; v1.0.18 anade optimizacion `SHARE_Q8_0` + 16 canales para prefill MoE |
| Modalidades | Entrada texto e imagen, salida texto (`image-text-to-text`) |
| Modos de razonamiento | `off`, `low`, `high` (por defecto) y `xhigh` por peticion |
| Tamano del repo | 45,0 GB (22,2 GB cargados en memoria: `model.q4nx`; 21,8 GB de tabla n-gram leida de disco por token) |

## Arquitectura y entrenamiento

El paquete no reentrena el modelo base: cuantiza Qwen4-35B-A3B mediante un proceso supervisado por una importance matrix (imatrix) que fusiona la publicada por unsloth con una calculada por FastFlowLM sobre el modelo en BF16 usando 67 × 4.096 tokens de `calibration_data_v5_rc` (texto de calibracion publico de llama.cpp) y WikiText-2. Solo los expertos enrutados se cuantizan a 4 bits; el resto de matrices permanece en Q8_0 porque, segun las mediciones del autor, cada grupo aporta mas reduccion de divergencia KL por GB que otras alternativas (por ejemplo, cuantizar a Q4 las down projections de los expertos costaria 5.5 GB con una ganancia menor). La tabla de embedding n-gram se toma sin cambios de `unsloth/Qwen4-35B-A3B-GGUF`.

La torre de vision (27 capas, 1.152 de ancho, patch merger de 2 × 2, celulas de 32 × 32 pixeles por token de imagen) se mantiene en BF16 y ejecuta sus matmuls y atencion en la NPU en bfp16, con el resto en CPU. El head de prediccion multi-token del modelo base no esta incluido en este paquete. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multiturno con contexto por defecto de 128K tokens y ventana extendida documentada hasta 1M.
- Entrada de imagen junto a texto, con salida exclusivamente en texto; un token de imagen equivale a una celula de 32 × 32 pixeles.
- Razonamiento configurable por peticion mediante esfuerzo `off`, `low`, `high` (valor por defecto en la plantilla de chat) y `xhigh`.
- Tool calling y function calling (etiqueta del repositorio `tool-calling`).
- Capacidades de codigo, matemeticas y tareas de razonamiento multiturno, segun las categorias medidas en el benchmark de KL (`sweep`, `chat`, `reasoning`, `code`, `tool calling`, `long context`, `multi-turn`).
- Soporte multilingue: no disponible.
- Modo conversacional con plantilla de chat incluida.
- Ejecucion acelerada en NPU AMD XDNA 2: prefill y decode de las matmuls (expertos, proyecciones densas y lm_head) corren en la NPU.

## Casos de uso

- Asistente local de desarrollo en portatiles con Ryzen AI: `flm serve qwen4:35b-a3b` expone una API local sobre un portatil Strix Halo sin GPU dedicada, con TTFT de 1,44 s para prompts de 2K y throughput de decode de 14-15 tokens/s.
- Analisis de documentos extensos: la ventana de 128K permite procesar informes, contratos o bases de codigo completas en una sola pasada; con 64K el prefill es de 892 tokens/s y TTFT de 69,4 s, asumible para tareas offline.
- Descripcion y analisis de imagenes en local: la torre de vision en BF16 procesa imagenes con TTFT de 1,8 s a 720p y hasta 19,0 s a 2160p, adecuado para clasificacion o captioning no interactivo en privacidad local.
- Agentes con tool calling: la combinacion de plantilla conversacional con modo de razonamiento y tool calling permite orquestar llamadas a herramientas en flujos multi-paso, con el nivel `high`/`xhigh` para razonamiento complejo.
- Generacion y revision de codigo en entornos aislados: con modos de razonamiento por peticion se puede usar `off`/`low` para autocompletado y `high`/`xhigh` para explicacion de errores o refactors, sin salir a la nube.
- Resumen de conversaciones largas y extraccion estructurada: la ventana larga mas el seguimiento multiflujo hyper-connection lo hacen util para consolidar historiales extensos en un solo prompt.
- Atendencia de razonamiento offline por lotes: el prefill de hasta 1M tokens funciona hasta 277 tokens/s, valido para analisis masivo nocturno sobre registros o corpus.
- Chat de imagen y texto en aplicaciones de escritorio: pipeline `image-text-to-text` permite asistentes visuales sobre capturas esquematicas con entrada de una imagen y texto.

## Benchmarks y rendimiento

Calidad de cuantizacion contra el modelo BF16, medida en 21 × 2.048 tokens retenidos de WikiText-2 y UltraChat (teacher-forced, divergencia KL media de la distribucion del siguiente token, menor es mejor; llama.cpp en CPU con los mismos pesos y tabla n-gram en Q8_0 en todas las filas):

| Pesos | Tamano (sin tabla n-gram) | KL media | Mismo top token | Perplejidad vs BF16 |
|---|---:|---:|---:|---:|
| unsloth UD-Q4_K_M GGUF (expertos Q5_K / Q6_K) | 23,7 GB | 0,026 | 93,8% | +0,08% |
| Este paquete (expertos Q4_K, Q8_0 en el resto, imatrix fusionada) | 21,6 GB | 0,033 | 92,8% | +0,39% |
| Todas las matrices en Q4_K, imatrix fusionada | 20,4 GB | 0,078 | 88,3% | +1,68% |

En la NPU (v1.0.18, KL teacher-forced frente a BF16 sobre 51 prompts y 3.223 posiciones cubriendo sweep, chat, razonamiento, codigo, tool calling, contexto largo y multiturno): KL media agrupada 0,0683 y coincidencia top-1 del 94,66%.

Velocidad de prefill y decode en la NPU (FLM v1.0.18 en Linux, v1.0.17 en Windows, modo de energia Performance, `flm bench`; Linux sobre Ryzen AI MAX+ PRO 395 Strix Halo 128 GB, Windows sobre Ryzen AI MAX+ 395):

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill Linux (tokens/s) | 1.075 | 1.362 | 1.188 | 1.102 | 1.039 | 974 |
| Prefill Windows (tokens/s) | 875 | 1.169 | 1.042 | 975 | 914 | 837 |
| Decode Linux (tokens/s) | 15,1 | 14,6 | 14,4 | 14,4 | 14,4 | 14,2 |
| Decode Windows (tokens/s) | 14,7 | 14,6 | 14,4 | 14,2 | 13,9 | 13,7 |

Contexto extendido `flm bench` hasta 1M (Linux, Ryzen AI MAX+ PRO 395, 128 GB DRAM, FLM v1.0.18):

| Contexto | 64K | 128K | 256K | 512K | 1M (1024K) |
|---|---:|---:|---:|---:|---:|
| Prefill Linux (tokens/s) | 892 | 797 | 663 | 463 | 277 |
| TTFT Linux (s) | 69,4 | 155,5 | 373,7 | 1.070,2 | 3.580,2 |
| Decode Linux (tokens/s) | 13,3 | 12,6 | 11,1 | 9,1 | 7,2 |

Entrada de imagen (runner CI Windows, prompt "Describe this image.", imagen a tamano original, media de 2 ejecuciones, v1.0.17): TTFT de 1,8 s a 720p, 4,0 s a 1080p, 7,6 s a 1440p y 19,0 s a 2160p.

No se han publicado resultados de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- NPU requerida: AMD XDNA 2 integrada en Ryzen AI (probado en Ryzen AI MAX+ PRO 395 / Ryzen AI MAX+ 395, Strix Halo). El formato `q4nx` y la libreria `flm` no cargan en otras plataformas (CUDA, ROCm, CPU generica).
- Memoria: 22,2 GB de pesos cargados en memoria (`model.q4nx`) mas la tabla n-gram de 21,8 GB leida de disco por token; el sistema de pruebas usa 128 GB de DRAM. El repo ocupa 45 GB en disco.
- Cabida en GPU consumer: no aplica; no se ejecuta en GPUs dedicadas (NVIDIA/AMD ROCm) segun la documentacion del paquete.
- Despliegue: exclusivamente con FastFlowLM (`flm`): `flm run qwen4:35b-a3b` o `flm serve qwen4:35b-a3b`. Requiere FLM >= v1.0.15; v1.0.18 aporta la optimizacion `SHARE_Q8_0` + 16 canales para el prefill MoE.
- Latencia y throughput medidos (Strix Halo, Performance): decode de 14-15 tokens/s en contextos de 1K-32K y 7,2 tokens/s a 1M; prefill de 277-1.362 tokens/s; TTFT de 1,44 s (2K) a 31,8 s (32K) y hasta 3.580 s (1M).
- Consumo de ancho de banda: el autor indica unos 0,55 GB leidos por token solo de expertos enrutados.
- No hay soporte vLLM, llama.cpp, Ollama ni TGI para estos pesos.

## Comparativa con modelos similares

No disponible en detalle. El unico comparable con datos en la informacion proporcionada es la cuantizacion de unsloth del mismo modelo base:

| Modelo | Cuantizacion | Tamano (sin n-gram) | KL media vs BF16 | Licencia | Runtime |
|---|---|---:|---:|---|---|
| Este paquete (FastFlowLM) | Expertos Q4_K, resto Q8_0, imatrix fusionada | 21,6 GB | 0,033 | Apache 2.0 | `flm` (NPU AMD XDNA 2) |
| unsloth UD-Q4_K_M GGUF | Expertos Q5_K / Q6_K | 23,7 GB | 0,026 | Apache 2.0 | llama.cpp y derivados (CPU/GPU) |
| Cuantizacion Q4_K uniforme | Todo Q4_K | 20,4 GB | 0,078 | Apache 2.0 | llama.cpp y derivados |

No se dispone de comparaciones frente a modelos de otros autores (Qwen4 de 30-40B alternativos, MoE de otros laboratorios) en la informacion proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Portabilidad restringida: los pesos estan en formato `q4nx`, specifico de FLM, y no son cargables por vLLM, llama.cpp, Ollama, TGI ni otros runtimes. Obliga a usar exclusivamente FastFlowLM y hardware AMD XDNA 2.
- Requisito de version de runtime: FLM >= v1.0.15; sin la v1.0.18 no se aplica la aceleracion de prefill MoE y parte de las cifras de velocidad publicadas no serian aplicables.
- Dependencia de disco: la tabla n-gram (21,8 GB) se lee de disco en cada token, por lo que un almacenamiento lento degrada el rendimiento.
- Pierdida de calidad por cuantizacion: KL media 0,033 en CPU/llama.cpp y 0,0683 en NPU; la perplejidad frente a BF16 empeora +0,39%, con un 92,8% de coincidencia del top-1 en la evaluacion en CPU.
- Razonamiento limitado al componente de texto: la torre de vision solo produce tokens de imagen; la salida es siempre texto.
- Head MTP ausente: la prediccion multi-token del modelo base no esta incluida, por lo que no hay decodificacion especulativa asociada en este paquete.
- Idiomas: no se detalla la cobertura ni los idiomas soportados; no disponible.
- Sesgos y alucinacion: no se documenta informacion sobre sesgos del modelo base; al ser un modelo generativo, existe riesgo de alucinacion, especialmente en contextos muy largos donde el decode cae a 7,2 tokens/s a 1M.
- Uso comercial: el modelo base y este paquete estan bajo Apache 2.0, lo que permite uso comercial, pero condicionado a que el despliegue utilice FLM y NPU AMD XDNA 2.
- La plantilla de chat fija el esfuerzo de razonamiento por defecto en `high`, lo que puede aumentar el numero de tokens generados en produccion si no se ajusta por peticion.
- TTT / licencia del modelo base: el paquete enlaza a `Qwen/Qwen4-35B-A3B/blob/main/LICENSE`; conviene revisar los terminos adicionales del modelo base, no reproducidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Cuantizacion GGUF y imatrix de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

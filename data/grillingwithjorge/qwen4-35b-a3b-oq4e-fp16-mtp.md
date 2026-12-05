# GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario GrillingWithJorge. El modelo base es un MoE (mezcla de expertos) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text). Esta version concreta esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX.

La publicacion resuelve un problema practico: hacer viable un MoE multimodal de gran tamano en Macs con memoria unificada limitada. Para ello se aplica la cuantizacion oQ nivel 4 "enhanced" (oQ4e) con la herramienta oMLX 0.8.5, se preservan las capas MTP (multi-token prediction) del modelo original y se fija el dtype en float16 para evitar la penalizacion de bfloat16 en chips M1 y M2, que carecen de soporte nativo para ese formato.

El resultado es un repositorio de 36,1 GB que, segun las mediciones del autor en un M4 Pro de 48 GB, alcanza unos 46-61 tokens/s de generacion y hasta 819 tokens/s de prefill con contextos de 8K, con un pico de memoria de 22,8-27,3 GB segun la longitud de contexto (hasta 131.072 tokens). Es relevante para desarrolladores que quieran evaluar un MoE multimodal de ultima generacion en hardware de consumo Apple sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal, transformer con capas MTP (multi-token prediction); familia qwen4_moe |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B nominales con 3B activos |
| Parametros activos | Aproximadamente 3.000 millones (segun denominacion A3B); no confirmado en la informacion disponible |
| Longitud de contexto | Hasta 131.072 tokens en las pruebas del autor; limite maximo no especificado |
| Tipos de cuantizacion | oQ nivel 4 enhanced (oQ4e) con dtype float16; pesos cuantizados a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, libreria MLX; requiere ejecucion de codigo remoto (trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de entrada (texto e imagen). La variante aqui descrita conserva la arquitectura original, incluidas las capas MTP (multi-token prediction), que permiten predecir varios tokens por paso y potencialmente acelerar la decodificacion. El pipeline declarado es image-text-to-text, lo que confirma soporte de vision.

Esta publicacion no entrena el modelo: es una cuantizacion post-entrenamiento realizada con oMLX 0.8.5 mediante `quantize_oq_streaming`, con `oq_level=4`, `enhanced=True`, `dtype="float16"`, `preserve_mtp=True` e `imatrix_reuse_cache=True`. La eleccion de float16 responde a que los chips M1 y M2 no tienen soporte nativo de bfloat16 y lo ejecutan mas lento; en M3 o posteriores el autor sugiere una build en bfloat16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada de vision incluida en esta build.
- Prediccion multi-token (MTP) preservada, orientada a acelerar la generacion.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagenes y texto, por lo que puede usarse para describir capturas, diagramas o documentos escaneados directamente en un equipo Apple Silicon sin enviar datos a la nube.
- Procesamiento de documentos largos: con contexto de hasta 131.072 tokens (probado por el autor), es adecuado para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Prototipado de agentes con vision: al combinar entrada de imagen y generacion de texto, sirve para construir flujos que interpretan pantallas o imagenes y generan acciones o respuestas.
- Desarrollo y pruebas offline en portatiles: la build en float16 y 4 bits permite ejecutar un MoE de gran tamano en M1/M2/M4 sin GPU dedicada, util para iterar en local antes de desplegar en servidor.
- Generacion aumentada por recuperacion (RAG) en local: el contexto largo y la ventana de 131K permiten inyectar muchos fragmentos recuperados; el pico de memoria medido (hasta 27,3 GB) encaja en Macs de 32-48 GB.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de oQ4e frente al modelo original en tareas de texto e imagen, con las cifras de throughput del autor como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de throughput en un M4 Pro de 48 GB (pasada no optimizada, contexto de codigo):

| Prueba (PP/TG) | TTFT (ms) | TPOT (ms) | PP TPS | TG TPS | E2E (s) | Memoria pico |
|---|---|---|---|---|---|---|
| PP 1024 / TG 128 | 1889,0 | 16,4 | 542,1 | 61,3 | 4,0 | 22,8 GB |
| PP 4096 / TG 128 | 5820,5 | 28,7 | 703,7 | 35,1 | 9,5 | 23,2 GB |
| PP 8192 / TG 128 | 9993,0 | 21,5 | 819,8 | 46,9 | 12,7 | 23,3 GB |
| PP 16384 / TG 128 | 20277,6 | 18,7 | 808,0 | 53,8 | 22,7 | 23,7 GB |
| PP 32768 / TG 128 | 42388,7 | 20,1 | 773,0 | 50,0 | 45,0 | 24,2 GB |
| PP 65536 / TG 128 | 85959,6 | 21,8 | 762,4 | 46,2 | 88,8 | 25,1 GB |
| PP 131072 / TG 128 | 172157,9 | 21,9 | 761,3 | 46,1 | 175,1 | 27,3 GB |

Resultados con batching (contexto de codigo): 1x baseline 61,3 TG TPS y 542,1 PP TPS; 2x 81,7 TG TPS (1,33x); 4x 113,0 TG TPS (1,84x); 8x 158,2 TG TPS (2,58x).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta picos de 22,8 GB con contexto de 1K y hasta 27,3 GB con 131K tokens. El repositorio ocupa 36,1 GB en disco.
- Hardware objetivo: Macs con Apple Silicon. La build en float16 esta pensada para M1 y M2; en M3 o posteriores se recomienda una build en bfloat16.
- Cabe en GPU de consumo Apple: si, en equipos con al menos 32 GB de memoria unificada (el autor probo en un M4 Pro de 48 GB). No se dispone de datos para GPUs NVIDIA.
- Opciones de despliegue: libreria MLX (formato nativo); requiere `trust_remote_code=True` o activar la ejecucion de codigo remoto en la app o servidor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT de 1,9 s (1K) a 172 s (131K); generacion de 35-61 tokens/s en single request; hasta 158 tokens/s con batch 8x, segun las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia, el unico punto de comparacion documentado es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 56,8B reales (35B/3B activos nominales) | hasta 131K probado | 4 bits oQ4e, float16 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (base) | 35B/3B activos nominales | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que lo cuantifiquen.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`), lo que implica confiar en el codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- La build esta optimizada para Apple Silicon (MLX); no es directamente portable a CUDA, vLLM ni llama.cpp sin conversion.
- float16 es la eleccion para M1/M2; en M3 o posteriores puede ser suboptima frente a bfloat16.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no especificados; no se puede garantizar cobertura multilingue.
- Capacidades de tool calling, agentes y modo thinking no confirmadas para esta build.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones completas remiten al modelo base Qwen/Qwen4-35B-A3B.
- El modelo tiene pocas descargas (75) y 0 likes; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oMLX (referenciada en la model card como `omlx.oq`): no disponible enlace directo en la informacion proporcionada.

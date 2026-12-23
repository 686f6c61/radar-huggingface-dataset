# FlashUniQ/Inkling-2-Mini-FlashUniQ-GGUF

## Resumen

Inkling-2-Mini-FlashUniQ-GGUF es una cuantizacion GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario FlashUniQ. El modelo base emplea una arquitectura de mezcla de expertos (MoE) dispersa y con bucles (3x Looped Sparse MoE 26B-A3B, 128 expertos con top-8, vocabulario de 201k con softcapping), con aproximadamente 26.070 millones de parametros totales segun los metadatos del Hub.

La particularidad de esta publicacion no es el modelo en si, sino el metodo de cuantizacion: FlashUniQ convierte el checkpoint UD-Q4_K_XL original (17,63 GB) a un formato de 15,92 GB (-9,7%) en 29,5 segundos, sin datos de calibracion ni imatrix, empleando un unico codebook 2D universal de 1 KB (VQ2D_K256 + H16, 4,25 bpw) y una cabeza LM MIPS de dos etapas invariante a escala. Es relevante porque demuestra una via de compresion rapida y casi sin perdida de precision, aunque requiere un runtime Metal parcheado especifico para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3x Looped Sparse MoE (inkling2_loop), 128 expertos top-8 |
| Parametros totales | 26.070.390.272 (~26B) |
| Parametros activos | ~3B (denominacion 26B-A3B) |
| Longitud de contexto | Verificado hasta 128k (benchmarks entre 2k y 8k en single-stream, 15k-30k en batched) |
| Tipos de cuantizacion | FlashUniQ VQ2D_K256 + H16 (4,25 bpw); fuente UD-Q4_K_XL con expertos NVFP4 nativos y capas Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (formato wire VQ2D_K256 propio de FlashUniQ) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini utiliza una arquitectura de transformer con mezcla de expertos dispersa y con bucles: tres iteraciones de bloque MoE con 128 expertos y enrutamiento top-8, vocabulario de 201k tokens con softcapping y una cabeza LM MIPS de dos etapas invariante a escala en la version cuantizada. La cuantizacion FlashUniQ preserva los 40 tensores de expertos NVFP4 entrenados nativamente y los gates de control del bucle en F32, mientras comprime los 76 tensores Q8_0 de atencion y capas tardias de expertos (de 3,43 GB a 1,71 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. La innovacion tecnica destacable de esta publicacion es el propio metodo FlashUniQ: cuantizacion en 29,5 segundos con un codebook universal de 1 KB, sin calibracion, con 4/4 salidas bit-exactas respecto a la variante MIPS=0 en la configuracion MIPS=1.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matematicas: el modelo base obtiene 100% en GSM8K y 70-72,5% en MATH-500 segun los benchmarks publicados.
- Codigo: 95% en CRUXEval-O.
- Conocimiento general: 60-62,5% en MMLU-Pro.
- Capacidad de contexto largo: verificado hasta 128k tokens con `--kv-unified`.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se ha documentado soporte explicito de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 15,92 GB y se ejecuta a 13,33-13,75 tok/s en un M5 Pro de 64 GB, adecuado para prototipos de chat en local sin depender de la nube.
- Razonamiento matematico y resolucion de problemas: con 100% en GSM8K y ~70% en MATH-500, sirve para tutoria o validacion de ejercicios en entornos educativos.
- Evaluacion de codigo y generacion asistida: el 95% en CRUXEval-O permite usarlo en tareas de prediccion de salidas y revision de fragmentos de codigo.
- Procesamiento de documentos largos: la ventana verificada de 128k tokens permite resumir contratos, informes o articulos extensos en una sola pasada.
- Experimentacion con cuantizacion e investigacion: el formato FlashUniQ y el runtime Metal parcheado son un banco de pruebas para estudiar metodos de compresion sin calibracion.
- Despliegue en estaciones de trabajo Mac: para equipos que ya trabajan en macOS y quieren inferencia local con un modelo de 26B sin GPU dedicada NVIDIA.

## Benchmarks y rendimiento

### Velocidad de decodificacion (Apple M5 Pro, 64 GB, Metal)

| Modelo | Tamano | Single-stream | Batched (-np 6) | Notas |
|---|---:|---:|---:|---|
| UD-Q4_K_XL (fuente) | 17,63 GB | 12,90 tok/s | 21,6 tok/s | Baseline |
| UD-Q4_K_XL + MIPS=1 | 17,63 GB | 13,13 tok/s (+1,8%) | — | Sin perdida |
| FlashUniQ (MIPS=0) | 15,92 GB | 13,33 tok/s (+3,3%) | — | NVFP4 nativo preservado |
| FlashUniQ (MIPS=1) | 15,92 GB | 13,75 tok/s (+6,6%) | 22,2 tok/s (+2,8%) | 4/4 bit-exact vs MIPS=0 |

### Precision (suite Unsloth de 4 benchmarks, greedy, 160 preguntas)

| Modelo | MMLU-Pro | GSM8K | MATH-500 | CRUXEval-O | Global | Delta vs original (IC 95%) |
|---|---:|---:|---:|---:|---:|---:|
| UD-Q4_K_XL | 60,0% | 100,0% | 72,5% | 95,0% | 81,88% | Baseline |
| FlashUniQ (MIPS=1) | 62,5% | 100,0% | 70,0% | 95,0% | 81,88% | +0,00 pp (-3,12 a +3,12) |

## Requisitos de hardware

- VRAM/unified memory: 15,92 GB para el archivo GGUF; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen a la cache KV en contextos largos.
- GPU recomendadas: Apple M5 Pro con 64 GB (unico hardware con benchmarks publicados). No hay datos para NVIDIA.
- GPU consumer: en Apple Silicon cabe en equipos con 32 GB o mas de memoria unificada. No se ha probado en RTX 4090 ni similares.
- Despliegue: requiere el runtime Metal parcheado de FlashUniQ (repositorio github.com/mohdyaser/FlashUniQ). El `llama.cpp` estandar no puede leer el formato wire VQ2D_K256. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 13,75 tok/s en single-stream y 22,2 tok/s con `-np 6` en M5 Pro; no hay mediciones de latencia por token ni first-token latency.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-FlashUniQ-GGUF | ~26B (A3B) | 128k verificado | 81,88% global (4-bench) | apache-2.0 | GGUF + runtime Metal FlashUniQ |
| UD-Q4_K_XL (fuente del base) | ~26B (A3B) | 128k verificado | 81,88% global (4-bench) | apache-2.0 | GGUF estandar llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | ~26B (A3B) | no disponible | no disponible | apache-2.0 | safetensors en el Hub |

No se dispone de datos sobre otros modelos comparables de la misma categoria (MoE ~26B activos ~3B) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime Metal parcheado y solo funciona en Apple Silicon; no es compatible con llama.cpp estandar ni con backends CUDA o ROCm segun la informacion disponible.
- El modelo es una cuantizacion de 4,25 bpw: la perdida de precision global es de 0,00 pp con IC 95% de -3,12 a +3,12, pero en MATH-500 se observa una caida de 2,5 pp (72,5% a 70,0%).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base no tiene datos publicados sobre sesgos.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- El modelo card no documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos.
- La licencia apache-2.0 permite uso comercial, pero el runtime FlashUniQ debe revisarse por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.
- Los benchmarks se limitan a 160 preguntas en una unica configuracion greedy; no se han publicado evaluaciones extensas ni de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlashUniQ/Inkling-2-Mini-FlashUniQ-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime FlashUniQ: https://github.com/mohdyaser/FlashUniQ

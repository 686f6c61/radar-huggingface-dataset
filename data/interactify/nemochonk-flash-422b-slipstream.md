# Interactify/NemoChonk-Flash-422B-Slipstream

## Resumen

NemoChonk-Flash-422B-Slipstream es un paquete de pesos preempaquetados por Interactify derivado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de Mistral de 422.000 millones de parametros totales con 24.000 millones activos. No es un modelo nuevo: es una reformateo y cuantizacion hibrida orientada a un motor de inferencia concreto, Slipstream (CUDA/C++), sobre dos nodos NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada cada uno) con tensor parallelism TP2.

Su relevancia radica en que consigue meter el 422B completo, junto con una cache KV de 512K tokens por dos slots concurrentes, dentro de 2x 128 GB de memoria unificada, con 95,97 GiB de pesos por rango. Para ello combina MXFP4 nativo sin perdida en los primeros 4 y ultimos 4 bloques MoE y el drafter MTP, cuantizacion H3 de 3,25 bpp (Hadamard-64 Lloyd-Max, 15,0 dB SNR) en los 28 bloques MoE intermedios y MXFP8 en todas las proyecciones densas, GDP, DSA, compartidas y de cabeza.

El paquete se publica como archivos `weights.vbin` + `index.json` por directorio, no como safetensors, y se carga directamente en Slipstream sin repack en tiempo de ejecucion. La licencia es la Mistral 5 Ecosystem Open Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DSA (Deep Sparse Attention), bloques GDP, proyecciones compartidas y drafter MTP |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (A24B) |
| Longitud de contexto | 524.288 tokens (512K x 2 slots concurrentes, KV en FP8) |
| Tipos de cuantizacion | Hibrida: MXFP4 nativo (4 primeros + 4 ultimos bloques MoE y MTP), H3 3,25 bpp Hadamard-64 Lloyd-Max (28 bloques MoE intermedios), MXFP8 (denso/DSA/compartido/GDP/head), KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | Slipstream (`weights.vbin` + `index.json`), no safetensors; tokenizador Tekken v15 (`tokenizer.json`) incluido |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE disperso de Mistral con 422B de parametros totales y 24B activos, del que se conocen por la model card la presencia de DSA (atencion dispersa), bloques GDP, proyecciones compartidas y un drafter MTP para decodificacion especulativa. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovacion especifica de esta version es la cuantizacion hibrida disenada por Interactify: los bloques mas sensibles (extremidades MoE y drafter MTP) conservan MXFP4 nativo sin perdida, los 28 bloques intermedios usan H3 a 3,25 bits por parametro con transformada de Hadamard-64 y cuantizacion Lloyd-Max (15,0 dB SNR, dequantizacion sin LUT basada en registros), y el resto de proyecciones pasa a MXFP8. Segun las mediciones publicadas, el error de norma en estado oculto frente a una referencia FP32 exacta es del 0,68% en 16 bloques (incluidos 6 bloques MoE H3 consecutivos), con determinismo de traza bit a bit y coincidencia bit-exacta entre draft y serial en contextos dispersos de 4K, 16K y 64K.

## Capacidades

- Generacion de texto autoregresiva, pipeline text-generation.
- Razonamiento y generacion de codigo y matematicas implicitas en la familia Mistral NemoChonk (no detallado en la model card).
- Decodificacion especulativa con drafter MTP integrado (modo copy-verify).
- Contexto largo de hasta 524.288 tokens con dos slots KV concurrentes.
- Atencion dispersa (DSA) para escalar a contextos de 64K+ sin colapso de throughput.
- Servicio via router multi-modelo expuesto como API compatible con OpenAI y Anthropic en el puerto 8080.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Procesado de repositorios completos: con 512K tokens de contexto por slot, el modelo cabe sobre codigo fuente de un monorepo entero sin trocear, permitiendo tareas de anallisis, refactorizacion o respuesta a preguntas sobre el codigo en una sola pasada.
- Asistentes de larga duracion en local: el despliegue en 2x DGX Spark permite mantener conversaciones multi-turno con historial de cientos de miles de tokens en una maquina de sobremesa de dos nodos, sin salida a la nube.
- Generacion de codigo con decodificacion especulativa: los 25,6-28,9 tok/s en modo codigo con MTP y 64,2-71,1 tok/s en copy-verify a 4K-64K hacen viable la asistencia interactiva en un entorno local de desarrollo.
- Servidor unificado OpenAI + Anthropic: el router integrado de Slipstream expone ambos protocolos en el puerto 8080, permitiendo sustituir endpoints de nube por inferencia local sin reescribir clientes.
- Investigacion sobre cuantizacion hibrida: el paquete sirve como referencia reproducible para estudiar el compromiso entre MXFP4, MXFP8 y H3 a 3,25 bpp con metricas de error de norma de estado oculto del 0,68%.
- Analisis de documentos extensos (manuales tecnicos, jurisprudencia, libros): 512K tokens permiten cargar volumenes completos y hacer preguntas sobre ellos con un solo pase.
- Despliegues air-gapped: los pesos se cargan desde `weights.vbin` sin repack y el tokenizador va dentro del directorio, lo que simplifica instalaciones sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento y calidad de la cuantizacion sobre NVIDIA DGX Spark (TP2):

| Metrica | Valor |
|---|---|
| Prefill (BF16 Tensor Core DSA + BM=256 MoE) | 819-833 tok/s (4K), 808 tok/s (16K), 779 tok/s (64K) |
| Decode modo codigo (CUDA Graphs 1..512K + MTP) | 25,64-28,94 tok/s (17,12-17,16 tok/s serial) |
| Decode serial (4K-64K, sparse) | 15,57-16,58 tok/s |
| Decode copy-verify (4K-64K, sparse) | 64,24-71,14 tok/s |
| Error de norma de estado oculto vs FP32 | 0,68% en 16 bloques (incluye 6 H3 consecutivos) |
| Determinismo | 100% bit-identical; draft == serial en 4K/16K/64K |
| Peso por rango TP2 | 95,97 GiB / 103,05 GB |
| Arena KV por Spark | 114,39 GB (512K x 2 slots, FP8) |

## Requisitos de hardware

- VRAM/memoria: 95,97 GiB (103,05 GB) de pesos por rango TP2; arena KV de 114,39 GB por Spark. Requiere 2x DGX Spark (128 GB de memoria unificada cada uno), un total de 256 GB unificados.
- GPU soportadas: NVIDIA DGX Spark (GB10, sm_121a) es el unico target documentado. No se listan A100, H100 ni RTX 4090 como soportadas por este paquete concreto.
- Consumer GPU: no; 422B de parametros y 512K de contexto exceden cualquier GPU de consumo aunque se cuantizara mucho mas.
- Opciones de despliegue: motor Slipstream (CUDA/C++), via `python3 server/slipstream.py serve nemochonk-flash-422b --profile balanced`, o el router multi-modelo `bash server/router-ctl.sh start` con endpoints OpenAI y Anthropic en el puerto 8080. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa un formato `weights.vbin` propio.
- Latencia y throughput: prefill de 779-833 tok/s; decode serial de 15,57-16,58 tok/s; decode con MTP de 25,64-28,94 tok/s en codigo; copy-verify de 64,24-71,14 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Slipstream | 422B totales / 24B activos | 524.288 | `weights.vbin` (Slipstream) | Mistral 5 Ecosystem Open Weight | HF, 2x DGX Spark |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | safetensors (presumiblemente) | Mistral 5 Ecosystem Open Weight | HF |
| Otros MoE de ~400B activos ~20B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es con el modelo base del que deriva: comparten pesos de origen y licencia, pero el paquete Slipstream presupone un motor y hardware especificos (2x DGX Spark) y no es portable a otros formatos sin reconversion.

## Limitaciones y advertencias

- Formato propietario: los pesos son `weights.vbin` + `index.json` y solo cargan en Slipstream. No hay safetensors ni GGUF, por lo que no se pueden ejecutar en vLLM, llama.cpp, Ollama u otros motores sin repack.
- Hardware restringido: solo soporta TP2 en 2x DGX Spark (sm_121a). No funciona en A100, H100 ni GPU de consumo.
- La cuantizacion H3 a 3,25 bpp en 28 bloques MoE introduce un error de norma de estado oculto del 0,68% frente a FP32; no se documentan evaluaciones de calidad en tareas estandar (MMLU, HumanEval) tras cuantizar.
- Sin datos de sesgo, alucinacion ni idiomas soportados en la model card; el campo de idiomas figura como no disponible.
- La licencia es la Mistral 5 Ecosystem Open Weight License, con restricciones propias que deben verificarse en el enlace antes de cualquier uso comercial.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la ficha) sin validacion externa de terceros.
- El pipeline se declara solo como text-generation; no hay evidencia documentada de tool calling, vision ni capacidades multimodales.
- La disponibilidad de 512K de contexto asume dos slots concurrentes; el throughput real en contextos de 64K cae (prefill de 779 tok/s frente a 833 tok/s a 4K).

## Enlaces

- Hugging Face: https://huggingface.co/Interactify/NemoChonk-Flash-422B-Slipstream
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Motor Slipstream: https://github.com/Interactify/slipstream

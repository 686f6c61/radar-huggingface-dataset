# loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom

## Resumen

Qwen-Qwen3-VL-4B-Instruct-loom es un paquete de despliegue para AMD Loom del checkpoint GGUF Qwen/Qwen3-VL-4B-Instruct-GGUF, concretamente la cuantizacion Q4_K_M (Qwen3VL-4B-Instruct-Q4_K_M.gguf). Lo publica el usuario loom-draft y no es un modelo nuevo: es una conversion del modelo base de Qwen a programas `.loom` y una tarjeta `model.json`, generada con la herramienta loom-port sin intervencion de un LLM en el bucle.

El interes practico esta en el runtime: permite servir el checkpoint GGUF sin modificar sobre GPU AMD Strix Halo a traves de `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El modelo subyacente es un Qwen3-VL de 4.000 millones de parametros con capacidad de vision en su version original, aunque el runtime Loom de esta version no soporta entrada de imagen.

El paquete es un borrador experimental: la model card advierte de que los programas se generaron con un commit concreto de loom-port y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni el proceso de alineacion (RLHF/DPO) del modelo base Qwen3-VL-4B-Instruct en la informacion proporcionada. El paquete publicado no entrena ni modifica pesos: reproduce el GGUF original mediante kernels generados por loom-port contra ROCm/hrx-system.

La innovacion tecnica relevante esta en el runtime, no en el modelo. Loom compila los operadores del modelo a programas especificos para el dispositivo AMD y expone el modelo mediante `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card indica que no hay decodificacion especulativa disponible para este GGUF (no hay cabeza MTP ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con rendimiento medido hasta 32k tokens de contexto.
- Soporte de tool calling: la model card lo marca como "not determined" (no determinado).
- Razonamiento / modo thinking: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom en esta version, aunque el modelo base upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: no determinado.
- Concurrencia: 1 peticion concurrente.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que se puede integrar como backend compatible con OpenAI en aplicaciones que ya usan ese esquema de API.
- Procesamiento de documentos largos de hasta ~32k tokens: el modelo mantiene decodificacion a 27,3 tok/s con 32k de contexto y prefill de 111,7 tok/s para documentos de 32k, adecuado para resumen o extraccion sobre textos extensos en un equipo de escritorio con GPU integrada.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm b1412 en el mismo runner y los mismos prompts, util para decidir entre motores en despliegues AMD.
- Prototipado de agentes conversacionales de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en asistentes interactivos de uso individual mas que en servicios multiinquilino.
- Inferencia en entornos sin GPU NVIDIA: al estar orientado a ROCm y Strix Halo, cubre escenarios donde no hay CUDA disponible y se quiere servir un GGUF de 4B cuantizado a Q4_K_M.
- Reproduccion de resultados de rendimiento: la model card documenta el run de DevLab Dispatch (run 50635985349) y la metodologia, lo que permite repetir las mediciones en el mismo tipo de runner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento del runtime en AMD Strix Halo a 85 W frente a llama.cpp ROCm b1412:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 76,7 | +4 % |
| Decode tok/s, contexto 2k | 68,2 | +3 % |
| Decode tok/s, contexto 32k | 27,3 | -6 % |
| Prefill tok/s, documento 1k | 1688,8 | -23 % |
| Prefill tok/s, documento 2k | 1238,5 | -43 % |
| Prefill tok/s, documento 8k | 453,8 | -75 % |
| Prefill tok/s, documento 16k | 233,9 | -84 % |
| Prefill tok/s, documento 32k | 111,7 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: mismos GGUF, mismo runner y mismos prompts; Loom con espera activa; valores medianos de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Roofline no calculado.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (mediciones en runners AMD DevLab Dispatch, limite de potencia de 85 W).
- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un GGUF Q4_K_M de un modelo de 4B, por lo que el peso de los pesos es del orden de unos pocos GB, pero la cifra exacta no se indica.
- GPU recomendadas: AMD Strix Halo segun la model card; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPU AMD integradas Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade; el paquete es un borrador y requiere `loom-serve` compilado desde el commit 85a695125d de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput medido: 76,7 tok/s de decode en prompt corto, 27,3 tok/s a 32k de contexto, prefill de 1688,8 tok/s en 1k y 111,7 tok/s en 32k.
- Latencia: no disponible como valor absoluto; solo se publican tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen3-VL-4B-Instruct-loom | 4B | 40.960 tokens | Loom / loom-serve (AMD) | MIT | Paquete `.loom` en HF; requiere build especifico |
| Qwen/Qwen3-VL-4B-Instruct-GGUF | 4B | no disponible | llama.cpp, Ollama, vLLM y otros con GGUF | no disponible en la informacion | Publico en Hugging Face |
| llama.cpp ROCm b1412 (mismo GGUF) | 4B | 65.536 en la configuracion medida (`-c 65536`) | llama.cpp ROCm | segun el proyecto | Binario publicado |

La comparativa se limita al mismo checkpoint servido por motores distintos; no hay datos de benchmarks de calidad ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador: la model card indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin soporte de imagen en Loom, aunque el modelo base Qwen3-VL si la tiene; la capacidad multimodal no esta disponible en este paquete.
- Concurrencia limitada a 1 peticion concurrente, lo que descarta servicios multiinquilino.
- El prefill empeora notablemente frente a llama.cpp en documentos largos (hasta -89 % en 32k), por lo que no es adecuado para cargas con prompts muy extensos.
- No hay evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.
- Tool calling y sampling aparecen como "not determined"; no se deben asumir en produccion sin validacion previa.
- La licencia del paquete es MIT, pero no se detalla la licencia del modelo base en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50635985349

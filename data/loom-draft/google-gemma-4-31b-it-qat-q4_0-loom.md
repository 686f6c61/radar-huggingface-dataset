# loom-draft/google-gemma-4-31B-it-qat-q4_0-loom

## Resumen

`loom-draft/google-gemma-4-31B-it-qat-q4_0-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `google/gemma-4-31B-it-qat-q4_0-gguf` (`gemma-4-31B_q4_0-it.gguf`), es decir, la variante de Google Gemma 4 de 31.000 millones de parametros con cuantizacion consciente del entrenamiento (QAT) en `q4_0` y ajuste instructivo. El autor del paquete es `loom-draft` y el modelo subyacente es de Google.

El problema que resuelve es la ejecucion de Gemma 4 31B cuantizado sobre GPUs AMD mediante el runtime Loom (ROCm/hrx-system), orientado a equipos Strix Halo (APU de AMD con memoria unificada). El paquete no contiene los pesos completos: el repositorio ocupa 0,1 GB porque solo incluye los programas generados y la tarjeta del modelo, que se descargan aparte con `loom-fetch`.

Es relevante ahora porque documenta un runtime alternativo a llama.cpp sobre ROCm con mediciones publicas de rendimiento (decode y prefill hasta 32k de contexto) en Strix Halo a 85 W, aunque se trata de un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, modelo base de Google; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 31B (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | `q4_0` con QAT (quantization-aware training) en el checkpoint base; el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun los metadatos del repositorio) |
| Formato de pesos | GGUF (checkpoint base `google/gemma-4-31B-it-qat-q4_0-gguf`); empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | `google/gemma-4-31B-it-qat-q4_0-gguf` |
| Tamano del repositorio | 0,1 GB (sin pesos; solo programas y tarjeta) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base de Google Gemma 4 31B en su variante instruct y QAT con cuantizacion `q4_0`. La informacion proporcionada no detalla el numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) del modelo subyacente; esos datos deben consultarse en la model card de `google/gemma-4-31B-it-qat-q4_0-gguf`.

El paquete Loom anade una capa de ejecucion especifica: los programas `.loom` se generan con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`) y exponen un servidor compatible con la API de chat completions de OpenAI. El preset usa `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional con ajuste instructivo (`-it`), servida mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con mediciones de prefill hasta 32k de documento.
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: no determinado en la tarjeta del paquete.
- Sampling: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las soporta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens por peticion (preset).

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete sirve un endpoint compatible con OpenAI a traves de `loom-serve` o Lemonade, permitiendo integrar un modelo de 31B cuantizado en aplicaciones locales sin GPU dedicada, con un contexto de 40.960 tokens por peticion.
- Procesamiento de documentos largos (hasta 32k tokens): las mediciones de prefill (157,9 tok/s a 32k) permiten resumir, extraer informacion o responder preguntas sobre documentos extensos en un unico contexto, aunque con una sola peticion concurrente.
- Evaluacion comparativa de runtimes sobre ROCm: el paquete incluye metodologia y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), por lo que es util como banco de pruebas reproducible para medir decode y prefill en Strix Halo a 85 W.
- Prototipado de agentes conversacionales de un solo hilo: con 4.096 tokens de salida maxima y contexto largo, se pueden encadenar conversaciones multi-turno con historial extenso, siempre que no se requiera paralelismo (concurrencia 1).
- Desarrollo y validacion de kernels Loom: el paquete sirve para probar el generador `loom-port` y el runtime `loom-serve` en un modelo real de 31B, aunque las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT declarada en el repositorio facilita la integracion en proyectos internos, con la advertencia de que el modelo base tiene su propia licencia de Google que debe verificarse por separado.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D06), Linux, limite de potencia 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 10,0 | -14 % | no calculado |
| Decode tok/s, contexto 2k | 9,5 | -10 % | no calculado |
| Decode tok/s, contexto 32k | 8,2 | -9 % | no calculado |
| Prefill tok/s, documento 1k | 256,8 | -13 % | no calculado |
| Prefill tok/s, documento 2k | 256,8 | -18 % | no calculado |
| Prefill tok/s, documento 8k | 229,3 | -24 % | no calculado |
| Prefill tok/s, documento 16k | 199,0 | -25 % | no calculado |
| Prefill tok/s, documento 32k | 157,9 | -26 % | no calculado |
| 4 streams, decode agregado tok/s | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medicion del 17 de diciembre de 2026. Un margen dentro de ±3 % se considera empate.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el checkpoint es un GGUF `q4_0` de 31B, lo que situa el peso de los pesos en torno a 16-18 GB antes de overhead de contexto y pool, pero la informacion proporcionada no da una cifra oficial.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), entorno de medicion en runners AMD DevLab Dispatch a 85 W.
- Cabe en GPU consumer: no disponible (las mediciones son exclusivamente sobre Strix Halo; no hay datos para RTX 4090, A100, H100 u otras).
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/google-gemma-4-31B-it-qat-q4_0-loom`); para el runtime en borrador es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. El checkpoint base GGUF puede servirse tambien con llama.cpp ROCm, que es la referencia de comparacion.
- Latencia y throughput estimados: decode de 10,0 tok/s con prompt corto y 8,2 tok/s a 32k; prefill de 256,8 tok/s a 1k-2k y 157,9 tok/s a 32k (Strix Halo, 85 W, espera activa).
- Concurrencia: 1 peticion concurrente; el preset usa pool de memoria fijo (`--pool_backing=fixed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/google-gemma-4-31B-it-qat-q4_0-loom` | 31B | 40.960 tokens | GGUF `q4_0` QAT empaquetado en Loom | MIT (repositorio) | Hugging Face, runtime en borrador |
| `google/gemma-4-31B-it-qat-q4_0-gguf` | 31B | no disponible en la informacion | GGUF `q4_0` QAT | no disponible en la informacion | Hugging Face (checkpoint base) |
| llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF | 31B | 65.536 (`-c 65536`) | GGUF `q4_0` | runtime open source | Disponible; referencia de rendimiento (+9 % a +26 % frente a Loom en las metricas medidas) |

No hay datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` commit `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Correccion sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en todas las metricas medidas: entre -9 % y -14 % en decode y entre -13 % y -26 % en prefill.
- Sin decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput de decode.
- Concurrencia de 1 peticion y maximo de 4.096 tokens de salida por peticion en el preset.
- Sin soporte de imagen ni de audio en Loom, aunque el modelo upstream si los soporta.
- Tool calling, razonamiento/thinking y sampling figuran como "not determined".
- El repositorio no contiene los pesos (0,1 GB); hay que descargarlos aparte con `loom-fetch` o Lemonade.
- Licencia: el repositorio declara MIT, pero el modelo base es de Google y su licencia debe verificarse por separado antes de uso comercial.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; son inherentes al modelo base y deben evaluarse con el checkpoint de Google.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin consultar la model card del modelo base.
- Las mediciones se hicieron en runners Strix Halo a 85 W con espera activa de GPU; los resultados pueden variar en otro hardware o configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/google-gemma-4-31B-it-qat-q4_0-loom
- Checkpoint base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch (benchmark): https://github.com/loom-fun/loom-port/actions/runs/50093496979
- `info.json` con datos brutos de throughput y roofline: referenciado en la model card como `info.json` del repositorio

# loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom

## Resumen

`loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system), generado con la herramienta `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M `noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-GGUF`. No es un modelo nuevo: es un artefacto de empaquetado (programas `.loom` y una tarjeta `model.json`) que permite servir el modelo base en GPUs AMD mediante `loom-serve` o Lemonade, con una API compatible con OpenAI en `/v1/chat/completions`.

El modelo subyacente es una variante "abliterated" de Qwen3-VL en version 8B Instruct, es decir, un modelo multimodal de vision-lenguaje de aproximadamente 8.000 millones de parametros al que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) sobre el checkpoint original de Huihui. En este paquete Loom, sin embargo, la entrada de imagen no esta soportada: se sirve unicamente como modelo de texto con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada y experimental: esta publicado como borrador de runtime (commit `85a695125d` de loom-port sobre hrx-system `cffb8e5e85`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`. El repo ocupa 0,0 GB, tiene 72 descargas y 0 likes, y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-VL 8B Instruct; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | ~8B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificacion como Qwen3-VL-8B-Instruct en su variante "abliterated". El paquete Loom no modifica el checkpoint GGUF: segun la model card, se generan programas `.loom` y una tarjeta `model.json` "for the unmodified GGUF checkpoint", mediante el generador `loom-port` sin intervencion de un LLM en el bucle. El archivo de pesos referenciado es `Huihui-Qwen3-VL-8B-Instruct-abliterated-Q4_K_M.gguf`.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni detalles del proceso de abliteration aplicado por Huihui o por noctrex. Tampoco se documentan innovaciones tecnicas del runtime mas alla de la espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y el respaldo de memoria fijo (`--pool_backing=fixed`) usados en las mediciones. La decodificacion especulativa figura como no aplicable: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en formato conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion; una sola peticion concurrente.
- Salida maxima de 4.096 tokens (parametro `max_tokens` del preset).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream (Qwen3-VL) si la tiene.
- Tool calling / function calling: no determinado ("not determined" en la model card).
- Razonamiento o modo thinking: no aplicable segun la model card del paquete.
- Razonamiento esfuerzo (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un LLM de ~8B en GPUs AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con el preset incluido, sin necesidad de convertir pesos ni ajustar el GGUF.
- Pruebas de integracion con Lemonade: `lemonade pull loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom` descarga el paquete para experimentar con el flujo de servicio, aunque las versiones publicadas actuales pueden no servirlo sin recompilar.
- Evaluacion comparativa de motores de inferencia: util para replicar los benchmarks de la model card frente a `llamacpp-rocm/b1416` con el mismo GGUF y las mismas peticiones.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden analizar documentos de decenas de miles de tokens, aunque el rendimiento de prefill cae notablemente pasados los 8k tokens (407,2 tok/s a 8k frente a 1.152,2 tok/s a 1k).
- Experimentacion con modelos sin censura (abliterated): el checkpoint base elimina rechazos, lo que puede interesar en investigacion sobre comportamiento de modelos; requiere evaluacion propia de seguridad.
- Prototipado de asistentes de chat de un solo flujo: la API OpenAI-like permite integrarlo con clientes existentes que esperen ese endpoint, con la limitacion de una sola peticion concurrente.
- Referencia para desarrollo del runtime Loom: el paquete sirve como artefacto de prueba de la revision `85a695125d` de loom-port y del backend ROCm/hrx-system.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del motor (no de calidad del modelo) en AMD DevLab Dispatch Strix Halo a 85 W, comparadas con llama.cpp ROCm `llamacpp-rocm/b1416` sobre el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,7 | +2 % |
| Decode tok/s, contexto 2k | 40,9 | +2 % |
| Decode tok/s, contexto 32k | 21,4 | -6 % |
| Prefill tok/s, documento 1k | 1.152,2 | -4 % |
| Prefill tok/s, documento 2k | 940,6 | -23 % |
| Prefill tok/s, documento 8k | 407,2 | -62 % |
| Prefill tok/s, documento 16k | 222,3 | -77 % |
| Prefill tok/s, documento 32k | 108,8 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El roofline no fue calculado. Las mediciones son la mediana de 3 sesiones y se realizaron el 24 de diciembre de 2026 en un runner X2-LA03-S02-D04.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano (~8B en Q4_K_M) se situa en el rango de 5-6 GB para pesos, mas overhead del runtime y de la KV cache hasta 40.960 tokens, que no se cuantifica en la informacion proporcionada.
- GPU recomendadas: el paquete esta dirigido a AMD Strix Halo (APU con memoria unificada) y se ha medido en runners AMD DevLab Dispatch; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; el runtime es especifico de AMD via ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade. Para usar este paquete es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, ya que hrx-loom 0.3.0 no lo sirve.
- Latencia y throughput: decode de 43,7 tok/s con prompt corto y 21,4 tok/s con contexto de 32k; prefill de 1.152,2 tok/s a 1k y 108,8 tok/s a 32k (Strix Halo a 85 W, espera activa habilitada).
- Concurrencia: 1 peticion concurrente. Los resultados de 4 streams no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento motor (Strix Halo, Q4_K_M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3-VL-8B abliterated) | ~8B | 40.960 tok | Decode 43,7 tok/s; prefill 1k 1.152 tok/s | MIT | Borrador de runtime, 72 descargas |
| Mismo GGUF en llama.cpp ROCm b1416 | ~8B | 65.536 tok (`-c 65536`) | Referencia: Loom va +2 % en decode corto y -85 % en prefill 32k | MIT (checkpoint) | Publicado y estable |
| Qwen3-VL-8B-Instruct (upstream sin abliterar) | ~8B | no disponible | no disponible | no disponible | Ampliamente disponible, pero no es el artefacto comparado |

No se dispone de datos de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision no publicada de hrx-system; ni hrx-loom 0.3.0 ni Lemonade pueden servirlos sin recompilar `loom-serve`.
- Sin entrada de imagen: aunque el modelo base es Qwen3-VL (vision-lenguaje), Loom no soporta imagenes en este paquete.
- Tool calling y muestreo sin determinar: la model card marca ambas capacidades con "?" / "not determined".
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` aparecen como "no evidence"; no consta que las salidas coincidan token a token con la referencia de llama.cpp.
- Una sola peticion concurrente: no apto para cargas con paralelismo sin evaluar el escenario de multiples hilos (no medido).
- Caida de rendimiento en contextos largos: el prefill a 32k es un 85 % inferior al de llama.cpp en la misma GPU; el decode a 32k cae a 21,4 tok/s.
- Modelo "abliterated": se ha eliminado el comportamiento de rechazo del checkpoint original; riesgos de contenido nocivo y de sesgo deben evaluarse antes de cualquier uso en produccion.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada, pero aplicables a cualquier LLM de 8B.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT declarada por el autor del paquete; las condiciones del checkpoint base de Huihui/noctrex no se detallan en la informacion proporcionada y conviene verificarlas antes de uso comercial.
- Repo de 0,0 GB y 0 likes: estado experimental, con 72 descargas en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom
- Checkpoint base GGUF: https://huggingface.co/noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51525057305

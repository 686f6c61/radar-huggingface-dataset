# loom-draft/Hcompany-Holo-3.1-35B-A3B-loom

## Resumen

Holo-3.1-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-draft para el checkpoint GGUF sin modificar `Hcompany/Holo-3.1-35B-A3B-GGUF`, en su variante `q4_k_m.gguf`. No es un modelo nuevo ni un fine-tune: es un empaquetado generado con la herramienta `loom-port` que permite servir el modelo original sobre GPUs AMD mediante el runtime `hrx-loom` (del proyecto ROCm/hrx-system).

El modelo subyacente es un MoE de 35B parametros totales con 3B activos por token, orientado a tareas image-text-to-text segun el pipeline declarado en Hugging Face. El interes practico del paquete es que ofrece una alternativa de inferencia a llama.cpp en hardware AMD Strix Halo, con mediciones de rendimiento publicadas y comparadas frente a llama.cpp ROCm.

Es relevante ahora porque documenta el estado incipiente del ecosistema Loom para AMD: el propio autor advierte de que se trata de un runtime en borrador (draft runtime) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir, y que requiere compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE segun el nombre 35B-A3B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuta con `-c 65536` en la comparativa |
| Tipos de cuantizacion | Q4_K_M (unico GGUF empaquetado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO para el modelo base Holo-3.1-35B-A3B. El nombre indica una mezcla de expertos (MoE) con 35B parametros totales y 3B activos, y el pipeline de Hugging Face lo clasifica como image-text-to-text, lo que sugiere capacidades multimodales en el modelo original.

El paquete en si no modifica los pesos: contiene los programas generados por `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`), con backports de runtime propios. Las innovaciones tecnicas documentadas son de despliegue, no de modelado: espera activa de completaciones en GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y un servidor compatible con la API OpenAI de `/v1/chat/completions`. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa figura como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de la API `/v1/chat/completions` con formato OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente.
- Limite de 4.096 tokens de salida por defecto (campo `max_tokens` del preset).
- Tool calling: no determinado en la model card del paquete.
- Razonamiento / modo thinking: no determinado en la model card del paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado en la model card del paquete.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir un MoE de 35B en hardware AMD Strix Halo: el paquete permite ejecutar el GGUF Q4_K_M con `loom-serve` sobre `amdgpu://`, ofreciendo una via de despliegue alternativa a llama.cpp ROCm con rendimiento medido en el mismo equipo.
- Evaluacion de rendimiento de runtimes en AMD: los datos publicados (71,8 tok/s de decode en prompt corto, 1.626,8 tok/s de prefill en documento de 8k) sirven para comparar Loom frente a llama.cpp en runners DevLab Dispatch a 85 W.
- Chat conversacional local con contexto largo: la ventana de 40.960 tokens por peticion permite mantener conversaciones extensas o procesar documentos largos en una sola peticion, aunque con una sola peticion concurrente.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a herramientas que ya hablan ese protocolo (por ejemplo, mediante Lemonade una vez que soporte este runtime).
- Prototipado de pipelines de inferencia en AMD: util para desarrolladores que quieran probar el ecosistema Loom (loom-fetch, loom-serve) con un modelo MoE de referencia antes de adoptarlo en produccion.
- Procesamiento de documentos largos: los benchmarks de prefill hasta 32k tokens (1.141,7 tok/s) indican que el paquete esta pensado y medido para cargas de documentos extensos, no solo chat corto.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (runner DevLab Dispatch X2-LA03-S01-D02), limite de potencia de 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1408` usando el mismo GGUF, los mismos prompts y los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 71,8 | +0 % | no calculado |
| Decode tok/s, contexto 2k | 69,4 | -1 % | no calculado |
| Decode tok/s, contexto 32k | 50,4 | -13 % | no calculado |
| Prefill tok/s, documento 1k | 1.375,4 | +2 % | no calculado |
| Prefill tok/s, documento 2k | 1.582,6 | +15 % | no calculado |
| Prefill tok/s, documento 8k | 1.626,8 | +15 % | no calculado |
| Prefill tok/s, documento 16k | 1.402,1 | +8 % | no calculado |
| Prefill tok/s, documento 32k | 1.141,7 | +0 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa | no aplicable | no aplicable | no calculado |

Metodologia: medianas de 3 sesiones; sin drafting en ninguno de los dos motores; Loom cronometrado por el cliente y llama.cpp por su servidor; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Medicion del 2026-12-15 sobre hrx-loom `loom-serve` del commit `40c6eb6cf9` de loom-port (hrx-system `4804a02`). No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un modelo de 35B parametros ronda los 20 GB de pesos, pero el dato no se publica en la informacion disponible.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware en el que se han publicado mediciones.
- Cabe en GPU de consumo: si, en Strix Halo; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `40c6eb6cf9` de loom-port con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/Hcompany-Holo-3.1-35B-A3B-loom`), aunque el autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: 71,8 tok/s de decode en prompt corto, 50,4 tok/s con 32k de contexto y hasta 1.626,8 tok/s de prefill en documento de 8k, medidos a 85 W en Strix Halo con espera activa (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-3.1-35B-A3B-loom (este) | 35B totales / 3B activos | 40.960 tokens por peticion | 71,8 tok/s decode corto; 1.626,8 tok/s prefill 8k (Strix Halo, 85 W) | MIT | Paquete `.loom` en Hugging Face; runtime en borrador |
| Hcompany/Holo-3.1-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | MIT (heredada) | GGUF original en Hugging Face |
| llama.cpp ROCm b1408 con el mismo GGUF | 35B totales / 3B activos | 65.536 configurado en la comparativa | Referencia: empate en decode corto, +13 % en decode 32k, hasta -15 % en prefill | MIT (modelo) | Disponible y estable |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la referencia de llama.cpp.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene; el pipeline declarado (image-text-to-text) no se puede aprovechar en este paquete.
- Tool calling, razonamiento y muestreo no determinados: no hay confirmacion de que funcionen correctamente en este runtime.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por defecto.
- Caida de rendimiento con contexto largo: el decode pasa de 71,8 a 50,4 tok/s entre prompt corto y 32k de contexto (-13 % frente a llama.cpp en ese punto).
- Sin datos de idiomas, sesgos ni alucinacion; no hay informacion para evaluar estos riesgos.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime desaconseja produccion sin validacion propia.
- El repositorio tiene 0,0 GB y 1 descarga en el momento de la consulta, lo que indica un paquete recien publicado y sin adopcion verificada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Hcompany-Holo-3.1-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B-GGUF
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 49537914811): https://github.com/loom-fun/loom-port/actions/runs/49537914811

# loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF` (`LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`) para su ejecucion sobre GPU AMD Strix Halo mediante el runtime `hrx-loom`. Lo publica el usuario `loom-draft`, vinculado al proyecto `loom-port` del ecosistema Loom, y su proposito no es entrenar un modelo nuevo sino traducir un GGUF existente a un formato nativo optimizado para el stack ROCm/hrx-system.

El modelo subyacente es un LFM2.5 de 24B de parametros totales con 2B activos (variante MoE, segun la nomenclatura A2B), en una version "uncensored" derivada de la familia LFM2.5 de Liquid AI. El paquete se distribuye bajo licencia MIT y esta orientado a ejecucion local en hardware AMD con memoria unificada, donde el runtime Loom compite con llama.cpp ROCm.

Su relevancia es fundamentalmente de infraestructura: demuestra una ruta alternativa de inferencia para GGUF cuantizados Q4_K_M en Strix Halo, con mediciones publicadas frente a llama.cpp ROCm b1410. No obstante, el propio autor lo marca como "draft runtime" (los programas provienen de un commit concreto de `loom-port` y no son servibles con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade) y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5, variante MoE segun nomenclatura A2B; detalles de capas y atencion no disponibles) |
| Parametros totales | 24B (segun nombre del modelo) |
| Parametros activos | 2B (segun sufijo A2B del nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (archivo `LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el GGUF original es el checkpoint base |
| Tamano del repo | 0,0 GB (metadatos; el repo no contiene los pesos completos) |
| Descargas / likes | 102 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base (tipo de atencion, capas, normalizacion, mezcla de expertos). El nombre `LFM2.5-24B-A2B` indica una familia LFM2.5 de Liquid AI con 24B de parametros totales y 2B activos, lo que sugiere un diseno MoE, pero no se documentan el numero de expertos, el routing ni la composicion de datos de entrenamiento. La version "Uncensored" es un finetune del checkpoint `AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF` cuyos datos de ajuste no se detallan.

Lo que si documenta la ficha es la capa de despliegue: el paquete se genera con `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`), sin LLM en el bucle de generacion. El runtime expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ajustes de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se menciona decodificacion especulativa: la tabla de caracteristicas la marca como no aplicable y el GGUF no incluye cabeza MTP ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset Loom, con `max_tokens` por defecto de 4.096.
- Concurrencia de 1 peticion simultanea en el preset publicado.
- Tool calling: estado "no determinado" en la tabla de caracteristicas.
- Razonamiento / thinking: estado "no determinado"; no se documenta modo de razonamiento ni esfuerzo de razonamiento.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Muestreo: estado "no determinado".

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en equipos con memoria unificada, ofreciendo una alternativa a llama.cpp ROCm con un preset ya calibrado (pool fijo y espera activa de GPU).
- Evaluacion comparativa de runtimes: sirve para reproducir el benchmark publicado (decode y prefill a distintas longitudes de contexto) y comparar Loom frente a llama.cpp ROCm b1410 en el mismo GGUF y las mismas prompts.
- Chat de proposito general con contexto largo: con 40.960 tokens por peticion y 4.096 de salida, es adecuado para conversaciones multi-turno extensas o analisis de documentos largos en local, siempre que se acepte el limite de una sola peticion concurrente.
- Integracion en pipelines que hablan la API de OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes (por ejemplo, scripts con `curl` o librerias compatibles) sin adaptadores propios, cambiando solo la URL base.
- Prototipado de despliegues ROCm: util para equipos que quieran validar el flujo `loom-fetch` + `loom-serve` antes de adoptar el runtime en produccion, dado que el paquete incluye instrucciones de compilacion desde el commit exacto de `loom-port`.
- Banco de pruebas de cuantizacion Q4_K_M en 24B: permite medir el equilibrio entre calidad y throughput de un GGUF Q4_K_M de 24B con 2B activos en GPU integrada, con datos de referencia publicados (91 tok/s en decode corto, 1.901 tok/s en prefill de 1k).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm b1410 sobre AMD Strix Halo (DevLab Dispatch, limite de 85 W, mismas prompts y mismo GGUF):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 91,0 | +9 % |
| Decode tok/s, contexto 2k | 87,9 | +7 % |
| Decode tok/s, contexto 32k | 59,5 | -9 % |
| Prefill tok/s, documento 1k | 1.901,5 | -20 % |
| Prefill tok/s, documento 2k | 2.169,5 | -6 % |
| Prefill tok/s, documento 8k | 2.442,4 | -4 % |
| Prefill tok/s, documento 16k | 2.088,0 | -8 % |
| Prefill tok/s, documento 32k | 1.712,2 | -16 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia declarada: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y una para el resto), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, y margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-17 en runner X2-LA03-S02-D03; roofline no calculado. Conviene senalar que los resultados mezclan ventajas y desventajas: Loom gana en decode corto y medio, pero pierde entre un 4 % y un 20 % en prefill y un 9 % en decode a 32k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint es un GGUF Q4_K_M de un modelo de 24B, lo que en la practica exige del orden de 13-15 GB solo para pesos, mas cache KV para hasta 40.960-65.536 tokens; el autor no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: el paquete esta especificamente construido para `amdgpu://` en Strix Halo; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos con APU Strix Halo y memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `lemonade pull loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` y `loom-fetch` + `loom-serve`. La version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 91,0 tok/s en decode con prompt corto, 87,9 tok/s a 2k y 59,5 tok/s a 32k; prefill entre 1.712,2 y 2.442,4 tok/s segun longitud del documento (Strix Halo, 85 W, espera activa).
- Concurrencia: 1 peticion simultanea en el preset; la fila de 4 streams figura como no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom | 24B totales, 2B activos | 40.960 tokens (preset Loom) | MIT | Paquete Loom (`.loom` + `model.json`); repo sin pesos (0,0 GB) |
| AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF | 24B totales, 2B activos | no disponible | no disponible en esta ficha | GGUF Q4_K_M (`LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`) |
| LiquidAI/LFM2.5-24B-A2B | 24B totales, 2B activos | no disponible | no disponible en esta ficha | Modelo original de la familia; aparece como `model` en el ejemplo de peticion |
| llama.cpp ROCm b1410 (motor, no modelo) | n/a | 65.536 configurado | n/a | Runtime alternativo usado como referencia de rendimiento |

No hay datos suficientes para comparar calidad, licencias del modelo base ni requisitos de memoria de las alternativas. La unica comparacion cuantitativa disponible es de motor (Loom frente a llama.cpp) y se ha recogido en la seccion de benchmarks.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957` con backports de runtime; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos, y hay que compilar `loom-serve` desde ese commit exacto.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento inferior en prefill y en contextos largos: pierde hasta un 20 % en prefill de 1k y un 16 % en prefill de 32k, y un 9 % en decode a 32k, frente a llama.cpp.
- El repositorio pesa 0,0 GB: los pesos no estan alojados aqui; el paquete depende del GGUF base de `AtomicChat`.
- Version "uncensored": al tratarse de un finetune sin censura, no hay garantias de filtrado de contenido sensible; debe revisarse el comportamiento antes de exponerlo a usuarios finales.
- Concurrencia limitada a 1 peticion simultanea en el preset, con `max_tokens` de 4.096; no apto para cargas de alta concurrencia sin reconfigurar.
- Tool calling, razonamiento y muestreo sin determinar: no deben asumirse capacidades de function calling ni de thinking mode.
- Idiomas no declarados: no hay lista de idiomas soportados en el repo ni en la model card.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto, lo que limita el techo de latencia.
- Licencia MIT en el paquete Loom, pero la licencia del modelo base y del finetune "uncensored" no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Hardware restringido: validado solo en AMD Strix Halo; no hay datos de funcionamiento en NVIDIA ni en GPUs discretas AMD.
- Fecha de publicacion futura (2026-12-15) y 0 likes: proyecto muy reciente y con poca validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 49978922368): https://github.com/loom-fun/loom-port/actions/runs/49978922368
- `info.json` con throughput y fuentes de medicion: https://huggingface.co/loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom/blob/main/info.json

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla), Loom (marca de ropa francesa) y Loom de Atlassian, y no guardan relacion con el runtime Loom para AMD ni con este modelo; se descartan como fuentes.

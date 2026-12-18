# loom-draft/bartowski-gemma-4-12B-it-loom

## Resumen

`loom-draft/bartowski-gemma-4-12B-it-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF sin modificar `bartowski/gemma-4-12B-it-GGUF` en cuantizacion Q4_K_M, junto con un fichero `model.json` de configuracion y programas `.loom` generados automaticamente con la herramienta `loom-port`. No es un modelo nuevo ni un fine-tune: es una conversion de formato para poder ejecutar Gemma 4 12B instruct en GPU AMD (concretamente Strix Halo) mediante el servidor `loom-serve` con API compatible con OpenAI.

El interes practico esta en el rendimiento medido frente a llama.cpp ROCm en el mismo hardware: mejoras del 5-9 % en decodificacion con contexto corto y medio, y del 13-47 % en prefill para documentos de 1k a 16k tokens, con una perdida del 18 % en decodificacion a 32k de contexto. Es un artefacto experimental (runtime en borrador, sin gates de correccion superados y con 69 descargas en el momento de la consulta) orientado a validar el stack Loom sobre hardware AMD, no a produccion.

La ficha describe el paquete tal como lo publica su autor; los datos del modelo base (arquitectura, parametros, licencia original) no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Gemma 4 12B; no detallada en la model card) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp configurado con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo del paquete) |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Tamano del repo | 0,0 GB reportado por Hugging Face |
| Modelo base | `bartowski/gemma-4-12B-it-GGUF` |
| Runtime requerido | hrx-loom `loom-serve` compilado desde `loom-port` commit `c78994a957` (no compatible con hrx-loom 0.3.0 ni Lemonade publicados) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento ni modificacion de pesos: parte del GGUF `gemma-4-12B-it-Q4_K_M.gguf` de bartowski y lo traduce a programas `.loom` mediante `loom-port` (commit `c78994a957`), un generador que no usa un LLM en el bucle. Los programas se compilan contra `ROCm/hrx-system` (revision `4804a0259e`) con backports del runtime de loom-port. La arquitectura subyacente es la del modelo Gemma 4 12B instruct original, cuyos detalles (tipo de transformer, datos de entrenamiento, tokens vistos, RLHF/DPO) no se documentan en la informacion disponible.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom genera kernels especificos para el checkpoint y expone un servidor con API OpenAI (`/v1/chat/completions`). El preset usa espera activa de completions en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset de Loom.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Sampling: no determinado en la model card.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion del runtime Loom en hardware AMD Strix Halo: el paquete sirve para medir throughput de decodificacion y prefill frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, tal como documenta el autor en su tabla de benchmarks.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 741,9 tok/s a 16k y 552,5 tok/s a 32k, es adecuado para resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Asistente conversacional de un solo usuario en estacion de trabajo AMD: la API OpenAI permite conectar clientes existentes (curl, SDK de OpenAI) apuntando a `http://127.0.0.1:8080` sin adaptar el codigo cliente.
- Prototipado de pipelines de IA generativa sobre ROCm: al exponer `/v1/chat/completions`, se puede integrar en frameworks que hablan el protocolo OpenAI para validar flujos antes de migrar a un backend estable.
- Desarrollo y depuracion de kernels generados: los programas `.loom` y el `model.json` permiten inspeccionar la traduccion del GGUF a kernels y comparar su salida con la referencia de llama.cpp (gates `golden`, `compare`, `kl`).
- Benchmarking de inferencia en el borde: con 27,0 tok/s de decodificacion en prompt corto a 85 W, sirve para caracterizar el equilibrio rendimiento/potencia de un modelo de 12B cuantizado a Q4_K_M en un SoC AMD.

## Benchmarks y rendimiento

Benchmark del autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones; ruido de +-3 %):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,0 | +5 % |
| Decode tok/s, contexto 2k | 25,7 | +9 % |
| Decode tok/s, contexto 32k | 17,7 | -18 % |
| Prefill tok/s, documento 1k | 995,0 | +47 % |
| Prefill tok/s, documento 2k | 1018,6 | +40 % |
| Prefill tok/s, documento 8k | 897,8 | +25 % |
| Prefill tok/s, documento 16k | 741,9 | +13 % |
| Prefill tok/s, documento 32k | 552,5 | +0 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un 12B en Q4_K_M y el preset de Loom reserva un pool de memoria fijo, pero el autor no publica el consumo exacto.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (por ejemplo X2-LA03-S04-D04) con limite de potencia de 85 W.
- Compatibilidad con GPU consumer: no confirmada; el stack depende de ROCm y de kernels generados para el dispositivo `amdgpu://`, por lo que no se documenta soporte en GPUs NVIDIA ni en GPUs AMD discretas concretas.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` commit `c78994a957` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade una vez que exista una release de hrx-loom que incluya esa revision. No compatible con hrx-loom 0.3.0 publicado.
- Latencia y throughput: 27,0 tok/s de decodificacion en prompt corto, 25,7 tok/s a 2k y 17,7 tok/s a 32k; prefill de 995 a 552,5 tok/s segun longitud del documento (1k a 32k). Con un unico stream concurrente.
- Flags relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).

## Comparativa con modelos similares

| Aspecto | Loom (este paquete) | llama.cpp ROCm `b1410` | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Modelo | Gemma 4 12B it Q4_K_M | Gemma 4 12B it Q4_K_M | No puede servir este paquete |
| Formato | Paquete `.loom` + `model.json` | GGUF directo | Paquete Loom (revision anterior) |
| Decode corto (tok/s) | 27,0 | ~25,7 (+5 % para Loom) | no disponible |
| Decode 32k (tok/s) | 17,7 | ~21,6 (-18 % para Loom) | no disponible |
| Prefill 1k (tok/s) | 995,0 | ~677 (+47 % para Loom) | no disponible |
| Prefill 32k (tok/s) | 552,5 | ~552,5 (empate) | no disponible |
| Contexto | 40.960 tokens por peticion | 65.536 configurado en el benchmark | no disponible |
| Concurrencia | 1 peticion | `-np 1` en el benchmark | no disponible |
| Licencia | MIT (paquete) | MIT (paquete) | no disponible |

Los valores de llama.cpp de la columna se derivan de los margenes publicados por el autor; no se han medido de forma independiente. No se dispone de comparativas con otros modelos de 12B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` commit `c78994a957`; las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, y hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Regresion en contexto largo: la decodificacion a 32k es un 18 % mas lenta que llama.cpp ROCm, y el prefill a 32k solo empata.
- Funcionalidades sin determinar: tool calling, modo razonamiento y estrategia de sampling no estan verificados en este runtime.
- Modalidades perdidas: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si las tiene.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Licencia: el paquete declara MIT, pero la licencia y los terminos del checkpoint base `bartowski/gemma-4-12B-it-GGUF` no se detallan en la informacion disponible; conviene verificarlos antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; son los inherentes al modelo base Gemma 4 12B instruct.
- Hardware restringido: solo validado en AMD Strix Halo con ROCm; el uso de espera activa (`completion_spin_ns`) consume CPU de forma significativa mientras hay trabajo en GPU.
- Repositorio con 69 descargas y 0 likes en el momento de la consulta; tamano de repo reportado de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en el propio repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/gemma-4-12B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49995579530

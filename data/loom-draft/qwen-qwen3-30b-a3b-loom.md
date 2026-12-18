# loom-draft/Qwen-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/Qwen-Qwen3-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` mas una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-30B-A3B-GGUF`, en su variante `Qwen3-30B-A3B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune de pesos: es una reempaquetado del Qwen3-30B-A3B original para el runtime Loom, orientado a GPUs AMD (ROCm/hrx-system) y, segun las etiquetas del repo, a equipos Strix Halo.

El interes practico esta en que permite ejecutar Qwen3-30B-A3B (arquitectura MoE de Qwen, con 30B parametros totales y del orden de 3B activos por token, segun la nomenclatura A3B) mediante un servidor compatible con la API de OpenAI (`/v1/chat/completions`) sobre hardware AMD, con cifras de rendimiento comparadas frente a llama.cpp ROCm. La generacion se hizo con `loom-port` sin intervencion de un LLM en el bucle, por lo que los pesos subyacentes son los del GGUF original.

Es relevante ahora como ejemplo temprano de empaquetado de modelos GGUF para el ecosistema Loom y como referencia de rendimiento en Strix Halo, aunque se trata de un "draft runtime": las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas y hace falta compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen3-30B-A3B; no se detalla en la informacion disponible) |
| Parametros totales | 30B (segun el identificador Qwen3-30B-A3B) |
| Parametros activos | ~3B (segun el identificador A3B; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (sin pesos en el repo; solo el paquete Loom) |
| Modelo base | Qwen/Qwen3-30B-A3B-GGUF |
| Backend | ROCm / hrx-system (Loom), GPU AMD |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Tool calling | no determinado |
| Modo razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |
| Entrada de imagen / audio | no aplicable |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: reproduce el checkpoint `Qwen3-30B-A3B-Q4_K_M.gguf` de Qwen, un modelo de mezcla de expertos (MoE) de la familia Qwen3 con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La model card no aporta detalles propios sobre datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO; esos datos corresponden al modelo base de Qwen y no se documentan aqui.

La innovacion tecnica del repo es de infraestructura, no de modelado: `loom-port` (commit `c78994a957`) genera kernels y programas `.loom` contra `ROCm/hrx-system` (`4804a0259e`), con backports de runtime propios. El servidor `loom-serve` expone una API estilo OpenAI, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El benchmark se midio con la espera activa activada y sin decodificacion especulativa en ninguno de los dos motores.

## Capacidades

- Generacion de texto conversacional en formato chat mediante `/v1/chat/completions`.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3-30B-A3B, no verificadas de forma independiente en este paquete.
- Ventana de contexto efectiva de 40.960 tokens por peticion en el preset servido.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Modo razonamiento / thinking: estado "no determinado"; no se especifica si las etiquetas think del modelo base se preservan o procesan.
- Muestreo (temperatura, top-p, etc.): estado "no determinado".
- Sin soporte de entrada de imagen ni de audio (no aplicable).
- Sin decodificacion especulativa (no aplicable).
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutar un MoE de 30B en Q4_K_M sobre APUs Strix Halo con ROCm, con un rendimiento de decodificacion de 85,3 tok/s en prompt corto y 74,6 tok/s tras 2k tokens de contexto, lo que lo hace viable para asistentes interactivos en local.
- Procesado de documentos largos: con 40.960 tokens de contexto y un prefill de 1.398 tok/s para documentos de 1k y 621,5 tok/s para 32k, resulta adecuado para resumir, extraer o responder preguntas sobre documentos extensos en una sola pasada.
- Evaluacion de runtimes AMD: sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm (b1411) con el mismo GGUF, el mismo runner y los mismos prompts, tal como documenta la model card.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Despliegue mediante Lemonade: una vez que una release de `hrx-loom` incluya el commit necesario, el flujo `lemonade pull loom-draft/Qwen-Qwen3-30B-A3B-loom` permite instalar y servir el modelo desde la interfaz de Lemonade.
- Prototipado de pipelines de agentes y codigo: el modelo base Qwen3-30B-A3B es conocido por sus capacidades de codigo y razonamiento, de modo que el paquete puede usarse para experimentar con generacion de codigo y flujos multi-paso, siempre que se valide antes el soporte real de tool calling, que aqui figura como no determinado.
- Servicio de chat de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o estacion de trabajo individual mas que en servicios multiusuario.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D02), limite de potencia de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, runner, job y prompts. Valores en tokens por segundo (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 85,3 | +9 % |
| Decode tok/s, contexto 2k | 74,6 | +3 % |
| Decode tok/s, contexto 32k | 26,3 | -28 % |
| Prefill tok/s, documento 1k | 1398,0 | -16 % |
| Prefill tok/s, documento 2k | 1473,0 | -11 % |
| Prefill tok/s, documento 8k | 1334,2 | -8 % |
| Prefill tok/s, documento 16k | 938,2 | -17 % |
| Prefill tok/s, documento 32k | 621,5 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de +-3 % se considera empate por ruido del mismo runner. llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`. Loom se sirvio con espera activa (`completion_spin_ns=4294967295`). Sin barrido de ajuste en ninguno de los dos motores. Medicion del 2026-12-18. Roofline no calculado.

Compuertas de correccion declaradas en la model card (todas sin evidencia): `kernel_tests` (tests unitarios de kernels generados frente a referencias) no superada; `golden` (referencia llama.cpp con tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k a 32k) no superada; `compare` (comparacion token a token frente a llama.cpp) no superada; `kl` (proximidad de probabilidades al calculo exacto f32) sin resultado completo en la informacion disponible.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un MoE de 30B, lo que en la practica ronda los 17-19 GB de pesos, pero la model card no publica la cifra y el repo no incluye pesos.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las etiquetas `strix-halo` y las mediciones en DevLab Dispatch.
- Backend: ROCm via `hrx-system`; no se documenta soporte CUDA en esta ficha.
- Cabe en GPU de consumo: si, en equipos con memoria unificada suficiente como Strix Halo; no se confirma para GPUs discretas concretas (RTX 4090, etc.) porque el paquete solo se ha probado en AMD.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar (`pipx install "hrx-loom[hf]==0.3.0"`), y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-30B-A3B-loom`) cuando la release de `hrx-loom` incluya el commit necesario.
- Latencia y throughput: ver tabla de benchmarks; 85,3 tok/s en decode corto y 1.398 tok/s de prefill en documento de 1k sobre Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea; no hay datos de 4 streams (no medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen3-30B-A3B-loom (este paquete) | 30B totales, ~3B activos (MoE) | 40.960 tokens por peticion | 85,3 tok/s decode corto en Strix Halo; sin benchmarks de calidad publicados | MIT | HF, runtime Loom en borrador |
| Qwen/Qwen3-30B-A3B-GGUF (modelo base) | 30B totales, ~3B activos (MoE) | Configurable en llama.cpp (referencia con `-c 65536`) | Base de comparacion; llama.cpp ROCm b1411 usado como referencia | MIT (segun el paquete) | HF, ampliamente soportado por llama.cpp, vLLM y Ollama |
| Qwen3-30B-A3B servido con llama.cpp ROCm | 30B totales, ~3B activos (MoE) | 65.536 tokens en la configuracion de referencia | Mejor en contexto largo (decode 32k +28 % frente a Loom) y prefill; peor en decode corto (-9 %) | MIT | Disponible hoy, sin compilacion desde commit |
| Otros modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al propio modelo base y a su ejecucion con llama.cpp, porque la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como no superadas o sin evidencia en la model card; no hay verificacion publicada de que la salida coincida con la de llama.cpp.
- Rendimiento inferior en contexto largo: decode a 32k un 28 % por debajo del mejor llama.cpp y prefill entre un 8 % y un 23 % por debajo en documentos de 1k a 32k.
- Concurrencia limitada a una peticion; no apto para servicios multiusuario sin cambios.
- Salida maxima de 4.096 tokens por defecto en el preset.
- Tool calling, modo razonamiento y muestreo figuran como "no determinado": no deben asumirse en produccion sin pruebas propias.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sin soporte de imagen ni audio.
- Idiomas no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los inherentes al modelo base Qwen3-30B-A3B, no evaluados aqui.
- Licencia MIT declarada en el repo; conviene verificar las condiciones del modelo base Qwen3-30B-A3B antes de uso comercial.
- Mediciones realizadas en runners DevLab Dispatch que difieren entre sesiones; los margenes dentro de +-3 % se consideran empate.
- El repo no contiene pesos (tamano 0,0 GB): solo el paquete `.loom` y la tarjeta `model.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-30B-A3B-loom
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia del benchmark: https://github.com/loom-fun/loom-port/actions/runs/50233590734

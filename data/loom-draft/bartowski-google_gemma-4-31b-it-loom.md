# loom-draft/bartowski-google_gemma-4-31B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-31B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/google_gemma-4-31B-it-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es una conversion de formato que permite ejecutar el modelo Gemma 4 de 31B (variante instruct) sobre el runtime Loom de AMD, orientado a GPUs integradas Strix Halo con ROCm. El autor del paquete es `loom-draft`, generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El valor de este repositorio es de infraestructura, no de modelado: ofrece un preset de inferencia para Loom con mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware. En concreto, reporta entre un 3 % y un 39 % de mejora en prefill y entre un 4 % y un 8 % en decode segun la longitud de contexto, con 40.960 tokens de contexto por peticion y una sola peticion concurrente.

Es relevante ahora porque el ecosistema Loom se encuentra en fase de borrador: los programas se generaron contra una revision concreta de `hrx-system` que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir, por lo que requiere compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Gemma 4; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo del paquete; la del modelo base no se detalla) |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: hereda integramente el modelo base `google_gemma-4-31B-it` en su version GGUF cuantizada Q4_K_M de bartowski. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta si el modelo base emplea innovaciones como decodificacion especulativa o atencion lineal; en el paquete Loom, la decodificacion especulativa figura como "no aplicable" porque el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

La contribucion tecnica del repositorio es la conversion a Loom: `loom-port` (commit `c78994a957`) genera programas `.loom` y una tarjeta `model.json` contra `ROCm/hrx-system` (`4804a0259e`), con backports de runtime. El preset activa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. Las mediciones de rendimiento del autor usan esa configuracion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con rendimiento medido hasta 32k tokens de documento.
- Salida limitada a 4.096 tokens por peticion segun el preset.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento: no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream las tiene.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: estado "no determinado".

## Casos de uso

- Inferencia local en equipos con GPU integrada AMD Strix Halo: el paquete esta disenado y medido especificamente para runners Strix Halo con ROCm, con un preset que reserva memoria de forma fija y mantiene 11,0 tok/s de decode en prompt corto y 8,8 tok/s a 32k de contexto, lo que lo hace adecuado para asistentes locales en portatiles o mini-PC sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill sostenido de 200,5 tok/s a 32k tokens y el contexto de 40.960 tokens permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o documentacion tecnica de decenas de miles de tokens en una sola pasada.
- Servicio de chat compatible con OpenAI para prototipos: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, interfaces tipo chat) a `http://127.0.0.1:8080` sin adaptar el codigo de aplicacion, util para validar flujos antes de migrar a un backend en produccion.
- Evaluacion comparativa de runtimes: el repositorio incluye metodologia reproducible (mismo GGUF, mismo runner, mismos prompts, medianas de 3 sesiones) frente a llama.cpp ROCm `b1410`, por lo que sirve como banco de pruebas para decidir entre Loom y llama.cpp en hardware AMD.
- Integracion con Lemonade: el paquete se puede obtener con `lemonade pull loom-draft/bartowski-google_gemma-4-31B-it-loom` para entornos que ya gestionan modelos locales con Lemonade, una vez que la version publicada de `hrx-loom` incluya la revision necesaria.
- Despliegue controlado de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o estacion de trabajo individual donde no se requiere servir a multiples usuarios simultaneos.
- Investigacion sobre runtimes alternativos: los programas `.loom` generados sin LLM en el bucle y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) permiten estudiar la fidelidad numerica de kernels generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad del modelo) frente a llama.cpp ROCm `b1410` en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,0 | +4 % |
| Decode tok/s, contexto 2k | 10,4 | +8 % |
| Decode tok/s, contexto 32k | 8,8 | +6 % |
| Prefill tok/s, documento 1k | 352,9 | +39 % |
| Prefill tok/s, documento 2k | 363,2 | +33 % |
| Prefill tok/s, documento 8k | 322,6 | +22 % |
| Prefill tok/s, documento 16k | 267,7 | +13 % |
| Prefill tok/s, documento 32k | 200,5 | +3 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, mismo runner y mismos prompts; Loom servido con espera activa; medianas de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-17 en AMD Strix Halo (runner X2-LA03-S01-D07), Linux, `loom-serve` de `loom-port c78994a957`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de un modelo de 31B, por lo que el peso ronda los 18-19 GB en disco y requiere memoria unificada o VRAM equivalente, mas el pool de memoria fijo que reserva el preset.
- Hardware objetivo: GPUs integradas AMD Strix Halo con ROCm; las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el runtime Loom esta orientado a `amdgpu://`.
- GPU de consumo: no hay datos de compatibilidad con GPUs consumer NVIDIA; en AMD, el soporte documentado es Strix Halo.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`), con la salvedad de que las versiones publicadas todavia no sirven estos programas.
- Latencia y throughput: 11,0 tok/s de decode en prompt corto, 10,4 tok/s a 2k y 8,8 tok/s a 32k; prefill de 352,9 tok/s a 1k y 200,5 tok/s a 32k, con espera activa de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-31B-it-loom` | 31B (Q4_K_M) | 40.960 tokens (preset Loom) | 11,0 tok/s decode corto; 352,9 tok/s prefill 1k en Strix Halo | MIT (paquete) | Hugging Face, runtime Loom en borrador |
| `bartowski/google_gemma-4-31B-it-GGUF` | 31B (multiples cuantizaciones) | no disponible en la informacion | Referencia de comparacion en las mediciones del autor | no disponible | Hugging Face, GGUF para llama.cpp y similares |
| `google/gemma-4-31B-it` (upstream) | 31B | no disponible en la informacion | no disponible | no disponible | Modelo original con vision y audio, no soportados por Loom |

La comparativa se limita al mismo modelo en distintos formatos y runtimes; no se dispone de datos de modelos alternativos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `ROCm/hrx-system 4804a0259e` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Capacidades del modelo base no disponibles: vision y audio existen en el modelo upstream pero Loom no las soporta; tool calling, razonamiento y muestreo estan "no determinados".
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida maxima, lo que restringe su uso en produccion multiusuario.
- La espera activa de GPU (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo; el preset de memoria fija reserva el pool por adelantado.
- La licencia MIT declarada corresponde al paquete Loom; no se detalla la licencia del modelo base Gemma 4, que debe verificarse antes de uso comercial.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo base: no disponibles en la informacion proporcionada.
- Solo se ha medido en Strix Halo a 85 W; el rendimiento en otras GPUs o limites de potencia no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-31B-it-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion de `loom-port`: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 49995582390): https://github.com/loom-fun/loom-port/actions/runs/49995582390

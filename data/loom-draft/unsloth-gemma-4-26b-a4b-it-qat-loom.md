# loom-draft/unsloth-gemma-4-26B-A4B-it-qat-loom

## Resumen

`loom-draft/unsloth-gemma-4-26B-A4B-it-qat-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `unsloth/gemma-4-26B-A4B-it-qat-GGUF`, en concreto la cuantizacion `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`. El modelo subyacente es Gemma 4 26B A4B en version instruct y con cuantizacion consciente de cuantizacion (QAT), es decir, un modelo de 26.000 millones de parametros totales con 4.000 millones activos (arquitectura MoE, segun la nomenclatura A4B). El autor del paquete es `loom-draft`, y el modelo base procede de Unsloth.

La relevancia de este repositorio no esta en el modelo en si, sino en el runtime: Loom es un formato de programas compilados para GPUs AMD (ROCm/hrx-system) orientado a aceleradores como Strix Halo, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete se genera con `loom-port` sin intervencion de un LLM en el bucle, y la model card publica mediciones comparativas frente a llama.cpp ROCm en un runner AMD Strix Halo a 85 W.

Se trata de un paquete en estado de borrador ("draft runtime"): segun la propia model card, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El repo ocupa 0.0 GB y registra 178 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura A4B del checkpoint base); detalles internos no disponibles |
| Parametros totales | 26B (segun nombre del checkpoint) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) en el GGUF de origen; el paquete Loom se sirve como `q4_0-unquantized` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`); empaquetado como programas `.loom` + `model.json` |
| Modelo base | `unsloth/gemma-4-26B-A4B-it-qat-GGUF` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B A4B en variante instruct y QAT. La nomenclatura indica una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La variante QAT (quantization-aware training) implica que el modelo fue entrenado teniendo en cuenta la cuantizacion a 4 bits, de modo que la perdida de calidad al pasar a Q4_K_XL es menor que en una cuantizacion post-entrenamiento convencional. No se dispone de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Lo especifico de este repositorio es el empaquetado para Loom: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime. El servidor expone la API de chat completions y aplica un preset con contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola peticion concurrente. La model card indica que la decodificacion especulativa no esta habilitada en este paquete ("does not use the classified assist drafter yet").

## Capacidades

- Generacion de texto conversacional en formato instruct, servida mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con mediciones de rendimiento hasta 32k tokens de contexto.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las soporta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en aceleradores AMD con ROCm mediante `loom-serve`, ofreciendo un endpoint `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para prototipos de chatbots en estaciones de trabajo con GPU integrada de gran ancho de banda.
- Procesamiento de documentos largos en local: con 32k tokens de contexto medidos y un prefill de 235-272 tok/s, el modelo puede resumir o extraer informacion de documentos extensos sin salir del equipo, siempre que se acepte el limite de una peticion concurrente.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm y un `info.json` con datos brutos, por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en Strix Halo.
- Integracion en pipelines con API OpenAI: al exponer un endpoint compatible, puede conectarse a clientes y orquestadores existentes (por ejemplo, frameworks de agentes) que esperen la interfaz de chat completions, aunque el soporte de tool calling no esta confirmado.
- Despliegue con Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-gemma-4-26B-A4B-it-qat-loom` como via de instalacion, util para entornos donde Lemonade ya gestiona modelos locales.
- Investigacion sobre formatos compilados de inferencia: el repo documenta el flujo `loom-fetch` + `loom-serve` y las banderas de runtime (`completion_spin_ns`, `pool_backing=fixed`), relevante para quien estudie la compilacion de kernels y la gestion de memoria en ROCm.
- Escenarios con requisitos de privacidad: al ejecutarse en local sobre el GGUF Q4_K_XL, permite mantener los datos dentro de la infraestructura propia, con la salvedad de que la licencia MIT del paquete no sustituye necesariamente a la del modelo base.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,8 | -11 % |
| Decode tok/s, contexto 2k | 56,0 | -3 % |
| Decode tok/s, contexto 32k | 43,5 | -9 % |
| Prefill tok/s, documento 1k | 270,3 | -81 % |
| Prefill tok/s, documento 2k | 272,3 | -82 % |
| Prefill tok/s, documento 8k | 264,7 | -83 % |
| Prefill tok/s, documento 16k | 253,5 | -80 % |
| Prefill tok/s, documento 32k | 235,6 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia declarada: mediana de 3 sesiones, sin ajuste fino de parametros en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, y margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. El margen de ±3 % se considera empate por ruido del runner. Medicion realizada el 2026-12-20 en un runner X2-LA03-S01-D06.

En cuanto a correctitud, la model card indica "no evidence" para las puertas `kernel_tests`, `golden` y `compare`, y la descripcion de la puerta `kl` queda truncada en la informacion disponible. Es decir, no hay evidencia publicada de que las salidas de Loom coincidan token a token con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint base es un MoE de 26B totales / 4B activos en Q4_K_XL, lo que en la practica implica pesos de aproximadamente 13-15 GB en 4 bits, mas la cache KV para 40.960 tokens; la cifra exacta no esta publicada.
- GPU recomendadas: el paquete esta orientado a AMD Strix Halo (ROCm/hrx-system) y las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W. No hay datos para NVIDIA (A100, H100, RTX 4090) porque el runtime es especifico de ROCm/AMD.
- GPU de consumo: Strix Halo es un APU con memoria unificada; el paquete esta disenado para ese tipo de dispositivo. No hay informacion sobre otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y, segun la model card, las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir todavia estos programas, por lo que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput: decode de 43,5-60,8 tok/s segun longitud de contexto; prefill de 235,6-272,3 tok/s para documentos de 1k a 32k tokens. El margen frente a llama.cpp es de -3 % a -11 % en decode y de -77 % a -83 % en prefill.
- Banderas relevantes de runtime: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

No se dispone de datos de calidad (benchmarks) para comparar el modelo en si. A nivel de runtime, la unica comparativa publicada es frente a llama.cpp ROCm, ya recogida en la seccion de benchmarks. Como alternativas de la misma categoria (MoE de ~26B con ~4B activos) no hay informacion en la busqueda web proporcionada.

| Modelo / runtime | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom + Gemma 4 26B A4B QAT Q4_K_XL (este paquete) | 26B totales / 4B activos | 40.960 tokens | Decode 43,5-60,8 tok/s; prefill 235,6-272,3 tok/s en Strix Halo | MIT (paquete); modelo base no disponible | Paquete en HF; runtime requiere compilacion desde commit |
| llama.cpp ROCm b1413 + mismo GGUF | 26B totales / 4B activos | 65.536 tokens configurado (`-c 65536`) | Mejor que Loom en todas las filas medidas (+3 % a +11 % decode, +77 % a +83 % prefill) | MIT (paquete); modelo base no disponible | Ampliamente disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de borrador: la model card advierte que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que no esta demostrado que las salidas coincidan con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en todas las filas medidas, especialmente en prefill (-77 % a -83 %).
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si las tiene.
- Tool calling, razonamiento/thinking y sampling figuran como "no determinado".
- Concurrencia limitada a 1 peticion simultanea, lo que restringe escenarios de servidor con varios usuarios.
- La licencia MIT corresponde al paquete de empaquetado; no se especifica en la informacion disponible la licencia del modelo base Gemma 4, que debe verificarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son riesgos generales de los modelos de lenguaje y deben evaluarse en el caso de uso concreto.
- Idiomas soportados no disponibles; no se puede asumir un rendimiento multilingue concreto.
- El repo ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados directamente o se descargan por otro mecanismo; conviene verificar el contenido real del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-26B-A4B-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50662775706

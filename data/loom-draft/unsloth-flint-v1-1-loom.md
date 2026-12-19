# loom-draft/unsloth-flint-v1.1-loom

## Resumen

`loom-draft/unsloth-flint-v1.1-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF `flint-v1.1-UD-Q4_K_XL.gguf` publicado por Unsloth bajo el identificador `unsloth/flint-v1.1-GGUF`. No se trata de un modelo nuevo ni de un fine-tuning: el autor (loom-draft) ha generado, con la herramienta `loom-port` en su commit `c78994a957`, un conjunto de programas `.loom` y una tarjeta `model.json` que permiten servir el GGUF sin modificar en GPUs AMD Strix Halo (APU con memoria unificada).

El interes practico esta en que ofrece una alternativa de inferencia al stack habitual (llama.cpp ROCm/Vulkan) para hardware Strix Halo, con un servidor compatible con la API OpenAI `/v1/chat/completions` y medidas de rendimiento publicadas a 85 W de limite de potencia. El paquete declara contexto de 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida por preset.

Es relevante ahora porque el runtime es experimental ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`. Ademas, las puertas de correccion del propio autor (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `unsloth/flint-v1.1-GGUF`; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`flint-v1.1-UD-Q4_K_XL.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Modelo base | `unsloth/flint-v1.1-GGUF` |
| Descargas / likes | 69 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-18 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `flint-v1.1`: no se indica si es un transformer denso, un MoE, un modelo hibrido ni el numero de parametros o tokens de entrenamiento. Lo unico que se sabe es que el checkpoint original es un GGUF cuantizado en formato `UD-Q4_K_XL` (cuantizacion dinamica de Unsloth) y que Loom lo sirve sin modificar.

El trabajo tecnico de este repositorio es de compilacion y empaquetado, no de entrenamiento. `loom-port` (commit `c78994a957`) genera los kernels y programas `.loom` a partir del GGUF, construidos contra `ROCm/hrx-system` (`4804a0259e`) con backports del propio `loom-port`. El autor indica que no hay ningun LLM en el bucle de generacion. El preset usa `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva previa del pool de memoria en lugar de crecimiento elastico). No se menciona decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con ventana de salida de 4.096 tokens por defecto.
- Servicio de una unica peticion concurrente (sin batching paralelo en el preset).
- Tool calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Razonamiento / modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como "no aplicable".
- Decodificacion especulativa: "no aplicable" (sin drafter ni cabeza MTP).
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta pensado para ejecutarse en memoria unificada de este tipo de APU con un preset precompilado (`loom-serve --device=amdgpu://...`), evitando configurar llama.cpp manualmente.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm/Vulkan con el mismo GGUF y los mismos prompts, tal como hace el propio autor con DevLab Dispatch.
- Prototipos de chat con contexto largo: con 40.960 tokens por peticion se pueden cargar documentos de hasta 32k tokens (el autor mide prefill a 32k) y mantener conversaciones largas en un unico flujo.
- Integracion en herramientas compatibles con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes o SDK que esperen el esquema OpenAI para pruebas de integracion.
- Experimentacion con el ecosistema Loom: util para desarrolladores que quieran validar `loom-port`, `loom-fetch` y `loom-serve` antes de que haya una release estable de `hrx-loom`.
- Despliegue via Lemonade: el autor documenta `lemonade pull loom-draft/unsloth-flint-v1.1-loom`, aunque advierte que las versiones actuales de Lemonade todavia no pueden servirlo.
- Escenarios de un solo usuario: con concurrencia de 1 peticion, encaja en asistentes personales o tareas por lotes secuenciales, no en servicios multiusuario.

## Benchmarks y rendimiento

El autor publica medidas de rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Son medianas de 3 sesiones; margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,9 | +5 % |
| Decode tok/s, contexto 2k | 59,3 | +3 % |
| Decode tok/s, contexto 32k | 42,3 | -10 % |
| Prefill tok/s, documento 1k | 1434,5 | -10 % |
| Prefill tok/s, documento 2k | 1430,4 | -8 % |
| Prefill tok/s, documento 8k | 1426,6 | -11 % |
| Prefill tok/s, documento 16k | 1242,9 | -13 % |
| Prefill tok/s, documento 32k | 1096,0 | -13 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia del autor: Loom se cronometra desde el cliente y llama.cpp desde su servidor; no hubo barrido de ajustes en ninguno de los dos motores; llama.cpp se lanzo con `-ngl 99 -cram 0 -c 65536 -np 1`; la medicion es del 2026-12-18 en un runner X2-LA03-S04-D06 con Linux y `loom-serve` del commit `c78994a957`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo esta orientado a memoria unificada de APU AMD Strix Halo, no a VRAM dedicada.
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch X2-LA03-S04-D06). No se menciona soporte para NVIDIA ni para GPUs AMD discretas.
- Compatibilidad con GPU de consumo: no disponible; el paquete es especifico de `amdgpu://` en Strix Halo.
- Despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` via pipx y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/unsloth-flint-v1.1-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver tabla de benchmarks (62,9 tok/s de decode en prompt corto, 1096,0 tok/s de prefill a 32k, a 85 W).
- Opciones alternativas de despliegue (llama.cpp, vLLM, Ollama, TGI): no se mencionan en la informacion disponible para este paquete; el GGUF base `unsloth/flint-v1.1-GGUF` si es compatible con llama.cpp segun la comparativa del autor.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion disponible. La unica comparacion publicada es de motor de inferencia (Loom frente a llama.cpp ROCm), no de modelo frente a modelo.

| Alternativa | Tipo | Resultado frente a este paquete |
|---|---|---|
| llama.cpp ROCm (`llamacpp-rocm/b1411`) | Motor de inferencia | Decode +3 a +5 % a favor de Loom en contexto corto/2k; -10 % en 32k; prefill -8 a -13 % a favor de llama.cpp |
| llama.cpp Vulkan | Motor de inferencia | Se usa como referencia en el calculo del margen ("max(ROCm, Vulkan)") |

## Limitaciones y advertencias

- Runtime en estado draft: las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp ni de que las probabilidades se acerquen a la matematica exacta del modelo.
- Tool calling, razonamiento y muestreo: estado "no determinado"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion concurrente y salida maxima de 4.096 tokens por preset.
- Sin decodificacion especulativa (no hay drafter ni cabeza MTP para este GGUF), lo que limita el throughput en generacion.
- Rendimiento inferior a llama.cpp en prefill (-8 a -13 %) y en decode con contexto de 32k (-10 %).
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero la ausencia de validacion de correccion y el estado draft del runtime desaconsejan uso en produccion.
- Riesgo de alucinacion y sesgos: no disponible; no hay informacion sobre el modelo base `flint-v1.1`.
- Idiomas soportados: no disponible.
- El repositorio aparece con tamano 0,0 GB en los metadatos, lo que puede indicar que los pesos no estan alojados en el propio repo (se descargan via `loom-fetch`).
- Los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de pantalla de Atlassian) y a la marca de ropa Loom, no al runtime AMD Loom; no son relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Herramienta `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las medidas: https://github.com/loom-fun/loom-port/actions/runs/50292992149
- `info.json` (throughput bruto y fuentes de medida): referenciado en la model card como `info.json` del propio repositorio

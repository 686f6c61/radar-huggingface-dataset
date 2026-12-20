# loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF` (fichero `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`). No es un modelo nuevo: es una portabilidad del checkpoint GGUF existente al runtime Loom, orientado a aceleradores AMD (ROCm/hrx-system) y, segun las etiquetas del repositorio, a placas Strix Halo.

El paquete resuelve un problema de infraestructura: permitir servir un GGUF de ~35B parametros totales con cuantizacion Q4_K_M sobre GPU AMD mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Su interes actual es que el autor publica mediciones comparativas frente a llama.cpp ROCm en hardware Strix Halo, con ventajas de decodificacion (~50 tok/s) y una penalizacion severa en prefill (~168-170 tok/s frente a llama.cpp).

El repositorio esta marcado explicitamente como **draft runtime**: los programas se generaron con `loom-port` en el commit `85a695125d` contra `ROCm/hrx-system` `cffb8e5e85`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. La licencia declarada es MIT y el modelo base es un fine-tune "uncensored" de la familia Qwen4 con nomenclatura A3B (indicativa de mezcla de expertos con ~3B parametros activos), aunque la model card no documenta arquitectura, contexto de entrenamiento ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (la nomenclatura del checkpoint base, Qwen4-35B-A3B, sugiere transformer con mezcla de expertos) |
| Parametros totales | 35B (segun el nombre del checkpoint base) |
| Parametros activos | 3B (segun el sufijo A3B del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); `-c 65536` en la configuracion de llama.cpp usada como referencia |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos de numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del checkpoint base. Lo unico documentado es el empaquetado: el GGUF `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf` se convierte en programas `.loom` y una tarjeta `model.json` mediante `loom-port`, "the generator alone, no LLM in the loop", generado contra `ROCm/hrx-system` en el commit `cffb8e5e85` con backports de runtime propios.

El elemento tecnico destacable del paquete es el runtime: `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica). Las mediciones publicadas usan esa configuracion. Segun la model card, no hay evidencia publicada de las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`), lo que deja sin verificar la equivalencia numerica frente a la implementacion de referencia de llama.cpp.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida de hasta 4.096 tokens (limites del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado (la model card no lo confirma; no se documentan etiquetas think en este paquete).
- Esfuerzo de razonamiento: no determinado.
- Muestreo: no determinado (la model card no detalla la politica de sampling del preset).
- Multilingue: no disponible (no se declaran idiomas).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable en este checkpoint.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el GGUF Q4_K_M en una placa Strix Halo con `loom-serve` o Lemonade y exponer `/v1/chat/completions` en `127.0.0.1:8080`, util para prototipos y asistentes de escritorio que requieren inferencia local sin depender de CUDA.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para medir decodificacion y prefill de Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts, tal como documenta el autor.
- Procesado de documentos de hasta ~32k tokens: el paquete mide decodificacion tras contextos de 2k y 32k tokens (49,8 y 48,8 tok/s respectivamente), adecuado para resumen o extraccion sobre documentos largos en una unica peticion, con la caveat de que el prefill es lento (~168 tok/s).
- Integracion en pipelines con cliente OpenAI: cualquier aplicacion que ya hable el protocolo OpenAI puede apuntar al endpoint local sin cambios de codigo, aunque solo admite una peticion concurrente.
- Experimentacion con modelos "uncensored": el checkpoint base esta orientado a reducir rechazos, por lo que encaja en investigacion sobre comportamiento de modelos alineados y no alineados, siempre con revision de contenido en produccion.
- Generacion de texto por lotes secuenciales: con 50,2 tok/s en prompt corto y 48,8 tok/s a 32k de contexto, es viable para tareas batch de una sola hebra donde la latencia de prefill no sea el cuello de botella.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (limite de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; valores medianos de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 50,2 | +8 % |
| Decodificacion, contexto 2k | 49,8 | +9 % |
| Decodificacion, contexto 32k | 48,8 | +13 % |
| Prefill, documento 1k | 169,1 | -83 % |
| Prefill, documento 2k | 168,1 | -84 % |
| Prefill, documento 8k | 169,7 | -85 % |
| Prefill, documento 16k | 168,2 | -84 % |
| Prefill, documento 32k | 167,1 | -84 % |
| 4 streams, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco hay techo roofline calculado ni evidencia publicada de las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B parametros totales ocupa del orden de 20 GB de pesos, mas el pool de memoria del preset y la cache KV para 40.960 tokens (la model card no publica cifras de memoria).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch X2-LA03-S04-D04 a 85 W.
- GPU recomendadas: no hay lista publicada; el paquete depende de `hrx-loom`/ROCm y de `--device=amdgpu://`, por lo que no es desplegable en NVIDIA CUDA con este runtime.
- Consumer GPU: no hay datos publicados de compatibilidad con GPUs de consumo; la ruta documentada es AMD con ROCm.
- Opciones de despliegue: `loom-serve` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), Lemonade (`lemonade pull loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom`), o compilacion propia de `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ~50 tok/s de decodificacion y ~168-170 tok/s de prefill en Strix Halo a 85 W segun las mediciones del autor.
- Nota de compatibilidad: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario el build desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenUncensored-Qwen4-35B-A3B-Uncensored-loom (este paquete) | 35B totales / 3B activos (segun nombre) | 40.960 tokens (preset Loom) | ~50 tok/s decodificacion, ~168 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime Loom en estado draft |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF (modelo base) | 35B totales / 3B activos (segun nombre) | No documentado en la informacion disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B totales / 3B activos (segun nombre) | 65.536 tokens (`-c 65536`) | Decodificacion ~8-13 % inferior; prefill ~83-85 % superior | No disponible | Disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes Qwen de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de `loom-port` y `hrx-system`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no los sirven todavia, y las instrucciones de compilacion manual son obligatorias como alternativa.
- Correctitud sin verificar: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de equivalencia numerica con llama.cpp.
- Prefill muy lento: 83-85 % por debajo de llama.cpp en procesado de prompts (1k-32k), lo que penaliza cargas con documentos largos o prompts extensos.
- Concurrencia de 1 peticion: no apto para cargas multiusuario sin encolar peticiones.
- Funcionalidades sin determinar: tool calling, modo de razonamiento, esfuerzo de razonamiento y politica de muestreo figuran como "not determined".
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga; sin audio.
- Modelo "uncensored": el ajuste del checkpoint base reduce los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o danoso y exige filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de calidad ni de fidelidad; el checkpoint es un fine-tune sin benchmarks de referencia en la informacion disponible.
- Licencia MIT declarada en este repositorio, pero la licencia y condiciones del checkpoint base no estan documentadas en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Idiomas no declarados: no se puede asumir cobertura multilingue.
- Benchmarks de una sola plataforma: todas las cifras proceden de AMD Strix Halo a 85 W; no hay datos para otras GPUs.
- Mediciones con metodologia heterogenea: Loom cronometrado por el cliente y llama.cpp por su servidor, con 4 muestras para `decode_2k` y una muestra para el resto de filas; el margen de ruido declarado es de +-3 %.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/OpenUncensored-Qwen4-35B-A3B-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50621465107): https://github.com/loom-fun/loom-port/actions/runs/50621465107

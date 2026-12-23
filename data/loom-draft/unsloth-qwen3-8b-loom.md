# loom-draft/unsloth-Qwen3-8B-loom

## Resumen

`loom-draft/unsloth-Qwen3-8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-8B-UD-Q4_K_XL.gguf` de Unsloth, derivado de Qwen3-8B. No es un modelo nuevo ni un fine-tuning: es una distribucion de inferencia precompilada para GPUs AMD concretas, generada con la herramienta `loom-port` y pensada para el runtime `hrx-loom` (ROCm/hrx-system).

El objetivo es ofrecer una via de ejecucion optimizada para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y para GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070), con presets de memoria y contextos ajustados a cada dispositivo. El modelo subyacente es un transformer denso de 8.000 millones de parametros con 40.960 tokens de contexto nativo, cuantizado en Q4_K_XL (aproximadamente 4 bits mixtos).

Su relevancia es acotada pero practica: permite servir Qwen3-8B en hardware AMD de gama consumer con un rendimiento de decodificacion comparable a llama.cpp ROCm (margen de +1 % en prompt corto y 2k de contexto segun las mediciones del autor) y con un consumo de memoria acotado a 15 GB en gfx1201, donde el paquete admite hasta 36.864 tokens por peticion. Es un artefacto en estado borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no lo sirven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B, checkpoint GGUF sin modificar) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens nativos; en gfx1201 16 GB el paquete sirve hasta 36.864 tokens por peticion con `--memory_bytes=15000000000` |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica mixta de ~4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el checkpoint base esta en GGUF |
| Modelo base | unsloth/Qwen3-8B-GGUF (`Qwen3-8B-UD-Q4_K_XL.gguf`) |
| Runtime requerido | hrx-loom (ROCm/hrx-system); `loom-serve` compilado desde loom-port `85a695125d` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 87 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parametros con 40.960 tokens de ventana de contexto. El paquete no modifica los pesos: toma el GGUF `Qwen3-8B-UD-Q4_K_XL.gguf` de Unsloth y lo acompaña de programas `.loom` y un `model.json` que describen el grafo de ejecucion, los presets de memoria y los parametros de servicio para cada GPU objetivo.

La generacion del paquete se realizo con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. No hubo un LLM en el bucle de generacion. El paquete no emplea todavia el "dflash drafter" clasificado para decodificacion especulativa, por lo que las mediciones de decodificacion de un solo flujo se hicieron sin drafting en ambos motores. Los detalles de entrenamiento de Qwen3-8B (numero de tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion disponible de este paquete.

## Capacidades

- Generacion de texto autoregresiva en modo chat mediante API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080).
- Razonamiento y matematicas heredados de Qwen3-8B (no se documentan en la ficha del paquete).
- Generacion de codigo heredada del modelo base.
- Contexto largo de hasta 40.960 tokens nativos, con servicio de hasta 36.864 tokens por peticion en gfx1201 16 GB.
- Servicio multi-flujo: el benchmark incluye una fila de 4 flujos en paralelo con decodificacion agregada.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Multilingue: no disponible (el campo de idiomas del repo esta vacio).
- Modo thinking: no documentado en la informacion disponible.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395: el paquete incluye un preset `chat` para gfx1151 que se sirve con `loom-serve` y `--pool_backing=fixed`, con 42,4 tok/s de decodificacion en prompt corto y 40,0 tok/s con 2k de contexto a 85 W, suficiente para un asistente personal en el propio equipo.
- Procesado de documentos largos en gfx1201 16 GB: con un presupuesto de memoria de 15 GB el paquete admite hasta 36.864 tokens por peticion, lo que permite resumir o extraer informacion de contratos, informes o articulos de decenas de miles de palabras en una sola pasada.
- Generacion de codigo en estaciones de trabajo con RX 9070 XT o RX 9070: Qwen3-8B rinde bien en tareas de programacion y el paquete expone una API compatible con OpenAI, por lo que se integra en extensiones de editor o scripts de CI/CD sin adaptadores adicionales.
- Evaluacion comparativa de motores de inferencia: el paquete publica tablas de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1413` con la misma cuantizacion, los mismos prompts y el mismo runner, lo que lo convierte en un banco de pruebas reproducible para comparar runtimes en AMD.
- Atencion al cliente automatizada en despliegue on-premise: la ventana de 40.960 tokens permite mantener historiales multi-turno largos y el formato GGUF Q4_K_XL reduce el consumo de memoria frente a pesos de 16 bits.
- Servicio multi-usuario ligero: la fila de 4 flujos del benchmark muestra que el runtime soporta peticiones concurrentes; es adecuado para un pequeno equipo interno que comparta una unica GPU.
- Prototipado de agentes con contexto extenso: los 32k tokens de contexto con 21,4 tok/s de decodificacion permiten mantener sesiones largas de razonamiento iterativo sobre un repositorio o un corpus documental.

## Benchmarks y rendimiento

Mediciones publicadas por el autor para Strix Halo (gfx1151), en runners AMD DevLab Dispatch a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto (tok/s) | 42,4 | +1 % |
| Decodificacion, contexto 2k (tok/s) | 40,0 | +1 % |
| Decodificacion, contexto 32k (tok/s) | 21,4 | -5 % |
| Prefill, documento 1k (tok/s) | 985,3 | -16 % |
| Prefill, documento 2k (tok/s) | 836,5 | -29 % |
| Prefill, documento 8k (tok/s) | 386,6 | -64 % |
| Prefill, documento 16k (tok/s) | 215,2 | -77 % |
| Prefill, documento 32k (tok/s) | 106,8 | -85 % |
| 4 flujos, decodificacion agregada | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: valores medianos de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de +-3 % se considera empate. Argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en un runner X2-LA03-S01-D07 con Linux. Roofline no calculada.

La tabla correspondiente a Radeon gfx1201 16 GB aparece truncada en la informacion disponible, por lo que no se recogen sus valores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset de gfx1201 16 GB fija `--memory_bytes=15000000000` (15 GB), con slabs de estado de 4 MiB y de pesos de 64 MiB; en Strix Halo el preset `chat` usa `--pool_backing=fixed` y memoria unificada del APU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No se documenta soporte para NVIDIA ni para otras arquitecturas AMD.
- GPU consumer: si, en las dos familias citadas; no hay datos para GPUs de menos de 16 GB.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-8B-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 y Lemonade publicados no sirven este paquete.
- Opciones de ajuste: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es la configuracion usada en las mediciones; `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: 42,4 tok/s de decodificacion en prompt corto y 985,3 tok/s de prefill en 1k en Strix Halo; el resto de cifras en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-8B-loom | 8B | 40.960 (36.864 en gfx1201 16 GB) | Q4_K_XL en paquete Loom | MIT | Hugging Face, runtime borrador |
| unsloth/Qwen3-8B-GGUF (modelo base) | 8B | 40.960 | GGUF, incluye UD-Q4_K_XL | MIT | Hugging Face, sirve en llama.cpp |
| Qwen/Qwen3-8B (original) | 8B | 40.960 | safetensors en BF16/FP16 | Apache 2.0 (segun el modelo original; no verificado en esta ficha) | Hugging Face, vLLM/TGI |

Frente al GGUF de Unsloth, este paquete anade los programas `.loom`, los presets de memoria por GPU y un runtime con rendimiento de decodificacion equivalente (+1 % en prompt corto y 2k) pero prefill inferior (-16 % a -85 % segun el tamano del documento). Frente al Qwen3-8B original en pesos completos, la ventaja es el menor consumo de memoria a costa de la perdida de precision de la cuantizacion Q4_K_XL. No hay datos de benchmarks de calidad que permitan comparar la precision de las tres variantes.

## Limitaciones y advertencias

- Estado borrador: el paquete no se puede servir con hrx-loom 0.3.0 ni con Lemonade publicados; exige compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Rendimiento de prefill muy inferior a llama.cpp en documentos largos (hasta -85 % en 32k), lo que penaliza cargas con prompts extensos.
- Sin decodificacion especulativa activada: el paquete no usa el dflash drafter, por lo que no hay ganancia por drafting.
- Contexto efectivo reducido en gfx1201 16 GB: 36.864 tokens frente a los 40.960 nativos, por el limite de `--memory_bytes=15000000000`.
- La cuantizacion Q4_K_XL introduce perdida de precision frente a pesos de 16 bits; no se publican evaluaciones de calidad que la cuantifiquen.
- Idiomas soportados no disponibles en los metadatos; no se puede confirmar cobertura multilingue.
- Soporte de tool calling, agentes y modo thinking no documentado en la informacion disponible.
- Licencia MIT declarada en el repo, pero el modelo base Qwen3-8B tiene su propia licencia; conviene verificar las condiciones del modelo original antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; son los propios de un modelo de 8B cuantizado.
- Rendimiento medido en runners AMD DevLab con variacion entre sesiones; el margen de ruido declarado es de +-3 %.
- El tamano del repo aparece como 0,0 GB en los metadatos, lo que sugiere que los artefactos no estan contabilizados o se sirven de otra forma; no se puede confirmar el contenido exacto del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-8B-loom
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50670642577): https://github.com/loom-fun/loom-port/actions/runs/50670642577

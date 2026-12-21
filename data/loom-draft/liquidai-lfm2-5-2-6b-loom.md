# loom-draft/LiquidAI-LFM2.5-2.6B-loom

## Resumen

LiquidAI-LFM2.5-2.6B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-2.6B-GGUF`, concretamente la cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo LFM2.5-2.6B de LiquidAI sobre GPUs AMD mediante el runtime Loom, que forma parte del ecosistema ROCm/hrx-system.

El modelo subyacente es un transformer de 2,6 mil millones de parametros desarrollado por LiquidAI, empaquetado aqui para el backend Loom con soporte de API compatible con OpenAI (`/v1/chat/completions`). El interes practico del paquete es que ofrece una ruta de despliegue alternativa a llama.cpp en hardware AMD Strix Halo, con mejoras medidas de hasta un 45 % en velocidad de prefill en documentos de 8k tokens y un rendimiento de decodificacion comparable.

Es importante senalar que se trata de un runtime en estado de borrador (*draft*): los programas se generaron con una revision concreta de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5 de LiquidAI; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 2,6 mil millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (amdgpu via ROCm/hrx-system) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo base LFM2.5-2.6B: no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se especifica es el proceso de empaquetado: los programas `.loom` se generaron con `loom-port` (commit `85a695125d`) a partir del GGUF `LFM2.5-2.6B-Q4_K_M.gguf` sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios de loom-port. La generacion se hizo con la herramienta sola, sin LLM en el bucle.

El runtime Loom traduce el grafo del modelo a kernels ejecutables sobre `amdgpu`. La tarjeta menciona dos opciones de ejecucion relevantes para el rendimiento: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No se indica que el GGUF incluya cabeza MTP ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta segun el preset.
- Tool calling: estado no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: estado no determinado.
- Razonamiento con esfuerzo configurable (*reasoning effort*): no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Muestreo: estado no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete expone un endpoint `/v1/chat/completions` compatible con OpenAI, de modo que cualquier cliente que hable ese protocolo puede conectarse sin adaptadores, con 40.960 tokens de contexto para conversaciones largas.
- Procesamiento de documentos extensos en local: la velocidad de prefill medida (entre 2.960 y 4.708 tokens/s en documentos de 8k a 32k tokens) permite ingerir documentos largos con latencia baja antes de generar la respuesta, lo que resulta util para resumenes y preguntas sobre textos de decenas de miles de tokens.
- Evaluacion comparativa de runtimes de inferencia en AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF y el mismo runner, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Despliegue integrado con Lemonade: la tarjeta documenta `lemonade pull loom-draft/LiquidAI-LFM2.5-2.6B-loom`, lo que permite incorporar el modelo a un entorno de servidor local gestionado por Lemonade una vez que la version publicada de `hrx-loom` incluya la revision necesaria.
- Prototipado de pipelines de IA generativa en entornos ROCm: al ejecutarse sobre `amdgpu` con ROCm/hrx-system, el paquete encaja en flujos de trabajo que ya usan el stack ROCm y quieren anadir un modelo de 2,6B sin depender de CUDA.
- Investigacion sobre portabilidad de kernels: los programas `.loom` generados automaticamente a partir de un GGUF permiten estudiar como se traduce un grafo de transformer a kernels especificos de GPU y comparar su correccion frente a la referencia de llama.cpp (aunque las puertas de correccion aparecen sin evidencia en la tarjeta).

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y los mismos prompts. Valores: mediana de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 110,6 | -1 % |
| Decode tok/s, contexto 2k | 106,8 | +0 % |
| Decode tok/s, contexto 32k | 74,5 | -13 % |
| Prefill tok/s, documento 1k | 4.443,2 | +35 % |
| Prefill tok/s, documento 2k | 4.424,3 | +34 % |
| Prefill tok/s, documento 8k | 4.708,6 | +45 % |
| Prefill tok/s, documento 16k | 3.885,8 | +26 % |
| Prefill tok/s, documento 32k | 2.960,6 | +8 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: no se aplico ajuste fino de parametros en ninguno de los dos motores; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; un margen dentro de +-3 % se considera empate; la medicion se realizo el 2026-12-20 en un runner X2-LA03-S01-D04 con Linux y `loom-serve` de loom-port `85a695125d`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el modelo es un GGUF Q4_K_M de 2,6B parametros, lo que en la practica implica unos pocos GB de memoria, pero la tarjeta no da una cifra.
- GPU objetivo: AMD Strix Halo, ejecutado via `amdgpu` con ROCm/hrx-system. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no disponible; la tarjeta solo documenta el backend `amdgpu` de AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que hay que compilarlo desde el commit `85a695125d` de loom-port para estos programas), Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-2.6B-loom`) y la propia API HTTP compatible con OpenAI en `127.0.0.1:8080`.
- Latencia y throughput: 110,6 tok/s de decodificacion con prompt corto, 106,8 tok/s con contexto de 2k y 74,5 tok/s con contexto de 32k; prefill entre 2.960,6 y 4.708,6 tok/s segun el tamano del documento.
- Concurrencia: 1 peticion simultanea segun la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-2.6B-loom (este paquete) | 2,6B | 40.960 tokens | Ver tabla de benchmarks mas arriba (Loom vs llama.cpp en Strix Halo) | MIT | Hugging Face, runtime Loom en estado draft |
| LiquidAI/LFM2.5-2.6B-GGUF (modelo base) | 2,6B | no disponible | Es la referencia frente a la que se mide este paquete | MIT (segun el paquete) | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` ejecutando el mismo GGUF | 2,6B | 65.536 tokens configurados (`-c 65536`) | Base de comparacion: hasta un 45 % mas lento en prefill, ligeramente mas rapido en decode a 32k | MIT (runtime) | Disponible |

No se dispone de datos de otros modelos de 2-3B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" o incompletas en la tarjeta, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Decodificacion especulativa no disponible (sin cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput en generacion larga.
- Tool calling, razonamiento y muestreo sin determinar: no hay confirmacion de soporte para flujos de agentes o function calling.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-13 %), aunque superior en prefill.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Dependencia de hardware AMD: el paquete esta orientado a `amdgpu`/ROCm y no documenta otros backends.
- Riesgo de alucinacion y sesgos: no disponible; la informacion proporcionada no incluye evaluaciones de calidad ni de sesgo del modelo base.
- Repositorio con 87 descargas y 0 likes, creado el 2026-12-15 y actualizado el 2026-12-20: proyecto muy reciente y con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-2.6B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50575311893): https://github.com/loom-fun/loom-port/actions/runs/50575311893

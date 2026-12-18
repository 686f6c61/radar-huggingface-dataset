# loom-draft/lmstudio-community-Qwen3.5-4B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3.5-4B-GGUF`, en concreto la cuantizacion `Qwen3.5-4B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce los pesos del modelo base Qwen3.5-4B (4.000 millones de parametros) a un runtime alternativo orientado a GPUs AMD, con enfasis en el chip Strix Halo.

El paquete esta publicado como borrador (`loom-draft`) y su interes principal es de infraestructura: demuestra que el GGUF original puede servirse con `loom-serve` mediante una API compatible con OpenAI (`/v1/chat/completions`), con mejoras medidas de rendimiento frente a llama.cpp ROCm en el mismo hardware. La generacion se hizo con `loom-port` en el commit `c78994a957`, sin LLM en el bucle, y el runtime publicado `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas.

Al tratarse de un artefacto derivado, las capacidades reales del modelo corresponden al Qwen3.5-4B de origen; la tarjeta solo documenta el empaquetado, los comandos de arranque, las mediciones de rendimiento y el estado de las comprobaciones de correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de Qwen3.5-4B; el paquete Loom no la documenta) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom / hrx-loom) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-4B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo que si documenta la tarjeta es el proceso de empaquetado: `loom-port` (commit `c78994a957`) compila el GGUF `Qwen3.5-4B-Q4_K_M.gguf` a programas `.loom` y una tarjeta `model.json`, enlazando contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime propios. La generacion es puramente mecanica, sin un LLM en el bucle.

El runtime expone un preset de inferencia con `max_tokens` de 4.096, contexto de 40.960 tokens y concurrencia de 1 peticion. El arranque recomendado usa `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. La entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto y chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por peticion (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea en la configuracion publicada.
- Tool calling: estado no determinado en la tarjeta ("not determined").
- Razonamiento / modo thinking: estado no determinado; el campo de esfuerzo de razonamiento figura como no aplicable.
- Muestreo (sampling): estado no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter publicado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en GPUs AMD Strix Halo: el paquete esta medido y optimizado para este chip (decode de 69,8 tok/s en prompt corto y 50,4 tok/s con 32k de contexto), por lo que encaja en estaciones de trabajo con memoria unificada que quieran servir un modelo de 4B sin depender de CUDA.
- Procesado de documentos largos en local: el contexto de 40.960 tokens y un prefill de 2.592 tok/s con documentos de 8k permiten resumir, extraer datos o responder preguntas sobre informes extensos en una sola peticion.
- Backend compatible con OpenAI para prototipos: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente que ya hable con la API de OpenAI cambiando solo la URL base, sin reescribir la aplicacion.
- Evaluacion comparativa de runtimes: el paquete incluye metricas frente a llama.cpp ROCm `llamacpp-rocm/b1411` en el mismo runner, lo que lo convierte en una referencia util para medir el rendimiento de Loom frente a llama.cpp con el mismo GGUF.
- Despliegue en memoria unificada con presupuesto fijo: `--pool_backing=fixed` reserva el pool por adelantado, algo util en entornos donde se necesita un consumo de memoria determinista y sin crecimiento dinamico.
- Integracion con Lemonade: la tarjeta documenta `lemonade pull loom-draft/lmstudio-community-Qwen3.5-4B-loom` como via rapida de despliegue, aunque con la advertencia de que la version publicada de Lemonade aun no puede servir estos programas y hace falta compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tarjeta si incluye mediciones de rendimiento del runtime en AMD DevLab Dispatch Strix Halo a 85 W frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,8 | +5 % |
| Decode tok/s, contexto 2k | 67,0 | +4 % |
| Decode tok/s, contexto 32k | 50,4 | +3 % |
| Prefill tok/s, documento 1k | 2.695,9 | +57 % |
| Prefill tok/s, documento 2k | 2.755,4 | +50 % |
| Prefill tok/s, documento 8k | 2.592,3 | +40 % |
| Prefill tok/s, documento 16k | 2.203,8 | +29 % |
| Prefill tok/s, documento 32k | 1.739,3 | +17 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto), mismo runner y mismas peticiones, Loom con espera activa y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. El techo roofline no se calculo. Medido el 2026-12-17 en un runner AMD Strix Halo (DevLab Dispatch X2-LA03-S02-D02), Linux, con `loom-serve` del commit `c78994a957` (hrx-system `4804a02`).

Estado de las comprobaciones de correccion: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El paquete usa una cuantizacion Q4_K_M de un modelo de 4B, pero la tarjeta no publica el consumo de memoria.
- GPU medidas: AMD Strix Halo (memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: no disponible; el runtime apunta a `amdgpu://` y no se documentan otros backends.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y arrancado con `loom-fetch` + `loom-serve`), o Lemonade mediante `lemonade pull`. Con la version publicada de `hrx-loom 0.3.0` y Lemonade no se pueden servir estos programas: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver tabla de benchmarks (decode entre 50,4 y 69,8 tok/s; prefill entre 1.739,3 y 2.755,4 tok/s segun tamano de documento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen3.5-4B-loom` | 4B | 40.960 tokens | decode 50,4-69,8 tok/s y prefill 1.739-2.755 tok/s en Strix Halo (frente a llama.cpp ROCm) | MIT | Hugging Face, 52 descargas, runtime en borrador |
| `lmstudio-community/Qwen3.5-4B-GGUF` (modelo base) | 4B | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face (referenciado como `base_model`) |
| llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF | 4B | configurado a 65.536 en el benchmark | margen de Loom de +3 % a +57 % segun metrica | no aplica (runtime) | disponible como runtime |

No se dispone de datos de otros modelos comparables de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port c78994a957` y las versiones publicadas `hrx-loom 0.3.0` y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las comprobaciones `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado, lo que restringe su uso en servicios con carga concurrente.
- Limite de 4.096 tokens de salida por peticion (`max_tokens` del preset).
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la tenga.
- Sin decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado), lo que deja margen de mejora en decode.
- Tool calling, razonamiento y muestreo figuran como "not determined": no hay evidencia publicada de su funcionamiento en este runtime.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue en este empaquetado.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3.5-4B).
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del modelo base antes de uso comercial.
- El paquete esta orientado a `amdgpu://` y se midio solo en Strix Halo; no hay datos de funcionamiento en otras GPUs.
- Repositorio con 0,0 GB declarados y 52 descargas: el artefacto es muy reciente (creado el 2026-12-15) y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50160743767
- `info.json` con throughput y fuentes de medicion: incluido en el repositorio del modelo

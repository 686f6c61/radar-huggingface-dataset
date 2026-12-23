# loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom

## Resumen

`loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom` es un paquete de ejecucion en formato Loom (programas `.loom` mas una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ego-ai/Gemma-4-31B-Persona-Voice-GGUF`, en su variante cuantizada Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervencion de un LLM en el bucle. No es, por tanto, un modelo nuevo: es un artefacto de portabilidad que permite servir ese GGUF concreto sobre el runtime Loom en GPUs AMD, en particular Strix Halo.

El interes practico esta en que Loom, el runtime de ROCm/hrx-system, reporta mejoras de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware: entre un 4 % y un 8 % mas de decodificacion y entre un 8 % y un 41 % mas de prefill segun la longitud del documento. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con contexto de 40 960 tokens por peticion, un maximo de 4 096 tokens de salida y una sola peticion concurrente.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD integradas de gran ancho de banda (Strix Halo) esta creciendo y este paquete documenta con mediciones reproducibles una alternativa a llama.cpp. Conviene tratarlo como un borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un port del GGUF base; la arquitectura del modelo base no se detalla en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Gemma-4-31B-Persona-Voice` (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo unico que se indica es que el checkpoint GGUF se usa sin modificar y que no incluye cabeza MTP ni drafter publicado, por lo que no hay decodificacion especulativa disponible para este modelo exacto.

El artefacto publicado es un port generado por `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El paquete contiene programas `.loom` y una tarjeta `model.json` que definen el preset de ejecucion: pool de memoria fijo (`--pool_backing=fixed`), espera activa de completions en GPU (`completion_spin_ns=4294967295`), contexto de 40 960 tokens, `max_tokens` de 4 096 y una sola peticion concurrente. El modelo base se etiqueta como "Persona-Voice", lo que sugiere capacidades de persona y voz en el modelo original, pero Loom no soporta entrada de audio ni de imagen.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por peticion.
- Salida maxima de 4 096 tokens (valor del preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Sampling: no determinado en la informacion disponible.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint OpenAI, adecuado para prototipos de asistente conversacional en hardware integrado con 40 960 tokens de contexto.
- Procesamiento de documentos largos en local: el prefill de 216 a 381 tok/s en documentos de 1k a 32k tokens permite resumir o extraer informacion de documentos extensos sin salir del equipo.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts.
- Integracion en aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar a librerias y frameworks que ya hablan el protocolo de OpenAI sin adaptadores.
- Experimentacion con modelos de persona: el nombre del modelo base indica un ajuste orientado a persona, util para probar consistencia de personaje en conversaciones multi-turno dentro del limite de contexto.
- Inferencia de un solo flujo en produccion ligera: con una concurrencia de 1 peticion y 9,3 a 11,4 tok/s de decodificacion, encaja en escenarios de un unico usuario o tareas por lotes secuenciales, no en servicios de alta concurrencia.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Margen positivo significa que Loom es mas rapido; un margen dentro de +-3 % se considera empate.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 11,4 | +4 % |
| Decodificacion, contexto 2k | 10,8 | +8 % |
| Decodificacion, contexto 32k | 9,3 | +8 % |
| Prefill, documento 1k | 371,7 | +41 % |
| Prefill, documento 2k | 381,4 | +35 % |
| Prefill, documento 8k | 342,8 | +24 % |
| Prefill, documento 16k | 286,4 | +17 % |
| Prefill, documento 32k | 216,0 | +8 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en el runner X2-LA05-S01-D04. Roofline no calculado.

No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la parte de la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Un checkpoint de 31B en Q4_K_M ocupa del orden de 18-20 GB de pesos, pero el paquete no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch a 85 W). El runtime es ROCm/hrx-system, orientado a `amdgpu://`.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA ni con GPUs AMD de escritorio; el paquete esta etiquetado `strix-halo`.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 11,4 tok/s de decodificacion en prompt corto, 9,3 tok/s a 32k de contexto, y 216-381 tok/s de prefill segun la longitud del documento, en Strix Halo a 85 W.
- Opciones de memoria: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` activa la espera activa en GPU, que consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom` | 31B (Q4_K_M) | 40 960 tokens | 11,4 tok/s decode, 371,7 tok/s prefill (Strix Halo, 85 W) | MIT | Hugging Face, runtime Loom en borrador |
| `ego-ai/Gemma-4-31B-Persona-Voice-GGUF` (modelo base) | 31B (Q4_K_M) | no disponible | mismo GGUF; el paquete Loom reporta +4 % a +8 % en decode frente a llama.cpp ROCm | no disponible en la informacion proporcionada | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 31B (Q4_K_M) | configurado a 65 536 en el benchmark | referencia del benchmark (Loom es hasta 41 % mas rapido en prefill) | MIT (llama.cpp) | disponible |

No se dispone de datos de otros modelos comparables de 31B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para servicios con multiples usuarios simultaneos.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si los tiene.
- Tool calling, razonamiento y sampling sin determinar: no conviene asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la documentacion proporcionada; son riesgos generales de los modelos de lenguaje de 31B.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar la del checkpoint `ego-ai/Gemma-4-31B-Persona-Voice-GGUF` antes de uso comercial.
- Mediciones en hardware concreto (Strix Halo a 85 W, runner X2-LA05-S01-D04) y con ruido de +-3 % entre ejecuciones; los runners varian entre sesiones.
- Roofline no calculado: no hay techo teorico publicado para interpretar el margen frente a llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ego-ai-Gemma-4-31B-Persona-Voice-loom
- Modelo base GGUF: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50550261973

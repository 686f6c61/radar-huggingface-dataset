# loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom

## Resumen

AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA` (concretamente el fichero `Inkling-2-Mini-Hermes-AD-Q4_K.gguf`). Lo publica el usuario `loom-draft` y no es un modelo nuevo: es una portabilidad del GGUF original al runtime Loom de ROCm/hrx-system, orientado a GPUs AMD y, segun los benchmarks del autor, ejecutado sobre AMD Strix Halo.

El paquete se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, y expone el modelo a traves de una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada pero concreta: permite servir un modelo GGUF cuantizado en Q4_K sobre hardware AMD con un stack alternativo a llama.cpp, con mediciones publicadas de decode y prefill frente a llama.cpp ROCm b1412.

Se trata de un runtime en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. La informacion disponible sobre parametros, arquitectura y datos de entrenamiento del modelo subyacente es practicamente nula en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K (GGUF de origen); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Inkling-2-Mini-Hermes-AD-Q4_K.gguf`), empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 119 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-19 / 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente (tipo de transformer, numero de capas, dimensiones, atencion, etc.) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del paquete Loom no describe el modelo en si, sino el empaquetado y el runtime.

Lo que si se documenta es la capa de ejecucion: el paquete contiene programas `.loom` generados por `loom-port` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime de `loom-port`. El servidor `loom-serve` expone una API estilo OpenAI y admite dos opciones relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun el preset del paquete.
- Salida limitada a 4.096 tokens por respuesta (parametro `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo pensamiento: no aplicable segun la model card (no se declara soporte de etiquetas think).
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el modelo en un equipo con Strix Halo mediante `loom-serve` y consumirlo desde una aplicacion con el endpoint `/v1/chat/completions`, aprovechando la compatibilidad con el esquema de OpenAI para no reescribir el cliente.
- Evaluacion de runtimes alternativos a llama.cpp: usar el paquete para comparar throughput de decode y prefill frente a llama.cpp ROCm b1412 en el mismo hardware y con los mismos prompts, tal como hace el propio autor en sus mediciones.
- Procesado de documentos largos de hasta 32k tokens: el benchmark del autor mide prefill con documentos de 1k a 32k tokens (de 309,6 tok/s a 60,1 tok/s), lo que permite estimar el coste de tareas de resumen o extraccion sobre textos extensos.
- Integracion en Lemonade: el flujo documentado (`lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom`) esta pensado para incorporar el modelo al gestor de modelos local de Lemonade, una vez que la version de `hrx-loom` incluya el commit necesario.
- Experimentacion con agentes conversacionales: el modelo base se distribuye como variante "Hermes-Agent-LoRA", por lo que el escenario natural es probar flujos de agente en un entorno local; no obstante, el soporte de tool calling en este paquete figura como "no determinado" y debe validarse antes de usarlo en produccion.
- Banco de pruebas de portabilidad GGUF a Loom: el paquete sirve como ejemplo reproducible de como `loom-port` convierte un GGUF Q4_K en programas `.loom`, util para equipos que quieran portar otros checkpoints al mismo runtime.
- Inferencia de un solo usuario en estacion de trabajo: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o herramienta interna de un solo operador, no en servicios multi-tenant.

## Benchmarks y rendimiento

El autor publica mediciones de Loom frente a llama.cpp ROCm b1412 sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, los mismos prompts y sin ajuste fino de parametros en ninguno de los dos motores. Los valores son la mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 23,3 | -19 % |
| Decode tok/s, contexto de 2k | 21,6 | -17 % |
| Decode tok/s, contexto de 32k | 16,0 | -10 % |
| Prefill tok/s, documento de 1k | 309,6 | -56 % |
| Prefill tok/s, documento de 2k | 264,7 | -64 % |
| Prefill tok/s, documento de 8k | 187,3 | -75 % |
| Prefill tok/s, documento de 16k | 115,1 | -83 % |
| Prefill tok/s, documento de 32k | 60,1 | -90 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; los valores de decode y prefill de una sola corriente se midieron sin drafting en ninguno de los dos motores; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se sirvio con espera activa. Las mediciones se realizaron el 2026-12-19 en un runner AMD Strix Halo (X2-LA03-S02-D02) bajo Linux, con `loom-serve` de `loom-port 85a695125d` sobre `hrx-system cffb8e5`. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el paquete sirve un GGUF Q4_K cuyo tamano en parametros no se especifica.
- GPU objetivo segun las mediciones: AMD Strix Halo (runners AMD DevLab Dispatch), con limite de potencia de 85 W.
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom esta orientado a AMD (`--device=amdgpu://`) y no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` mientras no haya release de `hrx-loom` con esa revision) y Lemonade (`lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 23,3 tok/s de decode con prompt corto, 16,0 tok/s con contexto de 32k y entre 309,6 y 60,1 tok/s de prefill segun el tamano del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea; no hay medicion publicada de 4 streams.

## Comparativa con modelos similares

La informacion disponible no permite comparar con modelos de la misma categoria porque se desconocen los parametros, la arquitectura y el rendimiento de calidad del modelo subyacente. La unica comparativa publicada es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo evaluado | `Inkling-2-Mini-Hermes-AD-Q4_K.gguf` | mismo GGUF |
| Hardware | AMD Strix Halo, 85 W | mismo runner |
| Decode, prompt corto | 23,3 tok/s | hasta un 19 % superior |
| Decode, contexto 32k | 16,0 tok/s | hasta un 10 % superior |
| Prefill, documento 32k | 60,1 tok/s | hasta un 90 % superior |
| API | OpenAI `/v1/chat/completions` | servidor propio de llama.cpp |
| Estado | runtime en borrador | build estable (`b1412`) |

Modelos comparables por tamano o tarea: no disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Rendimiento inferior a llama.cpp en todas las metricas publicadas: entre un 10 % y un 19 % menos en decode y entre un 56 % y un 90 % menos en prefill, con la brecha creciendo con la longitud del documento.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la del modelo original.
- Tool calling y muestreo sin determinar: no se puede asumir soporte de function calling ni de parametros de muestreo concretos.
- Sin soporte de imagen en Loom, aunque el modelo original si la soporta; tampoco hay audio ni decodificacion especulativa.
- Concurrencia limitada a 1 peticion, lo que descarta despliegues multi-usuario.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base (`AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA`), no incluida en esta ficha.
- Repositorio con 0,0 GB declarados y 119 descargas: el paquete puede no contener los pesos completos y depender de la descarga del GGUF de origen; conviene comprobar el contenido antes de desplegarlo.
- Las mediciones provienen de un unico tipo de hardware (AMD Strix Halo) y de runners que varian entre sesiones; no son extrapolables a otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom
- Modelo base: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50521875928): https://github.com/loom-fun/loom-port/actions/runs/50521875928

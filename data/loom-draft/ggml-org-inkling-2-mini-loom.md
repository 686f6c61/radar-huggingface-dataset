# loom-draft/ggml-org-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini es un modelo de lenguaje publicado por Thinking Machines en formato GGUF (cuantizacion Q8_0) y distribuido por ggml-org. Este repositorio, `loom-draft/ggml-org-Inkling-2-Mini-loom`, no contiene pesos nuevos: empaqueta el checkpoint original sin modificar como un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado con `loom-port`, una herramienta que traduce grafos GGUF a kernels ejecutables sobre el runtime ROCm `hrx-system`.

La relevancia del paquete es de infraestructura, no de modelado: permite servir el modelo con `loom-serve` sobre GPU AMD (en concreto Strix Halo) con una API compatible con OpenAI, y publica una comparativa medida frente a llama.cpp ROCm. El modelo subyacente se distribuye bajo licencia MIT, con una ventana de contexto de 40.960 tokens por peticion y un limite de 4.096 tokens de salida.

El paquete es un borrador de runtime: requiere un build concreto de `loom-serve` (commit `85a695125d` de loom-port) porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo. El repo ocupa 0,0 GB, lo que indica que no incluye los pesos GGUF, solo los artefactos Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de Inkling-2-Mini; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (unico checkpoint referenciado: `Inkling-2-Mini-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como artefactos Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (valor del preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, numero de capas o dimensiones) ni sobre su proceso de entrenamiento: tokens vistos, composicion del dataset, uso de RLHF o DPO, o tecnicas de decodificacion especulativa. La model card del paquete Loom no cubre esos aspectos y el autor del paquete no es el autor del modelo.

Lo que si documenta la tarjeta es la capa de ejecucion: `loom-port` genera kernels especificos para el grafo del GGUF, y el paquete se sirve con `loom-serve` sobre el runtime ROCm `hrx-system`. La comparativa publicada usa espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos en un unico turno.
- Limite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no aplicable segun la tarjeta.
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplicable.
- Estrategia de muestreo: no determinada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local sobre GPU AMD: el paquete se despliega con `loom-serve` o con Lemonade (`lemonade pull loom-draft/ggml-org-Inkling-2-Mini-loom`) y expone un endpoint compatible con OpenAI, lo que permite sustituir un backend en la nube por inferencia local en un equipo Strix Halo sin cambiar el codigo cliente.
- Evaluacion de rendimiento de runtimes: la tarjeta publica mediciones comparadas con llama.cpp ROCm (decodificacion de 30,0 tok/s en prompt corto y 27,3 tok/s con 2k de contexto), por lo que el paquete sirve como banco de pruebas reproducible para comparar motores de inferencia sobre el mismo GGUF.
- Procesamiento de documentos largos en una sola pasada: con 40.960 tokens de contexto, el modelo puede recibir informes, contratos o expedientes completos y responder sobre ellos sin troceado previo, siempre que la salida quepa en 4.096 tokens.
- Asistente de codigo en estacion de trabajo local: al ejecutarse sobre una GPU de escritorio con 128 GB de memoria unificada (Strix Halo), permite mantener un asistente de programacion sin enviar codigo propietario a servicios externos.
- Prototipado de aplicaciones con API OpenAI: al replicar la ruta `/v1/chat/completions`, los clientes existentes (SDK de OpenAI, frameworks de agentes) pueden apuntar a `http://127.0.0.1:8080` para pruebas de integracion sin coste de tokens.
- Investigacion sobre compilacion de grafos GGUF: los programas `.loom` generados por `loom-port` permiten estudiar como se traduce un checkpoint GGUF a kernels ROCm y validar la correccion frente a la referencia de llama.cpp.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, el paquete puede integrarse en productos comerciales sin obligaciones de atribucion mas alla de las habituales de esa licencia.

## Benchmarks y rendimiento

La tarjeta publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Los valores son la mediana de 3 sesiones y la margen se calcula frente al mejor backend de llama.cpp (ROCm o Vulkan).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 30,0 | -3 % |
| Decodificacion tok/s, contexto 2k | 27,3 | +0 % |
| Decodificacion tok/s, contexto 32k | 19,2 | +4 % |
| Prefill tok/s, documento 1k | 312,1 | -50 % |
| Prefill tok/s, documento 2k | 265,9 | -61 % |
| Prefill tok/s, documento 8k | 186,1 | -73 % |
| Prefill tok/s, documento 16k | 115,7 | -82 % |
| Prefill tok/s, documento 32k | 62,8 | -88 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correccion de la tarjeta registra los gates `kernel_tests`, `golden`, `compare` y `kl` con resultado "sin evidencia" en los casos visibles, es decir, no hay verificacion publicada de que la salida de Loom coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- GPU objetivo de las mediciones: AMD Strix Halo (memoria unificada), en runners DevLab Dispatch con limite de 85 W.
- VRAM estimada: no disponible; el checkpoint es Q8_0 y el paquete no publica el tamano de los pesos. Strix Halo comparte memoria unificada entre CPU y GPU, por lo que no aplica una cifra de VRAM discreta.
- GPU recomendadas: Strix Halo para el caso medido; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime `hrx-system` se distribuye bajo ROCm, lo que apunta a GPU AMD.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"` y descarga mediante `loom-fetch`) y Lemonade (`lemonade pull loom-draft/ggml-org-Inkling-2-Mini-loom`). Para el borrador actual hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Throughput medido: 30,0 tok/s de decodificacion en prompt corto, 19,2 tok/s con 32k de contexto, y prefill de 312,1 tok/s en documentos de 1k que cae hasta 62,8 tok/s en 32k.
- Latencia: no publicada de forma explicita; puede derivarse del throughput de prefill y decodificacion.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini (paquete Loom) | Inkling-2-Mini-GGUF (ggml-org) | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 40.960 tokens | no disponible | 65.536 configurado (`-c 65536`) |
| Decodificacion (32k) | 19,2 tok/s | no aplica | referencia (+4 % para Loom) |
| Prefill (32k) | 62,8 tok/s | no aplica | referencia (+88 % para llama.cpp) |
| Licencia | MIT | MIT | MIT (llama.cpp) |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Disponibilidad | borrador, requiere build concreto | publico | publico, estable |

No se dispone de datos de otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada, por lo que la comparativa se limita al propio checkpoint y al motor de referencia.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no esta verificado que la salida coincida con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp: entre un 50 % y un 88 % por debajo en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a una sola peticion simultanea; no hay medicion de 4 streams.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la soporta.
- Tool calling, esfuerzo de razonamiento y muestreo sin determinar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- El repo ocupa 0,0 GB: no contiene los pesos, solo los artefactos Loom; la descarga de pesos se hace por separado.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Inkling-2-Mini-loom
- Checkpoint base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50516775594): https://github.com/loom-fun/loom-port/actions/runs/50516775594

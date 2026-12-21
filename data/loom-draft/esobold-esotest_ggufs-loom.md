# loom-draft/Esobold-EsoTest_GGUFs-loom

## Resumen

Esobold-EsoTest_GGUFs-loom es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Esobold/EsoTest_GGUFs` (fichero `Gpb.Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso. No es un modelo nuevo: es una conversión de formato para ejecutar un GGUF existente sobre GPUs AMD Strix Halo mediante el servidor `loom-serve`.

El interes practico esta en el rendimiento: el paquete incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo a 85 W, reportando entre un 4 % y un 8 % más de velocidad de decodificacion y hasta un 41 % más de prefill en documentos de 1k tokens. El contexto por peticion es de 40.960 tokens, con una sola peticion concurrente y un maximo de 4.096 tokens de salida.

La relevancia es acotada pero clara: demuestra el estado del ecosistema Loom sobre hardware AMD de consumo/estacion de trabajo y sirve como referencia reproducible de rendimiento para ese stack. El modelo subyacente es un fine-tune de nombre generico (`EsoTest_GGUFs`) del que no se publican parametros, arquitectura ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF subyacente `Esobold/EsoTest_GGUFs`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (`Gpb.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | estilo OpenAI `/v1/chat/completions` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `Esobold/EsoTest_GGUFs` |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente: la model card del paquete Loom no describe capas, atencion, tipo de transformer ni si se trata de un modelo denso o MoE. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. El unico dato de procedencia es que el checkpoint original es `Esobold/EsoTest_GGUFs` y que este paquete es un fine-tune/derivado de ese repositorio segun los tags de Hugging Face.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` compila el GGUF en programas `.loom` ejecutables por `loom-serve` sobre ROCm/hrx-system. El paquete se genero con el generador en solitario, sin LLM en el bucle, y esta construido contra la revision `cffb8e5e85` de ROCm/hrx-system con backports del runtime. La model card advierte de que se trata de un runtime en borrador: la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset `max_tokens`.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento o modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no determinada.
- Entrada o salida de audio: no determinada.
- Estrategia de muestreo: no determinada.
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en equipos con memoria unificada, ofreciendo una alternativa a llama.cpp ROCm con mejor prefill en documentos largos (hasta +41 % en 1k tokens).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 217,2 tok/s en prompts de 32k, es viable resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Asistente conversacional de un solo usuario: la configuracion de 1 peticion concurrente y 4.096 tokens de salida encaja en un asistente personal de escritorio, no en un servicio multiusuario.
- Evaluacion comparativa de runtimes: el repositorio incluye metodologia reproducible (mediana de 3 sesiones, mismo runner, mismos prompts) util para validar el stack Loom frente a llama.cpp en nuevas revisiones.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/Esobold-EsoTest_GGUFs-loom` permite desplegar el paquete desde el gestor de modelos de Lemonade cuando la version de hrx-loom soporte la revision del runtime.
- Pruebas de concepto de agentes con tool calling: solo si se valida previamente la capacidad, ya que la model card la marca como no determinada; sirve como banco de pruebas para medir si el modelo subyacente emite llamadas a herramientas correctas.
- Referencia para portar otros GGUF a Loom: el repositorio documenta el pipeline (`loom-port`, `loom-fetch`, `loom-serve`) y los parametros de arranque (`completion_spin_ns`, `--pool_backing=fixed`), util para replicar el proceso con otros checkpoints.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,4 | +4 % |
| Decode tok/s, contexto 2k | 10,8 | +8 % |
| Decode tok/s, contexto 32k | 9,3 | +8 % |
| Prefill tok/s, documento 1k | 372,2 | +41 % |
| Prefill tok/s, documento 2k | 382,5 | +34 % |
| Prefill tok/s, documento 8k | 344,5 | +25 % |
| Prefill tok/s, documento 16k | 287,8 | +17 % |
| Prefill tok/s, documento 32k | 217,2 | +8 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, una muestra para el resto). Loom se sirve con el preset del paquete y espera activa (`completion_spin_ns=4294967295`); llama.cpp con sus valores por defecto más `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Sin drafting en ninguna de las filas de un stream. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. Medido el 2026-12-20 en el runner X2-LA03-S02-D02, Linux, con `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`). Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el numero de parametros del GGUF; el fichero es una cuantizacion Q4_K_M).
- GPU objetivo: AMD Strix Halo (memoria unificada), validada en runners AMD DevLab Dispatch a 85 W de limite de potencia.
- Compatibilidad con GPU NVIDIA o consumer GPU dedicadas: no documentada; el paquete esta construido contra ROCm/hrx-system y se sirve con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, requiriendo compilacion desde el commit de `loom-port` para esta revision del runtime) y Lemonade (`lemonade pull loom-draft/Esobold-EsoTest_GGUFs-loom`). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Parametros de arranque relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Throughput estimado: 11,4 tok/s de decode en prompt corto, 9,3 tok/s con 32k de contexto, 217,2-382,5 tok/s de prefill segun longitud del documento.
- Latencia: no publicada de forma explicita; se deduce del throughput anterior.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Aspecto | Esobold-EsoTest_GGUFs-loom | Esobold/EsoTest_GGUFs (GGUF original) | llama.cpp ROCm b1412 sobre el mismo GGUF |
|---|---|---|---|
| Formato | Paquete Loom (`.loom` + `model.json`) | GGUF (`Gpb.Q4_K_M.gguf`) | GGUF cargado directamente |
| Runtime | `loom-serve` (hrx-loom / ROCm) | Cualquier runtime compatible con GGUF | llama.cpp |
| Contexto | 40.960 tokens por peticion | no disponible | 65.536 configurado en el benchmark (`-c 65536`) |
| Decode, prompt corto | 11,4 tok/s | no disponible | referencia (−4 % frente a Loom) |
| Prefill, 1k | 372,2 tok/s | no disponible | referencia (−41 % frente a Loom) |
| Licencia | MIT | MIT (segun tag del paquete) | MIT (llama.cpp) |
| Estado | Runtime en borrador, requiere compilacion | Disponible | Disponible |
| Concurrencia | 1 peticion | no disponible | 1 slot en la configuracion medida (`-np 1`) |

No se dispone de datos para comparar con otros modelos de la misma categoria por tamano o tarea, ya que no se publican parametros ni resultados de calidad del modelo subyacente.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit con Bazel.
- Correctitud no verificada: las cuatro puertas de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia". No hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, entrada de imagen, audio y muestreo estan marcados como "no determinado"; no deben asumirse en produccion.
- Concurrencia limitada a una peticion: no es adecuado para servicios multiusuario sin cambios en el runtime.
- Salida maxima de 4.096 tokens por respuesta segun el preset; respuestas mas largas requieren ajustar la configuracion.
- Sesgos conocidos: no disponible. No hay informacion sobre datos de entrenamiento, idiomas ni evaluaciones de sesgo del modelo subyacente.
- Riesgo de alucinacion: no cuantificado; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados: no disponible; no hay garantia de cobertura multilingue.
- Licencia MIT: permisiva para uso comercial, pero el modelo subyacente y el runtime tienen sus propias condiciones que deben revisarse por separado.
- Dependencia de hardware AMD: el paquete apunta a `amdgpu://` y se ha medido solo en Strix Halo; no hay datos de funcionamiento en otras GPU.
- Rendimiento medido con espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser contraproducente.
- Los margenes frente a llama.cpp se midieron con los valores por defecto de cada motor, sin barrido de ajuste, y con ruido de ±3 % entre ejecuciones en el mismo runner.
- Repositorio con 44 descargas y 0 likes; tamano reportado de 0,0 GB, lo que sugiere que los pesos no estan alojados en este repositorio o que los metadatos no reflejan el contenido real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Esobold-EsoTest_GGUFs-loom
- Modelo base: https://huggingface.co/Esobold/EsoTest_GGUFs
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50554625459

# loom-draft/ggml-org-SmolLM3-3B-loom

## Resumen

`loom-draft/ggml-org-SmolLM3-3B-loom` es un paquete de inferencia para la plataforma AMD Loom, generado a partir del checkpoint GGUF `ggml-org/SmolLM3-3B-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado por el autor: es un artefacto de portabilidad que traduce los pesos originales de SmolLM3-3B (desarrollado por Hugging Face) a programas `.loom` ejecutables sobre GPUs AMD mediante el runtime `hrx-loom` y el generador `loom-port`.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida, y concurrencia de una sola peticion. Su relevancia actual es acotada: se trata de un runtime en estado de borrador (draft) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir, y cuyas mediciones de rendimiento y correccion sobre Strix Halo (gfx1151) aun no se han vuelto a registrar.

El modelo subyacente, SmolLM3-3B, es un transformer de 3.000 millones de parametros con licencia MIT, pensado para despliegue en hardware modesto. Esta ficha documenta el paquete Loom, pero las especificaciones de arquitectura y capacidades del modelo base solo pueden indicarse cuando la informacion disponible las respalda; en caso contrario se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolLM3-3B; el paquete es un port a programas `.loom`) |
| Parametros totales | 3B (segun el nombre del checkpoint base; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | loom-port `85a695125d`, contra ROCm/hrx-system `cffb8e5e85` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Lo unico confirmado es que el checkpoint de partida es `ggml-org/SmolLM3-3B-GGUF` en su variante `SmolLM3-Q4_K_M.gguf`, fijado en el commit `4965cb6`.

Lo que si describe la documentacion es la arquitectura del paquete de despliegue. `loom-port` (commit `85a695125d`) genera, sin intervencion de un LLM en el bucle, un conjunto de programas `.loom` y un archivo `weights.loom` a partir del GGUF sin modificar. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime `loom-serve` se ejecuta con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se documentan innovaciones como decodificacion especulativa: la tabla de caracteristicas la marca como "not applicable".

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia de una unica peticion simultanea.
- Tool calling: estado "not determined" en la documentacion; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; el esfuerzo de razonamiento se marca como "not applicable".
- Muestreo (`sampling`): estado "not determined".
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de inferencia en GPUs AMD con el stack Loom: el paquete permite levantar un endpoint compatible con OpenAI sobre `amdgpu://` usando `loom-serve`, util para validar el runtime antes de que exista una release estable de `hrx-loom` que lo soporte.
- Evaluacion de portabilidad de kernels generados: los programas `.loom` se generan automaticamente desde el GGUF, de modo que el paquete sirve como banco de pruebas para comparar la salida de Loom frente a la referencia de llama.cpp en prompts cortos y documentos de 1k a 32k tokens.
- Procesamiento de documentos largos en hardware de gama integrada: con 40.960 tokens de contexto, el modelo puede recibir documentos extensos (informes, contratos, transcripciones) siempre que el despliegue se realice en una plataforma AMD compatible con el runtime.
- Asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion y la ventana de 40.960 tokens encajan con escenarios de escritorio o laboratorio donde un unico usuario mantiene conversaciones multi-turno largas.
- Generacion de texto en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del checkpoint base facilita su uso en proyectos internos y comerciales sin obligaciones de atribucion restrictivas.
- Integracion con Lemonade: el paquete esta pensado para `lemonade pull loom-draft/ggml-org-SmolLM3-3B-loom`, lo que permite incorporarlo a un flujo de gestion de modelos local una vez actualizado el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151, AMD Ryzen AI Max+ 395) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas.

## Requisitos de hardware

- Plataforma objetivo: GPUs AMD, con el dispositivo `amdgpu://` gestionado por `hrx-loom`.
- Hardware de referencia mencionado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); las mediciones sobre este hardware aun no se han repetido.
- VRAM estimada: no disponible. El checkpoint es un GGUF de 3B en Q4_K_M, pero la informacion proporcionada no incluye cifras de memoria del paquete Loom.
- GPU recomendadas: no disponible; la documentacion solo cita Strix Halo como plataforma de medida.
- Compatibilidad con GPU de consumo: no disponible (no se confirma soporte para RTX 4090 ni otras GPUs NVIDIA).
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade. Las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-SmolLM3-3B-loom` | 3B (base) | 40.960 tokens | `.loom` / `loom-serve`, Lemonade | MIT | Borrador; gates sin medir |
| `ggml-org/SmolLM3-3B-GGUF` | 3B | no disponible en la informacion | GGUF / llama.cpp | MIT (heredada) | Checkpoint base publicado |
| `HuggingFaceTB/SmolLM3-3B` | 3B | no disponible en la informacion | safetensors / transformers | MIT (heredada) | Modelo original |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento ni de contexto de alternativas de otros autores. El paquete Loom se diferencia del GGUF original por el runtime (AMD Loom en lugar de llama.cpp) y por la API compatible con OpenAI; el checkpoint de pesos es el mismo.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Ninguna puerta de correccion tiene evidencia registrada sobre Strix Halo: no hay datos de `kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits` ni `decision`.
- Rendimiento sin medir: no existen cifras de latencia ni throughput frente a llama.cpp para este paquete.
- Tool calling, razonamiento y muestreo sin determinar: la model card los marca como "not determined", por lo que no deben asumirse en produccion.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Salida maxima de 4.096 tokens por peticion, independientemente de la ventana de contexto de 40.960 tokens.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Sesgos y riesgo de alucinacion: no disponible en la informacion proporcionada; el paquete no anade mitigaciones documentadas.
- Licencia MIT declarada en la tarjeta, pero el modelo base y el runtime tienen sus propias condiciones que deben verificarse antes de un uso comercial.
- Dependencia de hardware AMD: no se documenta soporte para GPUs NVIDIA ni para CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-SmolLM3-3B-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

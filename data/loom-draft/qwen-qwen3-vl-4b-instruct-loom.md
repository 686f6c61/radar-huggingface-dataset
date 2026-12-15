# loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system` / `loom-serve`) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-VL-4B-Instruct-GGUF` en su cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es un artefacto generado automaticamente por la herramienta `loom-port` (commit `40c6eb6cf9`) que traduce el grafo del modelo a programas `.loom` y un `model.json` consumibles por el servidor de inferencia de Loom sobre GPUs AMD, con foco declarado en Strix Halo (gfx1151).

El interes practico esta en que permite ejecutar Qwen3-VL-4B-Instruct con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante ROCm, sin depender de llama.cpp. El paquete expone 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. Es un borrador de runtime: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

La relevancia es limitada y experimental: 0 descargas y 0 likes en Hugging Face, sin mediciones de rendimiento ni evidencia de gates de correccion registrada para Strix Halo, y con la entrada de imagen explicitamente no soportada por Loom pese a que el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-4B-Instruct; el paquete Loom solo describe el grafo generado) |
| Parametros totales | no disponible (el nombre del checkpoint indica 4B) |
| Parametros activos | no aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3VL-4B-Instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` (`program/*.loom`, `weights.loom`) mas `tokenizer.json`, `llm_config.json`, `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend / dispositivo | AMD GPU via ROCm (`--device=amdgpu://`), objetivo declarado Strix Halo (gfx1151) |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: parte del checkpoint GGUF `Qwen3VL-4B-Instruct-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-VL-4B-Instruct-GGUF` (revision `1cd86af`) y lo compila a programas `.loom` mediante `loom-port`, generado contra `ROCm/hrx-system` en la revision `4804a0259e` con backports de runtime. La model card indica explicitamente que la generacion se hizo "the generator alone, no LLM in the loop". No se detalla la arquitectura interna del modelo base, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden al modelo Qwen original y no aparecen en la informacion disponible.

A nivel de runtime, el paquete incorpora un conjunto de gates de correccion de `loom-benchmark` (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF. Para Strix Halo todas figuran como "not yet re-measured", es decir, sin evidencia registrada. Tampoco hay mediciones de rendimiento frente a llama.cpp en gfx1151. El unico ajuste de ejecucion documentado es `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos de 1k-32k tokens segun los propios gates descritos.
- Maximo de 4.096 tokens de salida por respuesta.
- Tool calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: no aplicable en este paquete; el campo de esfuerzo de razonamiento tambien figura como no aplicable.
- Decodificacion especulativa: no aplicable segun la tabla de caracteristicas, aunque existe un gate `spec` definido en `loom-benchmark`.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen3-VL si la soporta. El gate `vision` esta definido pero sin medicion.
- Audio (entrada o salida): no aplicable.
- Sampling: estado "not determined"; los gates `sampling` y `logits` cubren temperatura, top_k, semilla y penalizaciones, pero no hay resultados registrados.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local sobre GPU AMD: desplegar un endpoint compatible con OpenAI en una maquina con Strix Halo (Ryzen AI Max+ 395) para asistentes de texto en local, aprovechando la API `/v1/chat/completions` y el contexto de 40.960 tokens.
- Procesamiento de documentos largos en local: analisis de contratos, informes o articulos de hasta 32k tokens en un unico prompt, dentro del limite de 40.960 tokens por peticion, con la ventaja de no enviar datos a la nube.
- Evaluacion de runtime ROCm frente a llama.cpp: usar el paquete como banco de pruebas para ejecutar los gates `golden`, `compare` y `kl` y medir la fidelidad numerica de Loom respecto a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de agentes en un solo hilo: con concurrencia 1 y sin tool calling determinado, el paquete sirve para probar bucles multi-turno basicos (gate `agent`) antes de llevarlos a un backend con soporte de herramientas confirmado.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom` esta documentado para incorporar el paquete a una interfaz de gestion de modelos local, aunque la version publicada de Lemonade todavia no puede servirlo.
- Reproducibilidad de despliegues: el paquete fija el checkpoint fuente por hash sha256 (`model.json.lock`) y la revision de `hrx-system`, lo que permite reconstruir exactamente el entorno de inferencia en otra maquina AMD.
- Generacion de texto de proposito general en entornos con VRAM limitada: la cuantizacion Q4_K_M de un modelo de 4B reduce el peso a un rango manejable para GPUs integradas con memoria unificada como Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todos los gates de correccion figuran sin medicion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada. El checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso ronda el rango de pocos GB, pero no se proporciona una medicion concreta; ademas Loom reserva un pool de memoria fijo con `--pool_backing=fixed`, cuyo tamano no se detalla.
- GPU recomendadas: el objetivo declarado es AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con memoria unificada. No se mencionan otras GPU.
- GPU consumer: el paquete esta orientado a GPUs AMD via ROCm; no se indica compatibilidad con RTX 4090 ni con GPU NVIDIA en general.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`). La model card advierte de que la version publicada de `hrx-loom` 0.3.0 no puede servir estos programas y que hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este paquete.
- Concurrencia: 1 peticion concurrente, con un gate `consistency` definido pero sin evidencia registrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom` | 4B (segun nombre del checkpoint) | 40.960 tokens por peticion | Paquete `.loom` para `loom-serve` sobre ROCm/AMD | MIT | Borrador de runtime, 0 descargas, gates sin medir |
| `Qwen/Qwen3-VL-4B-Instruct-GGUF` | 4B | no disponible en la informacion proporcionada | GGUF para llama.cpp y derivados | no disponible en la informacion proporcionada | Checkpoint fuente, revision `1cd86af` |
| llama.cpp como runtime de referencia | no aplica (runtime) | no disponible | GGUF | no disponible | Usado como referencia en los gates `golden`, `compare` y `kl` |

No se dispone de datos de rendimiento del paquete Loom ni de comparativas numericas con llama.cpp en Strix Halo, por lo que la comparativa se limita a formato, runtime y estado de validacion.

## Limitaciones y advertencias

- Borrador de runtime: la model card advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correccion: todos los gates de `loom-benchmark` figuran como "not yet re-measured" para Strix Halo; no hay prueba registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Vision no soportada: aunque el modelo base Qwen3-VL es multimodal, Loom no admite entrada de imagen en este paquete.
- Tool calling sin determinar: el estado figura como "not determined", por lo que no se puede asumir soporte de function calling en produccion.
- Sampling sin determinar: temperatura, top_k, semilla y penalizaciones no tienen comportamiento verificado.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Maximo de 4.096 tokens de salida por respuesta, inferior al contexto de entrada de 40.960 tokens.
- Dependencia de hardware AMD/ROCm: no se documenta soporte para GPU NVIDIA ni para CPU.
- Consumo de CPU: la configuracion recomendada `completion_spin_ns=4294967295` mantiene espera activa y consume CPU mientras hay trabajo en la GPU.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue a partir de la informacion disponible.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint Qwen subyacente no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Sesgos y riesgo de alucinacion: no documentados en la model card; son los inherentes al modelo base Qwen3-VL-4B-Instruct, no evaluados aqui.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom
- Checkpoint fuente: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video, loom.com) y a Loom (marca de ropa, loom.fr), no relacionados con el runtime AMD Loom; no se han incluido como enlaces relevantes.

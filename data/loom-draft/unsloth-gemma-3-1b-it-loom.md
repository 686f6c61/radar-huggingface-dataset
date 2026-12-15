# loom-draft/unsloth-gemma-3-1b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-1b-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de AMD basado en ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-3-1b-it-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez de Gemma 3 1B instruct de Google. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle) que produce programas `.loom`, un `model.json` y los ficheros auxiliares necesarios para servir el modelo con `loom-serve`.

El interes practico esta en que permite ejecutar Gemma 3 1B cuantizado en Q4_K_XL sobre GPUs AMD (objetivo declarado: Strix Halo, gfx1151) mediante una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 32.768 tokens por peticion y un maximo de 4.096 tokens de salida. Es relevante ahora porque amplia las opciones de inferencia local en hardware AMD fuera del ecosistema CUDA, aunque el propio autor lo marca como runtime en borrador (draft) y las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir en Strix Halo.

El modelo subyacente es Gemma 3 1B instruct, un transformer denso de ~1.000 millones de parametros con licencia MIT en este empaquetado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB registrado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 1B instruct, checkpoint GGUF de Unsloth) |
| Parametros totales | ~1.000 millones (1B, segun el checkpoint base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `unsloth/gemma-3-1b-it-GGUF` @ `f0b45be` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B instruct de Google, un transformer denso de aproximadamente 1.000 millones de parametros. Este repositorio no aporta entrenamiento propio: toma el GGUF `gemma-3-1b-it-UD-Q4_K_XL.gguf` publicado por Unsloth (cuantizacion dinamica Q4_K_XL) y lo traduce a programas Loom mediante `loom-port` en el commit `40c6eb6cf9`, compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom genera kernels especificos para la GPU objetivo (Strix Halo, gfx1151) a partir del grafo del modelo, y expone un servidor HTTP con API estilo OpenAI. El autor advierte que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y hay que compilar `loom-serve` desde el mismo commit de loom-port (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si Gemma 3 1B uso RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (instrucciones).
- Ventana de contexto de 32.768 tokens por peticion, adecuada para documentos medianos.
- Maximo de 4.096 tokens de salida por respuesta.
- API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integrarla con clientes existentes.
- Tool calling: no aplicable segun la tabla de caracteristicas del autor.
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` sobre una GPU AMD y responde via `/v1/chat/completions`, lo que permite integrarlo en un chat interno sin depender de CUDA ni de la nube.
- Prototipado de aplicaciones con API OpenAI: al exponer el mismo esquema de peticiones, se puede sustituir un endpoint de OpenAI por el servidor local cambiando la URL base, util para desarrollar y probar flujos antes de pasar a modelos mayores.
- Procesamiento de documentos de hasta 32.000 tokens: resumenes, extraccion de informacion o preguntas y respuestas sobre textos largos, aprovechando la ventana de contexto completa en un modelo de 1B que cabe en memoria de una GPU integrada.
- Evaluacion de la plataforma Loom: el paquete sirve como caso de prueba para validar kernels generados, puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) y rendimiento frente a llama.cpp en hardware AMD.
- Generacion de texto en entornos con recursos limitados: al ser un modelo de 1B en Q4_K_XL, puede ejecutarse en GPUs integradas o de gama media, util para tareas de clasificacion, etiquetado o generacion de borradores.
- Base para experimentos de cuantizacion y portabilidad: investigadores que comparan el comportamiento de un mismo GGUF en distintos runtimes (llama.cpp frente a Loom) pueden usar este paquete como referencia reproducible, dado que el autor documenta el commit exacto y el checkpoint fuente.
- Servicio de chat de un solo usuario en un equipo personal: con concurrencia de 1 y 4.096 tokens de salida, encaja en un asistente de escritorio monousuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un Q4_K_XL de un modelo de 1B, por lo que el peso de los parametros ronda el orden de 0,5-0,8 GB, mas overhead de runtime y pool de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system, no se menciona soporte para NVIDIA ni para GPUs consumer concretas.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`), Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-1b-it-loom`) y `loom-fetch` para descargar el paquete. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este empaquetado.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a medir.
- Nota de compilacion: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-1b-it-loom` | ~1B | 32.768 | Loom (GGUF Q4_K_XL) | MIT | Runtime en borrador, solo AMD/ROCm |
| `unsloth/gemma-3-1b-it-GGUF` | ~1B | 32.768 (segun modelo base) | GGUF | MIT (segun este paquete) | Checkpoint fuente, sirve con llama.cpp |
| Gemma 3 1B instruct (Google) | ~1B | no disponible en esta ficha | safetensors / GGUF | no disponible en esta ficha | Modelo original |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia y requieren compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no hay datos de latencia ni throughput.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Sin tool calling, sin modo de razonamiento, sin vision, sin audio y sin decodificacion especulativa.
- Estado del muestreo "no determinado": no hay garantia documentada sobre temperature, top_k, seed o penalizaciones.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingue del empaquetado.
- Riesgo de alucinacion propio de un modelo de 1B: no hay evaluaciones publicadas en este paquete.
- Licencia MIT declarada en el empaquetado, pero conviene verificar las condiciones de la licencia del modelo base Gemma 3 antes de uso comercial.
- Repositorio sin descargas ni likes y con 0,0 GB registrados en Hugging Face: el artefacto puede no estar completo o no haber sido validado por terceros.
- Dependencia de hardware AMD via ROCm: no hay soporte declarado para CUDA ni para GPUs NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-1b-it-loom
- Checkpoint fuente: https://huggingface.co/unsloth/gemma-3-1b-it-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

# loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom

## Resumen

Shockem-Qwen3.8-27b-Terse-Coder-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por el usuario `loom-draft` a partir del checkpoint GGUF `Shockem/Qwen3.8-27b-Terse-Coder-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo: es una reempaquetacion del checkpoint original para el runtime Loom, orientado a GPUs AMD (concretamente Strix Halo, gfx1151) y servido mediante `loom-serve` con una API compatible con OpenAI.

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`, sin intervencion de un LLM en el proceso. El autor lo etiqueta explicitamente como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, por lo que es necesario compilar `loom-serve` desde el mismo commit de loom-port.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de ~27 mil millones de parametros en cuantizacion Q4_K_M sobre hardware AMD Strix Halo con un runtime alternativo a llama.cpp, con ventana de contexto de 40.960 tokens por peticion y concurrencia de una sola peticion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los artefactos no estan subidos o el repo esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-27b; no se detalla en la informacion proporcionada) |
| Parametros totales | ~27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. El paquete Loom no contiene un modelo entrenado por el autor: es una compilacion de programas (`.loom`) generados automaticamente por `loom-port` a partir del GGUF `Qwen3.8-27b-Terse-Coder.Q4_K_M.gguf` (revision `7602ead` del repo `Shockem/Qwen3.8-27b-Terse-Coder-GGUF`). El proceso de generacion no incluye un LLM en el bucle; es una traduccion mecanica del grafo de computo del GGUF a programas Loom.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base. Lo unico especifico del empaquetado es la configuracion de ejecucion: `completion_spin_ns=4294967295` habilita espera activa de finalizacion de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa figura como "no aplicable" en el paquete.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la propia model card.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible (no se listan idiomas).
- Concurrencia: limitada a una peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar un modelo de ~27B en Q4_K_M sobre un Ryzen AI Max+ 395 usando `loom-serve`, como alternativa a llama.cpp en ese hardware concreto. Apropiado porque el paquete esta generado y orientado especificamente a gfx1151.
- Asistente de codigo en estacion de trabajo local: el nombre del checkpoint ("Terse-Coder") indica orientacion a generacion de codigo; con 40.960 tokens de contexto se pueden pasar ficheros y fragmentos de repositorio en una sola peticion.
- Procesado de documentos largos: analisis o resumen de documentos de hasta ~40k tokens en una unica llamada, sin troceado manual.
- Integracion en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI existente apuntando a `http://127.0.0.1:8080` sin reescribir el codigo de integracion.
- Evaluacion y desarrollo de runtimes: el paquete incluye evidencia de gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar Loom contra llama.cpp token a token; util para quien desarrolle o audite el runtime.
- Prototipado de agentes con tool calling: aunque el estado de tool calling es "no determinado", el paquete contempla gates especificos (`agent`, `agent_think_off`) para validar bucles multi-turno de llamadas a herramientas frente a la referencia de llama.cpp.
- Despliegue con Lemonade: `lemonade pull loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom` para gestionar el paquete desde el gestor de Lemonade (con la caveat de que la version publicada aun no puede servirlo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo "no se han vuelto a medir" ("not yet re-measured"), y todos los gates de correctitud aparecen sin medicion registrada.

| Gate | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencia | sin medir |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp (prompts cortos y documentos de 1k-32k) | sin medir |
| `compare` | Salida greedy frente a llama.cpp token a token | sin medir |
| `kl` | Distancia de probabilidades frente a la matematica exacta del modelo (f32) | sin medir |
| `vision` | Entrada de imagen frente a llama.cpp | sin medir |
| `consistency` | Consistencia bajo peticiones concurrentes | sin medir |
| `spec` | Decodificacion especulativa activada frente a desactivada | sin medir |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | sin medir |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | sin medir |
| `sampling` | Comportamiento de temperature, top_k, seed y penalizaciones | sin medir |
| `logits` | Lectura de logits en host frente a llama.cpp | sin medir |
| `decision` | Respuestas de decision (choice, score, probabilidades) frente a llama.cpp | sin medir |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de ~27B en Q4_K_M ocupa del orden de 16-17 GB de pesos, pero la informacion proporcionada no da cifras de consumo.
- GPU recomendada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD con ROCm/hrx-system, no se mencionan NVIDIA ni Apple.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade como gestor. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Configuracion de ejecucion recomendada: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shockem-Qwen3.8-27b-Terse-Coder-loom | ~27B | 40.960 tokens | Loom (`.loom`) | MIT | Paquete para runtime Loom en AMD Strix Halo; sin mediciones de rendimiento |
| Shockem/Qwen3.8-27b-Terse-Coder-GGUF | ~27B | no disponible | GGUF (Q4_K_M) | MIT (heredada) | Checkpoint base del que deriva el paquete Loom; ejecutable con llama.cpp |
| Modelos Qwen3.x de ~27-32B en GGUF | ~27-32B | variable | GGUF | variable | Alternativas de la misma familia; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y contexto declarado.

## Limitaciones y advertencias

- Runtime en estado draft: el paquete no funciona con hrx-loom 0.3.0 ni con Lemonade en sus versiones publicadas; requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port.
- Sin evidencia de correctitud: todos los gates de la model card aparecen sin medir en Strix Halo, por lo que no hay garantia registrada de equivalencia frente a llama.cpp.
- Estado "no determinado" en tool calling, razonamiento, reasoning effort y muestreo: no se puede asumir que estas funciones operen correctamente.
- Entrada de imagen no soportada por Loom, aunque el modelo base si la soporta; la capacidad multimodal se pierde en este empaquetado.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en servidores con carga concurrente.
- Limite de 4.096 tokens de salida por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Repositorio con 0 descargas, 0 likes y tamano de 0,0 GB: los artefactos pueden no estar disponibles o el repo estar incompleto.
- Idiomas soportados no declarados; no se puede verificar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; son los habituales de un modelo de ~27B sin datos de alineacion publicados.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base y de los pesos derivados antes de uso comercial.
- Dependencia de hardware AMD con ROCm/hrx-system; no hay soporte documentado para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom
- Checkpoint base en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

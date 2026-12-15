# loom-draft/ukisai-Swift-Qwen3.8-27B-loom

## Resumen

`loom-draft/ukisai-Swift-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ukisai/Swift-Qwen3.8-27B-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce el grafo de ejecución del GGUF a programas nativos de Loom para ejecutarse sobre GPUs AMD mediante el stack `hrx-system` y `loom-serve`, con una API compatible con OpenAI.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parametros, del que este paquete hereda arquitectura, tokenizador y pesos sin cambios. El interes actual del paquete reside en que permite servir un modelo de 27B en hardware AMD de gama consumer y workstation (en concreto la APU Ryzen AI Max+ 395 "Strix Halo", gfx1151) sin depender de llama.cpp, con un contexto de 40.960 tokens por peticion.

El paquete se genero con `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`) y se publica como borrador: las versiones liberadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve` desde ese mismo commit. Las mediciones de rendimiento y las puertas de correccion para Strix Halo aun no se han vuelto a medir, por lo que la evidencia disponible es incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; el paquete no documenta la arquitectura interna) |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint, 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa los pesos de ese GGUF |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`Swift-Qwen3.8-27B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (sin datos de pesos en el repositorio de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO). El nombre del checkpoint indica que deriva de la familia Qwen3.8 con 27.000 millones de parametros, pero la model card de este repositorio no aporta detalles tecnicos del modelo subyacente.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` genera programas `.loom` a partir del GGUF sin modificar, y `loom-serve` los ejecuta sobre `amdgpu://` con dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hash sha256 de los ficheros fuente verificados por `loom-fetch`, e `info.json` con las mediciones y evidencias de versiones.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado"; la puerta `sampling` no tiene ejecucion registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio: no aplicable.
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: 1 peticion simultanea; la puerta `consistency` no tiene ejecucion registrada.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Asistente conversacional local sobre APU AMD: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores. Es adecuado para entornos donde no se quiere depender de CUDA ni de llama.cpp.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede recibir contratos, informes o expedientes completos en una sola llamada y responder preguntas sobre ellos, evitando troceado y recuperacion.
- Integracion en Lemonade: el paquete se instala con `lemonade pull loom-draft/ukisai-Swift-Qwen3.8-27B-loom`, lo que permite incorporarlo como backend de un servidor local de modelos ya existente, una vez que la version de `hrx-loom` incluya el commit requerido.
- Evaluacion de portabilidad de modelos a Loom: el repositorio incluye `REPORT.md`, `info.json` y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`), por lo que sirve como banco de pruebas para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF.
- Prototipado de agentes con tool calling: aunque el soporte de tool calling figura como "no determinado", la API de chat completions y el contexto de 40k permiten experimentar con bucles multi-turno; conviene validar antes la puerta `agent`.
- Generacion de codigo y tareas tecnicas en estacion de trabajo: un modelo de 27B cuantizado en Q4_K_M es un tamano habitual para asistencia de codigo local; el limite de 4.096 tokens de salida obliga a dividir tareas largas en varias llamadas.
- Despliegue en un unico equipo sin GPU dedicada: al ejecutarse sobre una APU con memoria unificada, el paquete permite servir un 27B en un portatil o mini-PC con Strix Halo, sin tarjeta grafica discreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numerica frente a llama.cpp.

| Puerta de correccion | Estado en Strix Halo |
|---|---|
| `kernel_tests` | no medido |
| `golden` | no medido |
| `compare` | no medido |
| `kl` | no medido |
| `vision` | no medido |
| `consistency` | no medido |
| `spec` | no medido |
| `agent` | no medido |
| `agent_think_off` | no medido |
| `sampling` | no medido |
| `logits` | no medido |
| `decision` | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos; a eso hay que sumar la cache KV para hasta 40.960 tokens de contexto, cuyo tamano exacto no se documenta. El paquete usa `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se documenta soporte para GPUs NVIDIA ni para otras AMD.
- GPU consumer: el paquete esta pensado para una APU con memoria unificada de gran capacidad; no hay datos sobre otras GPU consumer.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Nota critica de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas. Hasta que una release de `hrx-loom` incluya el commit `40c6eb6cf9625d77c28349cc395771493739cc54`, hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no hay mediciones registradas para este paquete.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en cargas de servidor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de este paquete, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ukisai-Swift-Qwen3.8-27B-loom` | 27B | 40.960 tokens | Loom (`loom-serve`, Lemonade) | MIT | Borrador; gates sin medir |
| `ukisai/Swift-Qwen3.8-27B-GGUF` | 27B | no disponible | GGUF (llama.cpp y afines) | no disponible | Checkpoint de origen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia practica frente al GGUF de origen es el runtime: el GGUF se ejecuta con llama.cpp y herramientas compatibles, mientras que este paquete requiere el stack Loom sobre AMD. No hay datos que permitan afirmar cual de los dos es mas rapido o mas fiel en Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: el paquete se genero con un commit concreto de `loom-port` y no funciona con `hrx-loom` 0.3.0 ni con Lemonade en sus versiones publicadas; requiere compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las doce puertas de correccion figuran como no medidas en Strix Halo. No hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni de throughput para este paquete.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined". No deben asumirse en produccion sin validacion previa.
- Sin vision: aunque el modelo upstream soporta entrada de imagen, Loom no la soporta en este paquete.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Salida limitada a 4.096 tokens por peticion, lo que obliga a trocear respuestas largas.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre calidad en castellano.
- Hardware restringido: el paquete esta orientado a AMD Strix Halo (gfx1151); no se documenta soporte para otras GPU.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas del modelo base en esta informacion.
- Licencia MIT declarada en el paquete; no se especifica la licencia del checkpoint de origen, por lo que conviene verificarla antes de uso comercial.
- El repositorio ocupa 0,0 GB, de modo que los pesos no se distribuyen en el propio repositorio y se obtienen mediante `loom-fetch` desde el repositorio del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-Qwen3.8-27B-loom
- Checkpoint de origen: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

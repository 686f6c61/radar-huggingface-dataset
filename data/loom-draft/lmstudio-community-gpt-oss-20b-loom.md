# loom-draft/lmstudio-community-gpt-oss-20b-loom

## Resumen

`loom-draft/lmstudio-community-gpt-oss-20b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gpt-oss-20b-MXFP4.gguf` de `lmstudio-community/gpt-oss-20b-GGUF`. No es un modelo nuevo ni un fine-tune: es una reempaquetado del checkpoint original para el runtime Loom de AMD (ROCm/hrx-system), pensado para ejecutarse sobre GPU AMD, en particular Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genero con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85`, sin intervencion de un LLM en el proceso de generacion. Segun la model card, se trata de un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de loom-port.

Su relevancia es acotada pero especifica: permite servir el modelo gpt-oss-20b en cuantizacion MXFP4 sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion y una concurrencia de una sola peticion simultanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base gpt-oss-20b; el paquete Loom no la documenta) |
| Parametros totales | no disponible (el nombre del checkpoint indica 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | MXFP4 (checkpoint `gpt-oss-20b-MXFP4.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`program/*.loom`, `weights.loom`) mas `tokenizer.json` y `llm_config.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (hrx-loom / loom-serve), GPU AMD (amdgpu) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: la model card solo documenta el proceso de empaquetado, no la red neuronal. El checkpoint de origen es `gpt-oss-20b-MXFP4.gguf` de `lmstudio-community/gpt-oss-20b-GGUF`, fijado en el commit `21f8a86`, y el paquete se genero con `loom-port` en el commit `85a695125d` contra ROCm/hrx-system `cffb8e5e85`.

El proceso de generacion es mecanico: `loom-port` traduce el GGUF a programas Loom (`.loom`) y un fichero de pesos (`weights.loom`), acompanados de `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 verificados por `loom-fetch`, e `info.json` con las mediciones y evidencias de gates. No hay datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa: la tabla de features marca "speculative decoding" como no aplicable.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`), con modelo expuesto como `openai/gpt-oss-20b`.
- Contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Tool calling: estado "not determined" en la tabla de features del paquete.
- Razonamiento / thinking: marcado como "not applicable" en la tabla de features; "reasoning effort" como "not determined".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: una unica peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, util para integrar un asistente conversacional en una estacion de trabajo con Ryzen AI Max+ 395 sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede recibir articulos, informes o ficheros de codigo extensos en una sola llamada, siempre que la salida se mantenga por debajo de los 4.096 tokens del preset.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; es un caso de uso de validacion de infraestructura, no de aplicacion final.
- Prototipado de agentes con tool calling: la feature esta marcada como "not determined", por lo que solo es adecuado para experimentacion controlada y no para produccion hasta que se verifique el gate `agent` y `agent_think_off`.
- Integracion via Lemonade: la model card documenta `lemonade pull loom-draft/lmstudio-community-gpt-oss-20b-loom`, aunque advierte de que las versiones publicadas de Lemonade todavia no pueden servir estos programas; sirve para preparar el flujo de distribucion una vez disponible el runtime.
- Reproduccion de inferencia con cuantizacion MXFP4: al conservar el checkpoint `gpt-oss-20b-MXFP4.gguf` sin modificar, el paquete permite comparar la fidelidad numerica de Loom frente a llama.cpp (gate `kl`, comparacion de probabilidades de siguiente palabra).
- Despliegue en un unico equipo con `--pool_backing=fixed`: la opcion reserva de antemano el pool de memoria del preset, util en entornos donde se quiere evitar crecimiento elastico de memoria durante la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://`.
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es de 20B en MXFP4, pero la model card no publica cifras de memoria.
- GPU recomendadas: unicamente se documenta Strix Halo (gfx1151); no hay datos para A100, H100 ni RTX 4090, y el runtime Loom esta orientado a AMD (ROCm/hrx-system).
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con GPUs consumer distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/lmstudio-community-gpt-oss-20b-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia. Es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de aceleracion: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU en curso); `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/lmstudio-community-gpt-oss-20b-loom | 20B (segun nombre del checkpoint) | 40.960 tokens | Loom (AMD, Strix Halo) | MIT | Borrador; gates sin re-medir |
| lmstudio-community/gpt-oss-20b-GGUF | 20B (segun nombre del checkpoint) | no disponible | GGUF (llama.cpp y afines) | MIT (heredada del base) | Checkpoint de origen, commit `21f8a86` |
| gpt-oss-20b (modelo original) | 20B (segun nombre) | no disponible | no disponible | MIT | no disponible |

La comparativa se limita al propio checkpoint de origen y al modelo base referenciado; no hay datos de rendimiento ni de arquitectura para establecer diferencias cuantitativas con alternativas de la misma categoria. Cualquier comparacion con otros modelos de 20B requeriria datos que no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured": no hay evidencia registrada de correccion frente a llama.cpp.
- Rendimiento en Strix Halo sin re-medir: no hay cifras de latencia ni throughput.
- Tool calling, reasoning effort y muestreo marcados como "not determined"; no se recomienda su uso en produccion para flujos de agentes hasta verificarlos.
- Concurrencia limitada a una peticion simultanea.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`), lo que acota respuestas largas aunque el contexto de entrada sea de 40.960 tokens.
- Sin soporte de imagen ni de audio; decodificacion especulativa no aplicable.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser un reempaquetado del checkpoint original, hereda los del modelo base, de los que no hay datos aqui.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint de origen antes de uso comercial.
- El repo ocupa 0.0 GB segun los metadatos de Hugging Face, lo que no refleja el tamano real de los pesos; hay que descargar con `loom-fetch` y comprobar los sha256 de `model.json.lock`.
- El termino "Loom" de las busquedas web corresponde a productos no relacionados (grabacion de pantalla, moda); no aportan informacion tecnica sobre este runtime.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gpt-oss-20b-loom
- Checkpoint de origen: https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/

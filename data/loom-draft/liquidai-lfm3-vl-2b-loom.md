# loom-draft/LiquidAI-LFM3-VL-2B-loom

## Resumen

LiquidAI-LFM3-VL-2B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `LiquidAI/LFM3-VL-2B-GGUF` (concretamente `LFM3-VL-2B-Q4_K_M.gguf`). El modelo subyacente es LFM3-VL-2B, un modelo multimodal de 2.000 millones de parametros desarrollado por Liquid AI y distribuido en cuantizacion Q4_K_M. El paquete lo publica el usuario `loom-draft` y esta orientado a la ejecucion sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`.

El problema que resuelve es la portabilidad del checkpoint GGUF a un runtime especifico de AMD (ROCm/hrx-system), con un servidor compatible con la API OpenAI (`/v1/chat/completions`). Es relevante ahora porque el ecosistema Loom se encuentra en fase de borrador: los programas se generaron contra un commit concreto de `hrx-loom` que aun no esta incluido en la version publicada 0.3.0 ni en Lemonade, por lo que su uso en produccion requiere compilar `loom-serve` desde ese mismo commit.

El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que indica que es un artefacto de borrador recien generado y sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); programas `.loom` y `weights.loom` en el paquete |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Interfaz | API estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), via `amdgpu://` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El paquete se limita a describir el artefacto de despliegue: un conjunto de programas `.loom` generados por `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (commit `4804a0259e`), junto con `tokenizer.json`, `llm_config.json`, `model.json` y `weights.loom`. El checkpoint GGUF de origen es `LFM3-VL-2B-Q4_K_M.gguf` del repositorio `LiquidAI/LFM3-VL-2B-GGUF` en el commit `1add221`.

La innovacion tecnica destacable de este artefacto no esta en el modelo sino en el runtime: `loom-serve` expone un servidor compatible con OpenAI y permite activar espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295` y reserva fija de memoria con `--pool_backing=fixed`. El modelo base es multimodal (segun su nombre, VL), pero el runtime Loom no soporta entrada de imagen en esta version.

## Capacidades

- Generacion de texto en conversaciones de chat mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens.
- Tool calling: estado no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: estado no determinado; el campo `reasoning effort` se marca como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo con AMD Strix Halo: el paquete se sirve con `loom-serve` y responde en `/v1/chat/completions`, adecuado para prototipos de chat privado sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) permiten contrastar la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para ingenieros que validan runtimes alternativos en AMD.
- Integracion en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Experimentacion con cuantizacion Q4_K_M en hardware AMD: util para medir el equilibrio entre calidad y memoria en un modelo de 2B sobre GPUs integradas de gran ancho de banda.
- Base para desarrollo de agentes (fase exploratoria): aunque el soporte de tool calling no esta determinado, la API de chat y el contexto largo permiten probar bucles multi-turno una vez validada esa capacidad.
- Despliegue con Lemonade: el flujo `lemonade pull loom-draft/LiquidAI-LFM3-VL-2B-loom` facilita la instalacion en entornos gestionados por Lemonade, aunque con la limitacion de version indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" (`not yet re-measured`), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 2B, lo que en la practica suele situarse en el entorno de 1,5 a 2 GB de pesos, pero no hay medicion publicada en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el backend `amdgpu://`.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para el runtime AMD `hrx-loom`, no para CUDA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/LiquidAI-LFM3-VL-2B-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Nota critica de version: los programas requieren un `loom-serve` compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`; la version publicada `hrx-loom 0.3.0` y Lemonade aun no pueden servirlos.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM3-VL-2B-loom (este) | 2B | 40.960 tokens | MIT | `.loom` + GGUF Q4_K_M | Paquete de borrador para runtime AMD Loom; sin benchmarks publicados |
| LiquidAI/LFM3-VL-2B-GGUF | 2B | no disponible | MIT (segun el paquete) | GGUF | Checkpoint upstream; soporta entrada de imagen, Loom no |
| Alternativas de 2B comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la informacion disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Artefacto en estado de borrador: los programas provienen de un commit de `loom-port` no incluido en `hrx-loom 0.3.0` ni en Lemonade; hay que compilar `loom-serve` manualmente desde ese commit.
- Sin evidencia de correccion: todas las puertas de calidad aparecen como "not yet re-measured"; no hay validacion publicada frente a llama.cpp.
- Sin benchmarks de rendimiento: no hay cifras de latencia ni throughput en Strix Halo.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream es multimodal (VL).
- Tool calling, razonamiento/thinking y muestreo marcados como "not determined": no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens, que puede ser insuficiente para tareas de generacion larga.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Repositorio sin descargas ni likes: no hay comunidad que haya validado el paquete.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del checkpoint upstream antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-VL-2B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

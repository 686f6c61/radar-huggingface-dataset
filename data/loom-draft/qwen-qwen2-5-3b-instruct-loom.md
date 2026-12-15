# loom-draft/Qwen-Qwen2.5-3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-3B-Instruct-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-3B-Instruct-GGUF` en su cuantizacion `qwen2.5-3b-instruct-q4_k_m.gguf`. No es un modelo entrenado ni ajustado: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta `loom-port` (sin LLM en el bucle).

El objetivo es servir Qwen2.5-3B-Instruct sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque permite ejecutar un modelo de 3B en hardware AMD integrado con un runtime nativo distinto de llama.cpp, aunque el propio autor lo marca como **draft runtime**: los programas se generaron contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros con 32.768 tokens de contexto, licencia MIT y capacidad de chat instruido. Todas las metricas de rendimiento y correctitud de esta ficha corresponden al paquete Loom, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), empaquetado como programas Loom |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como `program/*.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom / loom-serve (ROCm, AMD) |
| Hardware objetivo | AMD Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en el modelo: el checkpoint es el `qwen2.5-3b-instruct-q4_k_m.gguf` original de Qwen, fijado al commit `7dabda4` del repositorio `Qwen/Qwen2.5-3B-Instruct-GGUF`. La capa adicional es de compilacion y despliegue: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y un `model.json` a partir de `llm_config.json` y del tokenizador, y `loom-serve` los ejecuta sobre `amdgpu://` con opciones como `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de arquitectura propias, porque el autor no entrena el modelo. La unica innovacion tecnica del paquete es el propio flujo de generacion de kernels y programas Loom, verificado mediante gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida frente a llama.cpp sobre el mismo GGUF. En la informacion disponible, **todos los gates aparecen como "not yet re-measured"** en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (API OpenAI-style).
- Capacidad de instrucciones heredada de Qwen2.5-3B-Instruct.
- Contexto de 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "not determined" en la tabla de features.
- Razonamiento / thinking: no aplicable.
- Razonamiento con esfuerzo variable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el modelo se sirve via `loom-serve` en `127.0.0.1:8080` y responde a peticiones `/v1/chat/completions`, adecuado para prototipos de chat privado sin GPU dedicada.
- Evaluacion del runtime Loom frente a llama.cpp: el paquete incluye gates de correctitud (`golden`, `compare`, `kl`) pensados para medir la fidelidad numerica de los kernels generados respecto al checkpoint GGUF de referencia.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen2.5-3B-Instruct-loom` permite desplegar el modelo desde el gestor de modelos de Lemonade cuando la version de `hrx-loom` lo soporte.
- Pruebas de inferencia en hardware AMD integrado: el contexto de 32.768 tokens y la cuantizacion Q4_K_M lo hacen viable en un APU con memoria unificada, util para validar rendimiento en gfx1151.
- Generacion de texto y resumenes de documentos de hasta 32k tokens: el gate `golden` se define sobre prompts cortos y documentos de 1k-32k, lo que indica que el caso de uso previsto incluye documentos largos.
- Base para pipelines de agentes con tool calling: aunque el estado de tool calling es "not determined", los gates `agent` y `agent_think_off` existen en el diseno del benchmark, orientados a bucles multi-turno de llamadas a herramientas.
- Desarrollo de kernels y programas Loom: el paquete sirve como ejemplo reproducible (`REPORT.md`, `model.json.lock` con sha256) para quien genere sus propios paquetes con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" indica explicitamente que los resultados para Strix Halo "are not yet re-measured", y todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base es de 3B en Q4_K_M, lo que en la practica se situa en torno a 2 GB de pesos, pero el autor no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado para el backend ROCm/hrx-system de AMD y no se mencionan otras GPUs.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Estado |
|---|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen2.5-3B-Instruct-loom | 3B | 32.768 | Loom (.loom) | MIT | hrx-loom / loom-serve (AMD) | Draft runtime |
| Qwen/Qwen2.5-3B-Instruct-GGUF | 3B | 32.768 | GGUF (Q4_K_M) | MIT | llama.cpp, Ollama, etc. | Estable |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | safetensors | MIT | Transformers, vLLM, TGI | Estable |

El paquete Loom es funcionalmente equivalente al GGUF de Qwen2.5-3B-Instruct en Q4_K_M, con la diferencia de que solo se sirve mediante el runtime Loom de AMD y se encuentra en estado de borrador. No se dispone de datos de rendimiento comparativo con llama.cpp en la informacion proporcionada.

## Limitaciones y advertencias

- **Draft runtime**: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) con backports de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port.
- **Sin evidencia de correctitud**: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay evidencia registrada de que la salida coincida con llama.cpp.
- **Sin mediciones de rendimiento**: la seccion de performance frente a llama.cpp no contiene resultados para Strix Halo.
- **Tool calling no determinado**: el estado de tool calling es "not determined"; el de muestreo tambien.
- **Concurrencia limitada a 1 peticion**: no apto para servir cargas concurrentes sin escalado horizontal.
- **Salida maxima de 4.096 tokens** por peticion segun el preset `max_tokens`.
- **Hardware restringido**: orientado a AMD Strix Halo (gfx1151) via ROCm; no se documenta soporte para otras GPUs.
- **Riesgo de alucinacion**: heredado del modelo base Qwen2.5-3B-Instruct; no hay evaluaciones especificas en este paquete.
- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada.
- **Idiomas**: no se especifican los idiomas soportados en la informacion proporcionada.
- **Licencia MIT**: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/hrx-system cuyas condiciones no se detallan en la informacion disponible.
- **Sin descargas ni likes**: el repositorio registra 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

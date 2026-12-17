# loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` de `ggml-org`. Lo publica el usuario `loom-draft` y esta pensado para ejecutar el modelo sobre GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, "Strix Halo") mediante el runtime `hrx-loom`.

No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce el GGUF original a programas Loom generados automaticamente con la herramienta `loom-port`, sin intervencion de un LLM en el bucle. Su relevancia es acotada pero practica: permite servir Qwen3-Coder-30B-A3B-Instruct con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD Strix Halo, un nicho donde el soporte de llama.cpp con ROCm suele ser irregular.

El modelo subyacente es un transformer MoE de 30B parametros totales y 3B activos, orientado a generacion de codigo y uso agentico. El paquete expone 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida, con una sola peticion concurrente. Se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30B (30,5B nominales segun nomenclatura Qwen3) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; el modelo base soporta mas) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` + `weights.loom` |
| Tamano del repo | 0,0 GB reportado por Hugging Face (artefacto de punteros y programas) |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Runtime | hrx-loom (build draft de loom-port `c78994a957`) |
| Dispositivo objetivo | AMD gfx1151 (Strix Halo) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-Coder-30B-A3B-Instruct, es un transformer con mezcla de expertos (MoE) de la familia Qwen3-Coder de Alibaba. Tiene 30B parametros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente. Esta especializado en generacion de codigo, razonamiento sobre repositorios y flujos agenticos con tool calling.

El paquete Loom no modifica los pesos ni el entrenamiento: toma el GGUF Q4_K_M publicado por `ggml-org` (commit `ef85c7f`) y genera programas `.loom` especificos para el backend ROCm/hrx-system. La generacion la realiza `loom-port` (commit `c78994a957`) de forma determinista, sin LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, e `info.json` con las mediciones y evidencias de los gates de correccion.

No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada; corresponden al modelo base Qwen3-Coder-30B-A3B-Instruct y no se detallan aqui.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas del modelo base Qwen3-Coder).
- Razonamiento y resolucion de problemas de programacion, incluyendo tareas de varios pasos.
- Soporte de tool calling / function calling: la model card lo marca como "not determined" en este paquete Loom, aunque el modelo base lo soporta.
- Capacidades agenticas y multi-step reasoning (heredadas del base; el gate `agent` de Loom aun no se ha re-medido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no aplicable segun la model card (el preset no lo expone).
- Vision y audio: no aplicables.
- Decodificacion especulativa: no aplicable en este paquete.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Muestreo (temperature, top_k, seed): marcado como "not determined".

## Casos de uso

- Asistencia de codigo en IDE o CLI sobre hardware AMD Strix Halo: el modelo puede atender peticiones de autocompletado y explicacion de codigo con 40.960 tokens de contexto, suficiente para incluir varios ficheros de un repositorio pequeno en el prompt. Es adecuado porque el MoE de 3B activos mantiene latencia baja en un equipo de escritorio con GPU integrada.
- Agente de refactorizacion local: con 40k de contexto se pueden pasar modulos completos y pedir cambios estructurados. El modelo base esta entrenado para tareas agenticas, aunque el tool calling en este paquete Loom esta sin verificar.
- Generacion de tests unitarios en pipelines locales: se integra via API OpenAI-compatible y se puede invocar desde scripts de CI en maquinas con Strix Halo, sin depender de la nube.
- Chat tecnico de documentacion: con 4.096 tokens de salida maxima y 40k de entrada se pueden resumir READMEs, RFCs o documentacion extensa y responder preguntas sobre ellos.
- Prototipado de aplicaciones con LLM en AMD: util para desarrolladores que quieren validar prompts y flujos agenticos en un runtime ROCm alternativo antes de portar a produccion.
- Evaluacion comparativa de runtimes: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `sampling`, `agent`) disenados para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas de fidelidad numerica.
- Despliegue en entornos sin GPU NVIDIA: permite servir un modelo de codigo de 30B en un Ryzen AI Max+ 395 con memoria unificada, escenario donde las alternativas CUDA no estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de throughput, latencia ni calidad para este paquete.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un MoE de 30B ocupa aproximadamente 18-19 GB en disco; en Strix Halo la memoria es unificada (hasta 128 GB en el Ryzen AI Max+ 395), por lo que el modelo cabe holgadamente en el pool de GPU compartido. La cifra exacta de VRAM en uso no esta disponible en la informacion proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el unico dispositivo objetivo declarado. No hay soporte documentado para NVIDIA ni para otras arquitecturas AMD en este paquete.
- GPU de consumo: no aplica en el sentido habitual (RTX 4090, etc.); el paquete esta generado para el backend ROCm/hrx-system y no para CUDA.
- Opciones de despliegue: `loom-serve` (build draft desde el commit `c78994a957` de loom-port, con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom`. La version publicada hrx-loom 0.3.0 y Lemonade "cannot serve them yet" segun la model card; es necesario el build draft.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado). La model card indica que las mediciones de rendimiento de la tarjeta usan esta configuracion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom` (este) | 30B totales / 3B activos | 40.960 tokens (preset Loom) | `.loom` sobre hrx-loom, solo gfx1151 | MIT | 69 descargas, 0 likes, runtime draft |
| `ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF` (base) | 30B / 3B activos | Contexto nativo del modelo base (no detallado aqui) | GGUF, ejecutable con llama.cpp | MIT | Publico en Hugging Face |
| Qwen3-Coder-30B-A3B-Instruct (original, Alibaba) | 30B / 3B activos | Contexto nativo del modelo base | Safetensors, ejecutable con vLLM/TGI/transformers | MIT | Publico en Hugging Face |

La comparativa se limita a variantes del mismo modelo porque el paquete Loom no introduce cambios de pesos. Frente al GGUF base, la diferencia es el runtime (hrx-loom vs llama.cpp) y el formato (`.loom` vs `.gguf`). Frente al modelo original en safetensors, la diferencia es la cuantizacion Q4_K_M y la orientacion a hardware AMD. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: la model card advierte que los programas se generaron con loom-port `c78994a957` y que hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones: todos los gates de correccion y las mediciones de rendimiento en Strix Halo figuran como "not yet re-measured". No hay evidencia publicada de que la salida coincida con llama.cpp en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso como servidor multiusuario.
- Contexto recortado a 40.960 tokens por el preset, inferior al contexto nativo del modelo base.
- Tool calling y muestreo marcados como "not determined": no se ha verificado su funcionamiento en este paquete.
- Modo thinking no aplicable en el preset, aunque el modelo base lo soporta.
- Hardware restringido a AMD gfx1151 (Strix Halo); no hay soporte documentado para otras GPUs.
- Riesgo de alucinacion: heredado del modelo base; no hay evaluaciones especificas en este paquete.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-Coder tiene su propia licencia (MIT segun la model card); conviene verificar los terminos del checkpoint original antes de produccion.
- El repositorio reporta 0,0 GB de tamano, lo que sugiere que los pesos se descargan por referencia (`loom-fetch`) y no se almacenan en el repo; hay que verificar la integridad mediante los hashes de `model.json.lock`.
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, no al runtime Loom de AMD; no aportan informacion tecnica relevante.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

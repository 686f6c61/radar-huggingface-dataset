# loom-draft/unsloth-Qwen3.5-4B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF no modificado `unsloth/Qwen3.5-4B-GGUF`, en su cuantizacion `Qwen3.5-4B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra el runtime ROCm `hrx-system`. No es un modelo nuevo ni un fine-tuning: los pesos son los del Qwen3.5-4B de Unsloth, empaquetados para ejecutarse sobre el stack Loom en GPUs AMD.

El interes practico esta en el soporte de hardware: apunta a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), una APU con memoria unificada, y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade. El paquete es un borrador: la model card advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

La relevancia es limitada pero concreta: ofrece una via de ejecucion de un modelo de 4B con 40.960 tokens de contexto en hardware AMD consumer/prosumer, sin CUDA, aunque el estado de validacion (gates de correctitud y rendimiento) figura como "no re-measured" en todos los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |

Otros datos del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, pipeline declarado `image-text-to-text` en Hugging Face aunque Loom no soporta entrada de imagen. Tamano del repo en Hugging Face: 0,0 GB (los pesos se descargan via `loom-fetch` desde el repo de Unsloth).

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada, salvo que se trata de Qwen3.5-4B distribuido por Unsloth en GGUF. El paquete Loom en si no entrena nada: `loom-port` genera kernels y programas `.loom` a partir de la configuracion del checkpoint (`llm_config.json`) y del tokenizador (`tokenizer.json`), y los pesos se referencian desde `weights.loom`.

El checkpoint fuente esta fijado al commit `e87f176` de `unsloth/Qwen3.5-4B-GGUF`, con verificacion sha256 en `model.json.lock` mediante `loom-fetch`. La generacion se hizo con `loom-port` commit `c78994a957`, compilado contra `ROCm/hrx-system` `4804a0259e` con backports de runtime propios. No se documentan datos de entrenamiento, tokens vistos, ni fases de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tabla de features; existe un gate `agent` para bucles multi-turno de tool calling, pero sin medicion registrada.
- Razonamiento / modo thinking: estado "not determined"; hay un gate `agent_think_off` para el bucle de herramientas con thinking desactivado, tambien sin medir.
- Razonamiento con esfuerzo variable: "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene (el pipeline de HF figura como `image-text-to-text`).
- Entrada/salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): "not determined"; existe gate `sampling` sin evidencia registrada.
- Concurrencia: 1 peticion simultanea; gate `consistency` sin medir.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el paquete se sirve con `loom-serve --device=amdgpu://...` y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede apuntar a `127.0.0.1:8080` sin adaptadores adicionales.
- Prototipado de aplicaciones sobre memoria unificada AMD: al no requerir CUDA, permite desarrollar y probar prompts y flujos sobre una APU Strix Halo antes de mover la carga a un servidor con GPU dedicada.
- Procesamiento de documentos largos de hasta 32k tokens: los gates `golden` y `kl` se definen explicitamente sobre documentos de 1k a 32k tokens, lo que indica que el caso de uso previsto incluye resumen y QA sobre textos extensos dentro del limite de 40.960 tokens.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye gates (`golden`, `compare`, `kl`, `logits`) disenados para comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF, util para equipos que quieran validar la fidelidad numerica de un runtime alternativo.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-Qwen3.5-4B-loom` como via de instalacion, pensada para entornos de escritorio con gestion de modelos locales.
- Servicio de un solo usuario con salida acotada: con concurrencia de 1 y un maximo de 4.096 tokens de salida, encaja en escenarios de asistente personal o herramienta de linea de comandos donde no se requiere escalado horizontal.
- Pruebas de cuantizacion Q4_K_XL en AMD: permite medir el impacto de la cuantizacion dinamica de Unsloth sobre un modelo de 4B en gfx1151, aunque las mediciones de rendimiento de este paquete aun no se han repetido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) pero indica explicitamente que "the results for this package are not yet re-measured". Todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Un checkpoint Q4_K_XL de 4B ocupa del orden de 2-3 GB de pesos, pero la informacion proporcionada no da cifras de consumo del runtime Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el dispositivo se selecciona con `--device=amdgpu://`.
- GPU NVIDIA: no soportada por este paquete (el runtime es ROCm/hrx-system).
- Cabe en GPU consumer: si, en APUs AMD Strix Halo; no hay datos para GPUs AMD discretas ni para CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la card advierte que hay que compilarlo desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico.
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-4B-loom` | 4B | 40.960 tokens | Loom (`.loom`), ROCm/AMD | MIT | Borrador, gates sin medir |
| `unsloth/Qwen3.5-4B-GGUF` | 4B | no disponible en la informacion | GGUF, llama.cpp y derivados | MIT (heredada) | Checkpoint fuente, commit `e87f176` |
| Qwen3.5-4B (modelo upstream) | 4B | no disponible en la informacion | safetensors y GGUF | MIT (segun el paquete) | Incluye entrada de imagen, no soportada en Loom |

La comparativa se limita al mismo checkpoint en distintos empaquetados, porque la informacion proporcionada no incluye datos de otros modelos de 4B ni mediciones que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Estado de borrador: la model card avisa de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: los doce gates de correctitud figuran como "not yet re-measured"; no hay verificacion registrada de fidelidad frente a llama.cpp ni de comportamiento de tool calling, muestreo o concurrencia.
- Sin mediciones de rendimiento: la comparativa de rendimiento frente a llama.cpp en Strix Halo no se ha repetido para este paquete.
- Tool calling y modo thinking sin determinar: la tabla de features los marca como "not determined", por lo que no deben asumirse en produccion.
- Sin entrada de imagen: aunque el pipeline de Hugging Face figura como `image-text-to-text` y el modelo upstream soporta vision, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta despliegues multi-usuario.
- Salida maxima de 4.096 tokens por peticion, muy por debajo del contexto de 40.960 tokens.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la documentacion proporcionada; son los inherentes al modelo base Qwen3.5-4B.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint fuente de Unsloth antes de uso comercial.
- Dependencia de un commit concreto de `loom-port` y de backports de runtime: la reproducibilidad a medio plazo no esta garantizada por versiones estables.
- El repo de Hugging Face ocupa 0,0 GB porque los pesos se descargan aparte con `loom-fetch`; sin ese paso el paquete no es funcional.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-4B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

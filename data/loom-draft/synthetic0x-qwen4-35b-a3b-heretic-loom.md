# loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom

## Resumen

`loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `synthetic0x/Qwen4-35B-A3B-Heretic-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce un GGUF preexistente a un runtime especifico, Loom, orientado a GPUs AMD y, en particular, al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El autor del paquete es `loom-draft` y la generacion se realizo con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle.

El modelo subyacente se identifica por su nombre como un Qwen4 de 35B de parametros totales con 3B activos, lo que sugiere una arquitectura Mixture of Experts (MoE). Sin embargo, la model card del paquete no documenta arquitectura, contexto de entrenamiento, datos ni benchmarks del modelo base; toda la informacion disponible se refiere al runtime Loom y a sus controles de correctitud.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 35B en hardware AMD integrado mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI, aunque en estado de borrador y sin mediciones de rendimiento publicadas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE: 35B totales / 3B activos) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del runtime Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo. El identificador `Qwen4-35B-A3B` apunta a un transformer con mezcla de expertos de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, pero esto es una inferencia a partir del nombre y no un dato confirmado en la documentacion proporcionada.

Lo que si esta documentado es la capa de despliegue. El paquete contiene programas `.loom` generados por `loom-port` contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime propios. El runtime expone atencion sobre GPU AMD via `amdgpu://`, con opciones de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y asignacion fija de memoria (`pool_backing=fixed`). No se aplica decodificacion especulativa (marcada como "not applicable"). El paquete incluye tokenizer, `llm_config.json` con la configuracion usada para generar los programas y `info.json` con mediciones y evidencias de gates.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta construido especificamente para gfx1151 (Ryzen AI Max+ 395), de modo que un equipo sin GPU discreta NVIDIA puede servir un modelo de 35B en Q4_K_M con el runtime Loom y `loom-serve`.
- Integracion como backend compatible con OpenAI: cualquier cliente que hable el protocolo `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` sin adaptadores adicionales, lo que simplifica prototipos y pruebas de integracion.
- Evaluacion de runtimes alternativos: el paquete incluye gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que evaluan portabilidad de kernels.
- Procesamiento de documentos largos de hasta 40k tokens: la ventana de 40.960 tokens permite resumir o consultar documentos extensos en una sola peticion, siempre que se acepte la concurrencia de 1.
- Generacion de respuestas de hasta 4.096 tokens: adecuada para tareas de redaccion, explicacion o generacion de codigo de extension media en un unico turno.
- Entorno de desarrollo y pruebas de `loom-port`: el paquete sirve como caso de referencia para validar el generador de programas Loom sobre un MoE de 35B con cuantizacion Q4_K_M.
- Despliegue en Lemonade: el flujo `lemonade pull loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom` permite instalar el paquete desde el gestor de Lemonade, util para entornos de escritorio con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Un GGUF Q4_K_M de 35B ocupa del orden de 20 GB de pesos, pero el paquete no publica cifras de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags y la model card.
- GPU recomendadas: no se documentan alternativas; el runtime usa el backend `amdgpu://` de Loom.
- Cabe en GPU consumer: el objetivo declarado es un APU AMD con memoria unificada; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La model card advierte que la version publicada hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos, y el paquete es un artefacto de runtime especifico de Loom mas que un modelo con benchmarks publicados. Como referencia estructural, el unico punto de comparacion mencionado en la model card es llama.cpp, usado como referencia de correctitud (gates `golden` y `compare`), pero sin cifras de rendimiento registradas para este paquete.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` commit `c78994a957`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y requieren compilar `loom-serve` desde ese commit.
- Sin mediciones: todos los gates de correctitud y el rendimiento en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de que el paquete funcione correctamente en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas con varios usuarios concurrentes.
- Limite de 4.096 tokens de salida por peticion, insuficiente para generaciones muy largas.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en agentes o pipelines que dependan de function calling.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar la licencia del checkpoint `synthetic0x/Qwen4-35B-A3B-Heretic-GGUF` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados para este paquete ni para el modelo base en la informacion disponible.
- Dependencia de hardware: el paquete esta orientado a `amdgpu://` y Strix Halo; no hay soporte documentado para otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom
- Checkpoint base GGUF: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF (revision `92d5a6c`, archivo `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf`)
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port (commit usado: `c78994a9570a94d0da032681a66503a79bf138f7`)
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

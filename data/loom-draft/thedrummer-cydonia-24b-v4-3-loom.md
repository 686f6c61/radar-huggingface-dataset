# loom-draft/TheDrummer-Cydonia-24B-v4.3-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un paquete de despliegue para el runtime AMD Loom. Concretamente, `loom-draft/TheDrummer-Cydonia-24B-v4.3-loom` empaqueta el checkpoint GGUF sin modificar `TheDrummer/Cydonia-24B-v4.3-GGUF` (fichero `Cydonia-24B-v4zg-Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervención de ningún LLM en el proceso.

El objetivo es permitir la ejecución del modelo base sobre GPUs AMD mediante el stack `hrx-loom` / `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque el ecosistema Loom busca ofrecer una alternativa nativa en ROCm frente a llama.cpp, y este paquete es un ejemplo de port generado automáticamente. El paquete se publica como borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo subyacente es Cydonia-24B v4.3 de TheDrummer, un modelo de aproximadamente 24.000 millones de parámetros en cuantización Q4_K_M. El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los pesos no están alojados directamente en este repositorio sino referenciados desde el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cydonia-24B v4.3; no se detalla en la informacion proporcionada) |
| Parametros totales | aproximadamente 24B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | AMD Loom (`hrx-loom` / `loom-serve`), ROCm |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Cydonia-24B v4.3 ni su proceso de entrenamiento (datos, tokens, RLHF/DPO). Lo unico documentado es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF original, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El generador trabaja de forma automática, sin LLM en el bucle.

El paquete incluye `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con verificación sha256 por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. El checkpoint fuente está fijado en el commit `5f34e78` de `TheDrummer/Cydonia-24B-v4.3-GGUF`.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens por preset.
- Tool calling: no aplicable según la model card.
- Razonamiento / thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`, `min_p`, penalizaciones): sin determinar.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo (gfx1151): el paquete está orientado explícitamente a AMD Ryzen AI Max+ 395 "Strix Halo", permitiendo servir un modelo de 24B en cuantización Q4_K_M mediante `loom-serve` sin depender de llama.cpp.
- Integración con Lemonade: el flujo documentado (`lemonade pull loom-draft/TheDrummer-Cydonia-24B-v4.3-loom`) permite desplegar el modelo desde el gestor de Lemonade, aunque la model card advierte de que las versiones publicadas aún no pueden servirlo.
- Sustitución directa de un endpoint OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con la API de OpenAI a `http://127.0.0.1:8080` para pruebas de chat.
- Evaluación de la calidad del port: las gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) permiten comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, útil para validar el runtime antes de adoptarlo.
- Procesamiento de documentos largos de hasta 40.960 tokens: el contexto por petición permite tareas de resumen o extracción sobre documentos extensos en una sola pasada (1k–32k tokens según las pruebas previstas).
- Experimentación con runtimes alternativos en ROCm: investigadores que quieran medir rendimiento y fidelidad numérica de Loom frente a llama.cpp en hardware AMD pueden usar este paquete como banco de pruebas reproducible (incluye `REPORT.md` con comandos y valores).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavía", y todas las gates de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 24B en Q4_K_M ocupa del orden de 13–15 GB de pesos, pero la model card no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete está pensado para Strix Halo (APU con memoria compartida); no se documenta soporte para NVIDIA ni para otras GPUs AMD.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade; `hrx-loom` 0.3.0 publicado no sirve estos programas.
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones aún no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| TheDrummer-Cydonia-24B-v4.3-loom (este paquete) | ~24B (Q4_K_M) | 40.960 tokens | Loom / `loom-serve` (AMD) | MIT | Borrador; gates sin re-medir |
| TheDrummer/Cydonia-24B-v4.3-GGUF (modelo base) | ~24B (Q4_K_M) | no disponible | llama.cpp y compatibles GGUF | MIT | Publicado; referencia de las gates |
| Mistral-Small-3.2-24B-Instruct-2506 | ~24B | no disponible | múltiples (vLLM, llama.cpp, etc.) | no disponible | El nombre aparece en los comandos de ejemplo de la model card, pero no se compara con Cydonia |

No hay datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de corrección: todas las gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; una gate sin ejecución registrada no aporta evidencia.
- Rendimiento frente a llama.cpp sin medir en Strix Halo.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Sin tool calling, sin modo razonamiento y sin decodificación especulativa (no aplicables en este paquete).
- Concurrencia limitada a 1 petición simultánea.
- Comportamiento de muestreo sin determinar.
- Repositorio de 0,0 GB: los pesos no están alojados aquí; la descarga depende del checkpoint original y de `loom-fetch`.
- Sesgos, riesgo de alucinación e idiomas soportados: no documentados en la información disponible.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base antes de uso comercial.
- Los comandos de ejemplo de la model card usan el identificador `mistralai/Mistral-Small-3.2-24B-Instruct-2506` y el directorio `Mistral-Small-3.2-24B-Instruct-2506`, lo que puede inducir a confusión sobre qué modelo se está sirviendo realmente.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/TheDrummer-Cydonia-24B-v4.3-loom
- Modelo base (GGUF): https://huggingface.co/TheDrummer/Cydonia-24B-v4.3-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

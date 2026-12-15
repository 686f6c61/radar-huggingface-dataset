# loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom

## Resumen

Este repositorio no contiene un modelo entrenado por sus autores, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado automáticamente con `loom-port` a partir del checkpoint GGUF `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF`, en su cuantización `Q4_K_M`. El modelo subyacente es un Qwen3.5 de 4B de parámetros, afinado por el usuario mradermacher bajo el nombre "SOMPOA-heresy-v2", y empaquetado aquí por `loom-draft` para su ejecución en el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con especial foco en el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete resuelve la portabilidad de un GGUF concreto a un runtime propietario de AMD, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Es relevante ahora porque el proyecto Loom está en fase de borrador: los programas generados dependen de una revisión concreta de `loom-port` (`40c6eb6cf9`) y de backports de runtime que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir.

La información técnica disponible es muy limitada: la model card no detalla la arquitectura interna, los datos de entrenamiento ni el origen del finetune "SOMPOA-heresy-v2", y el repositorio ocupa 0.0 GB con 0 descargas en el momento de la consulta. La ventana de contexto declarada en el paquete es de 40.960 tokens por petición, con 1 petición concurrente y un máximo de 4.096 tokens de salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | 4B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en formato Loom: `program/*.loom`, `weights.loom`, `model.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base más allá de su nombre (Qwen3.5-4B) y del hecho de que es un transformer de 4.000 millones de parámetros según la convención de nomenclatura. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y un `model.json` a partir del GGUF `Qwen3.5-4B-SOMPOA-heresy-v2.Q4_K_M.gguf`, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime propios. El generador funciona sin LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones. El modelo base incluye capacidades de imagen según la propia model card, pero Loom no las soporta en esta versión.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed): estado "no determinado".

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete se ejecuta con `loom-serve` sobre GPUs ROCm, lo que permite desplegar un modelo de 4B en un equipo con Ryzen AI Max+ 395 sin depender de CUDA ni de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos de decenas de miles de tokens en una sola petición.
- Integración en aplicaciones existentes con SDK de OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, lo que facilita prototipado y pruebas locales.
- Evaluación comparativa de runtimes: el paquete incluye gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar Loom frente a llama.cpp sobre el mismo GGUF, útil para equipos que validan motores de inferencia alternativos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su incorporación en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Investigación sobre finetunes comunitarios: el modelo "SOMPOA-heresy-v2" es un finetune de Qwen3.5-4B; este paquete permite probarlo en hardware AMD sin necesidad de convertir manualmente el GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 4B en Q4_K_M suele ocupar del orden de 2,5-3 GB de pesos, más overhead del runtime y de la ventana de contexto de 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU consumer: el paquete está orientado a GPUs AMD con ROCm; no se documenta soporte para NVIDIA ni para GPUs consumer AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (no se han vuelto a medir).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría (Qwen3.5-4B, Llama 3.2 3B, Gemma 3 4B u otros). Las únicas referencias comparativas son los gates de corrección frente a llama.cpp, que figuran sin mediciones.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y no son servibles por las versiones publicadas de `hrx-loom` 0.3.0 ni por Lemonade; hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de corrección: todos los gates figuran como "not yet re-measured" y no hay datos de latencia, throughput ni comparación con llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en producción.
- Sin soporte de imagen: aunque el modelo upstream tiene visión, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Repositorio vacío en el momento de la consulta: 0.0 GB de tamaño y 0 descargas, lo que sugiere que el paquete puede no estar completo o no haberse publicado aún.
- Origen del finetune no documentado: no se detalla qué es "SOMPOA-heresy-v2", qué datos se usaron ni cómo afecta al comportamiento respecto al Qwen3.5-4B original.
- Idiomas no especificados: no se indica qué idiomas soporta el modelo base ni el finetune.
- Licencia MIT del paquete, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del finetune de mradermacher antes de uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

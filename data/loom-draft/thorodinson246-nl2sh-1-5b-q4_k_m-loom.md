# loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom

## Resumen

`loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom` es un paquete de despliegue en formato Loom (`.loom` programs más una tarjeta `model.json`) generado a partir del checkpoint GGUF `ThorOdinson246/nl2sh-1.5b-Q4_K_M` (archivo `nl2sh-1.5b-Q4_K_M.gguf`). No es un modelo nuevo: es una conversión del GGUF original a un runtime específico para GPUs AMD, en concreto orientado a Strix Halo (gfx1151) mediante `loom-port`, el generador de paquetes Loom, sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: permite servir el checkpoint con `loom-serve` (o vía Lemonade) exponiendo una API compatible con OpenAI (`/v1/chat/completions`), con 32.768 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida. El nombre del checkpoint base (`nl2sh-1.5b`) sugiere un modelo afinado para traducción de lenguaje natural a shell, de 1.500 millones de parámetros y cuantización Q4_K_M, aunque la model card no documenta la tarea de entrenamiento.

Es relevante ahora porque ilustra el ecosistema emergente de runtimes alternativos a llama.cpp para hardware AMD (hrx-loom, loom-serve, Lemonade), todavía en estado de borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base de 1,5B; arquitectura no documentada en la model card) |
| Parametros totales | 1,5 mil millones (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) convertido a programas Loom (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Tool calling | no determinado |
| Sampling | no determinado |
| Vision / audio | no aplicable |
| Decodificación especulativa | no aplicable |
| Modo razonamiento | no aplicable |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del checkpoint base: no indica si es un transformer denso estándar, ni detalles de capas, cabezas de atención o entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único deducible del nombre es que se trata de un modelo de 1,5B parámetros cuantizado en Q4_K_M, presumiblemente orientado a la tarea de traducción de lenguaje natural a shell (`nl2sh`).

Lo que sí documenta el paquete es la capa de despliegue: los programas Loom se generan con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `program/*.loom` y `weights.loom` con los programas generados, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de gates, y `REPORT.md` con la metodología de medición. El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

## Capacidades

- Generación de texto conversacional a través de la API `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de hasta 32.768 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida de hasta 4.096 tokens por respuesta (límite del preset).
- Traducción de lenguaje natural a comandos de shell: capacidad inferida del nombre del checkpoint base (`nl2sh`), no confirmada por la model card.
- Tool calling / function calling: no determinado (la tabla de características lo marca como "?").
- Agentes y razonamiento multi-paso: no determinado; los gates `agent` y `agent_think_off` existen pero no tienen mediciones registradas.
- Capacidades multilingües: no disponible.
- Visión, audio, decodificación especulativa y modo de razonamiento: no aplicables según la tabla de características.
- Control de sampling (temperature, top_k, seed, penalizaciones): no determinado; el gate `sampling` no tiene mediciones registradas.

## Casos de uso

- Generación asistida de comandos de shell: si el afinado `nl2sh` cumple su propósito, el modelo puede convertir instrucciones en lenguaje natural en comandos de terminal, integrándose en herramientas de línea de comandos o asistentes de DevOps. El contexto de 32.768 tokens permite incluir el historial de la sesión y el estado del entorno en el prompt.
- Servicio local en hardware AMD Strix Halo: el paquete está diseñado específicamente para GPUs gfx1151 (Ryzen AI Max+ 395), de modo que se puede desplegar un endpoint compatible con OpenAI en un equipo con memoria unificada, sin GPU discreta NVIDIA.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede sustituir la URL base en clientes existentes (SDK de OpenAI, LangChain, etc.) para pruebas locales con un modelo de 1,5B y bajo consumo de memoria.
- Evaluación de runtimes alternativos: el paquete sirve como caso de prueba para comparar `loom-serve` frente a llama.cpp en el mismo GGUF, con gates de corrección (kernel_tests, golden, compare, kl, consistency, sampling, logits) definidos en `gates.sh`.
- Chat de propósito general de baja latencia: con 1,5B parámetros en Q4_K_M y una sola petición concurrente, es adecuado para asistentes personales o demos interactivas donde la prioridad es el tiempo de respuesta y no la calidad máxima.
- Integración en pipelines de CI/CD para tareas de texto cortas: resúmenes de logs, generación de mensajes de commit o explicación de errores, siempre que se valide la calidad del checkpoint base, ya que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una tabla de gates de corrección (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision), pero todas las celdas para Strix Halo indican "not yet re-measured". Tampoco hay mediciones de rendimiento frente a llama.cpp: la sección "Performance vs llama.cpp" para Strix Halo (gfx1151) indica explícitamente que los resultados de este paquete aún no se han vuelto a medir.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 1,5B en Q4_K_M, el peso de los pesos ronda aproximadamente 1 GB, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está etiquetado con `strix-halo`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom (este) | 1,5B | 32.768 | Loom (GGUF convertido) | MIT | Solo AMD Strix Halo; runtime en borrador |
| ThorOdinson246/nl2sh-1.5b-Q4_K_M | 1,5B | no disponible | GGUF | MIT (heredada) | Checkpoint origen, sirve con llama.cpp |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF | Apache 2.0 | Referencia citada en los comandos de ejemplo de la model card; no confirmado como base real |

La comparativa se limita al checkpoint origen y a Qwen2.5-Coder-1.5B-Instruct, que aparece en los ejemplos de la model card como nombre de modelo en las peticiones (`"model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"`) y en el nombre de salida de `loom-fetch`, lo que sugiere que el checkpoint `nl2sh-1.5b` podría derivar de Qwen2.5-Coder-1.5B-Instruct, aunque la model card no lo confirma. No hay datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de corrección: todos los gates (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision, agent) aparecen como "not yet re-measured" para Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares; la calidad del checkpoint base `nl2sh-1.5b` no está documentada.
- Tool calling y sampling sin determinar: la propia tabla de características marca ambas filas con "?", lo que impide asumir soporte fiable de function calling o de parámetros de muestreo en producción.
- Concurrencia limitada a 1 petición: no es adecuado para servir a múltiples usuarios simultáneos sin escalado horizontal.
- Hardware restringido: depende de ROCm y de GPUs AMD gfx1151 (Strix Halo); no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Idiomas no disponibles: no se documenta qué idiomas soporta el checkpoint, lo que impide asumir buen rendimiento en castellano.
- Riesgo de alucinación: no evaluado; al ser un modelo de 1,5B y sin benchmarks, el riesgo es alto en tareas de razonamiento o generación de comandos shell potencialmente destructivos, que deberían validarse antes de ejecutarse.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint origen `ThorOdinson246/nl2sh-1.5b-Q4_K_M` y, si deriva de Qwen2.5-Coder, las obligaciones de atribución de Apache 2.0.
- Cero descargas y cero likes en el momento de la consulta: paquete sin validación por parte de la comunidad.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom
- Checkpoint base GGUF: https://huggingface.co/ThorOdinson246/nl2sh-1.5b-Q4_K_M
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

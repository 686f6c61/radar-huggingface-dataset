# loom-draft/Qwen-Qwen3-0.6B-loom

## Resumen

`loom-draft/Qwen-Qwen3-0.6B-loom` es un paquete de inferencia en formato Loom (ficheros `.loom` y un `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-0.6B-GGUF` (concretamente el fichero `Qwen3-0.6B-Q8_0.gguf`). No es un modelo entrenado ni afinado: es una reempaquetación del modelo base de Qwen para el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151) mediante ROCm/hrx-system.

El valor del repositorio no está en el modelo en sí, sino en la cadena de herramientas: permite servir Qwen3-0.6B con `loom-serve` o Lemonade exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("draft runtime") generado con el commit `40c6eb6cf9` de loom-port; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar `loom-serve` desde ese mismo commit.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros de la familia Qwen3 de Alibaba, cuantizado en Q8_0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con licencia MIT y fecha de creación 2026-12-15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B); empaquetado como programas Loom generados por loom-port |
| Parametros totales | 0,6B (heredados del checkpoint Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de features del paquete) |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen) |
| Idiomas soportados | No disponible en la model card del paquete |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` (`program/*.loom`, `weights.loom`) generados desde GGUF Q8_0; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: se genera con `loom-port` (commit `40c6eb6cf9`) a partir del GGUF `Qwen3-0.6B-Q8_0.gguf` del repositorio `Qwen/Qwen3-0.6B-GGUF` (revisión `23749fe`). `loom-port` produce programas `.loom` y un fichero `weights.loom` a partir del checkpoint, más un `model.json` con la configuración y las medidas. Según la model card, la generación se hizo "con el generador solo, sin LLM en el bucle".

El runtime objetivo es ROCm/hrx-system (revisión `4804a0259e` con backports de loom-port), pensado para GPUs AMD, con mención explícita a Strix Halo (gfx1151, Ryzen AI Max+ 395). La model card indica que las medidas de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) **no se han vuelto a medir todavía** para este paquete en Strix Halo, por lo que no hay evidencia registrada de corrección ni de rendimiento frente a llama.cpp.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Máximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Decodificación especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Capacidades multilingües: no disponibles en la información del paquete (dependen del modelo base Qwen3-0.6B, no documentadas aquí).

## Casos de uso

- **Servicio local de chat en GPU AMD**: desplegar Qwen3-0.6B con `loom-serve` o Lemonade en una máquina con Strix Halo y consumirlo desde un cliente compatible con OpenAI mediante `curl` o el SDK de OpenAI apuntando a `http://127.0.0.1:8080/v1/chat/completions`.
- **Prototipado de la cadena loom-port**: usar este paquete como referencia para validar el flujo `loom-fetch` → `loom-serve` → petición HTTP antes de portar checkpoints más grandes.
- **Pruebas de integración de runtimes alternativos**: comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF (las puertas `golden`, `compare` y `kl` están definidas para ello, aunque aún sin medidas registradas).
- **Asistente de texto ligero en local**: tareas de resumen, reescritura o generación corta con un modelo de 0,6B cuantizado en Q8_0, adecuado cuando no se dispone de GPU de gran VRAM.
- **Evaluación de latencia en Strix Halo**: medir el efecto de `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria preasignado) en el throughput de un modelo pequeño.
- **Banco de pruebas para decodificación y muestreo**: una vez determinados los parámetros de muestreo, usar el paquete para validar comportamiento de `temperature`, `top_k` y `seed` frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavía", y que todas las puertas de corrección aparecen como "not yet re-measured".

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Para un modelo de 0,6B en Q8_0, el peso ronda los 0,6-0,7 GB, más overhead de contexto y pool; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- **GPU recomendadas**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; el runtime es ROCm/hrx-system, por lo que se asume GPU AMD compatible con ROCm.
- **Consumer GPU**: no hay datos de compatibilidad con GPUs NVIDIA o consumer AMD en la información proporcionada.
- **Opciones de despliegue**: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este paquete hay que recompilarlo desde el commit `40c6eb6cf9` de loom-port con Bazel) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-0.6B-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- **Latencia y throughput**: no disponibles; las medidas en Strix Halo están pendientes de repetir.
- **Concurrencia**: 1 petición simultánea según la tabla de features.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-0.6B-loom` | 0,6B | 40.960 tokens | Loom (`.loom`) desde GGUF Q8_0 | MIT | Borrador de runtime para AMD/ROCm; sin métricas registradas |
| `Qwen/Qwen3-0.6B-GGUF` | 0,6B | No disponible en esta ficha | GGUF | No disponible en esta ficha | Checkpoint de origen, sin modificar |
| `Qwen/Qwen3-0.6B` | 0,6B | No disponible en esta ficha | safetensors (presumible) | No disponible en esta ficha | Modelo base original de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Runtime en borrador**: el paquete se generó con un commit de loom-port (`40c6eb6cf9`) cuyos backports no están en `hrx-loom` 0.3.0 ni en Lemonade; hay que recompilar `loom-serve` desde ese commit para servirlo.
- **Sin evidencia de corrección**: todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- **Sin métricas de rendimiento**: no hay comparación medida frente a llama.cpp en el hardware objetivo.
- **Capacidades sin determinar**: tool calling, modo thinking y muestreo aparecen como "not determined".
- **Concurrencia limitada**: 1 petición simultánea, lo que descarta cargas de producción con múltiples usuarios concurrentes.
- **Idiomas no documentados**: la model card del paquete no lista idiomas soportados.
- **Riesgo de alucinación y sesgos**: no documentados en la información disponible; al tratarse de un modelo de 0,6B, cabe esperar limitaciones propias de su tamaño, pero no hay datos específicos en la ficha.
- **Licencia**: MIT según las etiquetas del repositorio; conviene verificar las condiciones del modelo base Qwen3-0.6B antes de uso comercial.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; tamaño de repo 0.0 GB reportado, lo que puede indicar que los artefactos no están subidos o que la medición no refleja su contenido real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-0.6B-loom
- Checkpoint de origen: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

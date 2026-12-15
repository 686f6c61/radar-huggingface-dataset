# loom-draft/tracinginsights-tif1-lfm3-runs-loom

## Resumen

`loom-draft/tracinginsights-tif1-lfm3-runs-loom` es un paquete de despliegue para AMD Loom (formato `.loom` con programas generados y una tarjeta `model.json`) que envuelve el checkpoint GGUF sin modificar `tracinginsights/tif1-lfm3-runs` (`ablit/ABL-own/model-Q4_0.gguf`). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el proceso. El objetivo no es entrenar un modelo nuevo, sino portar un GGUF existente al runtime Loom para ejecutarlo sobre GPUs AMD vía ROCm/hrx-system.

El interés actual del paquete es de infraestructura: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, en particular Strix Halo (gfx1151), con una ventana de contexto declarada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. Se trata de un runtime en estado de borrador: la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo y que es necesario compilar `loom-serve` desde el commit indicado de `loom-port`.

La información disponible sobre el modelo subyacente es mínima: la tarjeta no declara arquitectura, número de parámetros, idiomas ni datos de entrenamiento, y la mayoría de las comprobaciones de corrección aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_0 (checkpoint GGUF `model-Q4_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo subyacente (`tracinginsights/tif1-lfm3-runs`): no se indica si es un transformer denso, MoE o híbrido, ni el número de parámetros, capas o cabezas de atención. El nombre del checkpoint sugiere una variante de la familia LFM3, pero no hay confirmación en los datos disponibles, por lo que no se puede afirmar.

Lo que sí se documenta es el proceso de empaquetado: `loom-port` genera programas Loom (`.loom`) y pesos (`weights.loom`) a partir del GGUF original sin modificarlo, junto con `tokenizer.json`, `llm_config.json`, `info.json`, `model.json`/`model.json.lock` y `REPORT.md`. No se mencionan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. Tampoco se indica ninguna innovación técnica del modelo (decodificación especulativa marcada como "not applicable", igual que reasoning effort).

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined".
- Entrada de imagen: estado "not determined".
- Entrada y salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone `/v1/chat/completions` con `loom-serve`, de modo que un cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` y consumir el modelo en hardware Strix Halo sin salir del entorno local.
- Evaluación de la pila Loom frente a llama.cpp: la tarjeta define gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`) pensados para comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF; es un caso de uso directo para ingeniería de runtimes.
- Procesado de documentos largos de hasta 40.960 tokens: la ventana declarada permite resumir, extraer información o responder preguntas sobre documentos extensos en una sola petición, siempre que el modelo base tenga la calidad suficiente (no verificada aquí).
- Integración en Lemonade: la tarjeta documenta `lemonade pull loom-draft/tracinginsights-tif1-lfm3-runs-loom` como vía de despliegue, útil para entornos que ya gestionan modelos desde ese servidor (con la salvedad de que la versión publicada aún no puede servir el paquete).
- Pruebas de portabilidad de checkpoints GGUF a ROCm: al generarse con `loom-port` a partir de un GGUF sin modificar, sirve para validar el flujo de portado de otros checkpoints de la misma familia.
- Banco de pruebas de kernels generados: los gates `kernel_tests` y `kl` permiten usar el paquete como caso de prueba para validar kernels generados frente a implementaciones de referencia y frente a la matemática exacta del modelo en f32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de corrección aparecen como "not yet re-measured".

| Gate | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencia | no re-medido |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp | no re-medido |
| `compare` | Salida greedy token a token frente a llama.cpp | no re-medido |
| `kl` | Distancia de probabilidades frente a la matemática exacta (f32) | no re-medido |
| `vision` | Entrada de imagen frente a llama.cpp | no re-medido |
| `consistency` | Concurrencia frente a ejecución aislada | no re-medido |
| `spec` | Decodificación especulativa activada frente a desactivada | no re-medido |
| `agent` | Bucle multi-turno de tool calling | no re-medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no re-medido |
| `sampling` | temperature, top_k, seed y penalizaciones | no re-medido |
| `logits` | Lectura de logits en host | no re-medido |
| `decision` | Respuestas de decisión (choice, score, noul) | no re-medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declara el número de parámetros del modelo base; el checkpoint es Q4_0, pero no se puede calcular el tamaño sin conocer los parámetros).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante ROCm/hrx-system.
- Compatibilidad con GPU consumer: no disponible; la única plataforma mencionada es Strix Halo (APU con memoria unificada), no se documentan RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que la versión publicada no sirve este paquete y hay que compilar desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`).
- Parámetros de ejecución documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput estimados: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| `loom-draft/tracinginsights-tif1-lfm3-runs-loom` | no disponible | 40.960 tokens | MIT | `.loom` (desde GGUF Q4_0) | no medido |
| `tracinginsights/tif1-lfm3-runs` (base) | no disponible | no disponible | MIT (según este paquete) | GGUF | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de corrección: los doce gates de la tarjeta aparecen como "not yet re-measured"; un gate sin ejecución registrada no aporta evidencia.
- Rendimiento sin medir: la comparativa frente a llama.cpp en Strix Halo está pendiente de re-medición.
- Capacidades sin determinar: tool calling, razonamiento/thinking, entrada de imagen, audio y muestreo figuran como "not determined".
- Concurrencia limitada a una única petición simultánea.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Riesgo de alucinación, sesgos e idiomas soportados: no disponibles; no hay información sobre el modelo base.
- Licencia MIT declarada en la tarjeta, pero la información sobre la licencia del checkpoint base no se detalla más allá de la etiqueta `license:mit` del paquete.
- Dependencia de una plataforma concreta: el paquete está orientado a AMD Loom y a GPU AMD (Strix Halo), no a CUDA.
- El paquete no modifica el checkpoint: cualquier limitación del GGUF original se hereda.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/tracinginsights-tif1-lfm3-runs-loom
- Checkpoint base: https://huggingface.co/tracinginsights/tif1-lfm3-runs
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de búsqueda web devueltos corresponden a servicios no relacionados (Loom de grabación de vídeo y la marca textil Loom) y no aportan información sobre este modelo.

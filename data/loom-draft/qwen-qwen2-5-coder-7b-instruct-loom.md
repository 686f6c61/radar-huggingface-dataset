# loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom` es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF` (concretamente la variante `qwen2.5-coder-7b-instruct-q4_k_m.gguf`) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo entrenado ni ajustado: es una conversión de formato generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle) para poder ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-system`/`loom-serve`.

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.610 millones de parámetros especializado en generación de código, desarrollado por el equipo Qwen de Alibaba. El paquete está pensado para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de código de 7B en GPUs AMD integradas de nueva generación sin depender de llama.cpp, aunque se publica como runtime en borrador y las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder-7B-Instruct); empaquetado como programas Loom sobre GGUF |
| Parametros totales | 7,61 mil millones (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (según la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF empaquetado); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` + `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Tool calling | No determinado |
| Decodificación especulativa | No aplicable |
| Entrada de imagen / audio | No aplicable |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-Coder-7B-Instruct, es un transformer decoder-only denso de la familia Qwen2.5-Coder, especializado en tareas de código y con capacidad de instrucciones. La información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen y no aparecen en este paquete.

Lo relevante de este repositorio no es el entrenamiento, sino el pipeline de portado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. Se trata de un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generación de texto y de código (modelo base Qwen2.5-Coder-7B-Instruct).
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no verificadas en este paquete.
- Servidor con API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición, apto para documentos largos y conversaciones multi-turno extensas.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Agentes y razonamiento multi-paso: no determinado; la puerta `agent` de corrección no tiene medición registrada.
- Modo de razonamiento o "thinking": no aplicable según la tarjeta.
- Visión, audio y decodificación especulativa: no aplicables.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre GPU AMD Strix Halo: el paquete permite servir Qwen2.5-Coder-7B-Instruct en cuantización Q4_K_M mediante `loom-serve` y consumirlo con cualquier cliente compatible con la API de OpenAI, sin depender de llama.cpp.
- Autocompletado y generación de código en IDE: con 40.960 tokens de contexto se pueden incluir ficheros completos y contexto de repositorio en la petición, lo que resulta adecuado para tareas de edición y refactorización sobre ficheros grandes.
- Procesamiento de documentación técnica larga: la ventana de 40.960 tokens permite resumir, extraer y responder preguntas sobre manuales, especificaciones o documentación de API en una sola petición.
- Integración en pipelines de CI/CD: al exponer un endpoint HTTP compatible con OpenAI, se puede invocar desde scripts de revisión de código o generación de parches, siempre que se respete el límite de una petición concurrente.
- Evaluación de runtime Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado en hardware AMD integrado: útil para desarrolladores que quieran validar cargas de trabajo de inferencia de 7B en Ryzen AI Max+ 395 antes de pasar a GPUs discretas.
- Chat multi-turno con contexto extenso: la ventana de 40.960 tokens y el formato de chat permiten conversaciones largas con historial completo, aunque con una sola petición concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es Q4_K_M de un modelo de 7,61B, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- GPU recomendadas: no disponible; el paquete está orientado a AMD con ROCm/hrx-system.
- Cabe en GPU consumer: no disponible; el paquete apunta a GPU integrada AMD de gama alta, no a GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom`), aunque la tarjeta advierte de que las versiones publicadas aún no pueden servirlo.
- Flags de ejecución relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-7B-Instruct-loom (este paquete) | 7,61B | 40.960 tokens | MIT | GGUF Q4_K_M empaquetado en `.loom`, runtime `loom-serve` | Runtime en borrador, sin mediciones en Strix Halo |
| Qwen/Qwen2.5-Coder-7B-Instruct-GGUF (modelo base) | 7,61B | No disponible en la información proporcionada | MIT | GGUF, runtime llama.cpp | Checkpoint original del que deriva este paquete |
| Qwen2.5-Coder-7B-Instruct (formato original) | 7,61B | No disponible en la información proporcionada | MIT | safetensors, runtime Transformers / vLLM | Modelo base sin empaquetar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Las alternativas de la misma categoría (otros modelos de código de 7B) no se han incluido porque no hay datos en la búsqueda web que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía; hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de corrección: todas las puertas de corrección y los resultados en Strix Halo figuran como "not yet re-measured"; no hay evidencia publicada de que la salida coincida con llama.cpp.
- Concurrencia de 1 petición: no es adecuado para cargas con múltiples usuarios simultáneos.
- Tool calling no determinado: no se debe asumir soporte de function calling en producción sin verificarlo.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; son los inherentes al modelo base Qwen2.5-Coder-7B-Instruct, no documentados en este paquete.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime `hrx-system`/`loom-serve`.
- Dependencia de hardware AMD: el paquete está orientado a `amdgpu` y Strix Halo; no hay evidencia de funcionamiento en otras GPUs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

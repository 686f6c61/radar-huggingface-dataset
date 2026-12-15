# loom-draft/Qwen-Qwen3-4B-loom

## Resumen

`loom-draft/Qwen-Qwen3-4B-loom` es un paquete de ejecución para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-4B-GGUF` (concretamente la cuantización `Qwen3-4B-Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`. Lo genera la herramienta `loom-port` (sin ningún LLM en el bucle) y está pensado para servir el modelo sobre GPUs AMD mediante el stack ROCm/hrx-system, en particular en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

No es un modelo entrenado ni afinado: es una conversión de formato y runtime. El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, con soporte de modo de razonamiento (etiquetas think) y una ventana de contexto de 40.960 tokens según la tarjeta del paquete.

Su relevancia es de nicho pero concreta: permite ejecutar Qwen3-4B en cuantización Q4_K_M sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), algo que hasta ahora requería llama.cpp u otras alternativas. La advertencia principal es que se trata de un runtime en borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3-4B-Q4_K_M.gguf`); empaquetado en `program/*.loom` y `weights.loom` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Versión de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3. El paquete Loom no modifica ni reentrena los pesos: toma el GGUF `Qwen3-4B-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-4B-GGUF` (revisión `bc64014`) y genera, mediante `loom-port` (commit `40c6eb6cf9`, construido contra ROCm/hrx-system `4804a0259e`), un conjunto de programas `.loom`, un `tokenizer.json`, un `llm_config.json` y metadatos en `model.json`/`model.json.lock` con comprobación sha256.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el paquete no entrena nada: hereda íntegramente las características del checkpoint Qwen3-4B original. La innovación técnica del paquete es de runtime: kernels generados para gfx1151, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuración usada en las mediciones de rendimiento de la tarjeta.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por petición (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone una API compatible con OpenAI, lo que permite conectar clientes existentes (por ejemplo, interfaces de chat o SDKs de OpenAI) sin cambiar el código de integración.
- Procesamiento de documentos largos de hasta 40.960 tokens: resúmenes, extracción de información o preguntas sobre contratos e informes que caben en la ventana de contexto del preset.
- Sustitución de llama.cpp en despliegues AMD ya basados en ROCm: el paquete está diseñado para compararse token a token contra la referencia de llama.cpp sobre el mismo GGUF (puertas `golden`, `compare`, `kl`), por lo que encaja en entornos que quieren validar un runtime alternativo con las mismas garantías de corrección.
- Integración con Lemonade: `lemonade pull loom-draft/Qwen-Qwen3-4B-loom` está documentado como vía de instalación, útil para equipos que ya gestionan modelos locales desde ese servidor (con la salvedad de que la versión 0.3.0 publicada aún no puede servir estos programas).
- Prototipado de aplicaciones de chat sobre GPU integrada: al ser un modelo de 4.000 millones en Q4_K_M, cabe en la memoria unificada de un APU y permite desarrollar y probar flujos de chat sin depender de una GPU discreta.
- Evaluación de runtimes de inferencia para investigación: las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) permiten medir la fidelidad numérica de Loom frente a llama.cpp en el mismo checkpoint, un caso de uso claro para ingeniería de compiladores y kernels de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta del paquete indica explícitamente que los resultados en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección aparecen como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numérica en esta publicación.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 4.000 millones de parámetros en cuantización Q4_K_M, lo que supone aproximadamente 2,5-3 GB de pesos; la tarjeta no publica una cifra de VRAM propia.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado en las etiquetas y en la sección de rendimiento. No hay datos para otras GPU.
- GPU de consumo: el paquete está orientado a hardware AMD con ROCm/hrx-system; no se documenta compatibilidad con GPU NVIDIA ni con GPU AMD discretas concretas.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete desde Hugging Face, y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-4B-loom`). La tarjeta advierte que la versión publicada de `hrx-loom` 0.3.0 y Lemonade aún no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-4B-loom` | 4.000 millones (denso) | 40.960 tokens | MIT | Programas `.loom` + `weights.loom`, runtime `loom-serve` sobre ROCm | Borrador; puertas de corrección sin medir |
| `Qwen/Qwen3-4B-GGUF` | 4.000 millones (denso) | 40.960 tokens (según el preset del paquete) | MIT | GGUF; llama.cpp, Ollama y otros runtimes GGUF | Publicado y estable; es el checkpoint de origen |
| `Qwen/Qwen3-4B` | 4.000 millones (denso) | No disponible en la información proporcionada | MIT | Safetensors; Transformers, vLLM, TGI | Publicado y estable |

La diferencia entre el paquete Loom y el GGUF original no está en los pesos ni en la licencia, sino en el runtime: el paquete Loom ofrece kernels generados para gfx1151 y una API OpenAI, mientras que el GGUF original se ejecuta en llama.cpp y otros motores GGUF con soporte mucho más amplio de hardware.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9`, construido contra ROCm/hrx-system `4804a0259e` con backports propios; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo. No hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput para este paquete en Strix Halo.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estas capacidades como "not determined", por lo que no se deben asumir en producción.
- Concurrencia limitada a 1 petición simultánea, lo que descarta escenarios de servidor con múltiples usuarios concurrentes.
- Salida máxima de 4.096 tokens por petición, insuficiente para tareas de generación muy larga.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar el comportamiento multilingüe del preset.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en esta ficha; son los del modelo base Qwen3-4B, no documentados aquí.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del checkpoint base y de las dependencias del runtime (ROCm/hrx-system, loom-port).
- Dependencia de hardware AMD con ROCm: no se documenta funcionamiento en GPU NVIDIA ni en CPU.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere un paquete recién publicado y sin validación comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-4B-loom
- Checkpoint base GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

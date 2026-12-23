# loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom

## Resumen

Este repositorio no contiene un modelo entrenado original, sino un paquete de despliegue en formato Loom (`.loom`) generado a partir de un checkpoint GGUF de terceros: `Qwen3Guard-Gen-0.6B.Q4_K_M.gguf`, publicado por mradermacher a partir del modelo Qwen3Guard-Gen-0.6B. El paquete ha sido producido por el autor `loom-draft` con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso de generación, y está orientado a su ejecución en GPUs AMD mediante el runtime `hrx-loom`/ROCm, en concreto la plataforma Strix Halo (gfx1151).

El interés del repositorio es de infraestructura más que de modelado: demuestra cómo un GGUF cuantizado en Q4_K_M puede convertirse en programas Loom ejecutables con una API compatible con OpenAI (`/v1/chat/completions`), con un límite de 32.768 tokens de contexto por petición, 4.096 tokens máximos de salida y una concurrencia de una sola petición. El modelo subyacente, Qwen3Guard-Gen-0.6B, es un modelo pequeño de ~0,6 mil millones de parámetros de la familia Qwen3Guard, orientado a tareas de moderación y clasificación de seguridad generativa.

Es relevante ahora porque el paquete se publica como "draft runtime": requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. Además, las mediciones de rendimiento y las puertas de corrección en Strix Halo aparecen como "not yet re-measured", por lo que no hay evidencia publicada de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3Guard-Gen-0.6B; el paquete Loom no declara arquitectura) |
| Parametros totales | ~0,6 B (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (Q4_K_M); empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3Guard-Gen-0.6B: no se detallan tipo de transformer, número de capas, dimensión de atención ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único verificable es que el checkpoint de origen es un GGUF cuantizado en Q4_K_M publicado por mradermacher, y que el paquete Loom se ha generado con `loom-port` a partir de ese archivo sin modificar el checkpoint (`unmodified GGUF checkpoint`).

La innovación técnica destacable del repositorio no está en el modelo sino en el pipeline de compilación: `loom-port` traduce el GGUF a programas Loom (`.loom`) y a un `model.json` con los ficheros fuente fijados por hash SHA-256, verificados por `loom-fetch`. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones. No se menciona decodificación especulativa, atención lineal ni otras optimizaciones; de hecho, la tabla de características marca "speculative decoding" como "not applicable".

## Capacidades

- Generación de texto y respuestas de chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por petición y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de una sola petición simultánea.
- Tool calling: no aplicable según la tabla de características del paquete.
- Razonamiento / modo thinking: no determinado ("not determined"); no se confirma soporte de etiquetas think.
- Razonamiento con esfuerzo configurable ("reasoning effort"): no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Decodificación especulativa: no aplicable.

## Casos de uso

- Moderación y clasificación de contenido en pipelines de producción: el modelo base Qwen3Guard-Gen-0.6B está orientado a tareas de seguridad generativa; el paquete permite servirlo en GPUs AMD con una API HTTP estándar y un contexto de 32.768 tokens, suficiente para evaluar documentos largos en una sola petición.
- Evaluación de la cadena de herramientas Loom en hardware AMD: el repositorio sirve como artefacto de prueba para validar `loom-port`, `loom-fetch` y `loom-serve` sobre Strix Halo (gfx1151) antes de que se publiquen releases estables de `hrx-loom`.
- Integración con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, cualquier cliente que hable el protocolo OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, lo que facilita pruebas de integración locales.
- Despliegue en equipos con Ryzen AI Max+ 395: el paquete está etiquetado para `strix-halo` y usa `--pool_backing=fixed` para reservar el pool de memoria por adelantado, un patrón útil en máquinas con memoria unificada.
- Flujos de moderación de baja latencia con una sola petición concurrente: con 0,6 B de parámetros en Q4_K_M y concurrencia 1, el modelo encaja en escenarios de verificación secuencial de mensajes o documentos cortos, donde no se necesita paralelismo.
- Banco de pruebas de corrección frente a llama.cpp: el paquete define puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, útil para equipos que desarrollan runtimes alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con ~0,6 B de parámetros en Q4_K_M el peso del modelo es del orden de cientos de megabytes, pero el repositorio no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la etiqueta `strix-halo` y la sección de rendimiento de la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a AMD ROCm y no se menciona soporte para NVIDIA ni para GPUs de escritorio convencionales.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade mediante `lemonade pull`. No obstante, se advierte que `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecución documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se han proporcionado datos comparativos de rendimiento en la información disponible. A continuación se comparan únicamente los atributos verificables del paquete frente a su origen y a la alternativa de ejecución con llama.cpp:

| Aspecto | Este paquete (Loom) | GGUF de origen (mradermacher) | Ejecución con llama.cpp |
|---|---|---|---|
| Modelo | Qwen3Guard-Gen-0.6B | Qwen3Guard-Gen-0.6B | Qwen3Guard-Gen-0.6B |
| Formato | Programas `.loom` + `weights.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Licencia | MIT | MIT | MIT |
| Contexto | 32.768 tokens por petición | no disponible | no disponible |
| Concurrencia | 1 petición | no disponible | no disponible |
| Hardware objetivo | AMD Strix Halo (gfx1151) | no disponible | CPU/GPU según build |
| Estado | Draft runtime, requiere compilación | Publicado | Estable |
| Rendimiento medido | No re-medido | No disponible | Referencia para las puertas de corrección |

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`85a695125d`) y no se pueden servir con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` manualmente.
- Sin evidencia de rendimiento ni de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) figuran como "not yet re-measured" en Strix Halo, por lo que no hay validación publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que impide atender cargas con paralelismo real.
- Tool calling, visión, audio, decodificación especulativa y razonamiento con esfuerzo configurable no son aplicables en este paquete; el soporte de modo thinking y de muestreo queda como "not determined".
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Tamaño del repositorio de 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos pueden no estar incluidos o no estar contabilizados; conviene verificar los ficheros antes de desplegar.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; al tratarse de un modelo de 0,6 B orientado a moderación, no debe asumirse fiabilidad en generación abierta sin evaluación propia.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom y de ROCm cuyas condiciones deben revisarse por separado.
- La búsqueda web realizada no devolvió información sobre este modelo ni sobre el ecosistema Loom: los resultados corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, sin relación con el proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3Guard-Gen-0.6B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

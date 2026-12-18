# loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF `Qwen3.8-9B-Distill-uncensored-heretic.i1-Q4_K_M.gguf`, publicado originalmente por mradermacher. El paquete se ha generado con la herramienta `loom-port` (commit `2f95d7bbcc`) sobre ROCm/hrx-system, sin intervención de ningún LLM en el proceso de generación, y está orientado a ejecutar el modelo en GPUs AMD, concretamente en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, según la nomenclatura del checkpoint, es una destilación de 9.000 millones de parámetros de la familia Qwen3.8, en una variante "uncensored-heretic" (es decir, con las capas de rechazo/alinhación reducidas) y cuantizada en Q4_K_M. El interés de este repositorio es de infraestructura más que de modelado: documenta cómo servir ese GGUF con `loom-serve` mediante una API compatible con OpenAI, con un contexto declarado de 40.960 tokens por petición y una concurrencia de una sola petición simultánea.

Es relevante ahora porque el ecosistema Loom está en fase de borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el commit indicado. Además, el repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere que el paquete aún no está materializado o es un borrador de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, según nomenclatura del checkpoint); detalles internos no disponibles |
| Parametros totales | 9B (según nombre del checkpoint `Qwen3.8-9B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite declarado del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en este repo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream sí la soporta) |
| Entrada/salida de audio | No aplicable |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Decodificación especulativa | No aplicable |
| Tamaño del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-18 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo subyacente más allá de lo que indica su nombre: un modelo de 9.000 millones de parámetros de la familia Qwen3.8, destilado ("Distill") y con una variante "uncensored-heretic" que, por convención en la comunidad, implica un ajuste fino orientado a eliminar o reducir los mecanismos de rechazo del modelo original. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o destilación supervisada.

La innovación técnica destacable de este repositorio no está en el modelo, sino en la capa de ejecución: los programas `.loom` se generan automáticamente a partir del GGUF con `loom-port`, que produce kernels específicos para la GPU destino. El paquete incluye `model.json` (tarjeta y ficheros fuente fijados con verificación sha256), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. La tarjeta describe un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de corrección numérica.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el paquete incluye una puerta `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin medición registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Decodificación especulativa: no aplicable en este paquete.
- Concurrencia: una única petición simultánea.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete está diseñado específicamente para gfx1151 y se sirve con `loom-serve` o mediante `lemonade pull`, lo que permite ejecutar un modelo de 9B cuantizado en Q4_K_M sin GPU dedicada, con contexto de 40.960 tokens.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o código de hasta decenas de miles de tokens en una sola petición, siempre que la salida quepa en 4.096 tokens.
- Evaluación de modelos "uncensored" para investigación: al tratarse de una variante heretic, es útil para estudiar el comportamiento de modelos sin capas de rechazo en tareas de análisis de contenido sensible, con la advertencia de que la licencia MIT no exime de responsabilidad sobre el uso.
- Integración en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, lo que facilita prototipado rápido en entornos de desarrollo.
- Benchmarking de la pila Loom frente a llama.cpp: el paquete incluye `REPORT.md` y un conjunto de puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue en entornos con restricciones de memoria: la cuantización Q4_K_M reduce el peso del modelo a aproximadamente 5-6 GB, lo que encaja en los 128 GB de memoria unificada de Strix Halo y permite dejar espacio para el contexto y el pool fijo (`--pool_backing=fixed`).
- Servicio de un solo usuario en estación de trabajo: con concurrencia 1, es adecuado para uso personal o desarrollo, no para servir a múltiples clientes simultáneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo "are not yet re-measured", y todas las puertas de corrección aparecen sin medición registrada. Tampoco se proporcionan cifras de latencia, throughput ni comparativas numéricas frente a llama.cpp.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada; por el tamaño del checkpoint (9B en Q4_K_M) se sitúa en torno a 5-6 GB de pesos, más el contexto de hasta 40.960 tokens, pero el autor no publica la cifra exacta.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete está generado contra ROCm/hrx-system y no se indica soporte para CUDA.
- Opciones de despliegue: `lemonade pull loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-i1-loom`, o `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Advertencia de versión: hrx-loom 0.3.0 y Lemonade publicados no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `2f95d7bbcc` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-9B-Distill-uncensored-heretic i1, Q4_K_M, Loom) | 9B | 40.960 tokens | GGUF empaquetado en `.loom` | MIT | Runtime Loom en borrador; sin mediciones de corrección |
| GGUF original de mradermacher (`Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF`) | 9B | No disponible en esta ficha | GGUF | MIT (según el paquete derivado) | Ejecutable con llama.cpp, Ollama o Lemonade estándar |
| Modelos Qwen de 9B de la familia base | 9B | No disponible | Safetensors / GGUF | No disponible | Referencia de la familia; sin datos de comparación en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Runtime en borrador: el paquete no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de corrección: todas las puertas de la tabla de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Repositorio vacío o no materializado: tamaño de 0,0 GB, 0 descargas y 0 likes; conviene verificar que los ficheros `.loom` y `weights.loom` están realmente disponibles antes de integrarlo.
- Variante "uncensored-heretic": el ajuste fino orientado a eliminar rechazos aumenta el riesgo de generar contenido inapropiado, dañino o inexacto; la licencia MIT no implica idoneidad para producción sin filtros adicionales.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad factual para esta variante destilada y sin censura.
- Contexto y salida asimétricos: 40.960 tokens de entrada frente a un máximo de 4.096 tokens de salida.
- Concurrencia limitada a 1 petición simultánea, lo que descarta su uso como servicio multiusuario.
- Tool calling, razonamiento y sampling figuran como "no determinado"; no deben asumirse en producción.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí lo tenga.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe concreto.
- La búsqueda web realizada no devuelve información relevante sobre el modelo: los resultados corresponden a la aplicación de grabación de pantalla Loom y a la marca de ropa Loom, no al runtime de AMD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

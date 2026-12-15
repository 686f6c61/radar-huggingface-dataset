# loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-VL-2B-Instruct-GGUF` de Qwen, en su variante `Qwen3VL-2B-Instruct-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) para su ejecución sobre GPUs AMD, en particular Strix Halo (gfx1151).

El interés del paquete es de infraestructura, no de modelado: permite servir el modelo Qwen3-VL-2B-Instruct con cuantización Q4_K_M mediante `loom-serve` y una API compatible con OpenAI (`/v1/chat/completions`), con un límite de contexto de 40.960 tokens por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida. El modelo subyacente es un modelo de 2.000 millones de parámetros con capacidades de visión, pero el runtime Loom todavía no soporta entrada de imagen, por lo que en este paquete se usa únicamente como modelo de texto.

Su relevancia actual es limitada y experimental: el propio autor lo marca como "draft runtime", las mediciones de rendimiento en Strix Halo no se han vuelto a medir y las puertas de corrección (`gates.sh`) aparecen sin evidencia registrada. Publicado el 15 de diciembre de 2026, con 0 descargas y 0 likes, es un artefacto de borrador para validar la cadena de herramientas `loom-port` + `loom-serve` sobre AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-2B-Instruct); el paquete Loom son programas `.loom` generados a partir del GGUF |
| Parametros totales | Aproximadamente 2.000 millones (según el nombre del modelo base; el dato exacto no está en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en origen (`Qwen3VL-2B-Instruct-Q4_K_M.gguf`); empaquetado como `weights.loom` y `program/*.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | No determinado |
| Muestreo (temperature, top_k, seed) | No determinado |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, de Qwen, un transformer de aproximadamente 2.000 millones de parámetros con capacidades multimodales (visión-lenguaje). Los detalles de arquitectura interna, número de tokens de entrenamiento, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

El paquete Loom no entrena ni modifica el modelo: `loom-port` (commit `40c6eb6cf9`) traduce el GGUF `Qwen3VL-2B-Instruct-Q4_K_M.gguf` (checkpoint `Qwen/Qwen3-VL-2B-Instruct-GGUF` @ `52d6c8f`) a programas `.loom` y un `model.json`, construidos contra ROCm/hrx-system `4804a0259e` con backports del runtime. El autor indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Las etiquetas de razonamiento no aplican en este paquete (el modelo base no usa modo de pensamiento en esta configuración).

## Capacidades

- Generación de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos (las pruebas de referencia del autor cubren documentos de 1k a 32k tokens).
- Salida limitada a 4.096 tokens por petición (preset `max_tokens`).
- Tool calling: no determinado en la tarjeta; existen puertas de corrección (`agent`, `agent_think_off`) para bucles de tool calling multi-turno, pero sin evidencia registrada.
- Razonamiento / thinking: no aplica según la tarjeta.
- Decodificación especulativa: no aplica según la tarjeta.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream (Qwen3-VL) sí la tiene.
- Entrada/salida de audio: no aplica.
- Multilingüismo: no disponible en la información proporcionada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio de chat de texto en local sobre GPU AMD: el paquete expone `/v1/chat/completions` con `loom-serve`, de modo que un cliente compatible con OpenAI puede enviar mensajes y recibir respuestas sin adaptar el código, siempre que se compile `loom-serve` desde el commit indicado.
- Procesamiento de documentos largos en un único paso: con 40.960 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre documentos de hasta decenas de miles de tokens en una sola llamada, sin troceado.
- Validación de la cadena de herramientas Loom sobre Strix Halo: el paquete sirve como banco de pruebas para verificar `loom-port`, `loom-serve` y las puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`) en hardware AMD Ryzen AI Max+ 395 (gfx1151) antes de adoptar el runtime en producción.
- Integración con Lemonade: el autor documenta `lemonade pull loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom`, por lo que el paquete puede incorporarse al flujo de Lemonade una vez que la versión publicada de hrx-loom incluya la revisión necesaria.
- Prototipado de asistentes de texto en entornos con VRAM limitada: al ser un modelo de 2.000 millones de parámetros en Q4_K_M, cabe en GPUs de gama media y permite experimentar con chat y generación de texto sin infraestructura de gran tamaño.
- Evaluación comparativa frente a llama.cpp: el autor define puertas que comparan la salida greedy y las probabilidades top-5 de Loom contra una referencia de llama.cpp sobre el mismo GGUF, útil para equipos que quieran medir la fidelidad numérica del runtime antes de migrar cargas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del autor indica que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada. Tampoco hay mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un modelo de 2.000 millones de parámetros en Q4_K_M ocupa del orden de 1,5 GB de pesos, pero el paquete Loom no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el backend `amdgpu://`.
- GPU recomendadas: no disponible; el autor solo documenta Strix Halo.
- Compatibilidad con GPU de consumo: no disponible; el runtime se dirige a AMD vía ROCm/hrx-system y no hay datos sobre otras GPUs.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom`, aunque el autor advierte de que la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de ejecución relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de imagen | Licencia | Runtime | Estado |
|---|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom` | ~2B (Q4_K_M) | 40.960 tokens | No (no soportada por Loom) | MIT | Loom / `loom-serve` (borrador) | Experimental, 0 descargas |
| `Qwen/Qwen3-VL-2B-Instruct-GGUF` | ~2B (GGUF) | No disponible | Sí (modelo upstream) | No disponible en la información | llama.cpp y otros compatibles con GGUF | Publicado por Qwen |
| `Qwen/Qwen3-VL-2B-Instruct` | ~2B | No disponible | Sí | No disponible en la información | Transformers, vLLM, etc. | Publicado por Qwen |

La comparativa se limita al propio modelo base y su GGUF de origen, porque la información disponible no incluye otros modelos de la misma categoría ni datos de rendimiento que permitan comparar. La diferencia clave del paquete Loom es el runtime (AMD/ROCm) y la pérdida de la entrada de imagen; el modelo upstream conserva la visión.

## Limitaciones y advertencias

- Runtime en estado de borrador: el autor advierte de que los programas proceden de `loom-port` `40c6eb6cf9` y que hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia, throughput ni memoria en Strix Halo.
- Entrada de imagen no soportada: aunque el modelo base es multimodal, Loom no admite imágenes, por lo que el paquete solo sirve texto.
- Tool calling y muestreo sin determinar: la tarjeta marca "not determined" para tool calling y sampling, lo que impide asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Límite de salida de 4.096 tokens por petición.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingüe del paquete.
- Riesgo de alucinación y sesgos: no hay información específica en la tarjeta; son riesgos propios de un modelo de 2.000 millones de parámetros y deben evaluarse antes de usar en producción.
- Licencia MIT declarada en la tarjeta del paquete; no se indica la licencia del modelo base en la información proporcionada, por lo que conviene verificarla antes de uso comercial.
- Publicación con 0 descargas y 0 likes: no hay evidencia de uso ni de validación por terceros.
- Dependencia de hardware AMD/ROCm: no se documenta funcionamiento en GPUs NVIDIA ni en CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-2B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a Loom (loom.com, herramienta de grabación de vídeo) y Loom (loom.fr, marca de ropa), que no guardan relación con el runtime Loom de este paquete; se han descartado.

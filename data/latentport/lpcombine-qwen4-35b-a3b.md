# latentport/LPCombine-Qwen4-35B-A3B

## Resumen

LPCombine-Qwen4-35B-A3B es un artefacto publicado por latentport (Simon P. Villani) para la librería de inferencia LatentPort. No es un modelo lingüístico entrenado por sí mismo, sino un accesorio de runtime: contiene un readout en BF16 que permite reconstruir los tokens de un estado de caché KV capturado de Qwen4 y recombinar dos estados independientes en orden izquierda-derecha, sin necesidad de conservar el texto original.

El modelo base es Qwen/Qwen4-35B-A3B, un modelo MoE con aproximadamente 35B de parámetros totales y un subconjunto activo (la nomenclatura A3B indica unos 3B activos). El artefacto de latentport pesa en torno a 4,2 millones de parámetros según los metadatos del Hub, distribuidos en un archivo `model.safetensors`, y los pesos completos del modelo base se descargan por separado.

Su relevancia práctica está en la gestión de contexto: permite empalmar estados capturados de forma independiente (por ejemplo, prefill de un documento y prefill de una conversación) reutilizando caché KV, recuperando los tokens del estado derecho mediante el readout entrenado o mediante canales de embedding guardados con los estados capturados. El runtime soporta backends BF16, NF4 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4 híbrido MoE (Qwen/Qwen4-35B-A3B); artefacto LatentPort de combinación de estados (readout sobre la primera capa de atención completa) |
| Parametros totales | Modelo base: ~35B (según nomenclatura); artefacto LPCombine: 4.198.400 parámetros |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (determinada por el modelo base Qwen4; no se especifica en la card) |
| Tipos de cuantizacion | BF16, NF4 (runtime CUDA) y GGUF (CPU nativo / offload GPU con llama.cpp b12977) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 (readout y runtime) |
| Formato de pesos | safetensors (`model.safetensors`); soporte de backends BF16, NF4 y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de Qwen con unos 35B de parámetros totales y aproximadamente 3B activos por token, según la convención de nombres del checkpoint. Sobre ese modelo, latentport no libera pesos completos: el repositorio contiene únicamente un readout BF16 entrenado que se aplica sobre las claves y valores de la primera capa de atención completa, lo que permite recuperar los tokens de estados BF16 antiguos. Para estados capturados con versiones recientes del runtime, la recuperación puede hacerse directamente desde los canales de embedding de entrada guardados junto al estado, y `method="tokens"` permite usar un historial de tokens retenido si está disponible.

El mecanismo de combinación es `combine(left, right, method="cache")`: se toman dos estados capturados de forma independiente (p. ej., `prefill` de un texto y `snapshot` de otro), se recuperan los tokens del estado derecho y se reproducen sobre el estado izquierdo, produciendo una única caché KV reutilizable. Ambos estados deben compartir la misma identidad de modelo. La validación publicada compara la combinación solo con caché frente a append nativo, eliminando el texto y los metadatos de tokens del estado derecho y comparando logits tras el append y tras guardar, recargar y continuar el estado combinado. No se documentan datos de entrenamiento del modelo base ni detalles del proceso de entrenamiento del readout más allá del tamaño de entrenamiento y el checksum registrados en `config.json`.

## Capacidades

- Combinación de estados de caché KV capturados de forma independiente en orden izquierda-derecha (`combine` con `method="cache"`).
- Recuperación de tokens desde canales de embedding de entrada guardados, desde un readout entrenado sobre claves/valores de la primera capa de atención completa, o desde historial de tokens retenido (`method="tokens"`).
- Persistencia y recarga de estados combinados: la validación incluye guardar, recargar y continuar un estado combinado comparando logits.
- Ejecución sobre tres backends: BF16 (checkpoint Qwen fijado), NF4 (cuantización en runtime, con streaming de proyecciones de expertos) y GGUF (CPU x64 nativo Windows/Linux, con offload GPU vía llama.cpp b12977 y `gpu_layers`).
- Gestión de contexto de conversaciones multi-turno mediante `model.live()` y `cache.snapshot()`, y consultas posteriores con `model.session(joined)`.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (generación, razonamiento, etc.) sujetas a la documentación de Qwen, no descritas en esta ficha.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con contexto persistente: se captura el estado del historial de una conversación con `cache.snapshot()` y se combina con el estado de una base de conocimiento prefijada, de modo que cada sesión arranca con ambos contextos en una sola caché reutilizable sin reenviar el texto.
- Agentes que comparten memoria entre tareas: dos agentes independientes capturan estados por separado y se empalman los de la tarea previa con los de la tarea actual, aprovechando la recuperación de tokens del estado derecho para no almacenar el texto original.
- Privacidad y minimización de datos: al eliminar el texto y los metadatos de tokens del estado derecho y recuperarlos desde el readout o los canales de embedding, un sistema puede operar sobre contextos sin conservar el texto en claro asociado.
- RAG con documentos prefijados: se prefija cada documento una sola vez, se guarda su estado y se combina en tiempo de consulta con el estado de la conversación, reduciendo el coste de re-prefill en escenarios con muchos documentos recurrentes.
- Servicio multi-sesión con backend NF4: el runtime cuantiza el checkpoint Qwen en NF4 y hace streaming de las proyecciones de expertos, lo que permite servir el modelo base con menor huella de memoria manteniendo el mismo flujo de combinación de estados.
- Despliegue en CPU o entornos sin GPU: con el backend GGUF y la build nativa x64 para Linux/Windows se puede ejecutar el modelo base en CPU, y añadir offload parcial a GPU mediante `NativeOptions` y `gpu_layers`.
- Evaluación de consistencia de contexto: usar las recetas de validación (comparación de logits con append nativo tras combinar, guardar y recargar) como test de regresión en pipelines propios de gestión de caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe la metodología de evaluación: comparación de logits entre combinación de caché y append nativo con los mismos pesos y backend, tras eliminar el texto y los metadatos de tokens del estado derecho, con resultados en `runtime-validation.json` (BF16) y `quantized-runtime-validation.json` (NF4 y GGUF), cuyos valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- El artefacto LPCombine en sí es pequeño (4.198.400 parámetros en `model.safetensors`), aunque el tamaño del repositorio figura como 0,0 GB en los metadatos del Hub.
- Los requisitos dominantes son los del modelo base Qwen4-35B-A3B (~35B totales, ~3B activos), cuyos pesos se descargan por separado.
- Backend BF16: requiere el checkpoint Qwen fijado; el runtime indica "checkpoint fijado Qwen" y `pip install "latentport[qwen4]>=0.4.16"`. No se publica cifra de VRAM.
- Backend NF4: cuantización en runtime con empaquetado de proyecciones densas en CUDA y streaming de proyecciones de expertos; ruta orientada a GPU CUDA. No se publica VRAM estimada.
- Backend GGUF: build nativo x64 de CPU para Windows y Linux; offload GPU opcional mediante la librería llama.cpp b12977 y `gpu_layers` en `lp.NativeOptions`.
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue documentadas: librería `latentport` (backends BF16, NF4, GGUF). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros artefactos de combinación de caché KV ni datos de rendimiento frente a alternativas. El propio modelo base Qwen/Qwen4-35B-A3B es la única referencia directa, y la documentación enlaza su checkpoint y su versión GGUF de ggml-org.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LPCombine-Qwen4-35B-A3B | 4,2M (artefacto); base ~35B totales / ~3B activos | No disponible | Apache-2.0 | safetensors (BF16), NF4 en runtime, GGUF | Readout de recuperación de tokens y combinación de estados |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | No disponible en la información | No disponible en la información | Checkpoint base requerido |
| ggml-org/Qwen4-35B-A3B-GGUF | No disponible en la información | No disponible | No disponible en la información | GGUF | Checkpoint GGUF enlazado por la card |

## Limitaciones y advertencias

- El artefacto no es utilizable por sí solo: requiere descargar los pesos base Qwen4-35B-A3B (o su GGUF) por separado.
- Ambos estados combinados deben pertenecer a la misma identidad de modelo; no se documenta compatibilidad cruzada entre checkpoints.
- Los estados BF16 antiguos dependen de un readout entrenado sobre claves y valores de la primera capa de atención completa; su comportamiento fuera de ese formato no está documentado.
- `method="tokens"` solo funciona si existe un historial de tokens retenido; en caso contrario debe usarse la recuperación por embedding o por readout.
- El backend GGUF usa por defecto una build nativa concreta (b12977) para CPU x64 en Windows o Linux; el offload GPU requiere esa librería y configuración explícita de `gpu_layers`.
- La evaluación publicada se limita a la coincidencia de logits frente a append nativo; no se informan benchmarks de calidad del modelo base.
- No se especifican idiomas soportados, longitud de contexto del modelo base, sesgos conocidos ni riesgo de alucinación en la información disponible.
- Licencia Apache-2.0 para el readout y el runtime; las condiciones del modelo base deben consultarse en su propio repositorio.
- El número de descargas (80) y likes (3) indica una adopción temprana; el artefacto se actualizó el 2026-12-24, con pocas versiones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen4-35B-A3B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio en GitHub: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Página del autor/proyecto: https://latentport.com/#combine
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Resultados de validación BF16: `runtime-validation.json` (en el repositorio del modelo)
- Resultados de validación NF4 y GGUF: `quantized-runtime-validation.json` (en el repositorio del modelo)
- Configuración del perfil: `config.json` (en el repositorio del modelo)
- Contacto: simon@latentport.com

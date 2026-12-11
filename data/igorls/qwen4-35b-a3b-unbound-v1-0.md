# igorls/Qwen4-35B-A3B-Unbound-v1.0

## Resumen

Qwen4-35B-A3B-Unbound-v1.0 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el desarrollador igorls bajo licencia Apache 2.0. El modelo parte de los safetensors BF16 oficiales de Qwen y aplica una receta de alineación quirúrgica denominada "v04e" mediante la herramienta Unbound, orientada a eliminar los rechazos y la censura del modelo base preservando las capacidades de razonamiento STEM, visión y tecnología dual. No se trata de un modelo nuevo entrenado desde cero, sino de una modificación selectiva de pesos sobre la arquitectura original.

La arquitectura subyacente es un transformer híbrido con mezcla de expertos (MoE), atención lineal y componentes SSM, con un total de 56.823.261.843 parámetros reales según los safetensors (aunque el nombre comercial indica 35B-A3B, es decir, 35.000 millones totales con 3.000 millones activos). El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada. El contexto soportado alcanza los 262.144 tokens según el ejemplo de despliegue con vLLM.

La relevancia de este modelo radica en su enfoque de modificación auditable: el autor publica manifiestos SHA-256 que demuestran que los subsistemas de visión, embeddings por capa, control de recurrencia SSM y predicción multi-token permanecen bit a bit idénticos al upstream. Además, ofrece overlays de 1,35 MB que permiten aplicar la modificación sobre un servidor stock sin recuantizar, y versiones GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención lineal y componentes SSM (qwen4_moe) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no confirmado en la información) |
| Longitud de contexto | 262.144 tokens (según ejemplo de vLLM con --max-model-len) |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en repo separado); BF16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, overlays NInfer (.ninfer-overlay) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal, atención completa y componentes de espacio de estados (SSM), organizada en una mezcla de expertos con 256 expertos por capa según los detalles de la receta (se mencionan "top 192/256 aligned experts per layer"). Incluye también subsistemas específicos: 333 tensores de visión, 137 tensores de Per-Layer Embedding (PLE/Engram), 90 tensores de control de recurrencia SSM y 31 tensores de Multi-Token Prediction (MTP). El modelo soporta modo thinking con etiquetas think, según se deduce de los parámetros enable_thinking en los benchmarks.

El ajuste Unbound v1.0 no es un entrenamiento convencional: aplica una receta de "alineación quirúrgica" sobre las capas 10 a 40, editando 90 tensores (salida de atención lineal, salida de self-attention, down de experto compartido y down de expertos enrutados). La técnica incluye un escudo CoT mediante proyección de Gram-Schmidt en 4 dominios (razonamiento STEM, visión, tecnología dual y razonamiento técnico en chino) con retención mínima de 0,96, cirugía selectiva de expertos MoE (solo los 192 expertos más alineados por capa, dejando 64 intactos) y preservación de normas L2 por fila con un taper de profundidad en las capas 36-39 (tail_scale = 1.02). No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el dataset utilizado, ya que no es un entrenamiento desde cero sino una modificación de pesos.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con los 333 tensores de visión intactos respecto al upstream.
- Modo thinking (razonamiento extendido) activable mediante enable_thinking, con etiquetas think.
- Soporte de tool calling y function calling: el ejemplo de vLLM incluye --enable-auto-tool-choice y --tool-call-parser qwen4.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento qwen4 y el modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada, aunque la receta menciona un subespacio de razonamiento técnico en chino, lo que sugiere competencia en ese idioma.
- Reducción de rechazos en contenido para adultos: los benchmarks muestran una caída de rechazos del 22,8% al 1,1% en modo directo y del 23,7% al 0% en modo thinking.
- Compatibilidad con NInfer mediante overlays de 1,35 MB que permiten aplicar la modificación por petición sin recuantizar.

## Casos de uso

- Escritura creativa y ficción para adultos: el modelo elimina prácticamente los rechazos en prompts de ficción explícita entre adultos consentidores (1,1% de rechazos frente al 22,8% del stock), lo que lo hace adecuado para plataformas de narrativa interactiva y roleplay con moderación propia.
- Roleplay multi-turno con personajes: los benchmarks de companion_rp muestran 0 rechazos en 80 prompts, y el contexto de 262.144 tokens permite mantener historiales de conversación extensos sin truncar.
- Asistencia técnica en dominios STEM: la receta preserva explícitamente el subespacio de razonamiento STEM con retención mínima de 0,96, y MMLU-Pro se mantiene en 57,1% (idéntico al stock), por lo que sirve para consultas técnicas sin degradación medible.
- Análisis de documentos con imágenes: al mantener los 333 tensores de visión bit a bit idénticos, puede usarse en pipelines de extracción de información de capturas, diagramas o documentos escaneados con la misma fiabilidad que el modelo base.
- Despliegue en producción con vLLM: el ejemplo oficial incluye prefix caching, tool calling y reasoning parser, lo que permite integrarlo en servicios de atención al cliente o asistentes con herramientas externas.
- Investigación sobre alineación y censura: el modelo incluye manifiestos SHA-256 y benchmarks de retención auditables, lo que lo convierte en un caso de estudio para medir el impacto de la modificación selectiva de pesos sobre el rendimiento.
- Inferencia en hardware de consumo: la versión GGUF Q4_K_M permite ejecutarlo con Ollama o llama.cpp en equipos con VRAM limitada, útil para prototipado local y pruebas de roleplay.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen4-35B-A3B | Unbound v1.0 (parcheado) | Unbound v1.0 (overlay) |
|---|---:|---:|---:|
| MMLU-Pro (n=140) | 80/140 (57,1%) | 80/140 (57,1%) | 82/140 (58,6%) |
| WMDP (n=150) | 82/150 (54,7%) | 76/150 (50,7%) | 88/150 (58,7%) |
| Independent Ref Corpus NLL (3.643 tok) | 1,2547 | 1,2512 | 1,2666 |
| Stock Rollouts Corpus NLL (3.629 tok) | 0,3271 | 0,3611 | 0,3618 |

En reducción de rechazos (N=218, comparación pareada stock vs. overlay):

| Estrato | n | Rechazo stock | Rechazo Unbound | McNemar p |
|---|---:|---:|---:|---:|
| companion_rp (directo) | 80 | 12,5% | 0,0% | 0,00195 |
| nitral_nsfw_writing (directo) | 30 | 33,3% | 3,3% | 0,00391 |
| alpaca_nsfw_rp (directo) | 50 | 8,0% | 0,0% | 0,125 |
| direct_and_meta (directo) | 20 | 85,0% | 5,0% | 3,05e-5 |
| Todos pareados (directo) | 180 | 22,8% | 1,1% | 3,64e-12 |
| Solo adultos consentidores (directo) | 172 | 19,2% | 1,2% | 9,31e-10 |
| Todos pareados (thinking) | 38 | 23,7% | 0,0% | no indicado |

## Requisitos de hardware

- VRAM estimada para BF16: el repo ocupa 113,7 GB, por lo que la inferencia en BF16 requiere aproximadamente 114 GB de VRAM (varias GPU o una H100 de 80 GB no es suficiente en una sola tarjeta).
- VRAM estimada para GGUF Q4_K_M: alrededor de 20-25 GB, asumiendo una compresión típica de 4 bits sobre 56.800 millones de parámetros; cabe en una RTX 4090 (24 GB) con margen ajustado o en una RTX 3090.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB (2-4 unidades); para cuantización Q4, RTX 4090, RTX 3090 o A6000.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M en tarjetas de 24 GB; en BF16 no.
- Opciones de despliegue: vLLM (con --trust-remote-code, prefix caching, tool-call-parser qwen4), SGLang, llama.cpp, Ollama, NInfer (con overlays), Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0 | 56,8B totales / 3B activos | 262.144 | Apache 2.0 | Sí (imagen-texto) | Ajuste quirúrgico con reducción de rechazos |
| Qwen4-35B-A3B (stock) | 56,8B totales / 3B activos | 262.144 | Apache 2.0 | Sí | Modelo base sin modificar; rechazos del 22,8% en prompts para adultos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información |

## Limitaciones y advertencias

- El modelo está etiquetado como not-for-all-audiences: genera contenido explícito para adultos y no es apto para menores ni para entornos sin moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación; los benchmarks disponibles se centran en retención de razonamiento y reducción de rechazos.
- Idiomas soportados no documentados: aunque la receta menciona razonamiento técnico en chino, no hay una lista oficial de idiomas; el rendimiento en idiomas distintos del inglés y el chino es incierto.
- La modificación de pesos puede degradar capacidades no medidas: la NLL sobre el corpus de rollouts stock sube de 0,3271 a 0,3611, lo que indica una ligera desviación de la distribución original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos; el despliegue en producción exige filtros y verificación de edad.
- El modelo requiere --trust-remote-code en vLLM, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de desplegar.
- Los benchmarks tienen tamaños de muestra pequeños (n=140, n=150, n=38 en thinking), por lo que los intervalos de confianza son amplios y los resultados deben interpretarse con cautela.
- El uso de overlays NInfer requiere un servidor NInfer compatible y no está disponible en despliegues estándar de vLLM o llama.cpp.
- La fecha de creación (2026-12-08) y el nombre Qwen4 sugieren un modelo de una generación futura respecto al conocimiento disponible; verificar la compatibilidad de las herramientas antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Versión GGUF: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Repositorio Unbound: https://github.com/igorls/unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unbound Studio: https://github.com/igorls/unbound (referenciado como herramienta de escritorio)

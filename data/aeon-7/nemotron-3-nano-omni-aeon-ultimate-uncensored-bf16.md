# AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16

## Resumen

Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16 es un ajuste fino del modelo multimodal de NVIDIA `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, publicado por el usuario AEON-7. Se trata de una variante "abliterated" (eliminación del subespacio de rechazo en el residual stream) que conserva intactas las capacidades de visión y audio del modelo base, y que según el autor reduce la tasa de rechazos a aproximadamente 0 % con modo de razonamiento activado y ~3 % desactivado.

El modelo base emplea una arquitectura híbrida NemotronH que combina capas Mamba2, atención y un MoE de 128 expertos, con una torre de visión C-RADIOv2-H y un codificador de audio Parakeet. El checkpoint ocupa 66,1 GB en BF16 y declara 33.015.632.214 parámetros totales en los metadatos del Hub, aunque el nombre del modelo base indica 30B-A3B (30 mil millones totales, 3 mil millones activos). La licencia es la NVIDIA Open Model Agreement, con restricciones específicas para uso comercial.

La relevancia de esta ficha radica en que se trata de un artefacto de investigación en fase alfa: el propio autor advierte de regresiones en razonamiento multiturno y de posibles bucles de pensamiento, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida (Mamba2 + atención + MoE de 128 expertos) con torre de visión C-RADIOv2-H y codificador de audio Parakeet |
| Parametros totales | 33.015.632.214 (metadatos del Hub); el nombre del base indica 30B-A3B |
| Parametros activos | ~3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | BF16 publicado; existe una variante complementaria NVFP4 del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Open Model Agreement |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es un NemotronH híbrido: mezcla capas Mamba2 (modelo de espacio de estados), capas de atención clásica y bloques MoE con 128 expertos. A esto se le añaden dos torres multimodales: una torre de visión C-RADIOv2-H y un codificador de audio Parakeet, lo que convierte al modelo en un sistema "any-to-any" capaz de procesar texto, imagen y audio.

El ajuste de AEON-7 no reentrena el modelo, sino que aplica una ortogonalización de un subespacio de rechazo de 12 dimensiones sobre 5 capas (17, 24, 31, 38 y 45), 3 posiciones de token y 2 modos de pensamiento. Según la model card, la señal de rechazo más fuerte se localiza en la capa 24, posición −4 del prompt (separación ≈ 4,94), y no en la posición canónica −1 usada por herramientas estándar de abliteración. Los 1.106 tensores de visión, audio, conectores y proyecciones se mantienen byte a byte idénticos al checkpoint base. No se documenta el proceso de entrenamiento original del modelo de NVIDIA (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto, razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Generación y depuración de código.
- Aritmética multi-paso, traducción, analogías, recuperación factual y escritura creativa (según el autor, con comportamiento equivalente al base en pruebas puntuales).
- Comprensión de imagen mediante la torre de visión C-RADIOv2-H.
- Comprensión de audio mediante el codificador Parakeet.
- Soporte de tool calling y function calling.
- Uso agéntico y razonamiento multi-paso.
- Compatibilidad con API OpenAI (etiquetas "openai-api", "openai-compatible").
- Capacidades de servido con vLLM, chunked prefill y prefix caching.
- Reducción del rechazo en prompts dañinos (≈0 % con modo de razonamiento activo, ~3 % desactivado, según el autor).

## Casos de uso

- Evaluación de seguridad de modelos: este checkpoint permite estudiar cómo se comporta un modelo multimodal sin capa de rechazo, útil para investigación en alineación y red-teaming controlado.
- Análisis de documentos con imagen y audio: al conservar las torres de visión y audio intactas, puede extraer información de capturas, escaneos o grabaciones en pipelines de análisis documental.
- Asistencia de código en entornos de investigación: el soporte de tool calling y modo de razonamiento permite integrarlo en flujos de depuración y generación de parches, siempre con revisión humana.
- Pruebas comparativas de abliteración: sirve como referencia para medir el impacto de la ortogonalización del subespacio de rechazo frente al modelo base de NVIDIA.
- Prototipado de agentes multimodales en DGX Spark: el autor publica una imagen de contenedor vLLM específica para sm_121a, lo que facilita desplegar el modelo en hardware Grace-Blackwell.
- Investigación en mecánica interna: los hallazgos sobre la dirección de rechazo en la capa 24 y la posición −4 son un caso de estudio reproducible para interpretabilidad.
- Generación de contenido sin filtros en entornos cerrados: en escenarios de escritura creativa o simulación donde se requiera ausencia de rechazos, aunque con las advertencias de calidad descritas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas del autor sobre tasa de rechazo (~0 % / ~3 % en una muestra de 100 prompts dañinos) y ausencia de deltas de capacidad detectados en pruebas puntuales, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 66,1 GB en disco, por lo que la inferencia en BF16 requiere del orden de 66-70 GB de VRAM (pesos más caché KV y activaciones).
- GPU recomendadas: NVIDIA H100 (80 GB), A100 80 GB, o configuraciones Grace-Blackwell como DGX Spark (sm_121a) para las que el autor publica imagen vLLM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; sería necesario cuantizar (por ejemplo, a 4 bits) para acercarse a ese rango, con la pérdida de calidad asociada.
- Opciones de despliegue: vLLM (imagen `ghcr.io/aeon-7/vllm-nemotron-omni-aeon-ultimate:v1`), transformers con `trust_remote_code`, y API compatible con OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16 | ~33B totales / ~3B activos | no disponible | NVIDIA Open Model Agreement | Variante abliterated en fase alfa, multimodal (visión + audio) |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 30B-A3B | no disponible | NVIDIA Open Model Agreement | Modelo base sin abliterar, referencia de calidad |
| AEON-7/...-NVFP4 (variante del mismo autor) | ~33B / ~3B | no disponible | NVIDIA Open Model Agreement | Cuantización NVFP4, ~3× compresión, artefactos adicionales según el autor |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría (multimodal any-to-any de ~30B con MoE).

## Limitaciones y advertencias

- Fase alfa experimental: el propio autor la califica como "research-grade artifact, not production-ready".
- Bucles de razonamiento: ~10 de cada 100 prompts en el banco interno produjeron repeticiones dentro del bloque de pensamiento que no se cierran, generando respuestas vacías o repetitivas.
- Degradación en conversación multiturno: las pruebas de un solo turno pasan, pero el chat sostenido muestra fallos no detectados por los bancos automáticos.
- Artefactos amplificados por cuantización: la variante NVFP4 añade ruido FP4 que agrava los problemas anteriores; el autor recomienda usar primero la variante BF16.
- Sesgos y alucinaciones: al eliminar el subespacio de rechazo, el modelo puede generar contenido dañino o inexacto sin señal de advertencia; no se han publicado evaluaciones de sesgo del modelo base en la información disponible.
- Idioma: solo inglés declarado; el rendimiento multilingüe no está documentado.
- Licencia: NVIDIA Open Model Agreement, con términos específicos para uso comercial que deben revisarse antes de desplegar.
- Contexto: aunque la etiqueta indica "long-context", no se publica la longitud exacta de ventana en la información disponible.
- Multimodalidad: las torres de visión y audio son idénticas al base, por lo que sus limitaciones heredadas no se han reevaluado en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Repositorio GitHub del autor: https://github.com/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored
- Guía de despliegue en DGX Spark: https://github.com/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored/blob/main/docs/dgx-spark-setup.md
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
- Discusiones del modelo: https://huggingface.co/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16/discussions

# biscet/Qwen4-35B-A3B-Q4-VOLTA

## Resumen

Qwen4-35B-A3B-Q4-VOLTA es una cuantización GGUF en formato Q4_K_M publicada por el usuario biscet, obtenida mediante la fusión (merge) de tres checkpoints: Swift-Qwen4-35B-A3B-GGUF, la LoRA LangLeak-fix de Baguvics y la LoRA Russian-Fix de 0xHgageface. El modelo subyacente es Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, del que no se dispone de model card oficial en la información proporcionada.

El objetivo declarado de esta variante es reducir los cambios no intencionados entre inglés y ruso durante la generación, preservando la calidad del inglés y del código. Por ejemplo, al explicar en ruso un traceback de Python en inglés, el modelo debe mantener la explicación en ruso y conservar los mensajes de error e identificadores originales. Es relevante para despliegues bilingües en entornos con recursos limitados, ya que el formato GGUF permite ejecutar el modelo con llama.cpp y runtimes derivados como ThunderLLM.

El repositorio ocupa 37,8 GB, tiene 768 descargas y 0 likes, y se distribuye bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, aunque la model card no detalla capacidades de visión más allá de esa etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun los tags qwen4-moe y moe |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | 3B (segun la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en shards (repo de 37,8 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo una fracción de los parámetros se activa por token. Los tags del repositorio incluyen `mtp` (multi-token prediction) y `reasoning`, lo que sugiere soporte de predicción multi-token y modo de razonamiento, aunque la model card no aporta detalles técnicos sobre estos mecanismos ni sobre la longitud de contexto.

Q4-VOLTA no es un entrenamiento desde cero, sino una fusión de pesos: parte de Swift-Qwen4-35B-A3B-GGUF y le aplica dos LoRA ya integradas en el merge, LangLeak v1 (corrección de mezcla de idiomas) y Russian Fix (mejora del ruso). La model card advierte explícitamente de que ambas LoRA ya están fusionadas: volver a cargarlas aplicaría sus cambios dos veces. La cuantización Q4_K_M se generó con imatrix, según los tags del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y ruso, con control explícito de la mezcla de idiomas (objetivo principal de esta variante).
- Razonamiento, según el tag `reasoning`; la model card no detalla si existe un modo de pensamiento con etiquetas think separadas.
- Generación y explicación de código, con pruebas específicas en Python (14/14 en ruso y 19/20 en inglés según la tabla de la model card).
- Preservación de mensajes de error e identificadores en inglés dentro de explicaciones en ruso.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`, sin detalles adicionales en la model card.
- Predicción multi-token (`mtp`) según los tags, sin documentación técnica disponible.
- Compatibilidad con llama.cpp y con el runtime ThunderLLM v2.1.0 del mismo autor.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente bilingüe ruso-inglés: el modelo mantiene la conversación en el idioma del usuario sin derivar a otro idioma, gracias a la corrección de mezcla de idiomas verificada (0/18 casos de mezcla en ruso y 0/18 de cirílico en inglés en las pruebas del autor).
- Explicación de errores de software en ruso: al analizar tracebacks de Python en inglés, el modelo explica en ruso y conserva los mensajes de error originales, un escenario que la model card cita como objetivo de diseño.
- Asistente de programación en entornos con GPU de gama alta antigua: con 233,64 tokens/s medidos en una V100 de 32 GiB usando ThunderLLM v2.1.0, es adecuado para autocompletado y revisión de código interactiva en infraestructura existente.
- Documentación técnica bilingüe: generación de guías y notas en ruso a partir de fuentes en inglés, manteniendo identificadores y fragmentos de código sin traducir.
- Despliegue local con llama.cpp: el formato GGUF Q4_K_M permite ejecutar el modelo en estaciones de trabajo sin depender de servicios en la nube, útil para equipos con requisitos de privacidad.
- Evaluación de calidad de cuantizaciones: el repositorio incluye benchmarks comparativos (Q4-VOLTA frente a Swift Q4_K_M y Swift con dos LoRA) que sirven como referencia para medir el impacto de la fusión de LoRA sobre la cuantización.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text sugiere aplicaciones de descripción o pregunta-respuesta sobre imágenes, aunque no hay documentación que confirme el alcance real de esta capacidad.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial de pruebas propias del autor (no benchmarks estándar como MMLU o HumanEval). Los datos disponibles:

| Modelo | RU · mezcla (↓) | EN · cirílico (↓) | RU código | EN código | Hechos | Copia |
|---|---|---|---|---|---|---|
| Q4-VOLTA | 0/18 | 0/18 | 14/14 | 19/20 | 20/20 | 8/8 |
| Swift + 2 LoRA | 0/18 | 0/18 | 14/14 | 18/20 | 20/20 | 8/8 |
| Swift Q4_K_M | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento de inferencia medido por el autor en una V100 de 32 GiB con ThunderLLM v2.1.0: 233,64 tokens/s con guía en ruso y 227,66 tokens/s con la plantilla original de Swift. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 37,8 GB en Q4_K_M, por lo que la inferencia completa requiere aproximadamente 38-40 GB de VRAM o memoria unificada; con offloading parcial a RAM puede ejecutarse en GPUs con menos memoria a costa de latencia.
- GPU recomendadas: V100 de 32 GiB (medida por el autor, presumiblemente con offloading parcial), A100 40/80 GB, H100, RTX A6000 de 48 GB.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en tarjetas de 16 GB; sería necesario offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y ThunderLLM v2.1.0, runtime del mismo autor con optimizaciones específicas para este modelo. No hay información sobre soporte en vLLM, Ollama o TGI.
- Latencia y throughput: 233,64 tokens/s en V100 de 32 GiB con ThunderLLM v2.1.0 y guía en ruso; 227,66 tokens/s con la plantilla original de Swift.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q4-VOLTA (este) | 35B MoE, 3B activos | no disponible | 0/18 mezcla RU, 19/20 código EN (pruebas del autor) | Apache 2.0 | GGUF en Hugging Face |
| Swift-Qwen4-35B-A3B-GGUF | 35B MoE, 3B activos | no disponible | 0/18 mezcla RU, 18/20 código EN (pruebas del autor) | no disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (base oficial) | 35B MoE, 3B activos | no disponible | no disponible | Apache 2.0 (segun license_link) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye modelos de otras familias con los que contrastar.

## Limitaciones y advertencias

- Cobertura lingüística limitada a inglés y ruso; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Las pruebas de calidad son propias del autor, con conjuntos pequeños (18, 20 y 8 casos) y sin benchmarks estándar publicados; no son comparables con evaluaciones académicas.
- Riesgo de alucinación no evaluado en la información disponible.
- Las LoRA LangLeak v1 y Russian Fix ya están fusionadas: cargarlas de nuevo duplica sus efectos y puede degradar el modelo.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; no hay datos sobre el impacto en tareas de razonamiento complejo.
- El modelo requiere aproximadamente 38 GB de almacenamiento y VRAM; no es viable en GPUs de consumo sin offloading.
- El pipeline declarado es image-text-to-text, pero no hay documentación sobre la calidad o el alcance de las capacidades de visión.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4 en el enlace proporcionado.
- La model card está parcialmente truncada en la información disponible; faltan secciones de descarga, inicio rápido y detalles de uso.

## Enlaces

- Hugging Face: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- ThunderLLM v2.1.0: https://github.com/biscet/ThunderLLM/releases/tag/v2.1.0
- Perfil del autor: https://huggingface.co/biscet
- SOURCES.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/SOURCES.md
- USAGE.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/USAGE.md
- LICENSE: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA/blob/main/LICENSE
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA LangLeak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA

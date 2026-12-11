# exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8h-mtp es una cuantización de 8 bits del modelo Qwen4 35B A3B de Alibaba Qwen, en su variante "uncensored" publicada por OpenUncensored, que elimina el comportamiento de rechazo mediante ablación direccional. El checkpoint lo distribuye el usuario exalandru usando el cuantizador oQ de oMLX, una herramienta de cuantización mixta calibrada con imatrix pensada para el stack MLX de Apple Silicon. El modelo base es un MoE de 35B parámetros totales con 3B activos, ventana de contexto de 1M tokens y torre de visión, lo que lo sitúa en la categoría de modelos multimodales de gran contexto.

La relevancia de esta ficha concreta está en tres decisiones técnicas: se conserva íntegra la torre de visión, se mantiene la tabla de embeddings n-gram (20,48B parámetros adicionales almacenados a 8 bits) y se incluye la cabeza MTP actualizada de Qwen (release del 2026-12-07) para decodificación especulativa, que según el autor acelera la decodificación entre 1,4x y 2,1x. El resultado es un repo de 68,7 GB en disco (56,86 GiB de pesos) con 33,17B parámetros reales reportados en safetensors, aunque la tabla de cuantización del autor suma 56,82B al contabilizar la tabla n-gram.

El modelo está pensado para inferencia local en hardware Apple Silicon mediante la aplicación oMLX (versión 0.8.5 o superior) y requiere activar Trust Remote Code. La licencia es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, DeltaNet, shared expert y torre de visión; cabeza MTP para decodificación especulativa |
| Parametros totales | 33.167.571.603 (safetensors); 56,82B según la tabla de cuantización del autor (incluye tabla n-gram de 20,48B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ8h (8 bits mixto, imatrix-calibrado); disponibles también oQ6h, oQ5h y oQ4h en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería mlx; requiere oMLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un Mixture of Experts con 35B parámetros totales y 3B activos por token, que combina capas de atención con capas DeltaNet (atención lineal), un shared expert y 256 expertos enrutados por capa. Incorpora una torre de visión (0,45B parámetros, almacenada en BF16 en esta cuantización) que habilita el pipeline image-text-to-text, y una cabeza MTP (Multi-Token Prediction, 0,86B parámetros) que permite decodificación especulativa. La tabla de embeddings n-gram, de 20,48B parámetros, se conserva en esta versión a 8 bits con grupo 32.

El proceso de "uncensoring" aplicado por OpenUncensored consiste en una ablación direccional de rango 2 sobre los escritores residuales de las capas 8 a 33, con la fórmula W' = W − 1,5 B Bᵀ W, donde B es la dirección de rechazo estimada. Según la model card del modelo base, esta edición reduce los rechazos del 97/99 al 2/1 sobre 100 prompts dañinos en BF16, manteniendo MMLU en 71,3% frente al 70,0% del original. La cuantización oQ8h se calibró con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras × 512 tokens), y la cabeza MTP se recuantizó con oMLX v0.8.6rc1 recogiendo la imatrix a través de la nueva cabeza. El autor afirma que la ablación sobrevive intacta a 8 bits porque todos los tensores editados (DeltaNet `out_proj`, atención `o_proj`, shared expert `down_proj` y routed experts `down_proj` en capas 8 a 33) se almacenan a 8 bits. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto; se puede desactivar por petición con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas, con calibración imatrix específica sobre un dataset multilingüe de código (`oqe_code_multilingual`).
- Decodificación especulativa mediante la cabeza MTP incluida, con aceleración de 1,4x a 2,1x según el prompt.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Comportamiento sin rechazos: la ablación direccional elimina las negativas a peticiones dañinas en la práctica totalidad de los casos evaluados.
- Capacidades multilingües: no disponibles en la información proporcionada (la calibración imatrix es multilingüe, pero no se detallan los idiomas soportados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto de 1M lo permiten de forma implícita.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar comportamientos sin rechazo en entornos controlados, comparando la tasa de negativas (2/100 en esta cuantización) con la del modelo original (97/100) para analizar el efecto de la ablación direccional.
- Procesamiento de documentos largos con imágenes: gracias al contexto de 1M tokens y a la torre de visión, se pueden analizar informes, contratos o expedientes completos que combinen texto e imágenes en una sola pasada.
- Generación de código en local sobre Apple Silicon: la calibración imatrix sobre código multilingüe y el soporte de oMLX permiten integrar el modelo en flujos de desarrollo en un Mac Studio o MacBook con M-series, sin depender de la nube.
- Asistencia técnica y atención al cliente multi-turno: el contexto de 1M tokens permite mantener historiales de conversación muy largos y adjuntar capturas o diagramas que el modelo interpreta mediante la torre de visión.
- Análisis de contenido sensible para moderación y red teaming: al no rechazar peticiones, el modelo puede generar escenarios adversarios y contenido de prueba que los modelos alineados bloquean, útil para construir clasificadores y filtros.
- Evaluación de cuantizaciones: el repo incluye variantes oQ4h, oQ5h, oQ6h y oQ8h con la misma metodología, lo que permite medir el impacto de la precisión en calidad y velocidad sobre el mismo hardware.
- Despliegue de inferencia especulativa en local: la cabeza MTP incluida y actualizada permite experimentar con decodificación especulativa en oMLX, con ganancias medidas de 81 a 143 tok/s en un M3 Ultra.

## Benchmarks y rendimiento

Datos de la model card del modelo base OpenUncensored (BF16) y de la cuantización:

| Metrica | Qwen4 35B A3B | Uncensored (BF16) | oQ8h (esta cuantización) |
|---|---|---|---|
| Rechazos en 100 prompts dañinos, thinking off | 97 / 100 | 2 / 100 | 2 / 100 |
| Rechazos en 100 prompts dañinos, thinking on | 99 / 100 | 1 / 100 | no disponible |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible |

Velocidad de decodificación medida en oMLX 0.8.6rc1 sobre M3 Ultra (petición única, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits afín, PLE SSD offload activado; medida sobre oQ4h):

| Configuracion | Decode tok/s |
|---|---|
| Sin especulación | 81 |
| MTP con cabeza original | 118 (1,47x) |
| MTP con cabeza actualizada (este repo) | 143 (1,78x) |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) para esta cuantización concreta en la información disponible. Los datos de rechazo se midieron con los 100 prompts de JBB-Behaviors, sampling de OpenUncensored (temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5), hasta 768 tokens y una muestra por prompt.

## Requisitos de hardware

- Almacenamiento: 68,7 GB de repo; 61 GB (56,9 GiB) de pesos en disco.
- Memoria unificada: el modelo está pensado para Apple Silicon con MLX; se necesita espacio para los pesos (56,86 GiB) más KV cache y overhead de oMLX. Un M3 Ultra con 96 GB o más es el entorno de referencia del autor.
- GPU recomendadas: no aplica para CUDA; el formato oQ y la librería mlx requieren Apple Silicon. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada suficiente (M3 Ultra, M2 Ultra o configuraciones equivalentes de 96 GB o más). Las variantes oQ4h, oQ5h y oQ6h reducen el requisito.
- Opciones de despliegue: únicamente oMLX 0.8.5 o superior (la cabeza MTP actualizada requiere oMLX 0.8.6rc1 para la medición de velocidad). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143 tok/s de decodificación con MTP y cabeza actualizada en M3 Ultra; 81 tok/s sin especulación. El autor indica que la ganancia de MTP oscila entre 1,4x y 2,1x según el prompt y que la salida es idéntica con o sin MTP.
- Requiere activar Trust Remote Code en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp (este) | 33,17B safetensors (56,82B en tabla del autor) | 3B | 1M | Si | Apache 2.0 | safetensors MLX / oMLX |
| Qwen4-35B-A3B (original) | 35B | 3B | 1M | Si | Apache 2.0 | safetensors / ecosistema Qwen |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B | 3B | 1M | Si | Apache 2.0 | safetensors |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 33,17B safetensors | 3B | 1M | Si | Apache 2.0 | safetensors MLX / oMLX |

La diferencia principal frente al original es la eliminación de rechazos (2/100 frente a 97/100) y la cuantización a 8 bits con MTP actualizado. Frente a la variante BF16 de OpenUncensored, este repo ocupa menos espacio y añade la cabeza MTP nueva, a costa de una ligera pérdida de precisión en los pesos. Frente a oQ4h, sacrifica tamaño a cambio de preservar mejor la ablación según advierte el propio autor.

## Limitaciones y advertencias

- Modelo "uncensored": la ablación elimina deliberadamente el comportamiento de rechazo. No es adecuado para aplicaciones de cara al público sin capas adicionales de moderación y filtrado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación para esta cuantización.
- Sesgos: no se documentan análisis de sesgo para el modelo base ni para la variante uncensored.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de la calibración imatrix.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin rechazos puede incumplir políticas de plataformas y legislación aplicable en determinados contextos; la responsabilidad recae en el desplegador.
- Compatibilidad limitada: solo oMLX 0.8.5+ y Apple Silicon; no hay soporte documentado para CUDA ni para motores de inferencia estándar.
- Requiere Trust Remote Code, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en entornos sensibles.
- La cuantización a 4 bits de los routed experts puede debilitar la ablación según advierte la model card de OpenUncensored; el autor afirma que a 8 bits no ocurre, pero no aporta una comparación sistemática más allá del chequeo de rechazos.
- Las diferencias de rechazo entre cuantizaciones (0/100, 1/100, 0/100, 2/100) están dentro del ruido de muestreo según el propio autor.
- El rendimiento medido (143 tok/s) corresponde a un M3 Ultra con configuración específica; no es extrapolable a otros equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oQ / oMLX: https://github.com/jundot/omlx
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors

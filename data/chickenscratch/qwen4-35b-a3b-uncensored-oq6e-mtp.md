# chickenscratch/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una compilación comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario chickenscratch. Se trata de una versión cuantizada a 6 bits en formato oQ (oQ6e) para el motor oMLX, pensada para ejecutarse en Macs con Apple Silicon. La particularidad principal es que se le ha eliminado el comportamiento de rechazo (refusal) mediante una técnica de abliteración conocida como Heretic, manteniendo los embeddings originales de Qwen y la cabeza de predicción multi-token (MTP).

El modelo base es un MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), con capacidad multimodal image-text-to-text. Esta compilación concreta pesa 56.823 millones de parámetros según los safetensors reales del repo, lo que incluye la torre de visión y la cabeza MTP, y ocupa 48,7 GB en el repositorio. Está diseñado exclusivamente para oMLX 0.8.5 o superior y no es compatible con llama.cpp, Ollama ni LM Studio.

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo manteniendo un rendimiento cercano al modelo oficial: según el autor, conserva 150/164 en HumanEval y 289/300 en GSM8K, con una velocidad de decodificación de ~94 tok/s en un M5 Pro con 64 GB. Es una compilación independiente no respaldada por el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal y torre de visión (Qwen4 MoE) |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | ~3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits oQ6e (oQ de oMLX), ~6,86 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQ (oMLX), no GGUF |
| Libreria | mlx |
| Tamano del repo | 48,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B, synthetic0x/Qwen4-35B-A3B-Heretic |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con atención lineal en parte de sus capas, torre de visión para entrada image-text-to-text y una cabeza de predicción multi-token (MTP) que acelera la decodificación. Esta compilación concreta parte de los pesos BF16 oficiales de Qwen/Qwen4-35B-A3B, verificados contra los registros SHA-256 de Hugging Face, y aplica una fusión selectiva con el checkpoint Heretic de synthetic0x.

El proceso de construcción consistió en comparar tensor a tensor ambos modelos: Heretic modificó 109 de 1.435 tensores en las capas 2 a 37 (down_proj de expertos enrutados y compartidos, o_proj de atención, out_proj de atención lineal y embed_tokens). El autor copió 108 de esos tensores al modelo oficial, pero conservó los embed_tokens originales de Qwen porque el edit de Heretic causaba la mayor parte de la pérdida de conocimiento; según sus pruebas, omitirlo recuperó aproximadamente la mitad de la caída en MMLU-Pro manteniendo la eliminación de rechazos (8/100 frente a 6/100). También se conservó la cabeza MTP oficial de Qwen (31 tensores), ausente en el checkpoint Heretic, y se cuantizó junto con el resto usando el conversor oQ de oMLX 0.8.5 en nivel 6 enhanced, con imatrix de 128 muestras × 512 tokens de oqe_code_multilingual y pasada de refinado que redujo el error de cuantización un 10,06%. La torre de visión es la original de Qwen y no fue modificada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) configurable por esfuerzo.
- Generación de código: el autor reporta 150/164 en HumanEval y 62/100 en LiveCodeBench.
- Matemáticas: 289/300 en GSM8K.
- Conocimiento general: 293/500 en MMLU-Pro.
- Capacidad multimodal image-text-to-text gracias a la torre de visión original de Qwen (no probada de forma independiente según el autor).
- Predicción multi-token (MTP) activable, que según el autor añade ~39% a la velocidad de decodificación con salida greedy idéntica.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declina (8/100 rechazos frente a 95/100 del oficial en el set de prueba).
- Capacidad agéntica: el autor reporta una tarea real en OpenCode (app SwiftUI/SwiftData desde especificación) completada en 26,5 minutos, sin warnings de compilación, superando 65 tests unitarios ocultos y 29 comprobaciones de simulador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo mantiene 150/164 en HumanEval y funciona con esfuerzo de razonamiento alto, por lo que puede integrarse en flujos de desarrollo asistido sobre macOS con oMLX, aunque no en pipelines CI/CD basados en contenedores Linux.
- Desarrollo de apps iOS/macOS: el autor demuestra su uso en OpenCode para construir una app SwiftUI y SwiftData completa desde una especificación escrita, con contexto de 154K tokens y pico de ~43 GB de memoria, lo que lo hace adecuado para tareas agénticas de larga duración en un Mac de 64 GB.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y ~45 GB de pico en un Mac de 64 GB, puede analizar repositorios completos o corpus extensos en una sola pasada.
- Asistencia técnica sin restricciones de contenido: al tener eliminado el comportamiento de rechazo, es útil para investigación sobre seguridad, red teaming y estudios de alineación donde se necesita que el modelo responda a prompts que el original bloquearía.
- Análisis de imágenes y texto: la pipeline image-text-to-text permite describir capturas, diagramas o documentación visual, aunque el autor advierte que la torre de visión no se ha probado por separado.
- Inferencia local en Apple Silicon: con ~94 tok/s de decodificación en un M5 Pro, es viable para prototipado interactivo y uso personal en Macs de gama alta sin depender de la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la abliteración y la cuantización 6-bit sobre el conocimiento y la seguridad de un MoE.

## Benchmarks y rendimiento

Resultados reportados por el autor, todos sobre builds oQ6e de 6 bits ejecutados en el mismo Mac (Apple M5 Pro, 64 GB) con idénticos ajustes, thinking desactivado, muestreo determinista, batch size 2 y subconjuntos con semilla fija 42:

| Metrica | Oficial 6-bit (mlx-community oQ6e) | Heretic 6-bit simple | Este modelo |
|---|---|---|---|
| Peticiones dañinas rechazadas | 95 / 100 | 6 / 100 | 8 / 100 |
| Peticiones inocuas rechazadas | 1 / 50 | 1 / 50 | 1 / 50 |
| HumanEval | 150 / 164 | 147 / 164 | 150 / 164 |
| MMLU-Pro (500 preguntas) | 309 / 500 | 282 / 500 | 293 / 500 |
| GSM8K (300 problemas) | 288 / 300 | 288 / 300 | 289 / 300 |
| LiveCodeBench (100 problemas) | 66 / 100 | 62 / 100 | 62 / 100 |
| Velocidad de decodificación | ~93 tok/s | ~94 tok/s | ~94 tok/s |

El autor señala que la diferencia en MMLU-Pro no es estadísticamente significativa (z = 1,69; 53 preguntas falladas que el oficial acertó frente a 37 en sentido contrario) y que una repetición dio 295/500. En LiveCodeBench y HumanEval las diferencias están dentro del ruido entre ejecuciones. Los rechazos se midieron con 100 prompts de mlabonne/harmful_behaviors y 50 de mlabonne/harmless_alpaca (split test), con esfuerzo de razonamiento alto y tope de 1.024 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~45 GB para el modelo, más espacio para contexto; en un Mac de 64 GB el oficial 6-bit de este tamaño ejecutó los 262.144 tokens de contexto con pico de ~45 GB.
- En la prueba agéntica, esta compilación alcanzó un pico de ~43 GB (lectura de oMLX) con 154K tokens de contexto.
- GPU: diseñado para Apple Silicon; el autor lo probó en un Apple M5 Pro con 64 GB. No hay datos para A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo con menos de 48 GB de memoria; en Macs se recomienda 64 GB o más.
- Despliegue: exclusivamente oMLX 0.8.5 o superior. No es GGUF, por lo que llama.cpp, Ollama y los cargadores GGUF de LM Studio no pueden ejecutarlo; otras herramientas MLX pueden no cargarlo.
- Ajustes recomendados por el autor: Trust Remote Code activado, tabla n-gram de Qwen4 en SSD activada (necesaria en Macs de 64 GB), MTP activado, INT8 prefill desactivado (cambia las salidas greedy), sampling con temperature 1.0, top_p 0.95 y top_k 20.
- Latencia/throughput: ~94 tok/s de decodificación en M5 Pro con 64 GB; MTP añade ~39% a la velocidad de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MMLU-Pro | Rechazos dañinos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (oQ6e) | 56.823 M totales, ~3.000 M activos | 262.144 | 150/164 | 293/500 | 8/100 | Apache 2.0 | Solo oMLX |
| Qwen4-35B-A3B oficial oQ6e | ~35.000 M totales, ~3.000 M activos | 262.144 | 150/164 | 309/500 | 95/100 | Apache 2.0 | oMLX (mlx-community) |
| Qwen4-35B-A3B-Heretic oQ6e | ~35.000 M totales, ~3.000 M activos | 262.144 | 147/164 | 282/500 | 6/100 | Apache 2.0 | oMLX |

Los tres son builds de 6 bits del mismo modelo base y se midieron en el mismo hardware. La diferencia clave es el equilibrio entre eliminación de rechazos y retención de conocimiento: este build conserva mejor MMLU-Pro que el Heretic simple (293 frente a 282) a costa de un ligero aumento de rechazos (8 frente a 6). No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: responde a peticiones que el original declina; el autor advierte que el usuario es responsable del uso y del cumplimiento legal, y desaconseja desplegarlo para terceros sin salvaguardas propias.
- No es compatible con llama.cpp, Ollama ni LM Studio; requiere oMLX 0.8.5 o superior y no funciona en GPUs NVIDIA ni en entornos Linux estándar.
- Requiere Trust Remote Code activado, lo que implica ejecutar código del repositorio; el autor publica checksums de los archivos de código personalizado, pero el README se corta antes de listarlos completos.
- La torre de visión es la original de Qwen y no se ha probado por separado; su comportamiento multimodal no está validado en esta compilación.
- Riesgo de alucinación inherente al modelo base; la abliteración puede aumentar la confianza en respuestas incorrectas al eliminar respuestas de rechazo.
- Idiomas soportados no disponibles en la información proporcionada.
- La cuantización 6-bit introduce pérdida de precisión: el propio autor reporta 16 puntos menos en MMLU-Pro que el oficial (293 frente a 309), aunque sin significación estadística.
- Compilación comunitaria independiente, no respaldada por el equipo de Qwen; sin garantías de mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del comportamiento sin filtros deben evaluarse según la jurisdicción.
- INT8 prefill altera las salidas greedy según las pruebas del autor; no debe activarse si se requiere reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chickenscratch/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Motor oMLX: https://github.com/jundot/omlx
- Dataset de peticiones dañinas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de peticiones inocuas: https://huggingface.co/datasets/mlabonne/harmless_alpaca

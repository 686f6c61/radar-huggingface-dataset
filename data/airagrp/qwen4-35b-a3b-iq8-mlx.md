# airagrp/Qwen4-35B-A3B-iq8-mlx

## Resumen

Qwen4-35B-A3B-iq8-mlx es una conversión cuantizada a formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario airagrp. Se trata de una variante de 8 bits pensada específicamente para ejecución en Apple Silicon, en la que solo se cuantizan los expertos enrutados de las capas 0 a 35, manteniendo el resto de componentes en BF16. El objetivo es reducir el peso en disco de los 105,8 GiB del original en BF16 hasta unos 82 GiB, preservando la calidad de salida.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura híbrida que combina atención estándar y atención lineal, además de un cabezal MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram PLE de 128 fragmentos. El repositorio declara 56.823.261.843 parámetros totales según los safetensors, si bien la nomenclatura "35B-A3B" del nombre indica del orden de 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token.

La relevancia de esta ficha radica en que es una de las primeras conversiones MLX documentadas de la familia Qwen4, con evaluación propia publicada y una comparación directa frente al BF16 original y una variante de 6 bits. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que conviene tener en cuenta respecto a su madurez en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención estándar + atención lineal, cabezal MTP, tabla n-gram PLE) |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial "35B-A3B" |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín con group size 32 en expertos enrutados de capas 0-35; BF16 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida: combina capas de atención estándar con capas de atención lineal, e incorpora componentes poco habituales como mezcladores de hiperconexión, proyecciones PLE y un cabezal MTP (multi-token prediction) que habilita decodificación especulativa. La conversión de airagrp mantiene en BF16 todos estos componentes sensibles y solo cuantiza los expertos enrutados de las 36 primeras capas (108 módulos: gate, up y down por capa), dejando los expertos de las capas 36 a 39 en BF16.

El proceso de cuantización se realizó con la herramienta omlx 0.8.6rc1 mediante `quantize_oq_streaming`, con calibración en streaming sobre 4690 prompts renderizados (1024 muestras de 512 tokens), cuantización ponderada por imatrix y refinamiento de código en los 108 módulos de expertos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona un modo de razonamiento ("thinking mode") con parámetros de muestreo recomendados (temperatura 1.0, top_p 0.95, top_k 20).

## Capacidades

- Generación de texto y razonamiento en modo thinking, con un nivel de esfuerzo configurable (la evaluación usa `xhigh`).
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text, lo que implica un torre de visión integrada (mantenida en BF16 en esta conversión).
- Razonamiento matemático y resolución de problemas (evaluado con GSM8K en la model card).
- Conocimiento general y respuesta a preguntas de opción múltiple (evaluado con MMLU y ARC-Challenge).
- Decodificación especulativa nativa mediante el cabezal MTP, activa en el servidor omlx.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; la model card no detalla idiomas.

## Casos de uso

- Asistente de razonamiento en local sobre Apple Silicon: un desarrollador con un Mac de 128 GiB puede cargar el modelo con la tabla n-gram en memoria (unos 83 GB residentes) y obtener respuestas de calidad cercana al BF16 original sin depender de la nube, gracias a la decodificación especulativa del cabezal MTP.
- Análisis de documentos con imagen y texto: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo prompt, útil para extracción de información de informes técnicos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de esquemas de 8 y 6 bits frente al BF16 original, ya que la model card publica una evaluación con 500 preguntas y tres modelos comparados.
- Prototipado de pipelines de razonamiento matemático: con un 96% en GSM8K en la evaluación propia, es adecuado para generar y verificar soluciones paso a paso en entornos de investigación educativa o financiera.
- Investigación en decodificación especulativa: el modelo conserva el cabezal MTP completo en BF16, lo que permite estudiar el impacto del draft model integrado en latencia y throughput sin degradación por cuantización del propio cabezal.
- Desarrollo de aplicaciones de escritorio offline: al ejecutarse con la librería MLX y el servidor omlx, puede integrarse en herramientas nativas de macOS que requieran inferencia local sin conexión, siempre que se active `trust_remote_code` para el tokenizador.
- Base para ajuste fino ligero o experimentación: la licencia Apache 2.0 y el formato safetensors facilitan su uso como punto de partida en experimentos académicos, aunque el tamaño de 82 GiB limita el hardware disponible.

## Benchmarks y rendimiento

Evaluación publicada en la model card: 500 preguntas (MMLU 200, ARC-Challenge 200, GSM8K 100), esfuerzo de razonamiento `xhigh`, temperatura 1.0, top_p 0.95, top_k 20, 8 peticiones concurrentes.

| Modelo | MMLU | ARC-Challenge | GSM8K | Total |
|---|---|---|---|---|
| Qwen4-35B-A3B-iq8-mlx (este modelo) | 179/200 (89,5%) | 196/200 (98,0%) | 96/100 (96,0%) | 471/500 (94,2%) |
| Qwen4-35B-A3B-iq6-mlx | 183/200 (91,5%) | 197/200 (98,5%) | 97/100 (97,0%) | 477/500 (95,4%) |
| Qwen4-35B-A3B (BF16 original) | 182/200 (91,0%) | 196/200 (98,0%) | 97/100 (97,0%) | 475/500 (95,0%) |

El autor advierte que las diferencias entre los tres modelos están dentro de la variación entre ejecuciones con muestreo activo, por lo que el resultado debe interpretarse como ausencia de pérdida medible y no como una clasificación. No se han publicado otros benchmarks (HumanEval, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 82 GiB en disco; en ejecución, el servidor omlx reporta unos 83 GB residentes en una máquina de 128 GiB con la tabla n-gram en memoria.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GiB o superior; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: no en configuraciones típicas de 24 o 48 GB; requiere equipos Apple de gama alta con memoria unificada muy grande.
- Opciones de despliegue: servidor omlx (con `trust_remote_code` activado para el tokenizador); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la decodificación es más rápida que el BF16 original en una máquina de 128 GiB porque la tabla n-gram se mantiene en memoria en lugar de leerse de disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-iq8-mlx (este modelo) | 56,8B totales (aprox. 3B activos) | No disponible | 94,2% en 500 preguntas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-iq6-mlx | No disponible | No disponible | 95,4% en 500 preguntas | Apache 2.0 (presumible) | Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 56,8B totales (aprox. 3B activos) | No disponible | 95,0% en 500 preguntas | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de aproximadamente 35B con activación de 3B) en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, lo que sugiere que la conversión no ha sido validada por la comunidad; conviene tratarla como experimental.
- El tokenizador se distribuye como código personalizado y requiere activar `trust_remote_code` en omlx, lo que implica ejecutar código del autor del modelo.
- La evaluación publicada es reducida (500 preguntas) y con muestreo activo; el propio autor reconoce que las diferencias frente al BF16 están dentro de la variación entre ejecuciones.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación; estos aspectos deben evaluarse empíricamente antes de usar el modelo en producción.
- El tamaño en memoria (unos 83 GB residentes) limita el despliegue a equipos Apple con memoria unificada muy alta, lo que restringe su viabilidad en entornos de servidor convencionales.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en esta conversión.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/airagrp/Qwen4-35B-A3B-iq8-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 6 bits: https://huggingface.co/airagrp/Qwen4-35B-A3B-iq6-mlx

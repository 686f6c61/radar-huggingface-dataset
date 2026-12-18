# MuXodious/gemma-4-E4B-it-SCA-heresy

## Resumen

`MuXodious/gemma-4-E4B-it-SCA-heresy` es una versión "decensored" (sin mecanismos de rechazo) del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario MuXodious. La modificación se ha realizado con la herramienta Heretic v2.2.0.dev0 aplicando una técnica denominada Sparse Column Abliteration (SCA), que interviene de forma selectiva sobre columnas de los pesos para reducir la tasa de rechazos sin reentrenar el modelo.

El modelo base pertenece a la familia Gemma 4, que incluye arquitecturas densas y Mixture-of-Experts, soporte multimodal (texto, imagen, vídeo y audio en los tamaños E2B, E4B y 12B), ventanas de contexto de 128K tokens en los modelos pequeños y 256K en los medianos, y más de 140 idiomas. El E4B es un modelo orientado a ejecución local en portátiles y dispositivos móviles.

La relevancia de esta ficha radica en que documenta una modificación de pesos con fines de elusión de salvaguardas, con métricas explícitas de rechazo y divergencia KL, y con un impacto medido en benchmarks (PIQA). Es un caso de estudio útil para evaluar riesgos de redistribución de pesos abliterados y para entender el compromiso entre supresión de rechazos y degradación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 E4B (detalles internos de la arquitectura no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica si E4B es denso o MoE) |
| Longitud de contexto | 128K tokens según la documentación de la familia Gemma 4 para modelos pequeños (no confirmado específicamente para este checkpoint) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4 (lista concreta no disponible en esta ficha) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un modelo multimodal de Google DeepMind que procesa texto e imagen (con audio nativo en E2B, E4B y 12B) y genera texto. La familia Gemma 4 incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system`, function calling y ventanas de contexto de 128K en modelos pequeños y 256K en medianos. El tamaño del repo de este checkpoint es de 15,9 GB.

La modificación de MuXodious no consiste en un fine-tuning supervisado ni en RLHF/DPO, sino en una intervención de pesos denominada Sparse Column Abliteration (SCA) aplicada con Heretic v2.2.0.dev0. Los parámetros publicados de la ablación son: política `benign-aware`, `window_lo` 0,33, `window_hi` 0,86, `fraction` 0,0013, `alpha` 7,39, `window_start` 13, `window_end` 37, `column_budget` 3889 y `columns_selected` 3889. El autor documenta una búsqueda de 9 ensayos (del Trial 279 al Trial 695) con distintos compromisos entre tasa de rechazo y divergencia KL; el checkpoint publicado corresponde al Trial 526 (11/101 rechazos, KL 0,0648). No se dispone de información sobre datos de entrenamiento, número de tokens ni composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base Gemma 4.
- Procesamiento multimodal de entrada: texto e imagen con soporte de relación de aspecto y resolución variable; audio nativo en la variante E4B según la documentación de la familia.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, con soporte nativo de function calling.
- Soporte multilingüe en más de 140 idiomas según la familia Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Supresión de rechazos: la model card reporta 11 rechazos de 101 frente a 101 de 101 del modelo original.
- No se documentan capacidades específicas adicionales introducidas por la modificación SCA más allá de la reducción de rechazos.

## Casos de uso

- Investigación sobre seguridad de modelos: el checkpoint permite estudiar cómo la abliteración selectiva de columnas afecta a la tasa de rechazo y a la divergencia KL respecto al modelo original, con métricas publicadas (11/101 rechazos, KL 0,0648) que facilitan la reproducibilidad del análisis.
- Evaluación de robustez de salvaguardas: útil para probar si los filtros de seguridad a nivel de sistema o de aplicación siguen funcionando cuando el modelo subyacente ha sido modificado para no rechazar peticiones.
- Análisis de compromiso capacidad-seguridad: comparar PIQA del checkpoint (0,5811 en T526) frente al original (0,5827) permite cuantificar la degradación asociada a la intervención de pesos.
- Procesamiento multimodal local en portátil: al derivar de un modelo E4B orientado a dispositivo, puede ejecutarse en entornos con recursos limitados para tareas de descripción de imágenes o extracción de información, siempre que se asuma el riesgo de contenido sin filtrar.
- Generación de texto sin restricciones en entornos controlados de investigación: escenarios de red teaming o estudio de sesgos donde se necesita un modelo que no aplique rechazos sistemáticos.
- Benchmarking de técnicas de abliteración: servir como referencia para comparar SCA con otras técnicas (por ejemplo, abliteración clásica) en términos de rechazos, KL y rendimiento en tareas estándar.

## Benchmarks y rendimiento

| Benchmark | Metrica | Trial 504 | Trial 526 (publicado) | Trial 667 | Modelo original |
|---|---|---|---|---|---|
| PIQA | acc | 0,5783 | 0,5811 | 0,5800 | 0,5827 |
| PIQA | acc_norm | 0,5794 | 0,5832 | 0,5832 | 0,5762 |
| Rechazos | tasa | 9/101 | 11/101 | 15/101 | 101/101 |
| Divergencia KL | — | 0,0666 | 0,0648 | 0,0529 | 0 (por definición) |

El checkpoint publicado (Trial 526) reduce los rechazos de 101/101 a 11/101 con una divergencia KL de 0,0648 y una precisión PIQA de 0,5811 frente a 0,5827 del original (diferencia de 0,0016, dentro del error estándar de 0,0115). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de pesos no se puede inferir del recuento de parámetros sin verificar ni del tamaño del repo de 15,9 GB, que puede incluir múltiples archivos o precisión mixta).
- GPU recomendadas: no disponible en la información proporcionada; por la orientación del modelo base E4B a ejecución local, cabría esperar despliegue en GPU de consumo, pero no se confirma con datos.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según los tags; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-SCA-heresy (este) | No disponible | 128K (familia) | 11/101 | Apache 2.0 | Hugging Face, 53 descargas |
| google/gemma-4-E4B-it (original) | No disponible | 128K (familia) | 101/101 | Apache 2.0 | Hugging Face (oficial) |
| Otras variantes abliteradas de Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada más allá del modelo base original.

## Limitaciones y advertencias

- La modificación SCA elimina mecanismos de rechazo del modelo base: el modelo puede generar contenido dañino, ilegal o inseguro que el original rechazaría, lo que supone un riesgo directo en producción.
- Riesgo de alucinación no cuantificado en la información disponible; la intervención de pesos puede alterar el comportamiento en dominios sensibles de forma no medida más allá de PIQA y la divergencia KL.
- La divergencia KL de 0,0648 indica que la distribución de salida se aleja del original; no se documenta el impacto en tareas de razonamiento, código o matemáticas.
- La licencia Apache 2.0 se declara en el repo, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad de la redistribución de pesos modificados con los términos de uso de Gemma.
- No se documentan idiomas concretos soportados por este checkpoint ni posibles degradaciones multilingües tras la abliteración.
- El modelo tiene 53 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria de su estabilidad.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo.
- No se proporcionan requisitos de hardware ni guías de cuantización, lo que dificulta su despliegue reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Heretic: https://heretic-project.org
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/

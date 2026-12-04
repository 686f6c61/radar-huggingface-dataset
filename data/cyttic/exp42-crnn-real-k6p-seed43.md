# cyttic/exp42-crnn-real-k6p-seed43

## Resumen

exp42-crnn-real-k6p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) desarrollado por cyttic dentro de una serie de experimentos denominada "Pinkas pilot" (exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC entrenada desde cero para leer líneas de texto manuscrito del corpus histórico Pinkas, un conjunto de documentos hebreos manuscritos de la colección Rabaev, Kurar Barakat y El-Sana publicada en Zenodo en 2019.

El modelo es de escala muy reducida: 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros para tareas de visión y transcripción, no como un modelo de lenguaje generativo. Su relevancia es acotada y experimental: se trata de un checkpoint concreto (seed 43, variante k6) de una campaña de ajuste fino sobre 136 líneas reales de 6 páginas adaptadas del corpus Pinkas, con métricas de validación publicadas (CER 0.2709 y WER 0.7305 sobre 3 páginas de desarrollo).

No dispone de pipeline declarado en Hugging Face, no registra descargas ni likes, y la model card es mínima: únicamente documenta la configuración del experimento, las métricas de desarrollo y los ficheros incluidos (pesos, results.json, dev_predictions.tsv y log de entrenamiento). Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la línea manuscrita, una capa recurrente que modela la secuencia de características y una cabeza de clasificación por carácter entrenada con la función de pérdida CTC, que permite alinear secuencias sin segmentación explícita a nivel de carácter. El modelo se ha entrenado "from scratch" (sin inicialización desde un checkpoint previo) con semilla 43, dentro de la variante k6 del experimento.

Los datos de entrenamiento son 136 líneas reales procedentes de 6 páginas adaptadas del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se documentan en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo HTR de este tipo). Tampoco se detallan innovaciones técnicas adicionales más allá del esquema CRNN-CTC estándar.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas.
- Transcripción de escritura hebrea manuscrita histórica (según el dominio del corpus de entrenamiento).
- Decodificación CTC greedy (la variante evaluada en desarrollo).
- Salida de secuencia de caracteres alineada con la imagen de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imagen de línea.
- Capacidades multilingües: no disponibles; el modelo está especializado en el dominio del corpus Pinkas.

## Casos de uso

- Investigación en HTR histórica: servir como checkpoint de referencia reproducible (seed 43, variante k6) para comparar configuraciones de CRNN-CTC sobre el corpus Pinkas en experimentos académicos.
- Transcripción asistida de manuscritos hebreos históricos: el modelo puede generar transcripciones preliminares de líneas del corpus Pinkas que un paleógrafo revise y corrija, dado su CER de 0.2709 en desarrollo.
- Generación de datos etiquetados preliminares: usar las predicciones como punto de partida para anotación semiautomática en proyectos de digitalización de archivos históricos.
- Estudio de robustez a variaciones de preprocesado: el checkpoint permite analizar el efecto del estiramiento de contraste (usado en el conjunto de desarrollo) sobre el rendimiento de un CRNN.
- Baseline para ajuste fino en dominios cercanos: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, puede servir como inicialización para experimentos con otros manuscritos de estructura similar.
- Docencia y reproducción de pipelines CTC: su tamaño reducido y sus ficheros de resultados (results.json, dev_predictions.tsv, log) lo hacen adecuado para ilustrar el entrenamiento y la evaluación de un sistema CRNN-CTC de principio a fin.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2709 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.7305 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo HTR de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia por línea).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090, A100 o H100 están sobradamente dimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware integrado para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN-CTC con pesos safetensors, requeriría un script de inferencia propio (PyTorch u otro framework compatible) y no es desplegable directamente con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k6p-seed43 | 5.329.926 | no aplica | CER 0.2709 / WER 0.7305 (dev) | MIT | Hugging Face (cyttic) |
| Otros checkpoints de la serie exp42 (variantes k6, otras seeds) | no disponible | no aplica | no disponible | MIT (presumible) | no disponible en la información |
| Modelos HTR genéricos (p. ej. Kraken, Calamari) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría; los datos de modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 136 líneas reales de 6 páginas: el riesgo de sobreajuste y de escasa generalización a otros manuscritos es alto.
- CER de 0.2709 y WER de 0.7305 en desarrollo indican un rendimiento bajo para uso directo en producción; requiere revisión humana.
- El WER superior al 70 % sugiere que la segmentación en palabras y la exactitud a nivel de palabra son limitadas.
- Especializado en el dominio del corpus Pinkas (hebreo manuscrito histórico); no se garantiza su funcionamiento en otros idiomas, escrituras o estilos caligráficos.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios generados por el decodificador CTC.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, lo que conviene verificar en usos derivados.
- No hay pipeline declarado ni documentación de inferencia; su uso requiere implementar el preprocesado y la decodificación de forma manual.
- Modelo de investigación con 0 descargas y 0 likes; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019): no disponible el enlace directo en la información proporcionada.

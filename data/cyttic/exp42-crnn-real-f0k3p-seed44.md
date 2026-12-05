# cyttic/exp42-crnn-real-f0k3p-seed44

## Resumen

exp42-crnn-real-f0k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, handwritten text recognition) desarrollado por el usuario cyttic en el marco del proyecto "Pinkas pilot" (experimento exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, entrenada desde cero ("finetune from scratch") para transcribir líneas de texto manuscrito del corpus Pinkas. El modelo se publica como un checkpoint concreto identificado por la semilla 44, dentro de una serie de experimentos de ajuste fino.

El modelo resuelve una tarea muy específica: la lectura de líneas manuscritas del dataset Pinkas, un corpus histórico de manuscritos hebreos. Con 5.329.926 parámetros, es un modelo pequeño y ligero, pensado para investigación en HTR más que para uso general. Su relevancia es acotada: se trata de un artefacto de experimentación reproducible (semilla fija, partición de validación declarada) más que de un modelo de propósito general.

No se dispone de información sobre arquitectura interna detallada, idiomas soportados ni pipeline de Hugging Face. Los datos disponibles se limitan a la model card del autor y a los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la tarea es transcripción de manuscritos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader", es decir, una arquitectura CRNN (habitualmente una pila de capas convolucionales seguidas de capas recurrentes) entrenada con la función de pérdida CTC para alineamiento secuencia a secuencia sin segmentación previa. El entrenamiento se realizó desde cero ("finetune from scratch"), con la semilla 44 y sin aumento de datos en tiempo de entrenamiento ("train-time augmentation: off"). Se aplicó una rotación A1 ("A1 rotation fold 0").

El conjunto de entrenamiento consta de 108 líneas reales del corpus Pinkas, repartidas en 3 páginas adaptadas. Las páginas de validación (held-out) son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo comprende 3 páginas y 108 líneas, con preprocesado de estiramiento de contraste y decodificación greedy, sobre el que se reporta CER 0.3546 y WER 0.8134. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0).

No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en una tarea de HTR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) sobre el corpus Pinkas.
- Transcripción secuencia a secuencia mediante decodificación CTC (greedy en la evaluación reportada).
- Entrenamiento reproducible con semilla fija (seed 44) y partición de validación declarada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni de agentes.
- No se documentan capacidades multilingües más allá del corpus de entrenamiento.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigación en HTR sobre manuscritos históricos: el modelo sirve como línea base reproducible para experimentos de reconocimiento de líneas del corpus Pinkas, con métricas CER/WER declaradas sobre un conjunto de desarrollo fijo.
- Reproducción de experimentos: al fijar semilla y partición de páginas, permite replicar resultados y comparar variantes de arquitectura o preprocesado.
- Evaluación de preprocesado de imagen: el contraste estirado y la rotación A1 documentados permiten estudiar su impacto en la tasa de error.
- Docencia y prototipado en HTR: su tamaño reducido (5,3 M de parámetros) facilita ejecutarlo en hardware modesto para demostraciones.
- Comparación de decodificadores CTC: sirve para contrastar decodificación greedy frente a otras estrategias sobre el mismo checkpoint.
- Análisis de errores en transcripción histórica: los ficheros dev_predictions.tsv y results.json permiten inspeccionar fallos por línea y por página.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.3546 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0.8134 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el checkpoint ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de imágenes de entrada; no se especifican requisitos concretos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no documentadas; al ser un CRNN con pesos safetensors, requeriría un entorno de inferencia compatible con la arquitectura del autor (no se detalla en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un checkpoint de investigación específico del corpus Pinkas, sin datos públicos de comparación con otras arquitecturas HTR.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0.3546 y WER 0.8134 sobre el conjunto de desarrollo indican una tasa de error elevada; no es apto para producción sin mejoras sustanciales.
- Entrenamiento con solo 108 líneas reales de 3 páginas, lo que limita la generalización a otras páginas o dominios.
- Sin aumento de datos en entrenamiento, lo que puede reducir la robustez ante variaciones de escritura o escaneo.
- Ámbito restringido al corpus Pinkas; no es un modelo de propósito general.
- No se documentan sesgos, pero al entrenarse sobre un corpus histórico concreto puede heredar las particularidades de ese material.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios, dado el decodificador CTC greedy y el elevado WER.
- Licencia MIT para el modelo; el corpus Pinkas subyacente es CC-BY-4.0, por lo que conviene verificar las condiciones de atribución al reutilizar datos derivados.
- Uso comercial no restringido por la licencia del modelo, pero la calidad actual no lo hace recomendable para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL directa en la información disponible.

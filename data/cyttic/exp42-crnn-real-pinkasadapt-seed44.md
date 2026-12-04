# cyttic/exp42-crnn-real-pinkasadapt-seed44

## Resumen

exp42-crnn-real-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el autor `cyttic` como parte de un piloto de investigación denominado "Pinkas pilot" (experimento 42). Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada desde cero sobre líneas manuscritas reales del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto que transforma una imagen de línea manuscrita en una secuencia de caracteres.

El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors con licencia MIT. Su relevancia radica en que aborda una tarea especializada y poco cubierta por los modelos generalistas: la transcripción automática de manuscritos históricos, en este caso del corpus Pinkas, con resultados de error medibles sobre un conjunto de desarrollo. Al ser un modelo pequeño y de licencia permisiva, puede desplegarse en hardware modesto y adaptarse a otros corpus manuscritos mediante *fine-tuning*.

La información disponible es limitada: la model card no especifica arquitectura detallada, idiomas soportados ni resultados de benchmarks estándar, por lo que varias filas de la ficha se marcan como "no disponible". El modelo se publicó el 1 de diciembre de 2026 y no registra descargas ni *likes* en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, según indica la model card ("crnn CTC reader"). Este tipo de red combina capas convolucionales para extraer características visuales de la imagen de la línea manuscrita con capas recurrentes que modelan la secuencia temporal de caracteres, y una cabeza CTC que permite alinear secuencias sin segmentación explícita a nivel de carácter. El modelo se entrenó "from scratch" (desde cero) con la semilla 44, sobre 564 líneas reales del corpus Pinkas correspondientes a 18 páginas de adaptación.

El conjunto de desarrollo empleado para evaluar consta de 3 páginas (108 líneas) con contraste realzado (*contrast-stretched*) y decodificación voraz (*greedy*). Los datos de entrenamiento provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documentan en la información disponible detalles sobre la composición exacta del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de aumento de datos o regularización más allá de lo indicado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: transforma una imagen de línea manuscrita en una secuencia de caracteres.
- Decodificación CTC con estrategia voraz (*greedy*) documentada en la evaluación.
- Entrenamiento y evaluación sobre manuscritos históricos hebreos del corpus Pinkas.
- Modelo pequeño (5,3 M de parámetros) apto para *fine-tuning* sobre otros corpus manuscritos.
- No se documentan capacidades de *tool calling*, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas de manuscritos hebreos del corpus Pinkas, facilitando la creación de índices y textos buscables a partir de imágenes de documentos originales.
- Investigación en humanidades digitales: permite a historiadores obtener transcripciones preliminares de manuscritos para su posterior revisión y corrección manual, reduciendo el tiempo de transcripción.
- *Fine-tuning* sobre nuevos corpus: al ser un modelo pequeño con licencia MIT, puede reentrenarse sobre otros conjuntos de manuscritos con anotaciones a nivel de línea para adaptarlo a distintas caligrafías o idiomas.
- Prototipado de pipelines HTR: sirve como componente base en un sistema de reconocimiento de texto manuscrito que combine detección de líneas, reconocimiento y posprocesado lingüístico.
- Evaluación comparativa de arquitecturas CRNN: su tamaño reducido y su configuración reproducible (semilla 44) lo hacen útil como referencia en experimentos de investigación sobre reconocimiento de escritura.
- Despliegue en entornos con recursos limitados: con 5,3 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para tareas de transcripción por lotes de imágenes de líneas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo del propio autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste realzado, greedy) | CER | 0,1549 |
| Dev (3 páginas, 108 líneas, contraste realzado, greedy) | WER | 0,4981 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precisión completa (5,3 M de parámetros); prácticamente despreciable en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable la inferencia en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un *script* de inferencia específico (PyTorch u otro *framework*) más que servidores de LLM como vLLM, llama.cpp u Ollama, que no están diseñados para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni establece comparaciones con otras arquitecturas HTR. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-pinkasadapt-seed44 | 5,3 M | no aplica | CER 0,1549 / WER 0,4981 (dev propio) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrenó sobre un corpus muy reducido (564 líneas de 18 páginas), lo que limita su generalización a otras caligrafías, estilos o idiomas.
- El WER de 0,4981 en el conjunto de desarrollo indica una tasa de error elevada a nivel de palabra; las transcripciones requerirán revisión humana en la mayoría de los casos.
- La evaluación se realizó sobre solo 3 páginas con contraste realzado, por lo que el rendimiento en condiciones de imagen diferentes puede degradarse.
- No se documentan sesgos específicos, pero al tratarse de un corpus histórico puede reflejar particularidades ortográficas o lingüísticas del material original.
- Riesgo de alucinación: en modelos CTC de reconocimiento, el equivalente sería la inserción de caracteres espurios; no se documenta su magnitud.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) tiene licencia CC-BY-4.0, lo que puede imponer obligaciones de atribución si se redistribuyen datos derivados.
- No se documentan limitaciones de contexto ni de idioma más allá de las derivadas del corpus de entrenamiento.
- El repositorio no incluye *scripts* de inferencia documentados en la información disponible, lo que puede dificultar su uso directo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt-seed44
- Pinkas Dataset (Zenodo, 2019): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.

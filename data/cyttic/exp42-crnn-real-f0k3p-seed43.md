# cyttic/exp42-crnn-real-f0k3p-seed43

## Resumen

`exp42-crnn-real-f0k3p-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el usuario `cyttic` en el marco de los "Pinkas pilot" (experimento 42). Se trata de un lector CRNN (red neuronal convolucional recurrente) entrenado con pérdida CTC y ajustado desde cero (*finetune from scratch*) sobre 108 líneas reales de documentos Pinkas, correspondientes a 3 páginas adaptadas del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo resuelve la transcripción de líneas manuscritas históricas del corpus Pinkas, un conjunto de manuscritos hebreos de naturaleza histórica. Su relevancia es experimental: se trata de una ejecución con semilla 43 en un pipeline de investigación con validación cruzada por pliegues (rotación A1, pliegue 0) y páginas retenidas explícitamente listadas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1). No es un modelo de propósito general.

Los pesos ocupan 5.329.926 parámetros según los metadatos del Hub y el repositorio pesa 0,0 GB. No hay información publicada sobre arquitectura concreta, contexto, cuantizaciones ni idiomas soportados más allá de lo que se deduce del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con cabeza CTC; detalles de capas no disponibles |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificación CTC, habitual en reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea y una componente recurrente modela la secuencia antes de la salida CTC. La model card no detalla el número de capas, los canales convolucionales, el tipo de celda recurrente ni la dimensión oculta.

El entrenamiento se realizó desde cero con semilla 43 sobre 108 líneas reales procedentes de 3 páginas adaptadas del corpus Pinkas, sin aumento de datos en tiempo de entrenamiento (*Train-time augmentation: off*). La validación emplea rotación tipo A1 en el pliegue 0 y deja fuera las páginas Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. No se indica si hubo ajuste fino con RLHF/DPO (no aplica a un modelo CTC) ni el número de épocas, la tasa de aprendizaje u otros hiperparámetros.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen, mediante decodificación CTC codiciosa (*greedy*).
- Entrenado específicamente sobre líneas del corpus Pinkas en hebreo manuscrito histórico.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (el corpus es de manuscritos hebreos).
- Sin modo *thinking*, visión general ni audio; la entrada es una imagen de línea de texto.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo produce una hipótesis de transcripción por línea que puede compararse con anotaciones de referencia para calcular CER/WER en tareas de investigación.
- Experimentos de ablación en HTR: al estar entrenado desde cero con semilla fija (43) y sin aumento de datos, sirve como punto de partida reproducible para comparar configuraciones de aumento, pliegues o arquitecturas.
- Validación de pipelines de evaluación: las páginas retenidas permiten medir de forma controlada el efecto de variantes del decodificador CTC (por ejemplo, greedy frente a búsqueda por haz).
- Prototipado de digitalización de manuscritos históricos: puede integrarse en un flujo que segmenta líneas de una página y las pasa una a una al CRNN.
- Investigación en reconocimiento de escritura histórica en hebreo: aporta un modelo de referencia de 5,3 M de parámetros para comparar con sistemas comerciales o modelos más grandes.
- Reproducibilidad de resultados: los archivos `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten auditar el rendimiento declarado y replicar el experimento.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,3481 |
| WER | 0,8185 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 5,33 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU con unos pocos cientos de MB de VRAM.
- GPU recomendadas: no hay recomendaciones específicas publicadas; cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU es suficiente para un modelo de este tamaño.
- Cabe en GPU consumer: sí, por tamaño; no se publica ninguna medición de latencia o throughput.
- Opciones de despliegue: no se especifican; al estar en safetensors, requeriría cargar los pesos con PyTorch u otra librería compatible, no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (y ninguno de ellos es el entorno natural para un CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. El modelo es un CRNN CTC de 5,33 M de parámetros entrenado sobre un corpus específico (Pinkas), y no hay en la ficha datos de otros sistemas HTR equivalentes para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f0k3p-seed43 | 5.329.926 | no disponible | CER 0,3481 / WER 0,8185 (dev, 3 páginas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a 108 líneas de 3 páginas de un único corpus, por lo que la generalización fuera de Pinkas es dudosa.
- Riesgo de alucinación: el modelo no genera lenguaje libre, pero la decodificación CTC sobre entradas fuera de dominio puede producir transcripciones corruptas o vacías.
- Limitaciones de contexto o idioma: no hay información sobre idiomas ni cobertura; el corpus Pinkas es de manuscritos hebreos históricos y el modelo no se ha evaluado en otros dominios.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además obliga a atribución.
- Caveat para producción: los datos de evaluación proceden de 3 páginas (108 líneas) con contraste estirado, y el conjunto de páginas retenidas es pequeño; el CER de 0,3481 refleja una precisión moderada y no se ha validado en un conjunto amplio independiente.
- El modelo fue entrenado sin aumento de datos, lo que puede reducir su robustez ante variaciones de iluminación, ruido o escala.
- Los pesos están en safetensors; no se documentan scripts de inferencia en la ficha, por lo que la integración requerirá reconstruir la arquitectura a partir del estado del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p-seed43
- Dataset citado en la model card: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.

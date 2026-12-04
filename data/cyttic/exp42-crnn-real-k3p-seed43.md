# cyttic/exp42-crnn-real-k3p-seed43

## Resumen

exp42-crnn-real-k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el autor cyttic bajo licencia MIT. El modelo forma parte de una serie de experimentos (exp42) orientados al reconocimiento de texto en manuscritos históricos del corpus Pinkas, un conjunto de documentos hebreos de carácter histórico-religioso. Con 5.329.926 parámetros, se trata de un modelo compacto de finetune "from scratch" entrenado con la semilla 43 sobre 83 líneas reales procedentes de 3 páginas adaptadas del corpus.

El modelo resuelve la transcripción automática de líneas manuscritas del dataset Pinkas, un problema de OCR histórico donde los sistemas genéricos rinden mal por la variabilidad caligráfica y la baja disponibilidad de datos anotados. La relevancia actual reside en su carácter de experimento reproducible y abierto: publica pesos, predicciones de validación, log de entrenamiento y resultados de evaluación, lo que facilita la comparación con otras variantes de la misma familia experimental.

La información disponible es limitada: no se especifican arquitectura detallada, longitud de contexto, idiomas soportados ni pipeline de Hugging Face. Los datos de rendimiento publicados (CER 0.3792, WER 0.8982 sobre 3 páginas de desarrollo) indican un modelo en fase piloto, con margen amplio de mejora y no apto todavía para producción sin refinamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos históricos) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN clásico para OCR de líneas: una pila de capas convolucionales que extrae características visuales de la imagen de la línea, seguida de capas recurrentes que modelan la secuencia de caracteres y una cabeza de salida con pérdida CTC para alinear la secuencia de predicciones con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El autor lo describe como "crnn CTC reader" y especifica que el entrenamiento se realizó "from scratch" (sin inicialización desde un modelo previo) con semilla 43.

Los datos de entrenamiento son 83 líneas reales extraídas de 3 páginas adaptadas del corpus Pinkas, con preprocesado de contraste estirado (contrast-stretched) en las páginas de desarrollo. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo CC-BY-4.0. No se especifica número de tokens, composición completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de OCR). Tampoco se detallan innovaciones técnicas adicionales como atención lineal o decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Decodificación CTC codiciosa (greedy) para la generación de transcripciones.
- Entrenamiento y evaluación reproducibles: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el alcance documentado se limita al corpus Pinkas.
- No se documentan modos especiales (thinking, visión general, audio) más allá del OCR de imágenes de líneas manuscritas.

## Casos de uso

- Digitalización asistida de manuscritos históricos: el modelo puede transcribir líneas de documentos del corpus Pinkas para alimentar proyectos de preservación digital, aunque el CER de 0.3792 exige revisión humana posterior.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla 43, pesos y predicciones publicadas) para comparar variantes de arquitectura CRNN en manuscritos hebreos.
- Generación de datos de entrenamiento preliminares: las transcripciones automáticas pueden usarse como pseudoetiquetas para preanotar grandes volúmenes y reducir el coste de anotación manual.
- Búsqueda y recuperación documental: las transcripciones permiten indexar texto de manuscritos para búsqueda por palabras clave en archivos históricos.
- Experimentación académica en decodificación CTC: el modelo permite estudiar el efecto de la decodificación greedy frente a beam search sobre el mismo conjunto de validación.
- Prototipado de pipelines de OCR en entornos con recursos limitados: con 5,3 millones de parámetros, es viable ejecutarlo en CPU o GPUs de gama baja para pruebas de concepto.

## Benchmarks y rendimiento

| Métrica | Conjunto | Valor |
|---|---|---|
| CER | 3 páginas de desarrollo (108 líneas, contraste estirado, greedy) | 0.3792 |
| WER | 3 páginas de desarrollo (108 líneas, contraste estirado, greedy) | 0.8982 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es ejecutable en CPU sin problemas de rendimiento por tamaño.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia por línea.
- Opciones de despliegue: al no documentarse pipeline ni formato GGUF, el despliegue requiere cargar los pesos safetensors con PyTorch y construir manualmente el preprocesado de imagen y la decodificación CTC. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (Pinkas dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k3p-seed43 | 5,3 M | no disponible | 0.3792 | MIT | Hugging Face |
| Otras variantes exp42 de cyttic | no disponible | no disponible | no disponible | MIT (presumible) | no verificado |
| Modelos OCR genéricos (p. ej. TrOCR) | no disponible | no disponible | no disponible | no disponible | no verificado |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0.3792 y WER de 0.8982 sobre solo 3 páginas de desarrollo indican que la transcripción requiere corrección humana sustancial.
- Entrenamiento con muy pocos datos: 83 líneas reales de 3 páginas, lo que limita la generalización a otras caligrafías, épocas o dominios.
- Sesgos conocidos: no documentados, pero el corpus Pinkas está restringido a manuscritos hebreos históricos, por lo que el modelo probablemente no generaliza a otros alfabetos ni a texto impreso.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o inserción de caracteres plausibles; con WER cercano a 0.9, este riesgo es alto.
- Limitaciones de idioma: no se declaran idiomas soportados; el alcance efectivo es el hebreo manuscrito del corpus Pinkas.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus de entrenamiento (CC-BY-4.0) exige atribución a Rabaev, Kurar Barakat y El-Sana.
- Caveat para producción: el modelo se presenta como experimento piloto (exp42), sin pipeline ni documentación de despliegue; no se recomienda su uso en producción sin validación adicional y ampliación del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p-seed43
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/record/3235500 (referencia citada en la model card; URL exacta no verificada)
- Repositorio del autor cyttic en Hugging Face: https://huggingface.co/cyttic

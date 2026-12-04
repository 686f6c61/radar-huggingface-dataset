# cyttic/exp42-crnn-real-aug-k6p-seed44

## Resumen

exp42-crnn-real-aug-k6p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (handwritten text recognition, HTR) desarrollado por el autor cyttic en el contexto de un "Pinkas pilot" (experimento 42). Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada desde cero y afinada sobre 136 líneas reales del dataset Pinkas, correspondientes a 6 páginas adaptadas. El modelo resuelve la transcripción de texto manuscrito histórico, un problema relevante para la digitalización de archivos y la investigación en humanidades digitales.

El modelo es extremadamente compacto: 5.329.926 parámetros en formato safetensors, con licencia MIT. No se trata de un modelo de lenguaje generativo, sino de un lector CTC especializado en líneas de texto manuscrito. Su relevancia es acotada: es un artefacto de investigación reproducible (semilla 44, con augmentation activada) más que un modelo de propósito general. No dispone de pipeline declarado en Hugging Face ni de idiomas especificados en los metadatos.

Los resultados reportados por el autor en la model card son CER 0.2302 y WER 0.6552 sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy). Estos valores indican un rendimiento moderado, coherente con un entrenamiento sobre un volumen muy reducido de datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, orientada a reconocimiento de líneas de texto manuscrito. El autor indica que el modelo se ha entrenado "from scratch" (sin inicialización desde pesos preentrenados) y afinado sobre 136 líneas reales del dataset Pinkas, provenientes de 6 páginas adaptadas. Se aplicó augmentation en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla utilizada es 44.

El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las 136 líneas citadas, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de reconocimiento). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (HTR) mediante decodificación CTC.
- Entrenamiento con augmentation, orientado a mejorar la robustez frente a variaciones de contraste (la evaluación de desarrollo usa contraste estirado).
- Decodificación greedy reportada en la evaluación de desarrollo.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No dispone de modo thinking, visión general ni audio; su única modalidad es imagen de línea de texto a transcripción.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de documentos tipo Pinkas, adecuado para proyectos de archivo que trabajen con material similar al del dataset de entrenamiento.
- Investigación reproducible en HTR: al ser un artefacto con semilla fija (44), augmentation documentada y resultados de desarrollo publicados, sirve como línea base para comparar variantes de CRNN.
- Prototipado de pipelines de transcripción: su tamaño reducido (5,3 M de parámetros) permite integrarlo en entornos con recursos limitados para pruebas de concepto.
- Extracción de texto en colecciones con contraste variable: la evaluación con contraste estirado sugiere cierta tolerancia a preprocesados de realce.
- Análisis cuantitativo de errores: los ficheros `dev_predictions.tsv` y `results.json` permiten estudiar CER/WER por línea y guiar mejoras del preprocesado.
- Docencia y experimentación: modelo pequeño y de licencia MIT útil para ilustrar el flujo completo CRNN + CTC en cursos de visión por computador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2302 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.6552 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros en fp32 el peso ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3060, RTX 4090 o inferiores.
- Opciones de despliegue: al ser un CRNN CTC con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (por ejemplo, PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k6p-seed44 | 5.329.926 | no disponible | CER 0.2302 / WER 0.6552 (dev propio) | MIT | Hugging Face |
| Alternativas CRNN-CTC para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparación con otras variantes del mismo piloto (otras semillas o configuraciones de augmentation) no está disponible.

## Limitaciones y advertencias

- Entrenado sobre un volumen muy reducido de datos reales (136 líneas, 6 páginas), lo que limita su generalización fuera del dominio Pinkas.
- WER de 0.6552 en desarrollo indica una tasa de error elevada a nivel de palabra; el uso en producción requeriría postprocesado y verificación humana.
- La evaluación se realizó con contraste estirado y decodificación greedy; no se documentan otros modos de decodificación ni su impacto.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingüe.
- Riesgo de sesgo hacia las características gráficas y de estilo del corpus Pinkas.
- Riesgo de alucinación de caracteres en líneas ruidosas o con preprocesado distinto al de entrenamiento.
- Licencia MIT: permite uso comercial, pero el dataset de origen (Pinkas, CC-BY-4.0) impone requisitos de atribución sobre los datos.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.

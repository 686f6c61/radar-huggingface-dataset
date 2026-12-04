# cyttic/exp42-crnn-p3ft-k6p-seed44

## Resumen

exp42-crnn-p3ft-k6p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic dentro del proyecto experimental "Pinkas pilot" (exp42). Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, especializada en la lectura de líneas de texto manuscrito del corpus histórico Pinkas. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k`, entrenado con semilla 44 sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas adaptadas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea vertical muy concreta: la transcripción de líneas manuscritas históricas. No es un modelo de lenguaje generativo ni un asistente conversacional; su función es mapear una imagen de línea de texto a una secuencia de caracteres. Su relevancia radica en el contexto de digitalización de patrimonio documental, donde los modelos genéricos de OCR rinden mal sobre escritura manuscrita histórica y se requieren ajustes específicos por dominio.

El modelo se publica bajo licencia MIT y sus pesos están en formato safetensors. Los resultados reportados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas) son CER 0,2333 y WER 0,6727 en decodificación greedy con contraste estirado, lo que sitúa su precisión en un rango de investigación más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea de texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito histórico; el modelo card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con función de pérdida CTC, el esquema clásico para reconocimiento de texto en imágenes: un extractor convolucional procesa la imagen de la línea de texto, una capa recurrente modela la secuencia de características y la cabeza CTC alinea la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k` y se ajusta con 136 líneas reales del corpus Pinkas distribuidas en 6 páginas adaptadas, con semilla 44.

El conjunto de datos de ajuste es muy reducido (136 líneas), lo que convierte a este modelo en un experimento de adaptación de dominio con pocos datos más que en un sistema entrenado a escala. El autor reporta el entrenamiento con registro (train log) y predicciones de desarrollo (dev_predictions.tsv) en el repositorio. No se documentan en la información disponible detalles sobre aumento de datos, número de épocas, composición del corpus de preentrenamiento ni uso de RLHF/DPO (no aplicable a esta tarea).

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico: transcribe una imagen de línea a una secuencia de caracteres mediante decodificación CTC.
- Especialización en el dominio Pinkas: ajustado sobre manuscritos del corpus Pinkas, con vocabulario y estilo caligráfico propios.
- Decodificación greedy: el autor reporta resultados con decodificación greedy sobre imágenes con contraste estirado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No es un modelo generativo de texto ni un modelo multimodal general: su entrada es una imagen de línea y su salida una transcripción.

## Casos de uso

- Digitalización de archivos históricos: uso del modelo para transcribir líneas manuscritas de documentos del corpus Pinkas, como paso previo a la indexación y búsqueda full-text del patrimonio documental.
- Investigación en HTR (handwritten text recognition): servir como checkpoint de referencia para experimentos de ajuste fino con pocos datos sobre dominios caligráficos específicos.
- Evaluación de pipelines de OCR histórico: comparar el rendimiento de un CRNN especializado frente a motores OCR genéricos sobre líneas manuscritas con contraste variable.
- Generación de transcripciones auxiliares para revisión humana: producir borradores de transcripción que un paleógrafo corrige, reduciendo el tiempo de tecleado manual.
- Reproducción de experimentos académicos: el repositorio incluye results.json, dev_predictions.tsv y el train log, lo que permite replicar y auditar el ajuste con semilla 44.
- Prototipado de sistemas de lectura de manuscritos en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo es ligero y puede ejecutarse en CPU o GPU de gama baja para pruebas de concepto.
- Análisis de calidad de digitalización: medir cómo afectan el contraste y el preprocesado de imagen al CER/WER de un lector CTC especializado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2333 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,6727 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no son aplicables a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 millones de parámetros (aproximadamente 21 MB de pesos en fp32); no se dispone de cifras oficiales de consumo en ejecución.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es viable en CPU para inferencia por línea.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k6p-seed44 | 5,3 M | HTR de líneas manuscritas (Pinkas) | no aplica | MIT | Hugging Face |
| Tesseract (LSTM) | no disponible | OCR impreso y manuscrito limitado | no aplica | Apache 2.0 | Código abierto |
| Kraken (modelos HTR) | variable por modelo | HTR histórica | no aplica | según modelo | Código abierto |
| TrOCR | ~334 M (base) | OCR/HWR de líneas | no aplica | MIT | Hugging Face |

La comparación es orientativa: no se dispone de resultados de benchmarks comunes entre estos sistemas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Conjunto de evaluación muy pequeño: solo 3 páginas y 108 líneas de desarrollo, lo que hace que las métricas reportadas tengan alta varianza y no sean representativas de un uso general.
- CER de 0,2333 y WER de 0,6727 indican un rendimiento insuficiente para transcripción automática sin revisión humana en producción.
- Entrenado con solo 136 líneas reales: riesgo elevado de sobreajuste al dominio y a las 6 páginas adaptadas.
- Dependencia del preprocesado: los resultados reportados usan contraste estirado; el rendimiento puede degradarse con otras condiciones de imagen.
- No se declaran idiomas soportados ni sesgos conocidos; al tratarse de un corpus histórico concreto, el vocabulario y la caligrafía fuera del dominio Pinkas pueden producir errores sistemáticos.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento ni tareas conversacionales.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene verificar la licencia del corpus Pinkas (CC-BY-4.0) para los datos derivados.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta): no hay evidencia externa de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k6p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; no se proporciona URL directa en la información disponible)

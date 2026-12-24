# cyttic/exp42-crnn-real-aug-f1k12p-seed44

## Resumen

`exp42-crnn-real-aug-f1k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, orientado a la lectura de líneas manuscritas históricas del corpus Pinkas. Lo publica el usuario `cyttic` dentro de una serie experimental denominada "Pinkas pilot (exp42)", cuyo objetivo es evaluar el entrenamiento y ajuste fino de lectores CTC sobre transcripciones de documentos manuscritos reales.

El modelo se ha entrenado desde cero (finetune from scratch) con la semilla 44 sobre 374 líneas reales de Pinkas procedentes de 12 páginas adaptadas, aplicando aumentación de datos en tiempo de entrenamiento (rotación de tipo A1 con fold 1). Con aproximadamente 5,33 millones de parámetros, un tamaño de repositorio de 0,0 GB y pesos en formato safetensors, es un modelo ligero pensado para experimentación en reconocimiento de escritura manuscrita y no para uso general.

Su relevancia es acotada: se trata de un experimento aislado con métricas de desarrollo (CER 0,1293 y WER 0,4290 sobre 3 páginas y 108 líneas con estirado de contraste y decodificación voraz) y una licencia restrictiva CC-BY-NC-SA-4.0, que impide el uso comercial. No hay pipeline declarado en el Hub ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imágenes: una etapa convolucional que extrae características visuales de la imagen de la línea manuscrita, seguida de una etapa recurrente y una cabeza de salida con pérdida CTC, lo que permite alinear secuencias de caracteres de longitud variable sin segmentación previa por carácter. El modelo se ha inicializado y ajustado "from scratch" (sin partir de un checkpoint previo), con la semilla 44.

El entrenamiento emplea 374 líneas reales del corpus Pinkas repartidas en 12 páginas adaptadas. La aumentación en tiempo de entrenamiento está activada (`exp42_pinkas/pinkas_augment.py`) e incluye rotación A1 con fold 1. Las páginas reservadas para evaluación (held-out) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documenta en la información disponible el número de épocas, la tasa de aprendizaje ni la composición detallada del conjunto de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea sobre imágenes del corpus Pinkas mediante CTC.
- Decodificación voraz (greedy) de las secuencias de caracteres predichas.
- Evaluación sobre conjunto de desarrollo con métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Aumentación de datos integrada en el flujo de entrenamiento (rotación A1, fold 1).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general fuera del OCR ni capacidades de audio.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Transcripción experimental de líneas manuscritas históricas: el modelo puede procesar recortes de líneas de páginas Pinkas y devolver la secuencia de caracteres predicha por CTC, útil para prototipos de digitalización de archivos.
- Investigación en reconocimiento de escritura manuscrita: sirve como línea base reproducible (semilla 44, aumentación A1 fold 1) para comparar técnicas de aumentación o cambios de arquitectura CRNN.
- Evaluación de pipelines de OCR con métricas CER/WER: al incluir `dev_predictions.tsv` y `results.json`, permite reproducir el cálculo de CER y WER sobre las 3 páginas de desarrollo.
- Estudio de robustez frente a rotación: el uso de rotación A1 con fold 1 facilita analizar el impacto de la aumentación geométrica en el reconocimiento de manuscritos.
- Integración en flujos de preprocesado documental: puede combinarse con segmentación de líneas y estirado de contraste para experimentar con cadenas completas de digitalización.
- Docencia y formación en OCR: el tamaño reducido (5,33 M de parámetros) y el formato safetensors lo hacen manejable para demostraciones académicas de entrenamiento CRNN+CTC.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0.1293 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0.4290 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 M de parámetros en safetensors, el modelo es muy pequeño y previsiblemente cabe en cualquier GPU consumer, aunque no se documenta el presupuesto exacto en bytes.
- GPU recomendadas: no disponible; al ser un modelo de 5,33 M de parámetros, no requiere aceleradores de datacenter como A100 o H100, y se espera que funcione en GPUs consumer (RTX 4090, RTX 3090 y gamas inferiores), aunque no se especifica.
- Cabe en GPU consumer: sí, por tamaño de parámetros (5,33 M), si bien no se ha verificado en la documentación.
- Opciones de despliegue: no disponible; no se menciona vLLM, llama.cpp, Ollama ni TGI, y el modelo no es un modelo de lenguaje, por lo que estas herramientas no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR CRNN+CTC sobre manuscritos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir igual las obras derivadas; no es apta para producción comercial.
- Entrenamiento muy limitado: solo 374 líneas reales de 12 páginas, lo que implica un riesgo alto de sobreajuste y de baja generalización a otros dominios manuscritos.
- Métricas pobres en desarrollo: CER 0,1293 y WER 0,4290 indican que aproximadamente 1 de cada 8 caracteres y 4 de cada 10 palabras se predicen incorrectamente.
- Evaluación con estirado de contraste y decodificación voraz: los resultados dependen del preprocesado; sin ese preprocesado el rendimiento puede degradarse.
- Idiomas no especificados: no hay garantía de soporte de un conjunto concreto de idiomas ni de alfabetos.
- Sesgos conocidos: no documentados; al entrenar sobre un corpus histórico concreto (Pinkas), el modelo puede reflejar las peculiaridades de esas páginas y no de manuscritos generales.
- Riesgo de alucinación de caracteres: inherente a CTC con vocabulario acotado, pero no cuantificado en la documentación.
- Pipeline no declarado en el Hub: la integración automática con frameworks estándar no está garantizada.
- Repositorio de tamaño 0.0 GB en metadatos del Hub: puede indicar que los pesos no están materializados o que el tamaño se redondea a cero; conviene verificar antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la información disponible; la model card indica Zenodo 2019 con licencia CC-BY-4.0.
- Repositorio o paper adicionales: no disponible.

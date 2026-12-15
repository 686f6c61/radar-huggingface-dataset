# cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-f1k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco de su proyecto "exp42" (piloto Pinkas). No es un modelo de lenguaje: está especializado en la lectura de líneas de texto manuscrito hebreo procedente del dataset Pinkas (manuscritos históricos de registro comunitario judío). El modelo se ha obtenido mediante fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43 sobre 374 líneas reales de 12 páginas adaptadas del corpus Pinkas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: transcribir líneas de manuscrito hebreo con un CER de 0.1157 y un WER de 0.3737 en su conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy). Su relevancia es acotada: sirve como referencia reproducible para experimentos de OCR histórico en hebreo, pero no tiene capacidades de propósito general ni datos de despliegue público más allá del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico: extracción de características con capas convolucionales, modelado secuencial con capas recurrentes y salida mediante Connectionist Temporal Classification (CTC) para alinear secuencias de caracteres sin segmentación previa. El checkpoint parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta durante 374 líneas reales extraídas de 12 páginas adaptadas del corpus Pinkas, con semilla 43.

El entrenamiento incorpora aumento de datos en tiempo de ejecución (`exp42_pinkas/pinkas_augment.py`), concretamente una rotación A1 en el pliegue 1. Las páginas reservadas para validación son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo (3 páginas, 108 líneas) se evaluó con estiramiento de contraste y decodificación greedy. No se documentan detalles sobre número de épocas, optimizador, tasa de aprendizaje ni composición completa del dataset de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea mediante decodificación CTC.
- Transcripción de líneas procedentes de páginas del corpus Pinkas (manuscritos históricos).
- Aumento de datos de rotación aplicado solo en entrenamiento, no como capacidad de inferencia.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general ni capacidades multilingües documentadas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Digitalización de registros comunitarios históricos en hebreo: el modelo transcribe líneas manuscritas del corpus Pinkas con un CER de 0.1157 en desarrollo, adecuado para proyectos de preservación documental donde se acepta revisión humana posterior.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla 43, checkpoint padre identificado) para comparar estrategias de aumento de datos como la rotación A1.
- Etiquetado asistido de corpus manuscritos: las predicciones del modelo (`dev_predictions.tsv`) pueden usarse como preanotación para acelerar la transcripción manual de nuevas páginas.
- Experimentos de fine-tuning sobre dominios relacionados: al ser un CRNN compacto de ~5,3 M de parámetros, es viable reentrenarlo en GPUs de gama media con presupuestos limitados.
- Evaluación de métricas CER/WER en pipelines de OCR: el repositorio incluye `results.json` y predicciones de desarrollo, lo que facilita integrarlo como componente de referencia en comparativas internas.
- Prototipado de lectura de líneas en documentos con contraste variable: el modelo se evaluó con estiramiento de contraste, por lo que es razonable usarlo en escenarios de manuscritos con iluminación desigual tras preprocesado similar.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1157 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0.3737 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el modelo es muy pequeño y previsiblemente cabe en cualquier GPU consumer, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por tamaño, aunque no se documenta.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repo solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de OCR manuscrito hebreo ni resultados de terceros. El único punto de referencia explícito es el checkpoint padre `cyttic/optionb-crnn-hhdonly-aug-s42`, del que este modelo es un fine-tuning, pero no se aportan métricas del padre para comparar.

## Limitaciones y advertencias

- Entrenado sobre un conjunto muy reducido (374 líneas de 12 páginas adaptadas), lo que limita su generalización a otras manos, épocas o dominios documentales.
- El WER de 0.3737 en desarrollo es alto, por lo que la salida requiere revisión humana en producción.
- No hay información sobre sesgos; al tratarse de un OCR de manuscrito hebreo histórico, los sesgos estarían ligados a la distribución del corpus Pinkas.
- Riesgo de alucinación de caracteres inherente a la decodificación CTC en líneas con mala calidad de imagen; no se documenta ningún mecanismo de confianza.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento Pinkas es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene verificar obligaciones de atribución si se redistribuyen derivados.
- No se documentan idiomas soportados oficialmente; asumir hebreo manuscrito exclusivamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni soporte.
- No se especifican requisitos de preprocesado (estiramiento de contraste) en la model card más allá de la mención en la evaluación; usarlo sin ese preprocesado puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed43
- Checkpoint padre: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019.

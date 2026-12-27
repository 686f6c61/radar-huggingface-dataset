# cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed44

## Resumen

`exp42-crnn-real-aug-pinkasadapt-cap400-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino entrenado desde cero (seed 44) sobre 564 líneas reales procedentes de 18 páginas del conjunto de datos Pinkas, con aumento de datos activado durante el entrenamiento.

El modelo resuelve la tarea de lectura de texto manuscrito histórico (manuscritos Pinkas, habituales en archivos comunitarios judíos europeos). Su relevancia radica en que documenta un intento reproducible de lectura automática de manuscritos con recursos limitados: apenas 5,3 millones de parámetros y 18 páginas de entrenamiento. Los resultados publicados en la model card son muy pobres (CER 0,9936 y WER 1,0000 en 3 páginas de desarrollo), lo que sugiere que el experimento no converge hacia una lectura útil, pero sirve como referencia negativa y como base para futuros ajustes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión/OCR, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN clásica: extractor convolucional de características sobre la imagen de la línea de texto, capas recurrentes para modelar la secuencia y cabeza de salida con pérdida CTC. No se especifica el número de capas convolucionales ni el tipo de celda recurrente (LSTM o GRU) en la información disponible.

El entrenamiento se realizó desde cero (sin pesos preentrenados) con la semilla 44, sobre 564 líneas reales extraídas de 18 páginas adaptadas del corpus Pinkas. Se activó aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. La validación se hizo sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se menciona uso de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR a nivel de línea).
- Decodificación CTC con salida greedy.
- Aumento de datos integrado en el pipeline de entrenamiento (no como capacidad de inferencia).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingües: no disponibles (el corpus Pinkas contiene manuscritos históricos, pero no se detallan idiomas).

## Casos de uso

- Investigación en OCR de manuscritos históricos: el modelo sirve como línea base reproducible para comparar estrategias de aumento de datos y ajuste fino sobre corpus Pinkas con pocos datos.
- Reproducción de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar el pipeline completo y detectar por qué el modelo no converge.
- Estudio de fallos en CRNN con datos escasos: los resultados (CER ~1,0) son útiles para analizar límites de aprendizaje con 564 líneas y sin preentrenamiento.
- Punto de partida para ajuste fino: puede servir como inicialización para experimentos posteriores con más datos o con modelos preentrenados de visión.
- Evaluación de métricas CTC: útil para validar implementaciones propias de CER/WER y decodificación greedy frente a una referencia pública.
- Docencia y formación: ejemplo didáctico de pipeline OCR completo (imagen, CRNN, CTC, métricas) con artefactos públicos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,9936 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 1,0000 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32 para 5,3 millones de parámetros; el cuello de botella es la memoria de la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe en cualquier GPU consumer y en Raspberry Pi o similares para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (safetensors); no se documenta exportación a ONNX, GGUF, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-pinkasadapt-cap400-seed44 | 5,3 M | no aplica | CER 0,9936 (dev) | MIT | Hugging Face |
| CRNN original (Shi et al., 2015) | ~8 M | no aplica | referencia académica | no disponible | implementaciones públicas |
| TrOCR (Microsoft) | 62-334 M | no aplica | estado del arte en manuscrito | MIT | Hugging Face |
| Kraken / OCRopus | variable | no aplica | orientado a manuscritos históricos | Apache-2.0 | repositorios públicos |

Los datos de benchmarks de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER 0,9936 y WER 1,0000 indican que el modelo no produce lecturas útiles en el conjunto de desarrollo.
- Entrenado con solo 18 páginas (564 líneas), lo que limita gravemente la generalización.
- Aumento de datos activado en entrenamiento, pero no se detalla su efecto; los resultados sugieren que no compensa la escasez de datos.
- No se especifican idiomas, alfabetos ni dominios de aplicación; el corpus Pinkas contiene manuscritos históricos en hebreo y otras lenguas, pero no se confirma.
- Riesgo de alucinación textual: en OCR con CTC, salidas inestables pueden producir transcripciones plausibles pero incorrectas.
- Licencia MIT permite uso comercial, pero el corpus Pinkas (CC-BY-4.0) exige atribución si se redistribuye.
- No se documentan sesgos, ni evaluación fuera del conjunto de desarrollo, ni pruebas en producción.
- No hay información sobre cuantización, exportación a formatos de despliegue ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL exacta)
- Paper CRNN (Shi, Bai, Yao, 2015): no disponible en la información proporcionada.

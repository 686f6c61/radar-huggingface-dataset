# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k` es un lector de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del "Pinkas pilot" (experimento 42, ejecución `read_f1_pre_s42`). Su propósito es transcribir texto manuscrito hebreo presente en el corpus histórico Pinkas a partir de glifos sintéticos generados con la metodología PinkasGlyph.

El modelo se entrena desde cero sobre un conjunto sintético de 50.000 muestras (`cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k`), aplicando aumento de datos durante el entrenamiento (rotación A1, plegado 1). En la partición de desarrollo de 3 páginas (108 líneas), con contraste estirado y decodificación voraz, obtiene un CER de 0,2290 y un WER de 0,6903.

Con 5.329.926 parámetros, es un modelo compacto orientado a la lectura de líneas manuscritas, no un modelo de lenguaje generativo pese al sufijo "llmgen" en el nombre. Su relevancia radica en que es un experimento reproducible y abierto (licencia MIT para el modelo; CC-BY-4.0 para los datos Pinkas) que explora la transferencia de glifos sintéticos generados por modelos de lenguaje a la transcripción de manuscritos históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (orientado a texto manuscrito hebreo según el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC para lectura de líneas de texto: una parte convolucional extrae características visuales y una parte recurrente modela la secuencia antes de la decodificación CTC. Se ha entrenado desde cero (`pretrain from scratch`) con semilla 42 sobre un conjunto sintético de glifos PinkasGlyph de 50.000 muestras, generadas mediante modelos de lenguaje según indica el nombre del dataset (`llmgen`).

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), concretamente dos aumentos independientes: rotación A1 y plegado 1 (`rotation fold 1`). Se reservaron como páginas de retención (`held-out pages`) las siguientes: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documentan en la información disponible detalles sobre el número total de tokens de texto, la composición exacta del conjunto sintético ni el uso de técnicas de refuerzo como RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito (OCR) a nivel de línea mediante decodificación CTC.
- Transcripción de glifos hebreos procedentes del corpus Pinkas (según el origen de los datos de entrenamiento).
- Lectura de líneas con contraste estirado y decodificación voraz, condición reportada en la evaluación de desarrollo.
- No está documentado soporte de tool calling ni function calling.
- No está documentado soporte de agentes ni razonamiento multi-paso.
- No está documentado soporte multilingüe explícito.
- No se documentan capacidades de visión general, audio ni modo "thinking".

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede transcribir líneas de documentos del corpus Pinkas para facilitar su consulta y preservación, dado que se ha entrenado específicamente sobre glifos derivados de ese corpus.
- Procesamiento por lotes de glifos sintéticos: puede emplearse para validar pipelines de lectura sobre glifos generados por modelos de lenguaje, verificando la calidad de la transcripción automática en conjuntos de 50.000 muestras como el utilizado en el entrenamiento.
- Investigación en OCR de bajo recurso: al ser un CRNN de 5,3 M de parámetros con pesos en safetensors y licencia MIT, sirve como línea base reproducible para comparar estrategias de aumento de datos (rotación, plegado) en la lectura de escritura histórica.
- Análisis de errores en transcripción: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que permite auditar las predicciones sobre las 3 páginas de desarrollo (108 líneas) y analizar patrones de error CTC antes de desplegar el modelo en otros conjuntos.
- Servicio de línea para archivos: puede integrarse en un flujo que recorta líneas de un escaneo y las pasa al modelo para obtener transcripciones con CER en torno a 0,2290 en condiciones similares a las de desarrollo.
- Evaluación de transferencia sintético-a-real: puede usarse para medir cuánto rendimiento se conserva al pasar de glifos sintéticos a páginas reales de Pinkas retenidas (`held-out pages`), informando decisiones sobre la conveniencia de generar más datos sintéticos.

## Benchmarks y rendimiento

| Partición | Configuración | Métrica | Valor |
|---|---|---|---|
| Desarrollo (3 páginas, 108 líneas) | Contraste estirado, decodificación voraz | CER | 0,2290 |
| Desarrollo (3 páginas, 108 líneas) | Contraste estirado, decodificación voraz | WER | 0,6903 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo es un lector OCR y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 5,3 M de parámetros en safetensors el modelo es muy pequeño y debería caber holgadamente en cualquier GPU con unos pocos cientos de MB de VRAM, pero no se aporta cifra medida.
- GPU recomendadas: no disponibles por parte del autor; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente, por el tamaño de pesos (5,3 M de parámetros); no se documenta el requisito mínimo real.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN con salida CTC, el despliegue dependerá del código de inferencia del propio experimento, no incluido en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR o CRNN.

## Limitaciones y advertencias

- El sufijo "llmgen" del nombre apunta a que los datos de entrenamiento proceden de glifos generados con modelos de lenguaje, no de texto manuscrito real; el despliegue en manuscritos reales requiere validar la transferencia.
- Los resultados reportados proceden de una partición de desarrollo muy pequeña (3 páginas, 108 líneas) con contraste estirado y decodificación voraz, por lo que la varianza de la estimación puedo ser considerable.
- El WER de 0,6903 indica un error elevado por palabra, mayor que el CER; la métrica debe considerarse antes de usar el modelo en producción.
- No consta evaluación con beam search u otras estrategias de decodificación más allá de la voraz.
- No se informa de sesgos conocidos ni de idiomas soportados oficialmente; el alcance se infiere del corpus Pinkas (hebreo manuscrito).
- La licencia del modelo es MIT (permite uso comercial), pero los datos Pinkas son CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) y requieren atribución.
- No se documenta la etiqueta `pipeline` en el Hub ni ejemplos de uso; la integración en producción requerirá código de inferencia propio.
- Riesgo de alucinación: al ser una arquitectura CTC de reconocimiento, no genera texto libre, pero sí puede insertar o suprimir caracteres erróneamente en pasajes ilegibles, produciendo transcripciones aparentemente plausibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k
- Dataset sintético: `cyttic/heb-pinkasglyph-cleanread-f1k3p-llmgen-50k` (referenciado en la model card)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- No se han encontrado en el material proporcionado enlaces adicionales a papers, blogs, repositorios de código o demostraciones.

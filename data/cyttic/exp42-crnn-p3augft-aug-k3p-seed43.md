# cyttic/exp42-crnn-p3augft-aug-k3p-seed43

## Resumen

exp42-crnn-p3augft-aug-k3p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el autor cyttic dentro de una línea de experimentos denominada "exp42", orientada al reconocimiento de texto en manuscritos históricos hebreos del corpus Pinkas. Se trata de un modelo de tipo CRNN (red convolucional recurrente) con decodificación CTC, afinado a partir de un checkpoint previo del mismo autor (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) sobre 83 líneas reales del Pinkas Dataset.

El modelo es de escala muy reducida: 5.329.926 parámetros en formato safetensors, lo que lo sitúa en el rango de modelos ligeros entrenables y desplegables en CPU o GPU de gama baja. Su relevancia es acotada y de investigación: no es un modelo de lenguaje generativo ni un asistente conversacional, sino un lector de líneas de manuscrito especializado en un dominio muy concreto (escritura hebrea histórica del corpus Pinkas).

No se dispone de información sobre arquitectura detallada más allá de la designación CRNN-CTC, ni sobre el número de tokens de entrenamiento, composición del dataset o técnicas de alineación. La model card reporta métricas de validación en 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy): CER 0,1710 y WER 0,5207.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo histórico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia y una cabeza CTC produce la transcripción sin necesidad de alineación carácter a carácter. La model card no detalla el número de capas, el tamaño de los filtros ni el tipo de celda recurrente (LSTM/GRU), por lo que estos datos deben considerarse no disponibles.

El entrenamiento consiste en un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` sobre 83 líneas reales de 3 páginas de adaptación del Pinkas Dataset, con semilla 43 y aumento de datos activado en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifica el número de épocas, la tasa de aprendizaje ni la composición exacta del conjunto de preentrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) sobre imágenes de líneas de manuscritos hebreos históricos del corpus Pinkas.
- Transcripción a nivel de línea con decodificación CTC greedy.
- Robustez parcial a variaciones de contraste, gracias al preprocesado de contraste estirado empleado en la evaluación.
- Aumento de datos en entrenamiento para mejorar la generalización sobre un conjunto de adaptación muy pequeño (83 líneas).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües documentadas ni de modo thinking, visión general, audio u otras modalidades.

## Casos de uso

- Digitalización asistida de manuscritos hebreos históricos: el modelo puede transcribir líneas segmentadas del corpus Pinkas como paso previo a la revisión humana, reduciendo el esfuerzo de tecleado en proyectos de humanidades digitales.
- Investigación en HWR de bajo recurso: sirve como punto de partida para experimentos de fine-tuning con pocas líneas anotadas, dado su tamaño reducido y su licencia MIT.
- Evaluación de técnicas de aumento de datos: el checkpoint permite reproducir y comparar el efecto del aumento (`pinkas_augment.py`) frente a variantes sin aumento del mismo autor.
- Prototipado en entornos con hardware limitado: con 5,3 M de parámetros cabe en CPU y en GPU de gama baja, lo que facilita pruebas rápidas sin infraestructura dedicada.
- Baseline para comparativas de CER/WER: sus métricas de desarrollo (CER 0,1710, WER 0,5207) pueden usarse como referencia en experimentos de reconocimiento sobre el mismo corpus.
- Pipeline de transcripción por líneas en archivos: integrable como componente de un sistema mayor que segmente páginas en líneas y delegue la transcripción a este modelo.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1710 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,5207 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 5,3 M de parámetros; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo es viable en GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo y en CPU sin problemas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN-CTC, requeriría un runtime de inferencia de visión propio (por ejemplo, PyTorch con el código del autor, no incluido en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN-CTC para manuscrito hebreo histórico) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- El conjunto de adaptación es muy pequeño (83 líneas de 3 páginas), lo que limita la generalización a otras manos, épocas o estilos caligráficos.
- El WER de 0,5207 en desarrollo indica una tasa de error por palabra elevada; el modelo no es apto para transcripción sin revisión humana.
- Las métricas se obtuvieron con preprocesado específico (contraste estirado) y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- No se documentan sesgos, pero al entrenarse sobre un corpus histórico concreto puede heredar las particularidades ortográficas y léxicas de ese corpus.
- Riesgo de alucinación de caracteres inherente a la decodificación CTC en regiones de imagen ambiguas.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento del Pinkas Dataset están bajo CC-BY-4.0, lo que puede imponer condiciones de atribución sobre los derivados.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no opera sobre texto sino sobre imágenes de líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.

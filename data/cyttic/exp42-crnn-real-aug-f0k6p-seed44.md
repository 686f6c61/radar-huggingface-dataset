# cyttic/exp42-crnn-real-aug-f0k6p-seed44

## Resumen

`exp42-crnn-real-aug-f0k6p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un experimento concreto ("exp42") del proyecto piloto Pinkas, entrenado desde cero (finetune from scratch) con semilla 44 sobre 190 líneas reales procedentes de 6 páginas del dataset Pinkas.

El modelo está orientado al reconocimiento de texto manuscrito histórico en alfabeto hebreo, dado que el corpus Pinkas proviene de registros comunitarios históricos judíos recopilados por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). Con 5.329.926 parámetros en pesos completos y un repositorio de tamaño prácticamente nulo en el Hub, es un modelo ligero, de nicho y experimental, no un modelo de propósito general.

Su relevancia es limitada fuera del contexto de investigación en HTR (Handwritten Text Recognition) histórico. Destaca por la transparencia metodológica del autor: publica páginas de validación excluidas del entrenamiento, aplica aumento de datos (rotación, pliegue A1) y reporta métricas de desarrollo (CER 0,1935, WER 0,5760 sobre 108 líneas de 3 páginas). No obstante, el rendimiento es todavía bajo para uso en producción (WER superior al 57 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión-secuencia, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el corpus de entrenamiento es manuscrito hebreo histórico del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica: capas convolucionales para extraer características visuales de la imagen de línea de texto, seguidas de capas recurrentes (habitualmente LSTM o GRU bidireccionales) que modelan la secuencia, y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El run se identifica como `crnn_f0k6p_real_aug_s44`, indicando CRNN, semilla 44 y entrenamiento con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`.

El entrenamiento parte de cero (from scratch) sobre 190 líneas reales extraídas de 6 páginas del dataset Pinkas. Se aplica aumento de datos con rotación (pliegue A1 rotación). Las páginas retenidas como held-out son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. El conjunto de desarrollo comprende 3 páginas y 108 líneas con contraste estirado y decodificación greedy. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO, algo por otra parte poco habitual en modelos HTR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del dominio Pinkas (manuscrito hebreo histórico).
- Decodificación CTC greedy para secuencias de caracteres sin segmentación previa.
- Procesamiento con aumento de datos en entrenamiento (rotación), que puede mejorar la robustez frente a líneas inclinadas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión general fuera de la tarea HTR.
- No consta soporte de tool calling, function calling ni uso como agente.
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es de un único dominio lingüístico.

## Casos de uso

- Digitalización de registros históricos comunitarios: el modelo puede transcribir líneas manuscritas de un corpus tipo Pinkas como paso previo a la indexación y búsqueda documental en archivos.
- Investigación en HTR histórico: sirve como punto de partida reproducible (semilla 44, páginas held-out publicadas) para comparar arquitecturas CRNN frente a modelos transformer en HTR de alfabetos históricos.
- Generación de transcripciones preliminares para revisión humana: con CER de 0,1935 en desarrollo, la salida puede usarse como borrador asistido en flujos de transcripción crowdsourced.
- Evaluación de técnicas de aumento de datos: el run documenta explícitamente el uso de rotación y permiso de experimentación con semillas, lo que facilita estudios de ablación sobre aumento de datos en reconocimiento de líneas.
- Desarrollo de pipelines ligeros de OCR on-premise: con ~5,3 millones de parámetros, el modelo es adecuado para prototipos en entornos con recursos limitados donde no se requiere precisión de producción.
- Base educativa y de referencia para implementar CRNN + CTC en PyTorch/Hugging Face: el repositorio incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento, útiles para reproducir el flujo completo.

## Benchmarks y rendimiento

El autor reporta métricas únicamente sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev (108 líneas, 3 páginas) | 0,1935 | 0,5760 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 dado el tamaño de 5,3 millones de parámetros (aprox. 20 MB en FP32, 10 MB en FP16). La memoria real vendrá determinada sobre todo por el tamaño de las imágenes de línea de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; CPU también es viable por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors publicado en el Hub, puede cargarse con `transformers`/`safetensors` o con un script propio de PyTorch que implemente el CRNN. Alternativas como llama.cpp, Ollama, vLLM o TGI no aplican para este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la model card ni de resultados de benchmarks cruzados. Los modelos públicos de HTR histórico (por ejemplo, redes CRNN o transformer entrenadas sobre datasets como Bentham, IAM o el propio Pinkas) no se citan en la ficha del autor.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k6p-seed44 | 5,33 M | No disponible | CER 0,1935 / WER 0,5760 (dev) | MIT | Hugging Face |
| Alternativas HTR históricas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento bajo para producción: WER de 0,5760 implica que más de la mitad de las palabras se reconocen con errores en el conjunto de desarrollo, por lo que la salida exige revisión humana sistemática.
- Entrenamiento con solo 190 líneas reales de 6 páginas: el modelo tiene una capacidad de generalización muy limitada y está fuertemente sesgado al dominio específico Pinkas.
- No está documentada la composición del alfabeto ni el idioma exacto soportado en la ficha; se infiere hebreo histórico por el origen del corpus Pinkas.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas, especialmente en líneas con degradación, manchas o escritura cursiva.
- Licencia MIT: permite uso comercial y modificación, pero el modelo deriva de datos con licencia CC-BY-4.0 (Pinkas Dataset, Zenodo 2019), por lo que conviene mantener la atribución correspondiente en trabajos derivados.
- Modelo experimental (etiqueta "pilot", run concreto con semilla 44): no cuenta con pipeline declarado en el Hub, ni descargas ni likes, y su tarjeta no documenta tokenizador, preprocesado de imagen ni formato de entrada exacto.
- No apto para aplicaciones de reconocimiento de texto generalista fuera del dominio manuscrito histórico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k6p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa en la información disponible)
- Repositorio de datos y scripts mencionado en la model card: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL en la información disponible)

# cyttic/exp42-crnn-real-aug-f0k3p-seed43

## Resumen

`exp42-crnn-real-aug-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` dentro de una serie experimental denominada "Pinkas pilot (exp42)". El modelo está especializado en la lectura de líneas de texto manuscrito del conjunto de datos Pinkas (documentos históricos hebreos), un dominio de nicho con escritura manuscrita compleja y de gran valor para proyectos de humanidades digitales.

El modelo se entrenó desde cero con la semilla 43 sobre 108 líneas reales procedentes de tres páginas de adaptación, aplicando aumentación de datos en tiempo de entrenamiento (`pinkas_augment.py`) y una rotación A1 en el pliegue 0. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: la transcripción de líneas manuscritas, no un modelo de lenguaje generalista.

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 0 descargas y 0 "likes" en el Hub, pensado para validar una configuración de entrenamiento concreta (CRNN + CTC + aumentación) sobre el corpus Pinkas, más que para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (convolutional recurrent neural network) con cabeza de decodificación CTC, un esquema clásico en OCR de líneas de texto manuscrito: capas convolucionales para extraer características visuales de la imagen de la línea, seguidas de capas recurrentes que modelan la secuencia de caracteres y una salida CTC que evita la necesidad de alineación carácter a carácter durante el entrenamiento. El modelo se entrenó desde cero ("finetune from scratch") con la semilla 43.

El entrenamiento utilizó 108 líneas reales de tres páginas de adaptación del corpus Pinkas, con aumentación de datos activada (`exp42_pinkas/pinkas_augment.py`) y una rotación A1 en el pliegue 0. Las páginas de validación retenidas fueron `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) alcanzó un CER de 0,2413 y un WER de 0,6665. No se documenta el número total de tokens ni la composición completa del dataset más allá de estas páginas, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito por líneas sobre imágenes del corpus Pinkas (documentos históricos hebreos).
- Decodificación CTC con estrategia greedy en la evaluación de desarrollo.
- Aumentación de datos integrada en el pipeline de entrenamiento (rotación A1, contraste estirado).
- No es un modelo de lenguaje: no genera texto libre, no razona, no escribe código ni resuelve matemáticas.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingües documentadas; el dominio es el manuscrito hebreo del corpus Pinkas.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo recibe una imagen de línea y devuelve la secuencia de caracteres mediante decodificación CTC, adecuado para digitalizar documentos históricos hebreos del proyecto Pinkas.
- Investigación en OCR manuscrito: sirve como línea base experimental para comparar configuraciones de aumentación (rotación A1, contraste estirado) y semillas de entrenamiento sobre el mismo corpus.
- Validación de pipelines de preprocesado: al estar entrenado con contraste estirado y aumentación, permite evaluar cómo afectan distintas transformaciones de imagen al CER y al WER en manuscrito histórico.
- Humanidades digitales: apoyo a la transcripción asistida de registros históricos hebreos, donde un CER de ~0,24 puede servir como primera pasada que un revisor humano corrige.
- Reproducibilidad de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir y auditar la configuración `crnn_f0k3p_real_aug_s43`.
- Estudio de modelos compactos: con 5,3 M de parámetros, es útil para analizar el compromiso entre tamaño, aumentación y precisión en OCR de líneas manuscritas.
- Detección de errores sistemáticos: el archivo `dev_predictions.tsv` permite analizar patrones de confusión carácter a carácter en las páginas de desarrollo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2413 |
| WER (dev) | 0,6665 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje generalista sino un OCR de líneas manuscritas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros en safetensors, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se documenta el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (5,3 M), aunque no se especifica el framework de inferencia.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a CRNN de OCR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de categoría, el propio corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0) sirve de base para otros trabajos de OCR manuscrito hebreo, pero no se dispone de métricas de esos modelos en la información proporcionada para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k3p-seed43 | 5.329.926 | no aplica (OCR por lineas) | CER 0,2413 / WER 0,6665 en dev | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| Alternativas de OCR manuscrito hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir igual, además de atribución; no es apta para productos comerciales sin permiso.
- Entrenado sobre solo 108 líneas reales de tres páginas de adaptación: el riesgo de sobreajuste y de generalización pobre a otras páginas o estilos de escritura es alto.
- CER de 0,2413 y WER de 0,6665 en desarrollo: el WER superior al 66 % indica que la salida requiere revisión humana sustancial en cualquier uso real.
- Sesgos conocidos: no documentados; al tratarse de un corpus histórico concreto, el modelo puede estar sesgado hacia el estilo de escritura y las condiciones de imagen de las páginas de entrenamiento.
- Riesgo de alucinación: en OCR, el equivalente son sustituciones y omisiones de caracteres; el CER y el WER elevados evidencian este riesgo.
- Limitaciones de idioma: no se documentan idiomas soportados; el dominio es el manuscrito hebreo del corpus Pinkas.
- Caveat para producción: modelo experimental con 0 descargas y 0 "likes", sin pipeline declarado en el Hub; no se recomienda su uso en producción sin validación adicional.
- La model card no documenta el framework de inferencia ni el formato de entrada exacto (dimensiones de imagen, normalización), lo que dificulta su integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.

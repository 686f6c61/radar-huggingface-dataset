# cyttic/exp42-crnn-p0augft-aug-k1p-seed43

## Resumen

`exp42-crnn-p0augft-aug-k1p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Forma parte de la serie experimental «exp42» (denominada «Pinkas pilot») y se ha obtenido mediante ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43, sobre 12 líneas reales del corpus Pinkas.

El modelo está especializado en la lectura de texto manuscrito histórico, concretamente de líneas procedentes del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Con 5.329.926 parámetros, es un modelo compacto orientado a investigación y experimentación en transcripción de manuscritos, no a un uso generalista de lenguaje. Su relevancia radica en servir como punto de partida reproducible para experimentos de OCR histórico con augmentation en tiempo de entrenamiento.

Los resultados publicados en la model card son modestos: sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) obtiene un CER de 0,4012 y un WER de 0,9290. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imagen: una columna convolucional extrae características visuales de la línea de texto, una capa recurrente modela la secuencia y una cabeza de salida con pérdida CTC permite alinear secuencia de imagen y transcripción sin segmentación explícita por carácter. El checkpoint se inicializa desde `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con 12 líneas reales del corpus Pinkas de una página de adaptación, con semilla 43.

El entrenamiento incluye augmentation activada (`exp42_pinkas/pinkas_augment.py`). No se dispone de información sobre el número total de tokens o muestras de entrenamiento, la composición completa del dataset ni el uso de técnicas de RLHF o DPO, que no aplican a un modelo de OCR. Los datos de origen son el *Pinkas Dataset* (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR/HWR) mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas.
- Procesamiento de imágenes con contraste estirado (según la configuración de evaluación publicada).
- Decodificación greedy sobre secuencias de salida.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo puede procesar líneas de imagen de documentos del corpus Pinkas y producir transcripciones mediante CTC, adecuado para proyectos de digitalización de archivos históricos.
- Investigación en OCR histórico: sirve como checkpoint base reproducible (semilla 43) para comparar el efecto de técnicas de augmentation en tiempo de entrenamiento sobre líneas manuscritas.
- Punto de partida para ajuste fino: al ser un modelo compacto de 5,3 M de parámetros, puede reentrenarse con relativa facilidad sobre subconjuntos específicos de manuscritos.
- Evaluación comparativa de pipelines CTC: permite medir CER y WER bajo configuraciones controladas (contraste estirado, decodificación greedy) frente a otros experimentos de la serie exp42.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite inferencia en CPU o GPU de gama baja para pruebas de concepto.
- Generación de datasets etiquetados asistida: las predicciones sobre líneas de desarrollo (`dev_predictions.tsv`) pueden usarse para análisis de errores y mejora iterativa de anotaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,4012 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |
| WER | 0,9290 | 3 paginas de dev, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 M de parámetros, el peso en fp32 ocupa aproximadamente 21 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; cualquier GPU con soporte para PyTorch es suficiente dada la escala del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: no disponible; al ser un checkpoint safetensors de CRNN, requeriría un script de inferencia propio con PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR/CRNN sobre manuscritos históricos) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Rendimiento bajo en la evaluación publicada: CER de 0,4012 y WER de 0,9290 sobre 108 líneas de desarrollo, lo que indica una tasa de error elevada para uso en producción.
- Entrenamiento muy limitado: solo 12 líneas reales del corpus Pinkas para el ajuste fino, lo que restringe la generalización.
- Sesgos conocidos: no disponible; el modelo está especializado en un corpus concreto (Pinkas) y puede degradarse fuera de ese dominio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero sí existe riesgo de transcripciones incorrectas por la naturaleza probabilística de la decodificación CTC.
- Limitaciones de contexto o idioma: no disponible; el modelo procesa líneas de imagen, no texto con ventana de contexto.
- Restricciones de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos comerciales sin permiso adicional.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB; se recomienda verificar la integridad de los artefactos antes de cualquier uso.
- Los datos de origen (Pinkas Dataset) tienen licencia CC-BY-4.0, distinta de la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k1p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible (referencia citada en la model card sin URL directa)

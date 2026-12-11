# MahziarHT/CNN-BiLSTM-cry-detector

## Resumen

CNN-BiLSTM Cry Detector es un clasificador de audio binario (llanto / no llanto) desarrollado por MahziarHT y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es una red neuronal convolucional recurrente que opera sobre espectrogramas log-mel de 80 bandas para detectar la presencia de llanto infantil en ventanas de audio de 7 segundos. La arquitectura deriva de DeepInfant (Skytells AI Research, Apache-2.0), pero ha sido reentrenada desde cero sobre el corpus donate-a-cry y clases complementarias de ruido.

El modelo se distribuye en formato ONNX en dos precisiones de la misma red: `model_int8.onnx` (20,0 MB, cuantizado a INT8) y `model_fp32.onnx` (75,6 MB, precisión completa). Su relevancia radica en el protocolo de evaluación: split subject-wise (ningún bebé o fuente aparece en ambos lados), eliminación de duplicados, tres semillas y test tocado una sola vez, además de una exportación INT8 validada numéricamente (99,3% de acuerdo en argmax y diferencia máxima de logits de 3,3e-06 frente al modelo PyTorch original).

El caso de uso principal es la detección de llanto en dispositivos embebidos y sistemas de vigilancia doméstica, con una latencia de 23,6 ms por ventana de 7 segundos en CPU de escritorio para la versión INT8. No debe confundirse con un dispositivo médico: el autor lo define explícitamente como herramienta de estudio y apoyo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiLSTM sobre espectrogramas log-mel de 80 bandas |
| Parametros totales | no disponible (pesos de 20,0 MB en INT8 y 75,6 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 7 segundos (procesamiento por ventanas deslizantes) |
| Tipos de cuantizacion | INT8 y FP32 |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

La red combina capas convolucionales para extraer patrones locales del espectrograma log-mel con una capa BiLSTM que modela la evolución temporal de la señal a lo largo de la ventana de 7 segundos. La receta mel está documentada en `labels.json`: 80 bandas, escala logarítmica natural, `fmax=8000`, `htk=False` y estandarización por fichero. La inferencia se realiza mediante ventanas deslizantes y se agrega la probabilidad de llanto como media de las ventanas.

El entrenamiento parte de cero (no es un fine-tuning de DeepInfant) sobre el corpus donate-a-cry (ODbL 1.0/DbCL 1.0), UrbanSound8K para la clase de ruido y otras fuentes complementarias detalladas en el fichero `NOTICE`. La evaluación emplea un split subject-wise con eliminación de duplicados para evitar fuga de información entre entrenamiento y test. La cuantización INT8 se validó comparando la salida ONNX con el modelo PyTorch original, con un 99,3% de coincidencia en el argmax.

## Capacidades

- Clasificación binaria de audio: distingue llanto infantil de no llanto en ventanas de 7 segundos.
- Detección con umbral de alarma configurable (por defecto 0,6) orientada a sistemas de aviso.
- Clasificación de tipo de llanto en 6 clases (belly_pain, burping, cold_hot, discomfort, hungry, noise), marcada como solo para investigación.
- Procesamiento por ventanas deslizantes para audio continuo (modo fichero y streaming de micrófono vía CLI en el repositorio GitHub).
- Despliegue en dispositivos embebidos gracias a la versión INT8 de 20 MB.
- Inferencia multiplataforma mediante ONNX Runtime.

## Casos de uso

- Vigilancia doméstica de bebés: el detector puede alimentar un sistema de alarma que avise al cuidador cuando la probabilidad de llanto supera el umbral de 0,6, con una sensibilidad del 97,3% y una tasa de falsas alarmas del 6,8% documentadas.
- Dispositivos embebidos tipo Raspberry Pi: la versión INT8 de 20 MB y la latencia de 23,6 ms por ventana permiten ejecución en CPU de bajo consumo, aunque la validación en dispositivo es trabajo futuro según el autor.
- Monitorización de guarderías o entornos de cuidado infantil: procesamiento de audio continuo por ventanas deslizantes para registrar episodios de llanto y su duración.
- Filtrado y etiquetado de datasets de audio: uso del clasificador para preetiquetar grandes volúmenes de grabaciones con presencia o ausencia de llanto antes de una revisión manual.
- Investigación en análisis de llanto infantil: la clasificación de 6 tipos de llanto (43,2% de accuracy, baseline mayoritaria del 19,3%) sirve como punto de partida para estudiar la relación entre características acústicas y causas del llanto.
- Aplicaciones de bienestar familiar: integración en apps móviles o de escritorio que notifiquen al progenitor cuando se detecte llanto en una habitación, usando ONNX Runtime para inferencia local sin enviar audio a la nube.
- Sistemas de alerta en hogares con ruido de fondo: la inclusión de UrbanSound8K como clase negativa permite discriminar llanto de ruidos ambientales urbanos.

## Benchmarks y rendimiento

Resultados sobre el split de test subject-wise (177 clips), evaluado una sola vez:

| Metrica | Valor |
|---|---|
| Accuracy binaria (seed 42) | 88,7% |
| Macro-F1 binario (seed 42) | 88,6% |
| Accuracy binaria (seed 1) | 80,2% |
| Accuracy binaria (seed 2) | 71,2% |
| Media ± desviacion en 3 semillas | 80,0% ± 8,8 |
| Sensibilidad (recall en llantos reales, umbral 0,6) | 97,3% |
| Precision al alarmar | 91,1% |
| Tasa de falsas alarmas | 6,8% |
| Accuracy clasificacion 6 clases (seed 3) | 43,2% |
| Macro-F1 clasificacion 6 clases | 39,7% |
| Baseline mayoritaria (6 clases) | 19,3% |
| Acuerdo argmax INT8 vs PyTorch | 99,3% |
| Diferencia maxima de logits INT8 vs PyTorch | 3,3e-06 |
| Latencia CPU escritorio INT8 (ventana 7 s) | 23,6 ms |
| Latencia CPU escritorio FP32 (ventana 7 s) | 44,2 ms |
| Accuracy en export check (150 clips, INT8) | 90,0% |
| Accuracy en export check (150 clips, FP32) | 89,3% |

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo corre en CPU. En GPU, los 20 MB (INT8) o 75,6 MB (FP32) de pesos caben en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU moderna es sobredimensionada para este modelo. El caso objetivo es CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU.
- Opciones de despliegue: ONNX Runtime (principal), con CLI de fichero y streaming de micrófono en el repositorio GitHub.
- Latencia: 23,6 ms por ventana de 7 segundos en INT8 y 44,2 ms en FP32 sobre CPU de escritorio. No se publica throughput agregado ni latencia en dispositivos embebidos (trabajo futuro según el autor).

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Accuracy reportada | Notas |
|---|---|---|---|---|---|
| CNN-BiLSTM Cry Detector (este) | CNN + BiLSTM | ONNX (INT8 y FP32) | MIT | 88,7% test subject-wise (seed 42); 80,0% ± 8,8 en 3 semillas | Protocolo documentado y reproducible, export INT8 validado |
| DeepInfant V2 | Deep learning sobre audio | CoreML (solo Apple) | Apache-2.0 | 89% sobre split no documentado | Sin protocolo de evaluación reproducible publicado |
| Audio Spectrogram Transformer (comparación del autor) | Transformer sobre espectrograma | no disponible | no disponible | 47,7% accuracy / 44,0% macro-F1 en 6 clases | No publicado en el repositorio; solo se cita como referencia interna |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo define como herramienta de estudio y apoyo, y prohíbe su uso como único medio de supervisión de un bebé.
- Alta varianza entre semillas: la accuracy binaria oscila entre 71,2% y 88,7% según la semilla, con una desviación estándar de 8,8 puntos. El resultado de la seed 42 no debe presentarse como rendimiento esperado sin matices.
- La clasificación de tipo de llanto (6 clases) está lejos de producción: 43,2% de accuracy, con la clase `cold_hot` prácticamente sin recall, limitada por la falta de datos etiquetados.
- La cuantización INT8 solo se ha validado en CPU de escritorio; no hay validación en dispositivos embebidos tipo Raspberry Pi.
- El modelo es binario por diseño: responde "¿es un llanto?" pero no "¿por qué llora?".
- Riesgo de falsos positivos y negativos en entornos con ruido no representado en el corpus de entrenamiento; la tasa de falsas alarmas del 6,8% se midió en el conjunto de test, no en condiciones reales de hogar.
- Los datasets de audio no se redistribuyen en el repositorio, solo se enlazan; el uso comercial debe respetar las licencias ODbL 1.0/DbCL 1.0 del corpus donate-a-cry y las condiciones de UrbanSound8K.
- No hay información sobre sesgos por idioma, cultura o tipo de micrófono; la evaluación se limita al corpus disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahziarHT/CNN-BiLSTM-cry-detector
- Repositorio GitHub: https://github.com/MahziarHT/baby-cry-detector
- Resultados de evaluacion: https://github.com/MahziarHT/baby-cry-detector/blob/main/results/eval_results.json
- DeepInfant (arquitectura base): https://github.com/skytells-research/DeepInfant
- Corpus donate-a-cry: https://github.com/gveres/donateacry-corpus
- UrbanSound8K: https://urbansounddataset.weebly.com/urbansound8k.html

# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k`, publicado por el usuario `cyttic`, es una red neuronal convolucional recurrente (CRNN) con capa de salida CTC diseñada para el reconocimiento óptico de texto manuscrito (lectura OCR/HWR) sobre páginas del corpus Pinkas. No es un modelo de lenguaje generativo pese a su etiqueta `llmgen`: se trata de un lector CTC de secuencias que convierte imágenes de líneas de texto manuscrito en transcripciones carácter a carácter.

El modelo se entrenó desde cero con semilla 42 sobre un conjunto sintético propio (`cyttic/heb-pinkasglyph-cleanink-f0k3p-llmgen-50k`) y augmentation activado (rotación A1, fold 0). Cuenta con 5.329.926 parámetros y se distribuye en formato `safetensors` bajo licencia MIT.

Es relevante por su enfoque: demuestra la viabilidad de entrenar lectores CRNN sobre datos sintéticos generados artificialmente para el dominio de manuscritos hebreos históricos (Pinkas), con métricas dev reportadas (CER 0,2901; WER 0,8003) y trazabilidad completa del experimento (log de entrenamiento, predicciones dev y `results.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida CTC de longitud variable por línea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas, manuscrito hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC (Connectionist Temporal Classification), una arquitectura clásica de OCR de secuencias que combina extractores convolucionales para codificar la imagen de la línea de texto con capas recurrentes para modelar dependencias secuenciales, y una cabeza CTC que alinea la salida con la transcripción sin necesidad de segmentación carácter a carácter.

Se entrenó desde cero (pretrain from scratch) con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleanink-f0k3p-llmgen-50k`, con data augmentation activada (`exp42_pinkas/pinkas_augment.py`, rotación A1, fold 0). No se documenta en la model card el número total de tokens, la composición detallada del dataset, el uso de RLHF/DPO (no aplicable a OCR) ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los datos base del dominio proceden del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). Las páginas de evaluación (held-out) son: pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) sobre líneas de imagen mediante decodificación CTC.
- Salida secuencial de caracteres alineada con la imagen de entrada.
- Entrenado específicamente sobre glifos sintéticos del dominio Pinkas (manuscrito hebreo), con augmentation de rotación A1.
- No se documenta soporte de tool calling ni function calling (no aplica a una arquitectura CRNN).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles.
- No se documentan capacidades especiales como modo de razonamiento, visión generativa o audio; el único dominio visual es la lectura de líneas de texto.

## Casos de uso

- Digitalización de archivos históricos Pinkas: transcripción automática de páginas manuscritas hebreas para construir corpus de investigación y facilitar la búsqueda por texto en fondos de archivo.
- Procesamiento por lotes de líneas de manuscrito: integración del CRNN en un pipeline de OCR que segmenta páginas en líneas y emite transcripciones CTC por línea.
- Análisis paleográfico asistido: generación de transcripciones preliminares que los paleógrafos pueden revisar y corregir, reduciendo el trabajo manual sobre documentos de difícil lectura.
- Investigación en OCR de manuscritos hebreos: línea base reproducible (semilla 42, dataset sintético, augmentación documentada) para comparar experimentos de datos sintéticos frente a datos reales.
- Evaluación de datasets sintéticos: herramienta para medir cuánto aportan los conjuntos sintéticos generados por LLM a la lectura de glifos históricos, usando dev_predictions.tsv como evidencia.
- Prototipado de sistemas de reconocimiento en entornos sin recursos de GPU dedicados: al contar con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU para pruebas de concepto.
- Extracción de líneas de texto para indexación: incorporación de las transcripciones a motores de búsqueda documental sobre fondos históricos.

## Benchmarks y rendimiento

Métricas reportadas en la model card sobre dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metric | Valor |
|---|---|
| CER (Character Error Rate) | 0,2901 |
| WER (Word Error Rate) | 0,8003 |
| Páginas dev | 3 |
| Líneas dev | 108 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; esos benchmarks no son aplicables a un lector OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,33 millones de parámetros y pesos en safetensors, la huella de memoria es muy reducida (decenas de MB en fp32) y cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU; no requiere aceleradores de gama profesional como A100 o H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX o TensorRT; el repo distribuye safetensors y el log de entrenamiento, por lo que el despliegue requiere cargar los pesos en el framework original del entrenamiento. No hay soporte confirmado de vLLM, llama.cpp, Ollama o TGI (no aplican a una CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El modelo pertenece a la familia de lectores CRNN-CTC para manuscritos históricos, pero la ficha no incluye referencias a modelos comparables (por ejemplo, otros baselines del corpus Pinkas).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al entrenarse sobre un conjunto sintético de glifos Pinkas, puede degradarse en dominios visuales distintos.
- Riesgo de alucinación: propio de los modelos CTC, que pueden emitir caracteres espurios en regiones de baja calidad de imagen; la decodificación greedy reportada (CER 0,29) indica un margen de error considerable.
- Limitación de idioma/dominio: el corpus base es manuscrito hebreo (Pinkas); no hay evidencias de generalización a otros idiomas o estilos caligráficos.
- Calidad limitada: un CER de 0,2901 y un WER de 0,8003 sobre solo 3 páginas dev indica que el modelo es experimental y no apto para producción sin revisión humana.
- Restricciones de licencia: el modelo se distribuye con licencia MIT; los datos de evaluación subyacentes (Pinkas) son CC-BY-4.0, por lo que atribución a Rabaev, Kurar Barakat y El-Sana es recomendable.
- Caveat de producción: el tamaño del repo es 0,0 GB según los metadatos del Hub, lo que puede indicar pesos no publicados o de tamaño mínimo; conviene verificar la integridad de `model.safetensors` antes de integrarlo.
- No hay información sobre el pipeline de la tarea en el Hub (`Pipeline: no disponible`), lo que complica su carga automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f0k3p-llmgen-50k
- Dataset sintético: `cyttic/heb-pinkasglyph-cleanink-f0k3p-llmgen-50k` (referenciado en la model card; URL no disponible en la información proporcionada)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — URL no disponible en la información proporcionada
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (`train log`)

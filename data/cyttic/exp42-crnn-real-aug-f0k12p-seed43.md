# cyttic/exp42-crnn-real-aug-f0k12p-seed43

## Resumen

El modelo `exp42-crnn-real-aug-f0k12p-seed43`, publicado por el usuario cyttic en Hugging Face, es un lector CRNN (red neuronal convolucional recurrente) con cabecera CTC destinado al reconocimiento de texto manuscrito en líneas pertenecientes al conjunto de datos Pinkas. Se trata de un experimento piloto ("exp42") entrenado desde cero con la semilla 43 y aumentación de datos activada en tiempo de entrenamiento.

El modelo se ha ajustado sobre 428 líneas reales extraídas de 12 páginas adaptadas de Pinkas, reservando 6 páginas para evaluación (held-out) y 3 páginas para desarrollo (108 líneas), donde alcanza un CER de 0,1185 y un WER de 0,3894 en decodificación greedy con contraste estirado. Con 5.329.926 parámetros, es un modelo ligero y especializado, orientado a la transcripción de documentos históricos manuscritos, no a tareas generales de lenguaje.

Su relevancia radica en que documenta un punto de referencia reproducible (semilla, augmentación, páginas exactas de evaluación y predicciones de dev) para pipelines OCR/HTR sobre material documental judío histórico del dataset Pinkas. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por líneas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (con results.json, dev_predictions.tsv y log de entrenamiento en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar para reconocimiento de texto en imagen: componente convolucional para extraer características de la línea de texto seguido de capas recurrentes y una cabecera CTC que permite decodificar secuencias de caracteres sin segmentación previa. El modelo se ha entrenado desde cero (sin punto de partida preentrenado) con la semilla 43 y la augmentación de datos activada mediante el módulo `exp42_pinkas/pinkas_augment.py`, con la variante A1 (rotación, fold 0).

El conjunto de entrenamiento comprende 428 líneas reales procedentes de 12 páginas adaptadas del corpus Pinkas. Las páginas reservadas para evaluación son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas), sobre el que se reporta CER 0,1185 y WER 0,3894 con decodificación greedy y contraste estirado. No se indica si hubo fases de RLHF, DPO u otros ajustes posteriores.

## Capacidades

- Reconocimiento óptico de texto manuscrito (HTR/OCR) a nivel de línea mediante decodificación CTC.
- Transcripción de documentos históricos manuscritos del dominio Pinkas.
- Decodificación greedy de secuencias de caracteres directamente desde la salida de la red.
- Evaluación reproducible mediante `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repositorio.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni modo de pensamiento (etiquetas think no mencionadas).
- No se declaran capacidades multilingües ni idiomas soportados.

## Casos de uso

- Digitalización de registros históricos judíos: el modelo transcribe líneas de páginas del corpus Pinkas, permitiendo convertir manuscritos históricos en texto indexable para archivos y bibliotecas digitales.
- Punto de referencia reproducible para investigación en HTR: al fijar semilla (43), augmentación (A1, fold 0) y páginas held-out concretas, sirve como baseline controlado en experimentos comparativos de reconocimiento de escritura histórica.
- Pipeline de preprocesado documental: con CER de 0,1185 en dev, puede integrarse como etapa inicial de transcripción que un revisor humano corrige después, reduciendo el coste de etiquetado manual.
- Evaluación de técnicas de augmentación: el run "real_aug" frente a variantes sin augmentación permite medir el impacto de rotación y otras perturbaciones en la precisión de transcripción.
- Análisis cuantitativo de corpus históricos: la salida de transcripción con WER de 0,3894 en dev puede usarse para búsqueda aproximada y minería de términos en colecciones de documentos.
- Formación y prototipado en HTR: con 5,3 millones de parámetros, el modelo es lo bastante pequeño para experimentar en GPU de gama media y para servir de ejemplo de entrenamiento CRNN-CTC desde cero.
- Investigación sobre robustez a variaciones de contraste: el modelo se evaluó con contraste estirado, por lo que sirve para estudiar el efecto del preprocesado en OCR histórico.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1185 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,3894 | Dev, 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es de propósito general y no aplica esas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida (por debajo de 1 GB en fp32 para 5,3 millones de parámetros, aproximadamente 21 MB solo de pesos; la memoria real vendrá dominada por las activaciones de imagen y el tamaño de lote). No hay datos oficiales de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe sin problemas en GPU consumer y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no disponibles en la información del repositorio; el formato safetensors permite cargarlo con PyTorch, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN-CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k12p-seed43 | 5,3 M | no aplica | CER 0,1185 / WER 0,3894 en dev Pinkas | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros runs CRNN sobre Pinkas del mismo autor | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Modelos HTR generales tipo TrOCR | no disponible en esta ficha | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido y obligación de compartir derivados bajo la misma licencia.
- Dominio muy restringido: entrenado con 428 líneas de 12 páginas de un único corpus (Pinkas), por lo que la generalización a otras escrituras o colecciones no está garantizada.
- WER alto en dev (0,3894) frente a CER moderado (0,1185): errores a nivel de palabra pueden ser frecuentes incluso con buena precisión por carácter.
- Evaluación sobre solo 3 páginas (108 líneas) de desarrollo: la varianza de las métricas puede ser elevada.
- Etiquetas de idioma no declaradas: no consta soporte multilingüe explícito.
- Entrenamiento desde cero y sin datos de preentrenamiento reportados: posible menor robustez frente a variaciones de estilo no vistas.
- El repositorio ocupa 0.0 GB según los metadatos del Hub, lo que puede indicar inconsistencias de empaquetado o pesos muy pequeños; conviene verificar los archivos antes de desplegar.
- Riesgo de alucinación en decodificación CTC: puede generar caracteres plausibles en regiones ambiguas o con ruido; se recomienda revisión humana.
- No se documenta pipeline ni modo de uso, por lo que la integración en producción requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p-seed43
- Dataset citado en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
- Paper, blog, repositorio o demo adicionales: no disponibles.

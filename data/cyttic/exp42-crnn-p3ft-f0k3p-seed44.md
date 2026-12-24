# cyttic/exp42-crnn-p3ft-f0k3p-seed44

## Resumen

`exp42-crnn-p3ft-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` en el marco del proyecto "Pinkas pilot" (experimento 42). El modelo está especializado en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos judíos anotados a nivel de línea procedentes del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

Se trata de un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, entrenado con semilla 44 sobre 108 líneas reales de 3 páginas de adaptación. Con aproximadamente 5,33 millones de parámetros, es un modelo compacto pensado para reconocimiento de líneas manuscritas en un dominio muy restringido, no un modelo generativo de propósito general.

Su relevancia radica en que documenta un experimento reproducible de adaptación de dominio sobre manuscritos históricos, con métricas publicadas (CER 0,2644; WER 0,7205 en el conjunto de desarrollo) y artefactos de evaluación incluidos, lo que permite auditar el procedimiento de entrenamiento y los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de lectura linea a linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dominio de entrenamiento son lineas manuscritas del corpus Pinkas |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC: un extractor de características convolucional procesa la imagen de la línea manuscrita y una capa recurrente modela la secuencia antes de decodificar la transcripción mediante Connectionist Temporal Classification. Los 5,33 millones de parámetros lo sitúan en la gama de modelos ligeros de OCR de línea.

El entrenamiento parte del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` y realiza un ajuste fino con semilla 44 sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas. La augmentación en tiempo de entrenamiento está desactivada ("Train-time augmentation: off"). El protocolo emplea una partición de rotación A1 (fold 0), con páginas reservadas para validación: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas), con contraste estirado y decodificación greedy, obteniendo CER 0,2644 y WER 0,7205. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019; licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Especialización en el dominio del corpus Pinkas (manuscritos históricos con anotación a nivel de línea).
- Lectura sobre imágenes preprocesadas con contraste estirado, según la configuración evaluada.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión generalista.
- Sin soporte de tool calling, function calling ni comportamiento de agente.
- Capacidades multilingües no documentadas: el modelo está ajustado a un corpus concreto.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de líneas en proyectos de humanidades digitales: el modelo puede integrarse en un pipeline de OCR para digitalizar páginas del corpus Pinkas a partir de recortes de línea ya segmentados, aprovechando su ajuste específico al estilo caligráfico del dataset.
- Línea base reproducible de investigación en OCR: con 5,33 millones de parámetros y semilla fijada (44), sirve como referencia para comparar estrategias de adaptación de dominio (con y sin augmentación, distintos folds) en manuscritos históricos.
- Evaluación de preprocesado de imagen: al haberse medido con contraste estirado y decodificación greedy, permite estudiar el impacto de técnicas de mejora de contraste sobre el CER en documentos degradados.
- Prototipado de pipelines CTC en entornos con recursos limitados: su tamaña reducido permite ejecutar inferencia en CPU o en GPU de gama baja durante experimentos exploratorios.
- Análisis de errores en transcripción manuscrita: los ficheros `results.json` y `dev_predictions.tsv` facilitan la inspección de confusiones de caracteres y palabras para diseñar estrategias de corrección posterior.
- Validación metodológica de particiones de datos: el establecimiento explícito de páginas de validación y de desarrollo permite reproducir el protocolo de evaluación en nuevos corpus con estructura similar.
- Integración como componente de lectura en un sistema mayor: al ser un lector de líneas, puede encajarse tras un detector/segmentador de líneas en una arquitectura de OCR completo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,2644 | Dev (3 paginas, 108 lineas) | Contraste estirado, greedy |
| WER | 0,7205 | Dev (3 paginas, 108 lineas) | Contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no corresponde aplicar dichos benchmarks a un modelo de OCR de línea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en safetensors, el peso en precisión completa (fp32) ronda los 21 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican requisitos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del modelo (dato inferido del número de parámetros, no publicado por el autor).
- Opciones de despliegue: no disponibles en la información proporcionada; el repo solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin scripts de inferencia documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del mismo autor, el checkpoint base del que deriva es `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, pero no se han publicado sus métricas en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-f0k3p-seed44 | 5.329.926 | no disponible | CER 0,2644 / WER 0,7205 (dev) | CC-BY-NC-SA 4.0 | Hugging Face |
| Alternativas de OCR de linea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; cualquier despliegue en producto requiere revisión legal.
- Dominio muy restringido: entrenado sobre 108 líneas reales de 3 páginas del corpus Pinkas; su generalización a otros manuscritos, idiomas o estilos caligráficos no está demostrada.
- Métricas moderadas: CER 0,2644 y WER 0,7205 indican que aproximadamente una de cada cuatro letras y siete de cada diez palabras presentan errores en el conjunto de desarrollo, lo que limita su uso directo en producción sin revisión humana.
- Sin augmentación en entrenamiento: la model card indica explícitamente "Train-time augmentation: off", lo que puede reducir la robustez frente a variaciones de iluminación, rotación o ruido.
- Evaluación reducida: el conjunto de desarrollo consta de solo 3 páginas (108 líneas), por lo que las métricas tienen alta varianza y no deben extrapolarse.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: como todo modelo CTC, puede producir secuencias plausibles pero erróneas en zonas degradadas del manuscrito.
- Idiomas y capacidades conversacionales no disponibles: no es un modelo de lenguaje; no admite instrucciones en lenguaje natural ni tool calling.
- Sin cuantizaciones publicadas ni scripts de inferencia: el despliegue requiere implementar el preprocesado (contraste estirado) y la decodificación greedy descritos para reproducir las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p-seed44
- Checkpoint base: `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` (referenciado en la model card; URL no disponible en la información proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL no disponible en la información proporcionada

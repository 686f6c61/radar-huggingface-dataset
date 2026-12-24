# cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed44

## Resumen

El repositorio `cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed44` contiene un modelo de reconocimiento de texto manuscrito basado en una arquitectura CRNN (red neuronal recurrente convolucional) con decodificación CTC, diseñado para leer líneas manuscritas del conjunto de datos Pinkas (documentos históricos judíos anotados). Lo publica el usuario de Hugging Face `cyttic` como parte de una experimentación de ajuste fino ("pilot exp42") derivada de un checkpoint anterior llamado `optionb-crnn-hhdonly-aug-s42`, entrenado con la semilla 44 sobre 374 líneas reales de 12 páginas adaptadas.

El problema que resuelve es el reconocimiento óptico de escritura manuscrita (HTR, Handwritten Text Recognition) a nivel de línea en documentos históricos, un dominio donde los modelos genéricos de OCR fallan por la variabilidad caligráfica, el envejecimiento del papel y la presencia de caracteres hebreos. El modelo aplica aumento de datos en tiempo de entrenamiento (rotación y transformaciones definidas en `pinkas_augment.py`) para mejorar la robustez frente a la variabilidad de las páginas escaneadas.

Es relevante como ejemplo de ajuste fino de bajo presupuesto (374 líneas de entrenamiento) para digitalización de archivos históricos, con métricas publicadas en tres páginas de desarrollo (Cer 0,1101 y Wer 0,3574, en decodificación greedy sobre imágenes con contraste estirado). El tamaño total de parámetros es de aproximadamente 5,33 millones, un modelo pequeño que puede ejecutarse en CPU o en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de secuencia de tokens extensa) |
| Tipos de cuantización | no disponible (repo solo con safetensors; sin GGUF) |
| Idiomas soportados | no disponibles (datos de entrenamiento en alfabeto hebreo; no declarados en metadatos) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Semilla de entrenamiento | 44 |
| Checkpoint base | `cyttic/optionb-crnn-hhdonly-aug-s42` |
| Páginas de desarrollo | 3 páginas, 108 líneas |
| Conjunto de entrenamiento | 374 líneas reales de 12 páginas adaptadas |
| Páginas retenidas | pinkas:Page 130_2, Page 115_1, Page 121_2, Page 130_1, Page 107_1, Page 122_1 |
| Métricas de desarrollo (greedy, contraste estirado) | Cer 0,1101; Wer 0,3574 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN convencional: capas convolucionales para extraer características de la imagen de entrada a nivel de línea, una secuencia de capas recurrentes (LSTM o GRU, el detalle exacto no se especifica en la ficha del Hub) para modelar dependencias temporales a lo largo de la línea y una cabecera CTC para alinear la salida con la secuencia de caracteres sin necesidad de segmentación a nivel de glifo. El modelo tiene 5.329.926 parámetros totales y se distribuye en un único archivo `model.safetensors`.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y aplica ajuste fino con la semilla 44 sobre 374 líneas reales procedentes de 12 páginas adaptadas del conjunto Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). El aumento incluye rotación (fold 1). Se retuvieron seis páginas concretas del conjunto Pinkas como evaluación (Page 130_2, Page 115_1, Page 121_2, Page 130_1, Page 107_1 y Page 122_1), y se monitorizó sobre tres páginas de desarrollo con 108 líneas en total, aplicando contraste estirado y decodificación greedy en evaluación. No se documentan datos sobre número de épocas, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas más allá del pipeline de aumento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) en imágenes de documentos históricos.
- Decodificación CTC con salida directa de secuencia de caracteres, sin segmentación previa.
- Robustez frente a rotaciones y variaciones de las páginas gracias al aumento en tiempo de entrenamiento.
- Evaluación con contraste estirado de las imágenes de entrada (procesado aplicado en las páginas de desarrollo).
- Capacidad de generación de predicciones por línea agregadas en `dev_predictions.tsv` y métricas agregadas en `results.json`.
- No se documenta soporte de tool calling, agentes, multimodalidad conversacional, thinking mode ni otras capacidades adicionales.
- No se declara cobertura multilingüe; los datos de entrenamiento son del corpus Pinkas (escritura hebrea manuscrita).

## Casos de uso

- Digitalización de archivos históricos judíos: integración del modelo en un pipeline de OCR sobre imágenes de página escaneadas para transcribir líneas del corpus Pinkas, con detección de líneas previa y paso del recorte por el CRNN.
- Transcripción asistida para investigadores en humanidades digitales: generación automática de transcripciones de borradores previos que un revisor humano corrige, útil dado el Cer de desarrollo de 0,11 sobre imágenes con contraste estirado.
- Indexación de corpus históricos: alimentar un motor de búsqueda textual a partir de transcripciones aproximadas de manuscritos, donde el Wer de 0,35 puede aceptarse con reranking posterior.
- Aprendizaje por transferencia: uso del checkpoint como base para ajustar un CRNN a otro corpus de manuscritos de la misma caligrafía o alfabeto con pocas líneas anotadas, replicando el esquema de ajuste fino desde `optionb-crnn-hhdonly-aug-s42`.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros puede ejecutarse en CPU y en GPUs de consumo para validar ideas de preprocesado (umbralizado, contraste estirado, corrección de inclinación) antes de invertir en modelos mayores.
- Análisis cuantitativo de calidad de digitalización: uso de las métricas Cer y Wer sobre páginas de desarrollo como señal para comparar configuraciones de escaneo o preprocesado de imágenes.
- Datos de entrenamiento sintético o aumento: reutilización del pipeline `pinkas_augment.py` documentado en la model card para replicar experimentos de aumento con distintas rotaciones y semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicas métricas reportadas por el autor, correspondientes a tres páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| Cer | 0,1101 |
| Wer | 0,3574 |

## Requisitos de hardware

- Modelo de 5,33 millones de parámetros: la inferencia es viable en CPU, incluso en un portátil, con latencias bajas para recortes de línea.
- VRAM estimada en fp32: aproximadamente 21 MB de pesos (5,33 M × 4 bytes); en fp16 aproximadamente 11 MB. Cualquier GPU de consumo reciente (GTX 1050 y superiores, RTX 20/30/40, integradas con varios GB) es sobrada.
- GPU recomendadas para entrenamiento o ajuste fino: incluso tarjetas modestas como RTX 3060 o RTX 4090 permiten ajustes con lotes grandes; no se reportan requisitos específicos.
- Caben en cualquier GPU de consumo con más de 1 GB de VRAM; también en Apple Silicon.
- Opciones de despliegue: con `safetensors` puede cargarse con `transformers` o con PyTorch directamente. No hay conversiones oficiales a GGUF, ONNX ni TensorRT publicadas; se podría exportar a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; no se documentan tiempos por línea.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de CRNN-CTC ajustados al corpus Pinkas ni alternativas específicas para las mismas páginas de evaluación.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido, requiere atribución y compartir derivados bajo la misma licencia.
- Modelo de reconocimiento de línea: no gestiona segmentación de líneas, layout de página ni detección de regiones; requiere un preprocesado previo.
- Entrenado con solo 374 líneas reales de 12 páginas: se espera degradación fuera de la distribución caligráfica del corpus Pinkas.
- Los datos del conjunto Pinkas son de un dominio concreto (documentos históricos en hebreo); no hay evidencia de generalización a otras escrituras o idiomas, y la lista de idiomas no se declara en los metadatos.
- Riesgo de alucinación de caracteres en decodificación CTC: la salida es una secuencia, no un texto verificado; se recomienda validación humana en producción.
- Evaluación sobre 3 páginas y 108 líneas: intervalo de confianza amplio en Cer y Wer; no debe extrapolarse directamente a archivos completos.
- El modelo base (`optionb-crnn-hhdonly-aug-s42`) no está incluido en este repositorio; comprobar su licencia y disponibilidad antes de aplicar ajustes finos.
- No hay pipeline declarado en el Hub (`pipeline: no disponible`), por lo que no es posible cargarlo con `pipeline("...")` sin definir la tarea manualmente.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.

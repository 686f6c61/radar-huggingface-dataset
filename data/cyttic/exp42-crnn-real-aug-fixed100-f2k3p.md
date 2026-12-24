# cyttic/exp42-crnn-real-aug-fixed100-f2k3p

## Resumen

exp42-crnn-real-aug-fixed100-f2k3p es un modelo de reconocimiento óptico de escritura manuscrita (HTR) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenado por el autor cyttic como parte de una serie de experimentos ("Pinkas pilot", exp42). El modelo se ha ajustado desde cero sobre 83 líneas reales manuscritas procedentes de tres páginas del dataset Pinkas (manuscritos hebreos históricos), con aumento de datos activado durante el entrenamiento.

El modelo resuelve la transcripción de líneas manuscritas mediante alineamiento CTC, sin necesidad de segmentación previa por caracteres. Su relevancia es experimental: se publica un punto de control concreto (semilla 42, esquema fijo de 100 épocas) junto a artefactos de evaluación (results.json, dev_predictions.tsv y log de entrenamiento) para reproducibilidad del piloto.

Los resultados de validación son modestos (CER 0,4131 y WER 0,9014 sobre 108 líneas de tres páginas), lo que refleja el reducido volumen de datos de entrenamiento (83 líneas reales). Los pesos ocupan aproximadamente 0,0 GB en el repositorio y contabilizan 5.329.926 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con capa de salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dataset de entrenamiento es manuscrito hebreo histórico del Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con decodificación CTC: las capas convolucionales extraen características de la imagen de la línea manuscrita y las recurrentes modelan la secuencia antes de la predicción por fotograma, que se alinea con la transcripción sin segmentación explícita. El entrenamiento parte de cero (finetune from scratch) con semilla 42, sobre 83 líneas reales del corpus Pinkas extraídas de tres páginas adaptadas, y con aumento de datos activado (script exp42_pinkas/pinkas_augment.py, que incluye una rotación A1 con fold 2).

El esquema de entrenamiento es fijo: 100 épocas, seleccionando el modelo final sin ajuste guiado por las páginas de desarrollo ("the dev pages chose nothing"). Las páginas retenidas son pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a un modelo CTC de este tipo.

## Capacidades

- Transcripción de líneas de escritura manuscrita mediante CTC (imagen a texto).
- Reconocimiento de manuscrito histórico del dataset Pinkas (hebreo manuscrito), entrenado sobre 83 líneas reales de tres páginas.
- Aumento de datos de entrenamiento (rotación A1, fold 2) para mejorar la robustez a variaciones de orientación.
- Evaluación reproducible con métricas CER y WER y predicciones de desarrollo publicadas (dev_predictions.tsv).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, generación de texto libre ni modalidades de audio o visión general.
- No se documenta soporte multilingüe fuera del dato de entrenamiento.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo convierte imágenes de líneas de escritura manuscrita en secuencias de texto mediante CTC, pensado para páginas del corpus Pinkas.
- Investigación en HTR de bajo recurso: al publicarse pesos, semilla (42), esquema fijo de 100 épocas y métricas, sirve como punto de partida reproducible para experimentos con pocas líneas etiquetadas.
- Evaluación de técnicas de aumento de datos: el repositorio incorpora el script de aumento (exp42_pinkas/pinkas_augment.py) y resultados, útil para medir el efecto de la aumentación en un régimen de datos muy reducido.
- Análisis comparativo de arquitecturas CRNN/CTC: los artefactos (results.json, dev_predictions.tsv, log de entrenamiento) permiten contrastar frente a otros lectores CTC bajo condiciones controladas.
- Prototipado de pipelines de digitalización documental: puede integrarse como primer eslabón de un flujo de OCR histórico para, una vez validada la calidad, escalar a modelos mayores entrenados sobre más páginas.
- Docencia y pruebas de concepto: por su tamaño reducido (5,33 M de parámetros) y un único archivo de pesos safetensors, es adecuado para demostrar en aula el funcionamiento de la decodificación CTC sobre manuscritos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4131 | Páginas de desarrollo: 3 páginas, 108 líneas (contrast-stretched, decodificación greedy) |
| WER | 0,9014 | Páginas de desarrollo: 3 páginas, 108 líneas (contrast-stretched, decodificación greedy) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 M de parámetros, los pesos en fp32 ocupan aproximadamente 21 MB, de modo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU estándar es suficiente; el cuello de botella real es el componente convolucional sobre imágenes, no el tamaño de parámetros.
- Cabe en GPU de consumo (incluso tarjetas de gama de entrada) y también en CPU para lotes pequeños.
- Opciones de despliegue: no se documenta ninguna compatible; al ser un modelo personalizado de imagen a secuencia con CTC, su integración requeriría cargar model.safetensors con el código del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. No obstante, se indica que el modelo se enmarca en la serie "Pinkas pilot (exp42)", con otras ejecuciones de la misma autora o autor (cyttic) que no se han detallado en esta ficha; no se aportan datos de parámetros, contexto ni rendimiento de esas ejecuciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f2k3p | 5.329.926 | no disponible (imagen a secuencia) | CER 0,4131 / WER 0,9014 en dev | cc-by-nc-sa-4.0 | Hugging Face (cyttic) |
| Alternativas CRNN/CTC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento de validación bajo: CER 0,4131 y WER 0,9014; aproximadamente cuatro de cada diez caracteres mal transcritos en las páginas de desarrollo.
- Entrenado con solo 83 líneas reales de tres páginas, lo que favorece el sobreajuste y limita la generalización a otras manos, estilos o páginas no vistas.
- Sesgos conocidos: no disponibles; no obstante, al provenir de un corpus histórico concreto (Pinkas), el modelo refleja las características de esas páginas y manos.
- Riesgo de confusión y errores de transcripción inherente a la decodificación CTC; las predicciones de desarrollo se generaran con decodificación greedy.
- Restricción de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y obliga a atribuir y compartir bajo la misma licencia las obras derivadas; además es copyleft en derivados.
- Los datos fuente (Pinkas, Zenodo 2019) son CC-BY-4.0; hay que respetar la atribución de Rabaev, Kurar Barakat y El-Sana.
- No se documenta idioma admitido ni tokenizador; su uso en producción con otros alfabetos o idiomas no está respaldado por pruebas disponibles.
- Es un modelo experimental de investigación; no se documenta pipeline, formato de entrada, ni código de inferencia en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k3p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la información proporcionada.

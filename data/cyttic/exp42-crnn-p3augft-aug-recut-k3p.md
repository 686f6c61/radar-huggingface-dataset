# cyttic/exp42-crnn-p3augft-aug-recut-k3p

## Resumen

`exp42-crnn-p3augft-aug-recut-k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) desarrollado por el usuario `cyttic` en el Hub de Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, ajustado con fine-tuning a partir de un modelo previo del mismo autor (`exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k`), con semilla 42 y sobre 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación.

El modelo forma parte de la serie experimental `exp42` orientada al reconocimiento de manuscritos históricos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), en el que se combinan datos reales con datos sintéticos generados por LLM y aumentado en tiempo de entrenamiento. Su relevancia es acotada: es un experimento de investigación con 5.329.926 parámetros, 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado en el Hub.

El rendimiento reportado por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) es de CER 0,1613 y WER 0,5088. La licencia MIT permite uso comercial, siempre que se respete la atribución del dataset fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CRNN con salida CTC, es decir, una pila convolutional que extrae características de la imagen de la línea de texto seguida de una etapa recurrente que modela la secuencia y una decodificación CTC para alinear la salida con las transcripciones de longitud variable. El modelo cuenta con 5.329.926 parámetros y se inicializa mediante fine-tuning desde la variante `exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k` del mismo autor, lo que sugiere un entrenamiento previo sobre datos sintéticos de glifos del Pinkas generados por LLM, seguido de adaptación a líneas reales.

El ajuste se ejecuta en la run `new_k3p_ft_s42` con semilla 42 y utiliza 83 líneas reales distribuidas en 3 páginas de adaptación. Se aplica aumentado de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. La evaluación se realiza sobre 3 páginas de desarrollo (108 líneas) con preprocesado de estirado de contraste (contrast-stretched) y decodificación greedy, obteniendo CER 0,1613 y WER 0,5088. No se especifican en la información disponible el número de épocas, el optimizador, la tasa de aprendizaje ni la composición detallada del dataset de entrenamiento previo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre manuscritos históricos del corpus Pinkas.
- Transcripción secuencial mediante decodificación CTC (modo greedy documentado en la evaluación).
- Robustez parcial ante variaciones de contraste gracias al preprocesado de estirado de contraste y al aumentado en tiempo de entrenamiento.
- Adaptación a dominio mediante fine-tuning sobre un número reducido de líneas reales (83 líneas de 3 páginas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización asistida de archivos históricos judíos (Pinkas): transcribir líneas de registros manuscritos como borrador previo a revisión humana, dado el CER de 0,1613 en el dominio de desarrollo.
- Investigación en HTR de bajo recurso: punto de partida reproducible (semilla 42) para experimentar con aumentado de datos y adaptación a pocas líneas reales.
- Generación de transcripciones preliminares indexables: el WER de 0,5088 lo hace útil para búsqueda aproximada y localización de páginas, no para transcripción final sin revisión.
- Evaluación comparativa de aumentado: usar `pinkas_augment.py` y la configuración de esta run como línea base frente a otras variantes `exp42`.
- Etiquetado semiautomático para crear datasets: sus predicciones (guardadas en `dev_predictions.tsv`) pueden servir como preanotación a corregir manualmente.
- Prototipado de pipelines de OCR histórico en investigación: el formato safetensors y los 5,3 millones de parámetros permiten cargarlo en entornos modestos para validar preprocesados de contraste y decodificación CTC.
- Reproducibilidad experimental: al publicar log de entrenamiento, resultados y predicciones de desarrollo, encaja en estudios de ablación sobre adaptación con pocas muestras.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1613 | Dev: 3 paginas, 108 lineas | Estirado de contraste, decodificacion greedy |
| WER | 0,5088 | Dev: 3 paginas, 108 lineas | Estirado de contraste, decodificacion greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 MB en pesos (5.329.926 parámetros en fp32); con overhead de activaciones de imagen y la etapa recurrente, se estima holgadamente por debajo de 1 GB en fp32 para una línea de texto, aunque no hay medidas publicadas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: previsiblemente sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: no disponibles en la información proporcionada; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un CRNN CTC de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-recut-k3p` | 5,33 M | CRNN + CTC | HTR linea (Pinkas) | CER 0,1613 / WER 0,5088 (dev, 108 lineas) | MIT | Hub HF |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k` | no disponible | CRNN + CTC | HTR linea (Pinkas), base pre-augment | no disponible | no disponible | Hub HF (referenciado como origen del fine-tuning) |
| Otros lectores HTR del Pinkas | no disponible | no disponible | HTR linea | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos CRNN CTC de referencia externos; el único comparable documentado es el modelo base del propio autor.

## Limitaciones y advertencias

- Rendimiento limitado: WER de 0,5088 implica que aproximadamente la mitad de las palabras presentan errores en el conjunto de desarrollo, por lo que no es apto para transcripción automática sin revisión.
- Dataset de tamaño reducido: el fine-tuning se realizó con solo 83 líneas reales de 3 páginas, lo que aumenta el riesgo de sobreajuste y de mala generalización a otras páginas, escribas o estilos.
- Evaluación sobre el mismo dominio: 3 páginas de desarrollo, 108 líneas; no hay validación cruzada ni evaluación en un test independiente reportada.
- Sesgo de dominio: entrenado específicamente sobre manuscritos del Pinkas; no hay evidencia de funcionamiento en otros manuscritos históricos ni en texto impreso.
- Riesgo de alucinación y omisión en decodificación CTC con entradas de bajo contraste o caligrafía densa; no se reportan tasas de inserción, sustitución ni borrado por separado.
- Idiomas soportados no documentados; el corpus Pinkas es predominantemente hebreo, pero no se confirma en la información proporcionada.
- Licencia MIT para el modelo, pero el dataset fuente (Pinkas, Zenodo 2019) es CC-BY-4.0: es obligatorio mantener la atribución a Rabaev, Kurar Barakat y El-Sana en cualquier uso derivado.
- Sin pipeline declarado en el Hub y con 0 descargas: no hay evidencia de uso en producción ni mantenimiento continuado.
- Soporte de cuantización no documentado; las recomendaciones de despliegue y latencia no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-k3p
- Modelo base referenciado en la model card: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k` (mismo espacio de nombres en Hugging Face; sin URL completa en la información disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0 (sin URL completa en la información disponible)

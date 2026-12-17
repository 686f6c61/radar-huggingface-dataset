# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n500-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. El modelo sigue el estilo de la librería PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, entrenada desde cero sobre el *split* "Option-B" del conjunto HHD (`cyttic/hhd-optionb-split`).

Se trata de un experimento de curva de aprendizaje (*learning curve*): la ejecución `lc_hhdonly_n500_s43` se entrenó únicamente con 500 líneas de texto procedentes de 29 escritores, seleccionadas mediante subconjuntos anidados de escritores con semilla 42, y con la semilla de entrenamiento 43. El mejor *checkpoint* corresponde a la época 75, evaluado sobre el 20 % fijo de escritores de desarrollo, sin fase 2 de ajuste. En test (955 líneas, decodificación greedy y entrada con contraste estirado) alcanza un CER de 0,1320 y un WER de 0,5111.

El interés del modelo es metodológico más que de producción: sirve para estudiar cómo escala el rendimiento de un lector de líneas CRNN cuando el volumen de datos de entrenamiento es muy reducido y los escritores de test son distintos de los de entrenamiento (escenario *writer-independent*). El repositorio pesa 0,0 GB en el Hub y cuenta con 5.329.926 parámetros según los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para lectura de líneas de texto manuscrito: cinco bloques convolucionales que extraen características de la imagen de la línea y una BiLSTM de tres capas que modela la secuencia temporal, con salida CTC para alinear las predicciones con el texto objetivo. El diseño sigue la convención de PyLaia, un *framework* habitual en HTR.

El entrenamiento se realizó desde cero sobre el *split* Option-B del conjunto HHD, con 500 líneas de entrenamiento procedentes de 29 escritores. Se aplicó *data augmentation* en tiempo de entrenamiento (referenciado en la model card como `exp42_pinkas/pinkas_augment.py`). El mejor modelo se seleccionó en la época 75 sobre el 20 % fijo de escritores de desarrollo y no se realizó fase 2. En inferencia se aplica decodificación greedy sobre la entrada con contraste estirado (*contrast-stretched*).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (*offline HTR*) mediante transcripción de imagen a secuencia de caracteres.
- Decodificación CTC greedy, sin modelo de lenguaje externo.
- Segmentación implícita a nivel de carácter gracias a la alineación CTC.
- Funcionamiento en escenario *writer-independent* (escritores no vistos en entrenamiento), aunque con las limitaciones propias de un entrenamiento con solo 29 escritores.
- No dispone de *tool calling*, capacidades de agente, razonamiento multi-paso ni modo de pensamiento: es un modelo de visión puro para OCR manuscrito.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: el modelo permite comparar el efecto de reducir el número de líneas (500) y de escritores (29) frente a entrenamientos completos sobre el mismo *split* Option-B.
- Digitalización de archivos históricos con pocos datos anotados: sirve como línea base para estimar el CER/WER alcanzable cuando solo se dispone de un pequeño conjunto etiquetado de líneas manuscritas.
- Validación de pipelines de preprocesado: al aplicar entrada con contraste estirado, el modelo puede usarse para medir el impacto de distintas normalizaciones de imagen en el CER.
- Reproducibilidad de experimentos: el repositorio incluye `results.json`, `test_predictions.tsv` y los *logs* de entrenamiento, lo que facilita replicar la ejecución `lc_hhdonly_n500_s43` con semilla 43.
- Evaluación de estrategias de selección de escritores: los subconjuntos anidados con semilla 42 permiten estudiar cómo afecta la composición de escritores al rendimiento en test.
- Prototipado académico de lectura de líneas en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo es ligero y puede ejecutarse en CPU para experimentos exploratorios.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1320 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,5111 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor época | 75 | Selección sobre el 20 % fijo de escritores de desarrollo |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU *consumer*.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, e incluso es viable la inferencia en CPU.
- Cabe en GPU *consumer*: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponible; el formato de pesos es safetensors y la arquitectura es compatible con PyLaia, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CRNN de OCR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN CTC para HTR) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Entrenado con solo 500 líneas de 29 escritores: el rendimiento en escritores o estilos muy distintos a los del conjunto HHD puede degradarse notablemente.
- WER de 0,5111 en test: la tasa de error a nivel de palabra es alta, por lo que no es adecuado para transcripción automática sin revisión humana.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres propias de la decodificación CTC greedy, especialmente sin modelo de lenguaje.
- Idiomas soportados no disponibles: no se documenta qué alfabeto o lengua cubre el conjunto HHD.
- El repositorio figura con 0,0 GB de tamaño en el Hub y 0 descargas, lo que sugiere que los artefactos pueden no estar completos o que el modelo no ha sido validado por la comunidad.
- No se documentan sesgos específicos más allá de los derivados de la composición del conjunto de entrenamiento (29 escritores).

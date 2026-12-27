# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s42

## Resumen

optionb-crnn-lc-hhdonly-aug-n500-o43-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario cyttic, consistente en una red CRNN con decodificación CTC para lectura de líneas de texto. La arquitectura sigue el estilo PyLaia: 5 bloques convolucionales seguidos de un BiLSTM de 3 capas, con un total de 5.329.926 parámetros en los pesos publicados.

El modelo se ha entrenado desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), correspondiente al conjunto histórico de escritura manuscrita HHD (HisHandwrittenDataset). La ejecución concreta, identificada como `lc_hhdonly_n500_o43_s42` con semilla 42, forma parte de una curva de aprendizaje con solo 500 líneas de entrenamiento procedentes de 31 escritores (subconjuntos anidados de escritores con SUBSET_SEED 43) y sin fase 2 de refinamiento.

Es relevante ahora porque demuestra el rendimiento de un CRNN clásico en un régimen de datos muy reducido y bien documentado (mejor época 86 sobre un 20 % de escritores de desarrollo fijos; CER 0.1229 y WER 0.4778 en el conjunto de test de 955 líneas con decodificación greedy y entrada con contraste estirado), lo que sirve como referencia reproducible de baselines de HTR en condiciones de escasez de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC tipo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea completa con decodificación CTC; sin ventana de contexto léxico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con cabeza CTC de tipo *line reader*: cinco bloques convolucionales que extraen características de la imagen de una línea manuscrita, seguidos de un BiLSTM de tres capas que modela la secuencia temporal y una capa de salida CTC sobre el vocabulario de caracteres. El despliegue es de PyLaia style, orientado a la transcripción de líneas completas sin segmentación previa de palabras.

El entrenamiento se realizó desde cero sobre el split HHD Option-B, con 500 líneas de entrenamiento de 31 escritores seleccionados por subconjuntos anidados de escritores (SUBSET_SEED 43) y semilla 42. Se validó sobre un 20 % fijo de escritores de desarrollo, alcanzando la mejor época en la iteración 86 y sin fase 2. Se aplicó aumento de datos en entrenamiento (`exp42_pinkas/pinkas_augment.py`) y, en inferencia, estiramiento de contraste de la entrada. No consta uso de RLHF, DPO ni datos adicionales más allá del split indicado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC greedy.
- Transcripción de imágenes de líneas (entrada visual, salida de secuencia de caracteres) con vocabulario de caracteres definido por el split.
- Manejo de escritores no vistos en entrenamiento, validado sobre un 20 % de escritores de desarrollo reservados.
- Robustez limitada frente a variación de estilo de escritura gracias al aumento de datos en entrenamiento y al estiramiento de contraste en inferencia.
- No dispone de tool calling, función de agente, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de documentos HHD para construir corpus de texto buscable, aprovechando que el modelo se ha entrenado específicamente sobre esa colección y sus convenciones de anotación.
- Baseline de investigación en HTR: referencia reproducible con CER 0.1229 y WER 0.4778 sobre 955 líneas para comparar métodos de reconocimiento manuscrito en régimen de pocos datos (500 líneas, 31 escritores).
- Estimación de curvas de aprendizaje: el identificador `lc_hhdonly_n500` y la selección de subconjuntos de escritores con semilla fija permiten integrarlo en estudios de escalado de datos y comparar el efecto de la cantidad de líneas de entrenamiento.
- Evaluación de aumento de datos: al incluir el pipeline `pinkas_augment.py`, sirve para medir el impacto del aumento en CER/WER frente a ejecuciones sin aumento sobre el mismo split.
- Despliegue embebido o de bajo coste: con 5,33 millones de parámetros, cabe en CPU y GPUs de gama baja para tareas de transcripción por lotes, donde la latencia no es crítica.
- Generación de predicciones de control en curación de datasets: los ficheros `test_predictions.tsv` permiten auditar anotaciones y localizar líneas mal transcritas para revisión humana.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Test HHD Option-B (955 lineas, greedy, entrada con contraste estirado) | CER | 0.1229 |
| Test HHD Option-B (955 lineas, greedy, entrada con contraste estirado) | WER | 0.4778 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en safetensors y en precisión de 32 bits, el peso del modelo ronda los 21 MB, por lo que la memoria dominante será la de activaciones de los mapas convolucionales y del BiLSTM sobre la altura de la imagen de línea.
- GPU recomendadas: no disponible en la model card; por tamaño, cualquier GPU moderna de consumo (RTX 3060, RTX 4060, RTX 4090) es sobrada, así como A100/H100 en despliegues por lotes.
- Cabe en GPU de consumo: sí, con alta probabilidad; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: no se indican en la información disponible; al ser un CRNN CTC con pesos safetensors de PyLaia style, el despliegue natural es mediante el propio ecosistema PyLaia o un script de inferencia propio con PyTorch. No consta conversión a GGUF ni soporte de llama.cpp, Ollama o vLLM, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-o43-s42 | 5.329.926 | CRNN CTC (5 conv + 3 BiLSTM) | no disponible | CER 0.1229 / WER 0.4778 en test HHD (955 lineas) | MIT | Hugging Face (cyttic) |
| Otros modelos HTR del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Baseline PyLaia estándar | no disponible | CRNN CTC tipo PyLaia | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 500 líneas de 31 escritores: la cobertura de estilos de escritura es reducida y el WER de 0.4778 indica que más de la mitad de las palabras se transcriben de forma incorrecta en test, aunque el CER sea 0.1229.
- Riesgo de alucinación de caracteres en el sentido de inserciones, sustituciones y omisiones propias de la decodificación CTC greedy, especialmente en líneas con escritura irregular o imágenes de baja calidad.
- El modelo está especializado en el vocabulario y las convenciones del split HHD Option-B; su uso fuera de ese dominio no está validado.
- Idiomas soportados no documentados: no hay garantía de cobertura multilingüe.
- El conjunto de test (955 líneas) y la métrica se reportan solo con decodificación greedy y entrada con contraste estirado; el rendimiento con otros preprocesados no está documentado.
- No consta información sobre sesgos demográficos o de estilo más allá de la escasez de escritores.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s42
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Ficheros incluidos en el repo: model.safetensors, results.json, test_predictions.tsv, train logs
- Script de aumento de datos citado en la model card: exp42_pinkas/pinkas_augment.py (ruta interna, sin URL disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

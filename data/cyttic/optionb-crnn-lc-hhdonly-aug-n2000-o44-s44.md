# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s44

## Resumen

El modelo `optionb-crnn-lc-hhdonly-aug-n2000-o44-s44`, publicado por el usuario `cyttic`, es una red neuronal recurrente convolucional (CRNN) con cabeza CTC para lectura de líneas de texto manuscrito, estilísticamente alineada con la arquitectura PyLaia. Se compone de cinco bloques convolucionales seguidos de una BiLSTM de tres capas y se ha entrenado desde cero sobre el conjunto de datos HHD, en su partición «Option-B» (repositorio `cyttic/hhd-optionb-split`), dentro de un experimento de curva de aprendizaje con solo 2000 líneas de entrenamiento procedentes de 173 escritores.

El modelo cuenta con 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT. En el conjunto de test (955 líneas, decodificación greedy con entrada contrastada) obtiene un CER de 0.0839 y un WER de 0.3620, con el mejor epoch en la iteración 48 sobre los escritores de validación fijos (20 % del conjunto). Su relevancia reside en documentar un punto concreto de la curva de aprendizaje: qué calidad de transcripción se alcanza con un presupuesto muy reducido de líneas etiquetadas, lo que resulta útil para proyectos de reconocimiento de escritura manuscrita histórica con recursos limitados de anotación.

No consta que el modelo exponga un pipeline de inferencia en el Hub ni idiomas declarados; su ámbito funcional es el reconocimiento de texto manuscrito, no la generación de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con cabeza CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de secuencia a nivel de línea de imagen, no de texto) |
| Tipos de cuantización | No disponible (solo se distribuyen pesos safetensors en precisión original) |
| Idiomas soportados | No disponible (tarea de reconocimiento de escritura manuscrita) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CRNN de PyLaia: cinco bloques convolucionales que extraen características espaciales de la imagen de la línea manuscrita, seguidos de una red BiLSTM de tres capas que modela la secuencia y una capa de salida con pérdida CTC para alinear predicciones y transcripciones sin segmentación por carácter. El entrenamiento se realizó desde cero (sin preentrenamiento) sobre la partición «Option-B» del corpus HHD, en la ejecución `lc_hhdonly_n2000_o44_s44` con semilla 44.

El experimento corresponde a un punto de la curva de aprendizaje: 2000 líneas de entrenamiento anotadas por 173 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 44). Se aplicó aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`) y no se realizó una segunda fase de ajuste. El mejor checkpoint se seleccionó en el epoch 48 evaluando sobre el 20 % de escritores de desarrollo, fijos para el experimento. No se documenta el número de tokens ni la composición detallada de datos más allá de la procedencia HHD, ni el uso de RLHF o DPO (no aplicables a una tarea CTC supervisada).

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea de texto, mediante transcripción secuencia a secuencia con decodificación CTC greedy.
- Extracción de características visuales con convoluciones y modelado secuencial bidireccional con BiLSTM.
- Generalización a escritores no vistos dentro del conjunto de desarrollo de HHD (20 % de escritores).
- Funciona como componente de un pipeline de OCR/HTR más amplio (preprocesado de imagen, segmentación de líneas, postprocesado).
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- Multilingüismo: no disponible; el entrenamiento se limita al corpus HHD.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas escaneadas a texto plano con CER 0.0839, útil como primer pase para proyectos de acceso a fondos documentales cuando se dispone de líneas segmentadas.
- Evaluación de curvas de aprendizaje en HTR: sirve como referencia reproducible (2000 líneas, 173 escritores, semilla 44) para estimar cuánta calidad se obtiene con pocas anotaciones frente a configuraciones con más datos.
- Selección de modelos en entornos de anotación escasa: su WER de 0.3620 documenta el límite de error a nivel de palabra, lo que permite decidir si un corpus pequeño justifica anotar más o cambiar de enfoque.
- Integración en pipelines de bajo coste: con ~5,3 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de consumo para procesar lotes de líneas sin infraestructura pesada.
- Investigación comparativa de arquitecturas: sirve de punto de partida para comparar CRNN+CTC estilo PyLaia con modelos transformer de reconocimiento de escritura sobre el mismo split.
- Reproducción de experimentos: los archivos `results.json`, `test_predictions.tsv` y los logs de entrenamiento incluidos en el repositorio permiten auditar métricas y reproducir la evaluación sobre las mismas particiones.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.0839 | Test HHD Option-B (955 líneas, decodificación greedy, entrada con contraste estirado) |
| WER | 0.3620 | Test HHD Option-B (955 líneas, decodificación greedy, entrada con contraste estirado) |
| Mejor epoch | 48 | Validación (20 % de escritores fijos) |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) ni resultados frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; por el tamaño (5,3 millones de parámetros), es previsible que quepa ampliamente en GPU de consumo, aunque no se aportan cifras medidas.
- GPU recomendadas: no disponible; al ser un modelo pequeño, cualquier GPU moderna (incluidas RTX de gama media) sería suficiente en principio, pero no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente sí, sin datos verificados.
- Opciones de despliegue: el repositorio incluye `model.safetensors`, por lo que el despliegue dependerá del código de inferencia PyLaia-compatible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s44` | 5,3 M | Línea de imagen (sin contexto de texto) | CER 0.0839 / WER 0.3620 en HHD Option-B | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de otros modelos de la misma tarea o del mismo conjunto para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado con solo 2000 líneas de 173 escritores: la cobertura de estilos caligráficos es reducida y el WER de 0.3620 refleja un error alto a nivel de palabra.
- Sesgos conocidos: no documentados, pero los sesgos de estilo de escritura del subconjunto de 173 escritores de HHD pueden penalizar la generalización a otras manos, épocas o idiomas.
- Riesgo de error de transcripción y de alucinación de caracteres: inherente a la decodificación CTC greedy; el modelo puede producir inserciones o sustituciones especialmente en regiones de baja calidad de imagen.
- Requiere preprocesado específico: la métrica reportada se obtiene con entrada contrastada y decodificación greedy; otros preprocesados pueden degradar los resultados.
- Restricciones de licencia: MIT permite uso comercial sin restricciones adicionales conocidas, pero el corpus subyacente HHD puede tener condiciones propias no reflejadas en la model card.
- No hay pipeline declarado en el Hub ni idiomas verificados; no debe asumirse soporte multilingüe ni uso fuera de HTR.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s44
- Partición de datos referenciada: `cyttic/hhd-optionb-split` (en Hugging Face)
- Código de aumento de datos citado en la model card: `exp42_pinkas/pinkas_augment.py` (ubicación exacta no disponible)
- Otros enlaces (paper, blog, demo): no disponibles

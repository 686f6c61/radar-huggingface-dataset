# Hieu510/vsl-svm

## Resumen

`vsl-svm` es un clasificador de reconocimiento de lenguaje de signos vietnamita (VSL) que identifica 115 clases de palabras a partir de vídeos, publicado por el usuario Hieu510 como resultado final del proyecto VSL-ML_Project. No es un modelo de lenguaje neuronal: es un pipeline clásico de scikit-learn compuesto por `StandardScaler` y una máquina de vectores soporte (`SVC`) con kernel RBF, entrenado sobre vectores de 326 características extraídas de landmarks de MediaPipe (pose y manos).

El modelo se entrenó con 3.303 vídeos procedentes de dos fuentes: 1.501 vídeos grabados por el propio equipo (51 clases) y 1.802 vídeos del conjunto público ViSignLanguage-Video (64 clases adicionales sin solapamiento). La evaluación mediante validación cruzada de 3 folds agrupada por persona arrojó un Macro-F1 de 0,853 ± 0,020, lo que lo convierte en una referencia ligera y reproducible para tareas de reconocimiento de signos aislados.

Su relevancia radica en que demuestra que un enfoque clásico con ingeniería de características explícita puede alcanzar un rendimiento sólido en reconocimiento de signos sin necesidad de GPUs ni modelos profundos, siempre que se reproduzca exactamente la cadena de preprocesado del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `StandardScaler` + `SVC` (kernel RBF, C=100, gamma=0.001, class_weight="balanced", probability=True) |
| Parametros totales | No disponible (no es una red neuronal; el modelo es un SVM con vectores de soporte sobre 326 características) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 326 características por clip; secuencia temporal remuestreada a 48 fotogramas) |
| Tipos de cuantizacion | No disponible (formato joblib/pickle) |
| Idiomas soportados | Lenguaje de signos vietnamita (115 clases de palabras); idiomas naturales no disponibles |
| Licencia | CC BY 4.0 |
| Formato de pesos | `svm_final.joblib` (diccionario serializado con joblib), acompañado de `classes.json` y `feature_names.json` |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal, sino un pipeline clásico de aprendizaje automático supervisado. La entrada es un vector de 326 características por clip, generado a partir de landmarks de MediaPipe: 33 puntos de pose con 4 valores cada uno (132), 21 puntos de mano izquierda con 3 valores (63) y 21 puntos de mano derecha con 3 valores (63), lo que da una matriz inicial de `(n, 258)` por vídeo. El preprocesado recorta el segmento del signo, aplica relleno de 4 fotogramas en los extremos, elimina detecciones espurias de mano con tamaño mínimo 0,02, interpola huecos cortos de hasta 5 fotogramas, normaliza respecto a los hombros (origen en el punto medio y escala por la distancia entre hombros), corrige la relación de aspecto `W/H` y remuestrea a 48 fotogramas, produciendo una secuencia de `(48, 275)`.

El entrenamiento se realizó sobre 3.303 vídeos de 115 clases: 1.501 vídeos propios (51 clases, incluida `00_IDLE`) y 1.802 vídeos de ViSignLanguage-Video (64 clases sin solapamiento). Se descartaron 106 vídeos por contener pocos fotogramas con manos visibles. La selección de hiperparámetros se hizo con validación cruzada de 3 folds agrupada por persona, obteniendo un Macro-F1 de 0,853 ± 0,020 antes de reentrenar el modelo final con todos los datos. El pipeline incluye el escalador dentro del propio objeto, de modo que no requiere un fichero de normalización separado. La salida de `predict` se obtiene por votación uno-contra-uno del SVC, mientras que `predict_proba` usa escalado de Platt con validación interna; el autor advierte que usar `argmax(predict_proba)` en lugar de `predict` reduce el Macro-F1 entre 5 y 9 puntos y cambia la etiqueta en aproximadamente el 8 % de los vídeos (264 de 3.303). El modelo incluye un umbral de confianza de 0,047436 (mediana de 6 umbrales de validación) para marcar predicciones poco fiables.

## Capacidades

- Clasificación de 115 clases de palabras del lenguaje de signos vietnamita a partir de vídeos.
- Detección de la clase `00_IDLE` cuando no se detectan manos o no se puede normalizar respecto a los hombros.
- Salida de probabilidades por clase mediante `predict_proba` (matriz de `(n, 115)`), con umbral de confianza configurable.
- Procesamiento de vídeo mediante landmarks de MediaPipe (pose y manos), con preprocesado robusto frente a huecos cortos y detecciones espurias.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Traducción de signos aislados en tiempo real: el modelo clasifica cada clip de vídeo en una de las 115 palabras VSL, adecuado para aplicaciones de accesibilidad que conviertan gestos en texto o voz.
- Sistemas de comunicación asistida para personas sordas en Vietnam: integrado en una aplicación móvil o web que capture vídeo con la cámara y muestre la palabra reconocida, usando el umbral de confianza para evitar falsos positivos.
- Educación y aprendizaje de VSL: una herramienta que evalúe si el gesto del estudiante coincide con la palabra objetivo, aprovechando las probabilidades por clase para dar retroalimentación.
- Investigación en reconocimiento de signos: línea base reproducible con Macro-F1 documentado (0,853 ± 0,020) para comparar enfoques clásicos frente a modelos profundos.
- Prototipado de bajo coste en CPU: al ser un SVM sobre 326 características, puede ejecutarse en dispositivos sin GPU, útil para entornos educativos o de recursos limitados.
- Filtrado y etiquetado de vídeos en corpus VSL: clasificación automática de clips para anotar o depurar conjuntos de datos antes de entrenar modelos mayores.
- Integración en pipelines de preprocesado: el código de extracción de características (`landmarks_to_features`, `predict_landmarks`) puede reutilizarse como módulo de detección de actividad de signos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación cruzada 3 folds agrupada por persona) | 0,853 ± 0,020 |
| Vídeos de entrenamiento final | 3.303 |
| Clases | 115 |
| Diferencia de etiqueta entre `predict` y `argmax(predict_proba)` | ~8 % de los vídeos (264/3.303) |
| Penalización de Macro-F1 al usar `argmax(predict_proba)` | 5–9 puntos en los 3 folds |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo es un SVM sobre vectores de 326 características y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos de bajo consumo.
- Opciones de despliegue: carga directa con `joblib.load` en Python (scikit-learn 1.x, Python 3.11.9 según la versión registrada), o integración en servicios web mediante FastAPI o Flask. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen principalmente del coste de extracción de landmarks con MediaPipe, no del SVM.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hieu510/vsl-svm` | SVM (scikit-learn) | 115 | 326 características de landmarks | CC BY 4.0 | Hugging Face |
| Modelos de reconocimiento de signos basados en CNN/LSTM | Red neuronal | No disponible | Vídeo o landmarks | No disponible | No disponible en la información proporcionada |
| ViSignLanguage-Video (conjunto de datos) | Dataset | 64 (fuente B) | Vídeo | CC BY 4.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoría en la información proporcionada. La comparación más cercana es el conjunto de datos ViSignLanguage-Video, que aporta 64 de las 115 clases, pero no es un modelo.

## Limitaciones y advertencias

- El modelo solo reconoce 115 clases de palabras aisladas en lenguaje de signos vietnamita; no realiza traducción continua ni reconocimiento de frases.
- La entrada debe generarse exactamente con el código del repositorio (`landmark_utils.py`, `preprocess.py`, `make_features.py`); reimplementar el preprocesado provoca desalineación de características y degradación del rendimiento.
- Debe usarse `predict` y no `argmax(predict_proba)` para obtener la etiqueta; hacerlo de otro modo reduce el Macro-F1 entre 5 y 9 puntos.
- El fichero `svm_final.joblib` es un pickle: solo debe cargarse desde fuentes de confianza por riesgo de ejecución de código arbitrario.
- El rendimiento depende de la calidad de la detección de landmarks; vídeos con manos o hombros no visibles se asignan a `00_IDLE` o devuelven `None` en la normalización.
- La evaluación se hizo con validación cruzada agrupada por persona, pero el modelo final se reentrenó con todos los datos; no hay una estimación independiente sobre un conjunto de test externo.
- Sesgos conocidos: no disponibles en la información proporcionada; el conjunto de entrenamiento procede de un grupo pequeño de grabadores y de un corpus público, por lo que la generalización a otros signantes, iluminaciones o fondos no está cuantificada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza; el umbral de 0,047436 mitiga parcialmente este problema.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; el autor indica que no se redistribuyen los vídeos originales, solo características derivadas.
- No se han publicado datos sobre latencia, throughput ni consumo de recursos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hieu510/vsl-svm
- Repositorio GitHub del proyecto: https://github.com/KhoaTranFitus/VSL-ML_Project
- Conjunto de datos ViSignLanguage-Video: https://huggingface.co/datasets/star092304/ViSignLanguage-Video
- PTIT AI Challenge: https://aichallenge.ptit.edu.vn/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

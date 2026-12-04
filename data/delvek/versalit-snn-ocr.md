# delvek/versalit-snn-ocr

## Resumen

Versalit SNN-OCR es un sistema de reconocimiento óptico de caracteres (OCR) para texto impreso cuyo clasificador de caracteres es una red neuronal de pulsos (Spiking Neural Network, SNN) implementada desde cero en PyTorch puro, sin dependencias de librerías especializadas como snnTorch o Norse. Lo desarrolla Delvek de Sousa, ingeniero de IA e investigador de la UFPA, dentro de la serie de modelos neuromórficos de Versalit. El modelo reconoce los caracteres 0–9 y A–Z en mayúsculas (36 clases) a partir de imágenes de 28×28 píxeles.

La relevancia del proyecto es fundamentalmente técnica y educativa: demuestra que un clasificador basado en neuronas LIF (Leaky Integrate-and-Fire) con gradiente subrogado puede entrenarse y desplegarse en un pipeline de OCR completo usando únicamente PyTorch, Pillow y NumPy. Con 415.716 parámetros y 12 pasos temporales, alcanza un 94,7% de accuracy sobre 3.600 caracteres sintéticos nuevos, según las métricas declaradas por el autor.

No es un modelo de lenguaje ni un transformer: es una CNN con dinámica temporal de pulsos que incluye además todo el pipeline clásico de OCR (binarización de Otsu, segmentación por proyección vertical, normalización y reconstrucción del texto). Su tamaño reducido y su licencia Apache-2.0 lo hacen adecuado para experimentación en computación neuromórfica y para tareas de OCR controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con neuronas LIF (Spiking Neural Network), entrenada con gradiente subrogado (arctan) y backpropagation through time |
| Parametros totales | 415.716 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 28×28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (.pt) |
| Pasos de tiempo (timesteps) | 12 |
| Neuronio | LIF con β = 0,85, umbral 1,0, reset a cero tras disparo |
| Clases reconocidas | 0–9 y A–Z mayúsculas (36 clases) |
| Entrada | imagen de carácter 28×28 píxeles |
| Dependencias | PyTorch, Pillow, NumPy (FastAPI solo para la API) |

## Arquitectura y entrenamiento

La red procesa la imagen de 28×28 como una corriente constante durante 12 pasos temporales. En cada paso, las neuronas LIF integran la entrada, disparan un pulso cuando el potencial de membrana supera el umbral y se resetean a cero. La topología es: Conv 3×3 (16 canales) + LIF → MaxPool → Conv 3×3 (32 canales) + LIF → MaxPool → FC (256) + LIF → FC (36) que solo acumula potencial. La clase predicha es la de mayor potencial medio a lo largo del tiempo.

El pulso no es derivable, por lo que el entrenamiento usa un gradiente subrogado: en el forward el disparo es una función escalón y en el backward se emplea la derivada de arctan, con retropropagación a través del tiempo. El entrenamiento puede realizarse con un generador sintético de caracteres en el momento (fuentes TrueType del sistema, rotación de ±15°, desenfoque, ruido y desplazamiento aleatorios, de modo que cada época ve caracteres nuevos) o con el dataset EMNIST byclass. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset de entrenamiento final, ni si hubo ajuste por RLHF o DPO (no aplicable en este tipo de modelo).

## Capacidades

- Reconocimiento de texto impreso de los caracteres 0–9 y A–Z en mayúsculas (36 clases).
- Clasificación de caracteres individuales a partir de imágenes de 28×28 píxeles.
- Pipeline OCR completo incluido: binarización de Otsu con inversión automática cuando el fondo es claro, segmentación por proyección vertical, normalización a 28×28 preservando el aspecto, clasificación y reconstrucción del texto con detección de espacios por distancia entre letras.
- Salida de texto con puntuación de confianza (por ejemplo, 'HELLO2028' con confianza 0,86 en el ejemplo del repositorio).
- API HTTP mediante FastAPI con endpoint POST /ocr para subir imágenes y obtener el texto reconocido.
- Visualización de los pulsos por capa y del potencial de membrana de la salida.
- Capacidades multilingües limitadas al alfabeto latino en mayúsculas sin acentos; los idiomas declarados son portugués e inglés.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de matrículas y códigos alfanuméricos: al reconocer únicamente mayúsculas y dígitos, encaja en la lectura de placas, números de serie o códigos de producto en imágenes controladas, siempre con ajuste fino al dominio.
- Lectura de formularios y etiquetas impresas: el pipeline de binarización y segmentación permite procesar líneas de texto impresas en una sola fila, útil para digitalizar etiquetas o tickets con tipografía clara.
- Experimentación en computación neuromórfica: sirve como referencia didáctica y de investigación para estudiar neuronas LIF, gradiente subrogado y backpropagation through time en un caso real y de tamaño reducido.
- Prototipado de sistemas OCR embebidos: con 415.716 parámetros y dependencias mínimas (PyTorch, Pillow, NumPy), es viable en entornos con recursos limitados para pruebas de concepto.
- Servicio HTTP de OCR en microservicios: la API FastAPI incluida permite desplegar el reconocimiento como endpoint POST /ocr dentro de una arquitectura de servicios.
- Generación de datos y aumento de datasets: el generador sintético de caracteres con fuentes TrueType, rotación, ruido y desplazamiento puede reutilizarse para crear corpus de entrenamiento de otros modelos OCR.
- Docencia y demostración de SNN: la visualización de pulsos por capa y del potencial de membrana facilita explicar el funcionamiento interno de una red de pulsos en clase o en artículos divulgativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acurácia general | 94,7% |
| Conjunto de evaluación | 3.600 caracteres sintéticos nuevos (100 por clase, semilla fija) |
| Checkpoint | el publicado en el repositorio |
| Clase O | 85% |
| Clase 0 | 87% |
| Clase B | 89% |
| Clase S | 90% |
| Clase 6 | 91% |
| Clase I | 91% |

Las confusiones más frecuentes son las esperadas en cualquier OCR sin contexto lingüístico: O frente a 0, I frente a 1 y S frente a 5. En el ejemplo del repositorio (demo/hello.png) la salida es 'HELLO2028' con confianza 0,86. No se han publicado resultados comparativos con otros modelos OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de decenas de megabytes, dado que el modelo tiene 415.716 parámetros y procesa imágenes de 28×28.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Funciona también en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: inferencia directa con PyTorch (python -m src.infer), API HTTP con Uvicorn y FastAPI (python -m uvicorn src.api:app --port 8000). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versalit SNN-OCR | SNN (LIF + gradiente subrogado) | 415.716 | 0–9, A–Z | Apache-2.0 | Hugging Face |
| Tesseract OCR | OCR clásico (LSTM) | no disponible | amplio, multilingüe | Apache-2.0 | open source |
| EasyOCR | OCR basado en deep learning | no disponible | multilingüe | Apache-2.0 | open source |
| Modelos SNN OCR de referencia (snnTorch, Norse) | SNN con librerías especializadas | variable | variable | variable | open source |

La comparación directa con Tesseract o EasyOCR no es equivalente en alcance: estos últimos cubren alfabetos completos, minúsculas, acentos y múltiples idiomas, mientras que Versalit SNN-OCR se limita a 36 clases en mayúsculas. Su interés diferencial es la implementación neuromórfica desde cero y su tamaño mínimo. No se dispone de datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Solo reconoce 0–9 y A–Z en mayúsculas; no admite acentos, minúsculas ni otros alfabetos.
- La segmentación por proyección vertical exige texto impreso, en una sola línea y con letras separadas; la escritura manuscrita o las letras pegadas rompen la segmentación.
- Entrenado con datos sintéticos: en fotografías reales con sombras, perspectiva o baja resolución es necesario un ajuste fino con imágenes del dominio de destino.
- No incorpora modelo de lenguaje, por lo que no corrige por contexto confusiones como 0 frente a O o 1 frente a I.
- Riesgo de alucinación bajo en el sentido habitual, pero sí existe riesgo de clasificación errónea en caracteres ambiguos, como reflejan las precisiones del 85–91% en O, 0, B, S, 6 e I.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar los avisos de copyright y licencia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado es de 0.0 GB, por lo que conviene verificar la integridad de los pesos antes de usarlo en producción.
- No se documentan sesgos demográficos ni de otro tipo, dado que el modelo opera sobre caracteres y no sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-snn-ocr
- Página del modelo con explicación completa: https://versalit.ia.br/modelos/snn-ocr.html
- Modelos abiertos de Versalit: https://versalit.ia.br/modelos/
- SNN-Tracker (misma serie neuromórfica): https://huggingface.co/delvek/versalit-snn-tracker
- SNN-Forecast (misma serie neuromórfica): https://huggingface.co/delvek/versalit-snn-forecast
- Match-Analytics (misma serie neuromórfica): https://huggingface.co/delvek/versalit-match-analytics
- SNN-Pistas (misma serie neuromórfica): https://huggingface.co/delvek/versalit-snn-pist

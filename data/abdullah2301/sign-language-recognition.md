# Abdullah2301/sign-language-recognition

## Resumen

`Abdullah2301/sign-language-recognition` es un clasificador de imágenes basado en una red neuronal convolucional (CNN) implementada con Keras y TensorFlow, orientado al reconocimiento de gestos estáticos del alfabeto de la lengua de signos americana (ASL). El autor, Abdullah M., lo desarrolla como proyecto académico dentro del área de Inteligencia Artificial y Ciencia de Datos, entrenándolo en Google Colab sobre el conjunto de datos público ASL Alphabet de Kaggle.

El modelo resuelve una tarea de clasificación multiclase con 29 categorías: las 26 letras del alfabeto (A-Z) más las clases SPACE, DELETE y NOTHING. Recibe imágenes RGB de 128 × 128 píxeles y devuelve una distribución de probabilidad sobre esas 29 clases. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de visión por computador de pequeño tamaño, sin pesos publicados en el repositorio en el momento de redactar esta ficha.

Su relevancia es limitada pero clara en el contexto de accesibilidad y visión por computador aplicada: sirve como punto de partida reproducible para experimentar con clasificación de gestos, aunque carece de métricas publicadas, de pesos disponibles y de soporte para reconocimiento continuo o de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (Conv2D + MaxPooling2D x3, Flatten, Dense, Dropout, Softmax) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 128 x 128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | other |
| Formato de pesos | H5 (Keras), archivo `Sign_Language_CNN.h5` (no presente en el repo) |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional clásica de tres bloques Conv2D + MaxPooling2D seguidos de una capa Flatten, una capa Dense, una capa Dropout y una capa de salida Softmax con 29 neuronas. La entrada es de 128 × 128 píxeles en tres canales RGB. El entrenamiento usa el optimizador Adam, la función de pérdida Sparse Categorical Crossentropy, activaciones ReLU y Softmax, un tamaño de lote de 32 y un máximo de 15 épocas.

El conjunto de datos es el ASL Alphabet de Kaggle, con 29 clases en formato JPG RGB de 200 × 200 píxeles originales. La partición declarada es 70 % entrenamiento, 15 % validación y 15 % prueba. No se documenta el número total de imágenes empleadas, ni el número de parámetros del modelo, ni si se aplicó aumento de datos, normalización o técnicas de regularización más allá del Dropout. Tampoco se documenta ningún proceso de ajuste fino con RLHF/DPO, algo que no aplica a un clasificador de este tipo.

## Capacidades

- Clasificación de imágenes de gestos estáticos de manos en 29 clases del alfabeto ASL (A-Z, SPACE, DELETE, NOTHING).
- Predicción de una única etiqueta por imagen mediante `argmax` sobre la salida Softmax.
- Procesamiento de imágenes RGB redimensionadas a 128 × 128 píxeles.
- Integración con el ecosistema TensorFlow/Keras mediante `load_model`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta capacidades multilingües: las etiquetas de clase están en inglés.
- No soporta visión general, audio, vídeo ni modo de razonamiento extendido ("thinking mode").

## Casos de uso

- Prototipado educativo de visión por computador: el modelo permite a estudiantes cargar una imagen de una mano y obtener la letra ASL predicha, sirviendo como ejemplo completo de un pipeline de clasificación de imágenes con Keras.
- Sistemas de accesibilidad para comunicación básica: puede integrarse en una aplicación que traduzca letras sueltas del alfabeto ASL a texto, útil para deletreo manual de nombres o palabras cortas.
- Investigación en reconocimiento de gestos: sirve como línea base (baseline) frente a la que comparar arquitecturas más modernas como ResNet, EfficientNet o ViT en la misma tarea.
- Aplicaciones de interacción humano-computador: permite mapear gestos estáticos a comandos o entradas de texto en interfaces sencillas.
- Generación de material didáctico: puede alimentar herramientas que muestren al usuario si su gesto de una letra ASL se reconoce correctamente.
- Filtrado previo en pipelines de visión: como clasificador rápido de gestos estáticos dentro de un sistema mayor que luego gestione reconocimiento de movimiento o lenguaje de signos continuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los valores de precisión y pérdida (entrenamiento, validación y prueba) y la matriz de confusión se añadirán tras la evaluación del modelo, pero no aparecen en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; por el tamaño típico de una CNN de tres bloques convolucionales con entrada 128 × 128 RGB, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con soporte TensorFlow, e incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo (`load_model`), TensorFlow Serving, conversión a TensorFlow Lite o ONNX para despliegue en móvil o edge.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abdullah2301/sign-language-recognition | CNN Keras (ASL estático) | no disponible | Imagen 128 x 128 RGB, 29 clases | other | Repo sin pesos publicados |
| Modelos CNN de ASL Alphabet en Kaggle/HF | CNN (ASL estático) | no disponible | Imagen variable, ~29 clases | variable | Variable |
| EfficientNet / ResNet fine-tuned en ASL | CNN preentrenada | decenas de millones | Imagen variable, 29 clases | variable (Apache/MIT según backbone) | Amplia en HF |
| Modelos de reconocimiento de lenguaje de signos continuo (p. ej. basados en vídeo) | Vídeo / secuencia | no disponible | Secuencias de vídeo | variable | Menos comunes |

La comparativa cuantitativa no está disponible porque el modelo no publica métricas ni pesos, lo que impide una comparación rigurosa frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene el archivo de pesos `Sign_Language_CNN.h5` en el momento de redactar esta ficha; el autor indica que lo subirá tras el entrenamiento, por lo que el modelo no es utilizable tal cual.
- No se han publicado métricas de precisión, pérdida ni matriz de confusión.
- Solo reconoce gestos estáticos: las letras J y Z, que en ASL real implican movimiento, están representadas como imágenes estáticas en el dataset, lo que limita su validez.
- Diseñado únicamente para ASL, no para otras lenguas de signos como la lengua de signos india (ISL).
- No traduce frases completas ni implementa reconocimiento continuo en tiempo real.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere consultar al autor.
- Riesgo de sobreajuste al dataset ASL Alphabet de Kaggle y de degradación con condiciones de iluminación, fondo o ángulo distintas a las del conjunto de entrenamiento.
- No se documenta el número de parámetros ni el tamaño real del modelo, lo que dificulta evaluar su coste computacional y su idoneidad para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Abdullah2301/sign-language-recognition
- Dataset ASL Alphabet en Kaggle: https://www.kaggle.com/datasets/grassknoted/asl-alphabet

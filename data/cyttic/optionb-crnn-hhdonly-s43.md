# cyttic/optionb-crnn-hhdonly-s43

## Resumen

`optionb-crnn-hhdonly-s43` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en lectura de líneas de texto manuscrito, desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC, al estilo de PyLaia, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, con un total de 5.329.926 parámetros. El modelo está entrenado desde cero sobre el split "Option-B" del conjunto HHD (`cyttic/hhd-optionb-split`), un dataset de manuscritos históricos.

La relevancia de este modelo es acotada pero concreta: no es un modelo de propósito general, sino un checkpoint de investigación con semilla 43, publicado junto con sus predicciones de test y sus logs de entrenamiento. Alcanza un CER de 0,0660 y un WER de 0,2863 sobre 955 líneas de test evaluadas con decodificación greedy y entrada con contraste estirado. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio está incompleto en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, sin ventana de contexto conceptual) |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de líneas: cinco bloques convolucionales que extraen características visuales secuenciales de la imagen de la línea, seguidos de una BiLSTM de tres capas que modela la secuencia y de una cabeza con pérdida CTC para reconocimiento sin segmentación previa de caracteres. El modelo se entrenó desde cero sobre el split Option-B del conjunto HHD, gestionado por cyttic bajo el identificador `cyttic/hhd-optionb-split`.

El entrenamiento se dividió en dos fases: en la primera, se usó el 80 % de los escritores de entrenamiento y se seleccionó la mejor época (época 60) evaluando sobre el 20 % restante de escritores; en la segunda, se entrenó durante 60 épocas adicionales sobre las 4.821 líneas de entrenamiento completas. La evaluación de test se realizó sobre 955 líneas con decodificación greedy y entrada con contraste estirado, obteniendo un CER de 0,0660 y un WER de 0,2863. No se documentan datos sobre RLHF, DPO ni técnicas de aumento más allá de las propias del pipeline.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas completas (OCR a nivel de línea).
- Decodificación CTC greedy de secuencias de caracteres.
- Modelo entrenado con estrategia de generalización a escritores no vistos (split por escritor).
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión generalista.
- No hay soporte documentado de tool calling, function calling ni agentes.
- Capacidades multilingües: no disponibles en la documentación.
- Capacidad especial: modelo de investigación con checkpoint específico de semilla 43, acompañado de `results.json`, `test_predictions.tsv` y logs de entrenamiento.

## Casos de uso

- Reconocimiento de manuscritos históricos: el modelo procesa líneas de documentos digitalizados y devuelve la transcripción con CER bajo (0,0660 en test), adecuado para digitalización de archivos con escritura homogénea de un conjunto de escritores limitado.
- Transcripción de formularios manuscritos: como lector de líneas, encaja en pipelines donde cada campo del formulario se recorta como imagen de línea antes de pasar por el modelo.
- Reproducción de resultados de investigación: al incluir `results.json`, `test_predictions.tsv` y logs, permite verificar exactamente la línea base del experimento con semilla 43 sobre el split HHD Option-B.
- Evaluación comparativa de arquitecturas CRNN: sirve como referencia cuantitativa (CER/WER) para comparar variantes de blques convolucionales o de profundidad de BiLSTM en el mismo dataset.
- Generación de anotaciones preliminares para reentrenamiento: sus predicciones de test pueden usarse como punto de partida para corrección humana y aumento del corpus, siempre respetando la licencia no comercial.
- Integración en un pipeline de línea base para OCR de manuscrito: al ser un modelo pequeño (5,3 millones de parámetros), puede ejecutarse en CPU para prototipado rápido antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la evaluación de test del propio autor:

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas, greedy, contraste estirado) | 0,0660 |
| WER (test, 955 lineas, greedy, contraste estirado) | 0,2863 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamaño de 5,3 millones de parámetros; cabría holgadamente en cualquier GPU con 1-2 GB de VRAM en precisión fp32, aunque no se publican mediciones concretas.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3090, series RTX 20/30/40) es sobrada; también es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en aceleradores de borde.
- Opciones de despliegue: no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Requeriría el código del pipeline CRNN del autor o una reimplementación compatible con PyLaia/CTG.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Alternativas genéricas de la categoría (CRNN de PyLaia, TrOCR de Microsoft, CRNN con CTC de ámbito académico) no tienen datos de comparación directa en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-s43 | 5.329.926 | no disponible | CER 0,0660 / WER 0,2863 (test propio) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| Alternativas CRNN/TrOCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Modelo de investigación con semilla concreta (43): su propósito es reproducir un experimento, no servir como producto.
- Entrenado sobre un conjunto específico de escritores manuscritos (HHD Option-B); su generalización a otros dominios, idiomas o estilos de escritura no está documentada.
- El tamaño del repo figura como 0.0 GB, lo que puede indicar que los pesos no están efectivamente accesibles o que los metadatos están incompletos.
- No hay idiomas declarados ni pipeline configurado en los metadatos del Hub.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: el CER de 0,0660 implica errores de carácter que pueden acumularse en documentos largos.
- No se documentan sesgos conocidos, pero el sesgo de dominio del dataset de entrenamiento es plausible y debe asumirse en producción.
- No debe usarse como lector OCR generalista sin validación previa sobre el corpus objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s43
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split

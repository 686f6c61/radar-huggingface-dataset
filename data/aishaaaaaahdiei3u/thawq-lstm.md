# Aishaaaaaahdiei3u/thawq-lstm

## Resumen

Thawq · LSTM es un clasificador binario de sentimiento para resenas en arabe, desarrollado por el usuario Aishaaaaaahdiei3u. Se trata de una red LSTM pequena (264.386 parametros) entrenada desde cero en Keras y JAX sobre resenas de reparto de Talabat, sin partir de ningun modelo preentrenado. La tarea es distinguir resenas negativas de positivas en funcion del contexto secuencial de las palabras.

El modelo es relevante como ejemplo de linea base ligera y reproducible: alcanza un 90,49 % de accuracy y un F1 macro de 0,9014 sobre 4.931 resenas de test, cifras comparables a un clasico TF-IDF + LinearSVC (90,85 % de accuracy), pero con un coste computacional minimo y exportacion a ONNX. Su valor practico esta en escenarios de analisis de opiniones en arabe con recursos muy limitados, no en tareas generativas ni de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (embedding 8.000 x 32, LSTM de 32 unidades, estado final, dropout 0,2, softmax) |
| Parametros totales | 264.386 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (truncado a las 32 primeras palabras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 (los datos de entrenamiento tienen licencia independiente) |
| Formato de pesos | Keras (libreria keras) y ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es una LSTM de una sola capa con 32 unidades ocultas que recibe secuencias de hasta 32 tokens. La capa de embedding tiene un vocabulario de 8.000 entradas y dimension 32; tras la LSTM se toma el estado final, se aplica dropout de 0,2 y una capa softmax de dos clases (negativo/positivo). El preprocesado normaliza con NFC, unifica variantes de alef, ta marbuta y ya, elimina diacriticos y signos, y tokeniza por palabras.

El entrenamiento parte de pesos aleatorios (no hay modelo base) y se realizo en local con Keras y JAX, con asistencia de ChatGPT para programacion, entrenamiento, evaluacion y documentacion. El dataset es una version limpia del corpus Talabat de Dheya Mustafa (2025, CC BY 4.0): 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test. El vocabulario se construyo solo con el conjunto de entrenamiento y la seleccion de pesos se hizo por minima perdida de validacion durante un maximo de cuatro epocas. No se usaron datos sinteticos ni tecnicas de aumento. Existe ademas una reimplementacion independiente en PyTorch con semilla 31 que obtuvo 89,56 % de accuracy y F1 macro de 0,8916.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) en resenas arabes.
- Modelado de contexto secuencial limitado a 32 palabras, suficiente para captar negaciones simples.
- Inferencia local ligera mediante ONNX Runtime o Keras.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni de capacidades de agente.
- No soporta vision ni audio.
- No maneja clases neutras: el modelo solo devuelve dos etiquetas.

## Casos de uso

- Analisis de opiniones de reparto de comida: clasificar automaticamente resenas de Talabat en positivas o negativas para alimentar paneles de satisfaccion por restaurante o zona.
- Monitorizacion de calidad en tiempo real: integrar el modelo ONNX en un pipeline de ingestion que etiquete cada nueva resena con latencia de milisegundos y coste minimo.
- Filtrado previo de resenas negativas: priorizar las resenas negativas para que un equipo humano las revise antes, reduciendo el volumen de lectura manual.
- Clasificacion en dispositivos con recursos limitados: al ocupar menos de 1 MB de pesos, puede ejecutarse en moviles o entornos edge sin GPU.
- Linea base para experimentos academicos: servir como referencia reproducible (codigo, datos y semilla documentados) frente a modelos transformer en tareas de sentimiento en arabe.
- Deteccion de quejas sobre servicio de entrega: el modelo esta entrenado con resenas de reparto, por lo que es adecuado para senalar quejas operativas en ese dominio concreto.
- Prototipado rapido en notebooks: el cuaderno de Colab incluido permite reproducir el entrenamiento y la evaluacion sin infraestructura adicional.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| LSTM (Keras, modelo principal) | 90,49 % | 0,9014 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |
| LSTM (reimplementacion PyTorch, semilla 31) | 89,56 % | 0,8916 |

Matriz de confusion del modelo principal (filas = verdad, negativo y luego positivo): `[[1765, 284], [185, 2697]]`, sobre 4.931 resenas de test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 50 MB; los pesos ocupan 264.386 parametros (del orden de 1 MB en float32).
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, e incluso en Raspberry Pi o moviles.
- Opciones de despliegue: ONNX Runtime (ejemplo incluido en la model card), Keras/TensorFlow, JAX; no hay soporte documentado para vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test Talabat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq · LSTM | 264.386 | 32 tokens | 90,49 % | Apache 2.0 | Hugging Face (Keras/ONNX) |
| TF-IDF + LinearSVC (referencia del autor) | no disponible | bolsa de palabras | 90,85 % | no disponible | implementacion de referencia |
| LSTM PyTorch (reimplementacion) | no disponible | 32 tokens | 89,56 % | no disponible | experimento del autor |

No se dispone de comparativas con modelos transformer arabes en la informacion proporcionada.

## Limitaciones y advertencias

- No reconoce neutralidad: solo devuelve dos clases y fuerza una etiqueta positiva o negativa.
- Trunca la entrada a las 32 primeras palabras, por lo que pierde informacion en resenas largas.
- Fallos documentados con negacion: clasifico como positiva la frase «الخدمة مش ممتازة» (servicio no excelente).
- No hay evidencia de generalizacion a dialectos distintos del usado en el corpus; en concreto, no hay datos sobre dialecto yemeni.
- El dominio esta limitado a resenas de reparto de Talabat; puede degradarse en otros dominios.
- El modelo no debe usarse de forma aislada para tomar decisiones sobre personas.
- La licencia Apache 2.0 cubre pesos y codigo, pero los datos de entrenamiento tienen licencia independiente (CC BY 4.0 del corpus Talabat), lo que hay que respetar en uso comercial.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas por sesgo del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-lstm
- Demo: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lstm-demo
- Laboratorio de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Cuaderno de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/Aishaaaaaahdiei3u/thawq-lstm/blob/main/notebook.ipynb
- Corpus original Talabat (Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

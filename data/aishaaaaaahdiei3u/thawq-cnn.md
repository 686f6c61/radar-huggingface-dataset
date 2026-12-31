# Aishaaaaaahdiei3u/thawq-cnn

## Resumen

Thawq-cnn es un clasificador binario de sentimiento para resenas en arabe, desarrollado por el usuario Aishaaaaaahdiei3u y publicado con licencia Apache 2.0. Se trata de una red neuronal convolucional (CNN) entrenada desde cero con Keras y JAX, sin modelo base preentrenado, sobre un corpus de resenas de la plataforma de reparto Talabat. El modelo clasifica cada resena como positiva o negativa y alcanza un 90,81 % de accuracy y un F1 macro de 0,9045 sobre 4.931 resenas de test retenidas.

El modelo es deliberadamente pequeno (260.754 parametros) y esta pensado como ejercicio de referencia sobre el comportamiento de las CNN en tareas de analisis de sentimiento en arabe, en particular frente a fenomenos como la negacion. Incluye pesos en formato Keras y ONNX, un tokenizador propio y demos interactivas en Hugging Face Spaces. Su relevancia actual es limitada frente a los LLM, pero resulta util como linea base ligera y desplegable en entornos sin GPU para clasificacion de resenas en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) sobre embeddings |
| Parametros totales | 260.754 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (truncado a las 32 primeras palabras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras y ONNX (model.onnx) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de texto sencilla: capa de embedding de 8.000 vocabulario x 32 dimensiones, seguida de una Conv1D con 48 filtros de anchura 3, global max pooling, dropout de 0,2 y capa softmax de dos clases (positivo/negativo). El modelo se entreno desde pesos aleatorios con Keras y JAX en local, sin modelo base ni fine-tuning de un transformer. La seleccion de pesos se hizo por menor perdida de validacion durante un maximo de cuatro epocas.

Los datos provienen del dataset Talabat de Dheya Mustafa (2025), distribuido bajo CC BY 4.0, a traves de una copia del autor. El preprocesado incluye eliminacion de diacriticos, normalizacion de letras (alef, ta marbuta, etc.) y comprobacion de duplicados. La particion es de 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test. El vocabulario se construyo unicamente con el conjunto de entrenamiento. No se emplearon tecnicas de data augmentation ni frases sinteticas adicionales. La model card menciona que ChatGPT colaboro en la programacion, el entrenamiento, la evaluacion y la documentacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas en arabe.
- Deteccion de patrones locales entre palabras adyacentes mediante convolucion de anchura 3.
- Inferencia ligera en CPU mediante ONNX Runtime.
- Tokenizacion y limpieza de texto arabe incluidas en el propio flujo de inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo arabe.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de reparto en produccion ligera: el modelo puede etiquetar automaticamente resenas de Talabat o plataformas similares como positivas o negativas en entornos sin GPU, con 260.754 parametros y salida softmax en milisegundos.
- Linea base para experimentos academicos: sirve como referencia para comparar CNN frente a TF-IDF + LinearSVC (90,85 % de accuracy en la misma particion) o frente a transformers en arabe.
- Monitorizacion de sentimiento en tiempo real: al ejecutarse via ONNX Runtime en CPU, puede integrarse en un pipeline de streaming que procese resenas conforme llegan.
- Filtrado previo en sistemas de atencion al cliente: puede usarse como primera capa para enrutar resenas negativas a un agente humano y las positivas a respuestas automaticas.
- Analisis de negacion y robustez linguistica: la demo "thawq-lab" permite estudiar como la CNN reacciona a la insercion de "mish" (negacion) o a errores ortograficos, util para investigacion sobre sesgos de modelos ligeros.
- Educacion y prototipado: al ser un modelo pequeno, entrenado desde cero y con notebook en Colab, es adecuado para docencia sobre NLP en arabe y para validar pipelines de tokenizacion y despliegue ONNX.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| CNN (Keras, modelo publicado) | 90,81 % | 0,9045 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |
| CNN (PyTorch, reentrenamiento independiente, semilla 31) | 88,89 % | 0,8844 |

Matriz de confusion del modelo Keras (filas = verdad, negativo y positivo): `[[1761, 288], [165, 2717]]`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB (modelo de 260.754 parametros).
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (ejemplo incluido en la model card), Keras/TensorFlow, y exportacion a otros runtimes compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (misma particion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq-cnn (Keras) | 260.754 | 32 tokens | 90,81 % | Apache 2.0 | Hugging Face |
| TF-IDF + LinearSVC | no disponible | no aplica | 90,85 % | no disponible | Referencia en la model card |
| Thawq-cnn (reentrenamiento PyTorch) | no disponible | 32 tokens | 88,89 % | Apache 2.0 | Referencia en la model card |

No se dispone de comparativas frente a transformers en arabe (como AraBERT o modelos multilingues) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no reconoce la clase neutra; solo distingue positivo y negativo.
- Trunca la entrada a las 32 primeras palabras, por lo que pierde informacion en resenas largas.
- La model card reporta un fallo concreto: la frase "الخدمة مش ممتازة" (servicio no excelente) se clasifica como positiva, lo que evidencia debilidades en el manejo de la negacion.
- No hay evidencia de generalizacion a dialectos arabes distintos del presente en los datos (por ejemplo, dialecto yemeni).
- El modelo puede describir la calidad del servicio de reparto, pero no debe usarse de forma aislada para tomar decisiones sobre personas.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos, como muestra la matriz de confusion.
- La licencia Apache 2.0 cubre pesos y codigo original, pero los datos de entrenamiento tienen licencia independiente (CC BY 4.0).
- No se recomienda su uso en produccion sin validacion adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-cnn
- Demo: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-cnn-demo
- Laboratorio de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Notebook en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/Aishaaaaaahdiei3u/thawq-cnn/blob/main/notebook.ipynb
- Fuente de datos (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

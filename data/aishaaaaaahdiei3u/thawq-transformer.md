# Aishaaaaaahdiei3u/thawq-transformer

## Resumen

Thawq-transformer es un clasificador binario de sentimiento para resenas de texto en arabe, desarrollado por el usuario Aishaaaaaahdiei3u y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer pequeno entrenado desde cero (sin modelo base preentrenado) con Keras y JAX, disenado especificamente para analizar resenas de un servicio de entrega de comida (Talabat) y determinar si la opinion es positiva o negativa. El modelo cuenta con 265.634 parametros y una ventana de contexto fija de 32 tokens, lo que lo convierte en una pieza muy ligera y facil de desplegar.

Su relevancia radica en que demuestra que un transformer diminuto entrenado desde cero puede igualar practicamente a una linea base clasica de TF-IDF + LinearSVC en una tarea concreta de analisis de sentimiento en arabe (90,73 % de accuracy frente a 90,85 %), con un coste computacional minimo y exportable a ONNX. Es un ejemplo util de ingenieria de modelos compactos para dominios acotados, aunque con limitaciones importantes: no maneja negacion de forma fiable, no detecta neutralidad y solo cubre un dominio muy especifico.

El modelo se publica junto con un dataset propio de resenas (thawq-reviews), un demo en Spaces, un cuaderno de Colab y un laboratorio de pruebas de robustez, todo orientado a la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 cabezas de self-attention de 16 dimensiones, conexiones residuales, layer normalization, feed-forward de 64 unidades, mean pooling, dropout 0,2, softmax) |
| Parametros totales | 265.634 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en Keras y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 (los datos de entrenamiento tienen licencia independiente CC BY 4.0) |
| Formato de pesos | Keras y ONNX (model.onnx), con tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de dimensiones muy reducidas: embedding de 8.000 entradas por 32 dimensiones, posiciones aprendidas, dos cabezas de self-attention de 16 dimensiones cada una, conexiones residuales, layer normalization, capa feed-forward de 64 unidades, mean pooling sobre la secuencia, dropout de 0,2 y una capa final softmax para clasificacion binaria. El tokenizador trunca las secuencias a 32 palabras tras un proceso de limpieza que normaliza caracteres arabes (alef, ta marbuta, etc.), elimina diacriticos y signos de puntuacion.

El entrenamiento se realizo desde cero con Keras y JAX en local, con asistencia de ChatGPT para programacion, entrenamiento, evaluacion y documentacion. No se partio de ningun modelo base. Los datos provienen del dataset Talabat de Dheya Mustafa (2025), publicado bajo CC BY 4.0, del que se eliminaron diacriticos, se normalizaron caracteres y se deduplicaron las entradas. El conjunto se dividio en 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test. El vocabulario se construyo unicamente a partir del conjunto de entrenamiento. La seleccion de pesos se hizo por menor perdida de validacion durante un maximo de cuatro epocas. No se emplearon datos sinteticos ni tecnicas de aumento de datos. Ademas, se realizo una comparacion independiente en PyTorch con semilla 31 que alcanzo 88,62 % de accuracy y un Macro F1 de 0,8827.

## Capacidades

- Clasificacion binaria de sentimiento (positivo o negativo) en resenas en arabe.
- Procesamiento de texto en arabe estandar con normalizacion basica de caracteres y eliminacion de diacriticos.
- Inferencia ligera mediante ONNX Runtime o Keras.
- Salida de probabilidades por clase (softmax de dos clases).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada exclusivamente al arabe.
- No detecta sentimiento neutro: solo existe la dicotomia positivo/negativo.

## Casos de uso

- Clasificacion de resenas de plataformas de entrega de comida: el modelo puede etiquetar automaticamente resenas de usuarios en arabe como positivas o negativas, lo que permite agregar puntuaciones de satisfaccion por restaurante o zona con un coste de inferencia minimo.
- Monitorizacion de reputacion en tiempo real: al ser un modelo de 265.634 parametros y exportable a ONNX, puede ejecutarse en CPU en entornos de bajo recursos para procesar flujos continuos de resenas y disparar alertas cuando aumenta el volumen de opiniones negativas.
- Analisis de sentimiento en encuestas de satisfaccion: integrable en pipelines de procesamiento de respuestas abiertas en arabe para convertir texto libre en indicadores cuantitativos.
- Filtrado previo en sistemas de atencion al cliente: el modelo puede preclasificar mensajes entrantes para enrutar quejas hacia agentes humanos y felicitaciones hacia canales de seguimiento automatico.
- Investigacion academica sobre modelos compactos: sirve como referencia reproducible para comparar transformers entrenados desde cero frente a lineas base clasicas (TF-IDF + LinearSVC) en tareas de PLN en arabe.
- Prototipado rapido en entornos educativos: su tamano reducido y su disponibilidad en Keras y ONNX permiten usarlo en cuadernos de Colab o en aulas para ilustrar el funcionamiento de self-attention y clasificacion de texto.
- Analisis de opiniones en dialectos arabes cercanos al estandar: con las debidas precauciones por la falta de evidencia de generalizacion a dialectos como el yemeni, puede emplearse en estudios exploratorios sobre resenas de servicios en zonas donde se use arabe estandar.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| TRANSFORMER (Keras) | 90,73 % | 0,9048 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |
| Transformer en PyTorch (semilla 31) | 88,62 % | 0,8827 |

Matriz de confusion del modelo Keras (filas = verdad, negativo y luego positivo): `[[1836, 213], [244, 2638]]`.

Los resultados se obtuvieron sobre 4.931 resenas de Talabat reservadas para test. El transformer Keras queda practicamente empatado con la linea base TF-IDF + LinearSVC, lo que sugiere que para este dominio y tamano de contexto la ventaja de la atencion es marginal.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en punto flotante de 32 bits; el modelo completo ocupa 265.634 parametros, por lo que cabe holgadamente en cualquier GPU, CPU o incluso microcontrolador con ONNX Runtime.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobrada y probablemente infrautilizada.
- Cabe en GPU consumer: si, en cualquier modelo, incluidos portatiles integrados.
- Opciones de despliegue: ONNX Runtime (recomendado para produccion ligera), Keras/TensorFlow, JAX, y exportacion a otros runtimes compatibles con ONNX. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thawq-transformer | 265.634 | 32 tokens | 90,73 % (Keras) / 88,62 % (PyTorch) | Apache 2.0 | Hugging Face (Keras, ONNX) |
| TF-IDF + LinearSVC (linea base del autor) | No aplica (modelo clasico) | No aplica (bolsa de palabras) | 90,85 % | No especificada | Reproducible en el cuaderno del autor |
| Modelos arabes preentrenados tipo AraBERT | Cientos de millones (no disponible en la ficha) | 512 tokens (tipico) | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| Otros clasificadores arabes de sentimiento en HF | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con modelos preentrenados arabes no puede cuantificarse con los datos disponibles; el autor solo reporta la comparacion frente a TF-IDF + LinearSVC. La principal diferencia frente a modelos preentrenados es el coste computacional y la especializacion: thawq-transformer es mucho mas ligero pero tambien mucho mas limitado en contexto y dominio.

## Limitaciones y advertencias

- No detecta sentimiento neutro: el modelo solo devuelve positivo o negativo, lo que puede forzar clasificaciones erroneas en resenas ambiguas o mixtas.
- Manejo deficiente de la negacion: el autor documenta que el modelo clasifico erroneamente la frase «الخدمة مش ممتازة» (servicio no excelente) como positiva, lo que indica que la atencion no captura de forma fiable la negacion en arabe.
- Contexto muy limitado: trunca las resenas a las primeras 32 palabras, por lo que pierde informacion relevante en textos largos.
- Dominio muy acotado: entrenado exclusivamente con resenas de Talabat, por lo que su aplicacion fuera de ese dominio no esta validada.
- Sin evidencia de generalizacion dialectal: el autor advierte explicitamente que no hay pruebas de que el modelo funcione en dialecto yemeni ni en otras variantes del arabe.
- Sesgos potenciales: al entrenarse sobre resenas de una plataforma concreta, puede heredar sesgos de ese corpus (tipo de usuarios, tipo de restaurantes, distribucion de opiniones).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en frases con negacion o vocabulario fuera de dominio.
- Restricciones de licencia: los pesos y el codigo estan bajo Apache 2.0 (uso comercial permitido), pero los datos de entrenamiento tienen licencia independiente CC BY 4.0, por lo que cualquier redistribucion de los datos debe respetar esa atribucion.
- No debe usarse de forma autonoma para tomar decisiones sobre personas, segun advierte el propio autor.
- Diferencia entre implementaciones: los resultados en Keras (90,73 %) y en PyTorch (88,62 %) no son intercambiables; hay que tener claro cual se esta desplegando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-transformer
- Dataset de resenas: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Demo en Spaces: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-transformer-demo
- Laboratorio de pruebas de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Cuaderno de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/Aishaaaaaahdiei3u/thawq-transformer/blob/main/notebook.ipynb
- Fuente de datos original (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

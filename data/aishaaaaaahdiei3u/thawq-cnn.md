# Aishaaaaaahdiei3u/thawq-cnn

## Resumen

Thawq CNN es un clasificador binario de sentimiento para texto en arabe, publicado por el usuario Aishaaaaaahdiei3u en Hugging Face. Se trata de una red neuronal convolucional de una sola capa Conv1D construida con Keras y entrenada desde pesos aleatorios mediante JAX, sin partir de ningun modelo preentrenado. El modelo tiene un tamano muy reducido: 260.754 parametros, con una capa de embedding de 8.000 entradas y dimension 32, filtros Conv1D de anchura 3 y pooling global maximo.

El modelo resuelve una tarea acotada: clasificar resenas de servicios de entrega en arabe como positivas o negativas. El dataset de origen es Talabat (Dheya Mustafa, 2025), distribuido bajo CC BY 4.0, y fue adaptado por el autor en el dataset `Aishaaaaaahdiei3u/thawq-reviews`. Con 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de prueba, el modelo alcanza un 90,81% de accuracy y un 0,9045 de macro F1, en linea con una linea base TF-IDF + LinearSVC (90,85% / 0,9059).

Su relevancia es practica y no arquitectonica: sirve como ejemplo reproducible y extremadamente ligero de un pipeline de clasificacion de texto en arabe, con exportacion a ONNX y demo en Spaces, aunque con limitaciones severas de generalizacion, licencia y cobertura linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre embebidos (embedding 8.000 x 32, Conv1D de 48 filtros y anchura 3, global max pooling, dropout 0,2, softmax) |
| Parametros totales | 260.754 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (truncado explicito a las 32 primeras palabras) |
| Tipos de cuantizacion | no disponible (solo se mencionan pesos Keras y exportacion ONNX) |
| Idiomas soportados | Arabe (ar) |
| Licencia | no disponible (el autor indica que no se ha establecido una licencia nueva para los pesos) |
| Formato de pesos | Keras y ONNX (`model.onnx`, `tokenizer.json`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador convolucional clasico de una sola capa: una tabla de embedding de 8.000 entradas por 32 dimensiones, seguida de una Conv1D de 48 filtros con kernel de tamano 3, pooling global maximo, dropout de 0,2 y una capa softmax de dos clases (negativo/positivo). El tokenizador es propio y se serializa en `tokenizer.json`; el preprocesado normaliza con NFC, sustituye las variantes `أ إ آ ى ة` por `ا ا ا ي ه`, elimina diacriticos y marcas tatweel y conserva unicamente caracteres del rango `ء-ي`. La secuencia se trunca a las 32 primeras palabras.

El entrenamiento se hizo desde regimen aleatorio con Keras y JAX en local, sin modelo base, con seleccion de pesos por menor perdida de validacion en un maximo de cuatro epocas. El vocabulario se construyo exclusivamente con el conjunto de entrenamiento. Los datos provienen de resenas de Talabat (Dheya Mustafa, 2025, CC BY 4.0), a traves de una copia "Thawq", tras eliminar diacriticos, normalizar letras y comprobar duplicados, con particiones de 17.752 (entrenamiento), 1.973 (validacion) y 4.931 (prueba). No se indica el uso de RLHF, DPO ni tecnicas de alineacion; el autor documenta haber recibido asistencia de ChatGPT para la programacion, el entrenamiento, la evaluacion y la documentacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre resenas cortas en arabe.
- Preprocesado ligero y tokenizacion basada en palabras (sin subpalabras); el vocabulario esta fijado en `tokenizer.json`.
- Inicio de sesion con ONNX Runtime para inferencia local ligera (`model.onnx`) y ejecucion via Keras.
- Entrada truncada a 32 palabras, lo que lo limita a textos muy breves.
- No dispone de modo de pensamiento, ni de razonamiento multietapa, ni de tool calling o function calling.
- No soporta vision, audio ni otros dominios distintos del texto.
- Capacidad multilingue: unicamente arabe; no hay evidencia de transferencia a otros idiomas ni de dialectos concretos.

## Casos de uso

- Clasificacion rapida de comentarios de clientes en tiendas o apps de entrega en arabe: con 260.754 parametros y ejecucion sobre CPU via ONNX Runtime, se puede integrar en un servicio de bajo coste que etiqueta feedback binario en tiempo real.
- Enrutado de tickets de atencion al cliente: usar el modelo como primera capa para separar opiniones negativas de positivas y priorizar colas de soporte, siempre con revision humana para decisiones sobre individuos.
- Analisis exploratorio de encuestas internas o reseñas en idioma arabe: prototipado rapido para estimar polaridad agregada en lotes de hasta unos pocos miles de textos, dado su coste minimo de inferencia.
- Modulo educativo o de benchmarking: el pipeline completo (limpieza, tokenizacion, Keras+JAX, exportacion ONNX, notebook) sirve como ejemplo reproducible de clasificacion de texto arabe con datos propios.
- Filtro previo para paneles de opinion en redes o formularios: una pasada barata para separar comentarios negativos relevantes antes de aplicar modelos mayores o clasificadores mas caros.
- Deteccion de avisos negativos en cadenas de mensajeria operativa: al ser extremadamente ligero, puede correr en entornos sin GPU para marcar mensajes with posible queja o insatisfaccion.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| Thawq CNN | 90,81% | 0,9045 |
| TF-IDF + LinearSVC | 90,85% | 0,9059 |

Matriz de confusion reportada (filas = verdad, orden negativo y positivo):

| Clase verdadera | Pred. negativa | Pred. positiva |
|---|---:|---:|
| Negativa | 1761 | 288 |
| Positiva | 165 | 2717 |

Otros resultados de pruebas como MMLU, HumanEval o GSM8K: no disponibles (el modelo no esta disenado para esas tareas y no se han publicado).

## Requisitos de hardware

- VRAM estimada: practicamente despreciable. Con 260.754 parametros en float32 son ~1 MB de pesos; el ONNX ocupa del orden de unos pocos cientos de kilobytes.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, 4070, 4090) seria excesiva y no aporta apenas ventaja.
- Cabe en cualquier dispositivo: portatil, Raspberry Pi, contenedor Docker sin GPU, entorno serverless.
- Opciones de despliegue: ONNX Runtime (el README proporciona un ejemplo con `onnxruntime`), Keras/JAX en local, servidor ligero. No se menciona compatibilidad con llama.cpp, vLLM o TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no se han publicado mediciones; al tratarse de una Conv1D con secuencias de 32 tokens, se espera una latencia de orden de milisegundos a microsegundos en CPU, pero estos valores no estan documentados.

## Comparativa con modelos similares

No hay modelos comparables proporcionados directamente como alternativas. La linea base publicada en la misma model card es TF-IDF + LinearSVC:

| Modelo | Parametros | Contexto | Accuracy | Macro F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Thawq CNN | 260.754 | 32 tokens | 90,81% | 0,9045 | no disponible | Hugging Face (Keras y ONNX) |
| TF-IDF + LinearSVC | no disponible | no aplica | 90,85% | 0,9059 | no disponible | linea base interna, no publicada como modelo |

Alternativas externas de sentiment analysis arabe (por ejemplo modelos BERT multiligue o AraBERT): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no establecida: el autor senala explicitamente que no ha determinado una licencia nueva para los pesos, por lo que el uso comercial queda sin cobertura clara y debe consultarse con el autor.
- Contexto muy corto: la entrada se trunca a las 32 primeras palabras, de modo que se pierde todo el contenido posterior.
- No detecta neutralidad: el modelo solo reparte positivo/negativo y no tiene clase neutra.
- Inestabilidad con negaciones: la model card cita un error concreto, «الخدمة مش ممتازة» clasificada como positiva.
- Sesgo de dominio: el entrenamiento proviene de resenas de Talabat, por lo que el modelo puede estar describiendo la calidad del servicio de entrega mas que la opinion general.
- Sin evidencia de generalizacion a dialectos: el autor indica que no hay pruebas de transferencia al dialecto yemeni.
- No recomendado para decisiones individuales: el propio autor advierte de no usarlo de forma aislada para tomar decisiones sobre personas.
- Riesgo de alucinacion: dado que es un clasificador y no un generador de texto, no produce texto, pero puede etiquetar incorrectamente comentarios sarcasticos o mixtos.
- Evaluacion incompleta fuera de la tarea: no hay pruebas de idiomas distintos del arabe, de textos largos ni de integracion con pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-cnn
- Space de la aplicacion: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-cnn-demo
- Space de pruebas de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Dataset original (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia del dataset original (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Notebook de entrenamiento: disponible en el repositorio del modelo (`./notebook.ipynb`), enlace directo no disponible
- Colab: https://colab.research.google.com/

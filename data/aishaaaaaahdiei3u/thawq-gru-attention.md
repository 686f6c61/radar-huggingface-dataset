# Aishaaaaaahdiei3u/thawq-gru-attention

## Resumen

Thawq GRU-ATTENTION es un clasificador binario de sentimiento para resenas en arabe, creado por el usuario Aishaaaaaahdiei3u. No es un modelo de lenguaje generativo ni parte de una familia preentrenada: se entrena desde pesos aleatorios con Keras (JAX como backend), lo que lo convierte en un modelo de tamano muy reducido (262.435 parametros) orientado a una unica tarea. El autor documenta asistencia de ChatGPT en programacion, entrenamiento, evaluacion y documentacion.

El modelo procesa texto arabe normalizado (sin diacriticos, con normalizacion de letras) y lo mapea a una secuencia de hasta 32 tokens, seguida de una capa GRU de 32 unidades, un mecanismo de atencion aprendida con softmax pooling, dropout de 0,2 y una salida softmax binaria (negativo/positivo). El conjunto de datos proviene de resenas de Talabat (Dheya Mustafa, 2025, CC BY 4.0) y se cuenta con 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test.

Su relevancia es limitada pero ilustrativa: sirve como referencia de un clasificador ligero desplegable en ONNX, con pesos y tokenizador propios, y ofrece una comparacion honesta frente a una linea base TF-IDF + LinearSVC (90,85 % de accuracy frente a 90,75 %). Es un caso de estudio de modelo pequeno, reproducible y con advertencias explicitas sobre sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Secuencia GRU con attention pooling (embedding 8.000 x 32 -> GRU de 32 unidades -> atencion escalar aprendida + softmax pooling -> dropout 0,2 -> softmax) |
| Parametros totales | 262.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens (truncado en prediccion) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible (el autor indica que no ha fijado una nueva licencia para los pesos) |
| Formato de pesos | Keras, ONNX (model.onnx); tokenizador JSON (tokenizer.json) |
| Pipeline | text-classification |
| Tarea | Clasificacion binaria de sentimiento (negativo / positivo) |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Arquitectura basada en una capa de embedding de 8.000 entradas por 32 dimensiones, seguida de una GRU de 32 unidades, un mecanismo de atencion escalar aprendida con softmax pooling, dropout de 0,2 y una capa softmax de dos clases. El vocabulario (8.000 entradas) se construyo unicamente a partir del conjunto de entrenamiento. El preprocesamiento aplica normalizacion NFC, eliminacion de diacriticos y tatweel, normalizacion de letras (أ، إ، آ، ى، ة a sus variantes simples), y filtrado a caracteres arabes.

Entrenamiento desde pesos aleatorios con Keras y JAX en entorno local, sin modelo base preentrenado. Se usaron 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test. La seleccion de pesos se hizo por menor perdida de validacion con un maximo de cuatro epocas. El autor indica que no se emplearon RES (tecnicas de regularizacion adicionales o refinamiento) ni frases sinteticas adicionales. Los datos originales provienen del dataset Talabat de Dheya Mustafa (2025), distribuido bajo CC BY 4.0, en la version "thawq" (ذوق). No se documenta RLHF, DPO ni ninguna tecnica de alineacion, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion binaria de sentimiento (positivo / negativo) de resenas en arabe.
- Normalizacion interna de texto arabe: eliminacion de diacriticos, tatweel y normalizacion de variantes de letras.
- Salida probabilistica mediante softmax de dos clases.
- Exportacion a ONNX para inferencia ligera con onnxruntime, sin dependencia de GPU.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene modo de razonamiento ni etiquetas think.
- Capacidad multilingue: no; unicamente arabe.
- No reconoce la clase neutra: solo dos etiquetas.

## Casos de uso

- Moderacion de resenas en plataformas de comida a domicilio: clasificar comentarios de usuarios en arabe como positivos o negativos antes de mostrarlos o priorizarlos; el modelo es ligero (262.435 parametros) y puede ejecutarse en CPU con ONNX para alto volumen.
- Monitorizacion de satisfaccion en tiempo real: procesar flujos de resenas de pedidos (comida, servicio, envio) y agregar el sentimiento por restaurante o zona; el truncado a 32 tokens es adecuado para resenas cortas.
- Filtrado previo en sistemas de atencion al cliente: separar rapidamente quejas de felicitaciones en bandejas de entrada de soporte en arabe antes de asignarlas a un agente humano.
- Linea base de investigacion en NLP arabe: el modelo y su notebook reproducen un pipeline completo (tokenizador propio, entrenamiento, evaluacion, exportacion ONNX) util como referencia para comparar tecnicas mas avanzadas.
- Deteccion de opiniones adversas sobre envio o entrega: el autor advierte que el modelo puede estar sesgado a describir el servicio de entrega; con esa salvedad, puede usarse como primer filtro de alertas operativas.
- Pruebas de robustez y evaluacion de sesgo: el Space "thawq-lab" permite probar entradas adversariales (por ejemplo, negaciones como "الخدمة مش ممتازة") y documentar la fragilidad de modelos pequenos ante negaciones.
- Prototipado de aplicaciones web ligeras: integrar el modelo ONNX en un backend de bajo coste (sin GPU, con dependencias minimas) para demos de clasificacion de resenas en arabe.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| GRU-ATTENTION (este modelo) | 90,75 % | 0,9046 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |

Matriz de confusion en test (filas = verdad, negativo y luego positivo): `[[1808, 241], [215, 2667]]`. No se publicaron resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 262.435 parametros (del orden de 1 MB en float32) la inferencia cabe sobradamente en CPU.
- GPU recomendadas: no se requiere GPU; funciona en CPU y en cualquier GPU consumer (RTX 3050, RTX 4090, etc.) sin restriccion practica.
- Cabe en consumer GPU: si, y tambien en dispositivos sin GPU (ejecucion con onnxruntime en CPU).
- Opciones de despliegue: ONNX Runtime (formato exportado `model.onnx`), Keras/JAX para entrenamiento, y un Space de Hugging Face ya publicado (demo y laboratorio de robustez). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con modelos GRU de 32 unidades y secuencias de 32 tokens, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy / Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq GRU-ATTENTION | 262.435 | 32 tokens | 90,75 % / 0,9046 | no disponible | Keras, ONNX, repo de 0,0 GB |
| TF-IDF + LinearSVC (linea base del autor) | no disponible (modelo clasico) | no aplica (bolsa de palabras) | 90,85 % / 0,9059 | no disponible | Referencia del propio estudio |
| Otros clasificadores de sentimiento arabe preentrenados (p. ej. basados en BERT) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No hay datos adicionales sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede sesgarse hacia la descripcion del servicio de entrega (Talabat): la evaluacion puede reflejar aspectos logisticos y no solo la calidad del producto o del restaurante.
- No reconoce la clase neutra: toda resena se asigna a positivo o negativo.
- Truncado a 32 tokens: se ignoran las palabras posteriores a la posicion 32, lo que degrada la clasificacion de resenas largas.
- Fragilidad ante negaciones: el autor documenta que "الخدمة مش ممتازة" (el servicio no es excelente) se clasifico erroneamente como positiva.
- No hay evidencia de generalizacion al dialecto yemeni ni a otros dialectos o variedades arabes.
- El autor advierte explicitamente de no usarlo de forma aislada para tomar decisiones sobre personas.
- Licencia no definida: el autor indica que no ha fijado una nueva licencia para los pesos, lo que introduce incertidumbre legal para uso comercial; los datos de origen estan bajo CC BY 4.0.
- Entrenado desde pesos aleatorios con un dataset limitado (17.752 ejemplos), por lo que no tiene capacidades generales fuera de la tarea de clasificacion binaria.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos (241 falsos positivos y 215 falsos negativos en el conjunto de test).
- Zero descargas y zero likes en el momento de la consulta; proyecto muy reciente (creado el 27 de diciembre de 2026) y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-gru-attention
- Demo (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-gru-attention-demo
- Laboratorio de robustez (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Fuente original de datos (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia de los datos: https://creativecommons.org/licenses/by/4.0/
- Notebook del autor: `./notebook.ipynb` (disponible en el repositorio del modelo)
- Badge de Colab enlazado en la model card: https://colab.research.google.com/

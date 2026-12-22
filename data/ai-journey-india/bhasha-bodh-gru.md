# ai-journey-india/bhasha-bodh-gru

## Resumen

Bhasha Bodh bi-GRU es un clasificador de intenciones para hindi desarrollado por Raj y Bhavesh Patil dentro del proyecto ai-journey-india. El modelo recibe una frase en hindi escrito en devanagari y devuelve una de las 60 intenciones definidas por el conjunto de datos MASSIVE (AmazonScience), como pedir una alarma, consultar el tiempo o reproducir una cancion. Es el baseline del proyecto Bhasha Bodh y la primera opcion de su demo publica.

Tecnicamente es un modelo muy pequeno: 508.260 parametros, formado por vectores de palabras de 100 dimensiones (entrenados con word2vec propio sobre 3.162 palabras) y una GRU bidireccional de 128 unidades por direccion, seguida de una capa de clasificacion a 60 clases. Su interes practico es que ocupa 1 MB en ONNX con pesos de 16 bits y ejecuta una inferencia en 0,3 ms p95 en CPU, lo que permite clasificar intenciones en un telefono sin conexion. Su interes pedagogico es que sirve como referencia minima frente a modelos tipo transformer (el propio proyecto incluye una variante MuRIL).

La relevancia actual es acotada pero clara: demuestra que para una tarea cerrada de clasificacion de intenciones en un idioma concreto, un modelo de menos de un millon de parametros puede alcanzar un macro-F1 de 0,784 en el split de test de MASSIVE, muy cerca del 0,787 que consigue un TF-IDF con regresion logistica. Es una linea base honesta y bien documentada, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de palabras (word2vec, 100 dim) + GRU bidireccional (128 unidades por direccion) + capa de clasificacion a 60 clases |
| Parametros totales | 508.260 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de frase; el vocabulario cubre 3.162 palabras) |
| Tipos de cuantizacion | Pesos en fp16 en ONNX; safetensors en precision de entrenamiento (fp16) |
| Idiomas soportados | Hindi (hi), solo en devanagari |
| Licencia | MIT |
| Formato de pesos | safetensors (2,0 MB) y ONNX (1,0 MB con pesos de 16 bits) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de NLP pre-transformer. Primero se construye un vocabulario de 3.162 palabras (mas un token de desconocido) y se entrena un word2vec con skip-gram, 10 muestras negativas por par real y 30 epocas, sobre el propio corpus de hindi de MASSIVE. Cada frase se convierte en una secuencia de indices de vocabulario (el indice 1 representa cualquier palabra desconocida), se pasa por una GRU bidireccional de 128 unidades por direccion y se agrega tomando el maximo por dimension, lo que produce un vector de 256 dimensiones que alimenta una capa lineal de 60 salidas.

El entrenamiento se realizo en una unica GPU de portatil RTX 3050 Ti de 4 GB en fp16, con 20 epocas, batch de 64, optimizador AdamW con learning rate de un ciclo (pico 2e-3), label smoothing de 0,1, dropout de 0,5 y enmascarado aleatorio del 10 % de las palabras. El proceso completo dura aproximadamente un minuto. Se selecciono la epoca con mejor macro-F1 en el conjunto de desarrollo. Los datos provienen del split oficial de hindi (hi-IN) de MASSIVE (arXiv:2204.08582, CC BY 4.0): 11.514 frases de entrenamiento, 2.033 de validacion y 2.974 de test, normalizadas a Unicode NFC, minusculas y sin puntuacion.

## Capacidades

- Clasificacion de intenciones en hindi (devanagari) sobre un conjunto cerrado de 60 etiquetas definidas por MASSIVE.
- Inferencia extremadamente rapida en CPU (0,3 ms p95 con ONNX) y en navegador (0,2 ms de mediana en la misma maquina).
- Ejecucion en dispositivos muy limitados: 1 MB en ONNX con pesos de 16 bits, apto para telefonos sin conexion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo: no produce texto, solo una distribucion de probabilidad sobre 60 intenciones.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al hindi en devanagari; no maneja hindi romanizado (Hinglish).

## Casos de uso

- Asistente de voz offline en telefono: clasificar la intencion de una frase dictada en hindi (alarma, tiempo, musica, llamada) y enrutar al modulo nativo correspondiente sin enviar audio ni texto a la nube, gracias al tamano de 1 MB y a la latencia de 0,3 ms en CPU.
- Enrutado de comandos en aplicaciones moviles para el mercado indio: dado un texto en devanagari escrito por el usuario, decidir que pantalla o accion abrir entre las 60 intenciones de MASSIVE, integrAndolo como primer filtro antes de un modelo mayor.
- Clasificacion por lotes de encuestas o formularios en hindi: procesar miles de respuestas cortas en un servidor modesto, ya que el modelo cabe en cualquier CPU y no requiere GPU.
- Filtrado previo en pipelines de atencion al cliente: etiquetar consultas entrantes en hindi por intencion para dirigirlas a colas especializadas, aceptando el limite de 60 categorias cerradas.
- Docencia y aprendizaje de NLP: usar el modelo como ejemplo reproducible de word2vec + GRU con codigo, datos y evaluacion publicos, para explicar embeddings, redes recurrentes y metricas macro-F1.
- Prototipado de demos web sin backend: la variante ONNX corre en el navegador con latencia de 0,2 ms de mediana, lo que permite demos interactivas de clasificacion de intenciones en hindi sin servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 2.974 frases de test en hindi de MASSIVE y sobre 120 frases propias (una version en devanagari y otra en Hinglish). Los intervalos entre parentesis son intervalos de confianza al 95 %.

| Metrica | bi-GRU | MuRIL |
|---|---|---|
| Hindi test, macro-F1 | 0,784 (0,760-0,814) | 0,839 (0,818-0,866) |
| Hindi test, accuracy | 0,821 (0,807-0,835) | 0,870 (0,857-0,882) |
| Hindi test, F1 en las 10 intenciones mas raras | 0,567 | 0,668 |
| Frases propias en devanagari, accuracy | 0,817 (0,750-0,883) | 0,933 (0,883-0,975) |
| Frases propias en Hinglish, accuracy | 0,267 (0,183-0,350) | 0,850 (0,783-0,908) |
| Tiempo de CPU por frase con ONNX, p95 | 0,3 ms | 9,6 ms |
| Navegador en el mismo portatil, mediana | 0,2 ms | 178 ms |

Dato adicional de la model card: un TF-IDF con regresion logistica alcanza un macro-F1 de 0,787 en el test de hindi, practicamente identico al bi-GRU. El macro-F1 se calcula sobre las 59 intenciones presentes en el test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB; el modelo completo ocupa 1 MB en ONNX con pesos de 16 bits y 2 MB en safetensors.
- GPU recomendadas: ninguna en particular; el entrenamiento se hizo en una RTX 3050 Ti de 4 GB y la inferencia funciona igual en CPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en telefonos moviles.
- Opciones de despliegue: ONNX Runtime (CPU o navegador via WebAssembly), PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 0,3 ms p95 por frase en CPU con ONNX y 0,2 ms de mediana en navegador; el throughput no esta publicado, pero a esa latencia se pueden procesar miles de frases por segundo en un solo nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 hindi (MASSIVE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhasha Bodh bi-GRU | 508.260 | no disponible (nivel de frase) | 0,784 | MIT | Hugging Face, ONNX y safetensors |
| Bhasha Bodh MuRIL | no disponible en la informacion | no disponible | 0,839 | no disponible en la informacion | Hugging Face |
| TF-IDF + regresion logistica (referencia del autor) | no disponible | no disponible | 0,787 | no disponible | No publicada como modelo |

La comparativa muestra que el bi-GRU iguala practicamente a un clasificador lineal clasico y queda unos 5,5 puntos de macro-F1 por debajo de MuRIL, a cambio de ser entre 30 y 900 veces mas rapido segun el entorno (CPU frente a navegador) y de ocupar tres ordenes de magnitud menos.

## Limitaciones y advertencias

- No lee Hinglish: el 79 % de las palabras de las frases en hindi romanizado son desconocidas para el modelo, y su accuracy cae al 26,7 % en ese conjunto. Lo poco que acierta se debe a palabras inglesas como "email" o "podcast".
- Vocabulario cerrado de 3.160 palabras: cualquier palabra nueva, variante ortografica o errata se convierte en token desconocido. En el conjunto de desarrollo esto afecta al 6 % de las palabras.
- Debe elegir siempre una de las 60 intenciones, incluso cuando ninguna encaja; no existe una clase "ninguna de estas".
- Las intenciones raras son debiles: `cooking_query` se aprendio con 4 frases y `general_greet` con 25. El F1 en las 10 intenciones mas raras es de 0,567.
- El modelo no supera a un TF-IDF con regresion logistica en hindi (0,787 frente a 0,784), por lo que su ventaja es de despliegue, no de calidad.
- Los datos de MASSIVE son traducciones del ingles adaptadas a India: hindi culto y escrito, sin dialectos, con numeros escritos como palabras. Hay etiquetas erroneas que el modelo ha aprendido.
- No debe usarse en escenarios donde un error de clasificacion tenga coste economico, de tiempo o de seguridad, segun la propia model card.
- Licencia MIT: permite uso comercial sin restricciones, pero la calidad del modelo sigue limitada por los puntos anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/bhasha-bodh-gru
- Variante MuRIL del mismo proyecto: https://huggingface.co/ai-journey-india/bhasha-bodh-muril
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/bhasha-bodh
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/05-bhasha-bodh
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/05-bhasha-bodh/notebooks/04_evaluation.ipynb
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582

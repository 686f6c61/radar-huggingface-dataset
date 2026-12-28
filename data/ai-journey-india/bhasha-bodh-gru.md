# ai-journey-india/bhasha-bodh-gru

## Resumen
Bhasha Bodh GRU es un clasificador de intenciones para hindi en escritura devanagari desarrollado por ai-journey-india (autores Raj Patil y Bhavesh Patil). Su tarea es determinar que pide una frase en hindi entre 60 intenciones predefinidas (alarma, tiempo, musica, etc.), siguiendo el esquema de etiquetas del conjunto de datos MASSIVE. El modelo combina embeddings de palabras de 100 dimensiones procedentes de un word2vec propio con una GRU bidireccional de 128 unidades y una capa final de clasificacion sobre 60 clases.

El modelo tiene 508.260 parametros totales y ocupa 2,0 MB en `model.safetensors` y 1,0 MB en `model.onnx` con pesos de 16 bits. Su interes practico reside en ser un modelo extremadamente pequeno, entrenado en un portatil con 4 GB de VRAM (RTX 3050 Ti) en aproximadamente un minuto, pensado como linea base educativa y para inferencia en movil o navegador sin conexion. Sirve como referencia frente a alternativas basadas en transformers como MuRIL: con ONNX procesa una frase en 0,3 ms en CPU (p95) frente a 9,6 ms de MuRIL.

No obstante, su alcance es muy limitado: solo comprende hindi en devanagari con un vocabulario de 3.160 palabras y obliga a elegir entre las 60 intenciones, sin clase "ninguna de estas". En frases Hinglish su precision cae al 26,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU bidireccional sobre embeddings word2vec (100 dimensiones), 128 unidades por direccion, max pooling por dimension y capa lineal de 60 clases |
| Parametros totales | 508.260 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: secuencia de indices de palabras de una frase; vocabulario de 3.162 vectores, indice 1 como desconocido) |
| Tipos de cuantizacion | no disponible (pesos en fp16 en ONNX; safetensors del modelo) |
| Idiomas soportados | hindi (hi-IN, devanagari) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
El modelo parte de un vocabulario de 3.162 vectores de palabras de 100 dimensiones inicializados con un word2vec propio entrenado con skip-gram (diez palabras aleatorias negativas por par real, 30 epocas). Cada frase se convierte a indices (con 1 como token desconocido) y se pasa por una GRU bidireccional con 128 unidades por direccion. La representacion se obtiene tomando el valor maximo de cada dimension entre las salidas de la GRU y, por ultimo, una capa lineal produce 60 logits correspondientes a las 60 intenciones de MASSIVE.

El entrenamiento se realizo sobre la particion hindi (`hi-IN`) de MASSIVE (FitzGerald et al., Amazon, 2022, arXiv:2204.08582): 11.514 frases de entrenamiento, 2.033 de desarrollo y 2.974 de test, tras normalizacion Unicode NFC, minusculas y eliminacion de puntuacion. Se entrenaron 20 epocas con batch 64, AdamW con one-cycle (pico de tasa de aprendizaje 2e-3), label smoothing 0,1, dropout 0,5 y word dropout del 10 %, en fp16 sobre una RTX 3050 Ti de 4 GB, durante aproximadamente un minuto. Se conservo la epoca con mejor macro-F1 en desarrollo.

## Capacidades
- Clasificacion de intenciones en hindi en escritura devanagari entre 60 etiquetas del esquema MASSIVE.
- Clasificacion de frases cortas de una sola entrada, con salida de 60 logits.
- Inferencia ultrarrápida en CPU y en navegador mediante ONNX (0,3 ms p95 en CPU para una frase).
- Ejecucion sin conexion en dispositivos con recursos muy limitados (1 MB en ONNX fp16).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No tiene modo "ninguna de las clases" ni deteccion de intenciones fuera de las 60 etiquetas.
- No comprende hindi romanizado ni Hinglish de forma fiable (79 % de palabras desconocidas en el conjunto Hinglish de los autores).

## Casos de uso
- Clasificacion de comandos de voz en un asistente movil sin conexion: el modelo identifica intenciones como alarma, tiempo o musica a partir de una transcripcion en hindi devanagari en menos de 1 ms en CPU, lo que permite ejecutar el pipeline completo en el propio telefono.
- Enrutamiento de consultas en un chatbot de atencion al cliente: si las consultas se han restringido a las 60 intenciones de MASSIVE, el modelo actua como clasificador previo para encaminar a la accion o respuesta adecuada.
- Etiquetado automatico de datos en proyectos de investigacion: dado su coste computacional minimo, es util para generar etiquetas iniciales sobre grandes volumenes de frases en hindi y luego revisar manualmente las de baja confianza.
- Linea base de referencia (baseline) en experimentos de NLP en hindi: sus 508.260 parametros y su entrenamiento en un minuto lo convierten en un punto de comparacion obligado antes de adoptar modelos mayores como MuRIL.
- Docencia de embeddings y redes recurrentes: el modelo sirve para demostrar paso a paso como funcionan word2vec, una GRU bidireccional y un clasificador lineal en una tarea real de clasificacion de intenciones.
- Inferencia en navegador para demos interactivas: su version ONNX encaja en Space o aplicacion web y responde en 0,2 ms de mediana en navegador, lo que permite mostrar predicciones en tiempo real por cada pulsacion de tecla.
- Aplicaciones integradas en dispositivos con muy poca memoria (microcontroladores con Linux o Android GO): su tamano de 1 MB permite embeberse donde no cabe ningun modelo basado en transformer.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de intenciones | MASSIVE hi-IN test | Accuracy | 0,821 |
| Clasificacion de intenciones | MASSIVE hi-IN test | Macro-F1 | 0,784 |
| Clasificacion de intenciones | Hinglish 120 frases (autores) | Accuracy | 0,267 |
| Clasificacion de intenciones | Hinglish 120 frases (autores) | Macro-F1 | 0,253 |

La model card amplia estos datos con intervalos de confianza del 95 % y comparacion con MuRIL, entrenado por los mismos autores:

| Metrica | bi-GRU | MuRIL |
|---|---|---|
| Hindi test, macro-F1 | 0,784 (0,760-0,814) | 0,839 (0,818-0,866) |
| Hindi test, accuracy | 0,821 (0,807-0,835) | 0,870 (0,857-0,882) |
| F1 en las 10 intenciones mas raras | 0,567 | 0,668 |
| Frases propias en devanagari, accuracy | 0,817 (0,750-0,883) | 0,933 (0,883-0,975) |
| Frases propias en Hinglish, accuracy | 0,267 (0,183-0,350) | 0,850 (0,783-0,908) |
| Tiempo CPU por frase (ONNX, p95) | 0,3 ms | 9,6 ms |
| Navegador, mediana | 0,2 ms | 178 ms |

Tambien se menciona en la model card que una regresion logistica con TF-IDF obtiene un macro-F1 de 0,787 en hindi test, practicamente igual al modelo.

## Requisitos de hardware
- VRAM para inferencia: minimo, unos pocos MB; el modelo pesa 2,0 MB en safetensors y 1,0 MB en ONNX fp16.
- GPU recomendadas: innecesaria; la propia model card indica que se entreno en una RTX 3050 Ti de 4 GB y que la inferencia opera principalmente en CPU.
- Cabe en cualquier GPU de consumo, incluso en CPU de telefono o navegador.
- Opciones de despliegue: PyTorch directo, ONNX Runtime (recomendado para CPU y navegador), cualquier entorno Python; no se mencionan soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,3 ms por frase en CPU (p95) con ONNX; 0,2 ms de mediana en navegador.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (MASSIVE hi-IN test) | Accuracy Hinglish | Licencia | Formato |
|---|---|---|---|---|---|---|
| Bhasha Bodh bi-GRU | 508.260 | no disponible | 0,784 | 0,267 | MIT | safetensors, ONNX, PyTorch |
| Bhasha Bodh MuRIL | no disponible | no disponible | 0,839 | 0,850 | no disponible | no disponible |
| TF-IDF + regresion logistica (referencia) | no disponible | no disponible | 0,787 | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible comparaciones con modelos externos al proyecto Bhasha Bodh.

## Limitaciones y advertencias
- No entiende Hinglish ni hindi romanizado. En las 120 frases Hinglish de los autores el 79 % de las palabras resultan desconocidas y la precision cae al 26,7 %.
- Vocabulario de solo 3.160 palabras: cualquier palabra nueva, variante ortografica o errata se convierte en token desconocido. En desarrollo eso supone un 6 % de palabras desconocidas.
- Obliga a elegir una de las 60 intenciones aunque ninguna encaje; no existe clase para "ninguna de las anteriores".
- Bajo rendimiento en intenciones raras: por ejemplo, `cooking_query` solo tiene 4 frases de entrenamiento y `general_greet` 25. Las 10 intenciones mas raras solo suman 74 frases en test.
- Los datos de MASSIVE fueron traducidos del ingles y adaptados a India: son hindi formales, sin dialectos, y los numeros aparecen escritos con palabras. Algunas etiquetas son incorrectas en el propio dataset.
- La model card advierte que no debe usarse en casos donde un error acarree coste economico, de tiempo o de seguridad.
- Un clasicador TF-IDF + regresion logistica logra un macro-F1 de 0,787, ligeramente superior al modelo, por lo que en varios escenarios este modelo no aporta ventaja predictiva.
- La licencia MIT permite uso comercial; aun asi, las limitaciones de cobertura lingüistica desaconsejan su uso con usuarios reales que escriban en Hinglish.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/bhasha-bodh-gru
- Alternativa MuRIL: https://huggingface.co/ai-journey-india/bhasha-bodh-muril
- Demo: https://huggingface.co/spaces/ai-journey-india/bhasha-bodh
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/05-bhasha-bodh
- Cuaderno de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/05-bhasha-bodh/notebooks/04_evaluation.ipynb
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582

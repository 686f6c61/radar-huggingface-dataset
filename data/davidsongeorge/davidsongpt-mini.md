# Davidsongeorge/davidsongpt-mini

## Resumen

DavidsonGPT Mini es un transformer decoder-only (arquitectura GPT) entrenado desde cero por el usuario Davidsongeorge sobre el corpus Tiny Shakespeare, un conjunto de texto de dominio publico de aproximadamente 1 MB. El modelo opera a nivel de caracter, con un vocabulario de 65 simbolos, y predice un caracter cada vez. Cuenta con 4 capas, 4 cabezas de atencion y un tamano de embedding de 128, con una ventana de contexto de 128 caracteres.

El proyecto tiene una finalidad exclusivamente educativa: su autor lo describe como un ejercicio de aprendizaje para entender el diseno GPT, el preprocesado a nivel de caracter y el bucle de entrenamiento. Fue entrenado en la CPU de un portatil durante 3.000 pasos, alcanzando una perdida de validacion de 1,588 frente a 4,17 que corresponderia a una prediccion aleatoria uniforme sobre 65 caracteres.

Su relevancia es pedagogica, no de produccion: sirve como referencia minima reproducible para estudiar tokenizacion por caracter, atencion causal y evaluacion de modelos de lenguaje pequenos. La discrepancia entre el numero de parametros de los metadatos del Hub (891.969) y el que cita la model card (826.433) probablemente incluye el contador de posiciones o los sesgos, pero no se especifica cual es la cifra exacta de parametros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (diseno GPT) |
| Parametros totales | 826.433 segun la model card; 891.969 segun los metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No disponible (pesos en precision original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas / cabezas / embedding | 4 / 4 / 128 |
| Vocabulario | 65 caracteres (tokenizacion por caracter) |
| Pasos de entrenamiento | 3.000 |
| Perdida de validacion | 1,588 (referencia aleatoria: 4,17) |

## Arquitectura y entrenamiento

El modelo sigue el diseno estandar de un GPT minimo: un transformer decoder-only con atencion causal, 4 capas, 4 cabezas de atencion por capa y una dimension de embedding de 128. La tokenizacion es a nivel de caracter, con un vocabulario de 65 simbolos que cubre el conjunto de caracteres presentes en Tiny Shakespeare (mayusculas, minusculas, signos de puntuacion y espacios basicos). La longitud de contexto es de 128 caracteres.

El entrenamiento se realizo desde cero sobre `karpathy/tiny_shakespeare` (aproximadamente 1 MB de texto de dominio publico, obras de Shakespeare) durante 3.000 pasos en la CPU de un portatil. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones. La perdida de validacion final fue de 1,588, comparable a modelos de juguete del mismo registro. El codigo de entrenamiento vive en el proyecto DavidsonGPT (`mini/model.py`), no en el repositorio de pesos.

## Capacidades

- Generacion de texto a nivel de caracter, imitando el estilo de escritura de Shakespeare.
- Continuacion de prefijos cortos (hasta 128 caracteres de contexto) con texto con forma shakespeariana.
- Modelo puramente autoregresivo: no dispone de modo chat, plantillas de instrucciones ni etiquetas think.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; no se ha entrenado para ello.
- Capacidad multilingue limitada al ingles, y dentro de este solo a los caracteres del corpus.
- No dispone de vision, audio ni otras modalidades.
- Capacidad de razonamiento, codigo y matematicas: no documentada ni esperable dado su tamano y objetivo.

## Casos de uso

- Docencia de transformers: el modelo permite ilustrar de forma reproducible el ciclo completo de tokenizacion por caracter, atencion causal, funcion de perdida de entropia cruzada y muestreo autoregresivo, con un coste de entrenamiento de minutos en CPU.
- Experimentos de tokenizacion: comparar tokenizacion por caracter con BPE sobre el mismo corpus ayuda a entender el efecto del vocabulario en el tamano del modelo y la longitud efectiva de contexto.
- Analisis de perdida y escalado: sirve como linea base (perdida de validacion ~1,59) para medir mejoras al variar capas, cabezas, embedding o pasos de entrenamiento en ejercicios academicos.
- Verificacion de pipelines de inferencia: por su peso minimo, se puede cargar con `safetensors` y `transformers` (o con codigo propio) para comprobar que un pipeline de carga, ejecucion y muestreo funciona antes de pasar a modelos grandes.
- Generacion de texto estilizado con fines ludicos o artisticos: crear fragmentos con apariencia isabelina para demos o talleres, siempre asumiendo que el contenido no sera coherente a nivel semantico.
- Evaluacion de tecnicas de decodificacion: por su tamano permite barrer temperatura, top-k, top-p y comparar efectos en pocos segundos, algo util para explicar el muestreo en clase.
- Referencia de reproducibilidad: al ser entrenado desde cero con dataset publico y licencia MIT, es adecuado como ejemplo de proyecto educativo replicable en un post o notebook.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de 1,588 (frente a 4,17 de una prediccion uniforme aleatoria).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 50 MB en precision original; cabe en cualquier CPU o GPU.
- GPU recomendadas: ninguna en particular; funciona en CPU de portatil y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no las aprovecha.
- Cabe en GPU consumer: si, con enorme margen.
- Opciones de despliegue: carga directa con `safetensors` y `transformers` o con el codigo del proyecto DavidsonGPT; no se documentan soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; por el tamano, la generacion de 128 caracteres en CPU deberia ser del orden de milisegundos, aunque no se ha medido publicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DavidsonGPT Mini | 826.433 (segun model card) | 128 caracteres | Caracter (65) | MIT | Hugging Face (safetensors) |
| nanoGPT (Karpathy, Tiny Shakespeare) | ~10,6 M (variante por defecto) | 256 caracteres | Caracter (65) | MIT | Repositorio de codigo, no pesos |
| GPT-2 (124 M) | 124 M | 1024 tokens | BPE (50.257) | MIT | Hugging Face, ampliamente soportado |

La comparativa relevante para tareas educativas es con nanoGPT, que usa el mismo corpus pero un modelo mayor y contexto mas largo; DavidsonGPT Mini es mas pequeno y esta pensado para entrenar en CPU. Frente a GPT-2 (124 M), el salto de escala y de tokenizacion implica que DavidsonGPT Mini no es un modelo de produccion.

## Limitaciones y advertencias

- No produce texto coherente a nivel semantico ni factual: el propio autor indica que escribe texto "con forma de Shakespeare", no contenido sensato.
- Riesgo de alucinacion alto en el sentido de que no tiene conocimiento verificable: cualquier nombre, hecho o cita que aparezca es invencion estadistica.
- Contexto muy limitado (128 caracteres), insuficiente para conversaciones, resumen o analisis.
- Solo ingles y solo caracteres del corpus Tiny Shakespeare; no cubre simbolos fuera de su vocabulario.
- No dispone de plantilla de chat ni ajuste por instrucciones; no responde a preguntas ni sigue ordenes.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no tiene calidad para produccion.
- Datos inconsistentes entre model card (826.433 parametros) y metadatos del Hub (891.969); conviene verificar `config.json` y `model.safetensors` antes de citar cifras.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), por lo que no se puede comparar rendimiento objetivo con otros modelos.
- No soporta cuantizacion documentada; no hay GGUF ni versiones cuantizadas listas para usar en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Davidsongeorge/davidsongpt-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/tiny_shakespeare
- Repositorio del proyecto DavidsonGPT (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Demo Space (referenciado en la model card): no disponible como URL en la informacion proporcionada

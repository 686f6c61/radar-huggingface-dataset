# mouadOJ/atlas-tiny

## Resumen

GERSNIS tiny (publicado en Hugging Face como `mouadOJ/atlas-tiny`) es un codificador de busqueda semantica de caracter educativo, entrenado desde cero con PyTorch por el autor mouadOJ. No utiliza embeddings preentrenados, transformers preentrenados ni APIs externas de embeddings: la arquitectura completa es un embedding de tokens entrenable, un pooling medio enmascarado, una proyeccion lineal y una normalizacion L2, con 138.112 parametros entrenables y vectores de salida unitarios de 128 dimensiones.

El modelo resuelve una tarea muy acotada: dada una pregunta de estudiante, recuperar las tres explicaciones mas similares de una base de conocimiento incluida de 70 entradas sobre inteligencia artificial, aprendizaje automatico, aprendizaje profundo, redes neuronales, Python, matematicas, informatica y bases de datos. Su relevancia es estrictamente pedagogica: sirve como demostracion reproducible de entrenamiento contrastivo y recuperacion semantica, no como componente de produccion.

El vocabulario es de 951 tokens construidos solo con el split de entrenamiento, la longitud maxima de secuencia es de 32 tokens y el objetivo de entrenamiento es Multiple Negatives Ranking Loss con temperatura 0,07. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de tokens entrenable, pooling medio enmascarado, proyeccion lineal y normalizacion L2 |
| Parametros totales | 138.112 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), junto con `vocab.json` y `model_config.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder de frases sin capas de atencion ni transformer: cada token se mapea a un embedding entrenable, se aplica pooling medio enmascarado sobre la secuencia (hasta 32 tokens), se proyecta a 128 dimensiones mediante una capa lineal y se normaliza a norma unitaria. El vocabulario de 951 tokens se construyo unicamente desde el split de entrenamiento, con `[PAD]=0` y `[UNK]=1`. La dimension de embedding y la de proyeccion son ambas de 128.

El entrenamiento uso 560 ejemplos `(anchor, parafrasis positiva, pregunta negativa)` generados de forma determinista por `data/generate_dataset.py` con semilla 1234 a partir de 70 conceptos escritos a mano. Se aplico Multiple Negatives Ranking Loss con negativos en batch y negativos duros explicitos, temperatura 0,07, y un 10 % de dropout aleatorio de tokens como regularizacion. El entrenamiento se ejecuto en CPU durante 60 epocas con semilla 42, y la perdida paso de 6,8666 a 0,6339. Las 70 parafrasis de evaluacion se reservaron y no se usaron para entrenar.

## Capacidades

- Recuperacion semantica de frases: genera vectores de 128 dimensiones comparados con similitud coseno centrada en la media.
- Busqueda top-k sobre una base de conocimiento de 70 entradas incluidas en el repositorio.
- Cobertura tematica limitada a los conceptos escritos a mano: IA, aprendizaje automatico, aprendizaje profundo, redes neuronales, Python, matematicas, informatica, bases de datos, nociones basicas de aprendizaje por refuerzo e interioridades de transformers.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No es un modelo generativo: no produce texto, solo embeddings de frases.

## Casos de uso

- Demostracion docente de entrenamiento contrastivo: el repositorio permite reproducir el pipeline completo (generacion de datos, entrenamiento y evaluacion) en CPU, lo que lo hace adecuado para explicar Multiple Negatives Ranking Loss y pooling en un curso introductorio.
- Prototipo de buscador de apuntes en un aula: con la base de 70 entradas y `SemanticSearchEngine`, se puede ilustrar como una pregunta del alumno recupera explicaciones relacionadas y comparar el resultado frente a una linea base TF-IDF.
- Comparacion de lineas base en recuperacion: los numeros medidos (Recall@1 de 0,4857 frente a 0,1571 de TF-IDF) sirven como ejemplo de evaluacion rigurosa de un sistema de recuperacion en un trabajo practico.
- Estudio de tokenizacion y vocabulario: al tener un vocabulario de 951 tokens construido solo con el split de entrenamiento, es util para analizar el efecto de vocabularios pequenos y de `[UNK]` en tareas de recuperacion.
- Analisis de similitud coseno centrada en la media: el modelo permite experimentar con normalizacion L2 y centrado de vectores en un entorno controlado y de bajo coste computacional.
- Prueba de concepto de busqueda de preguntas frecuentes: se puede integrar en un cuaderno de Jupyter para mostrar el flujo completo de carga de checkpoint, vocabulario y base de conocimiento antes de migrar a un encoder preentrenado en un proyecto real.

## Benchmarks y rendimiento

Resultados medidos por el autor con `python evaluate.py` sobre las 70 parafrasis de evaluacion reservadas:

| Sistema | Recall@1 | Recall@3 | MRR |
|---|---|---|---|
| GERSNIS tiny (desde cero) | 0,4857 | 0,7286 | 0,6153 |
| Linea base TF-IDF | 0,1571 | 0,2571 | 0,2549 |
| Expectativa aleatoria | 0,0143 | 0,0429 | 0,0690 |

Perdida de entrenamiento: 6,8666 a 0,6339 en 60 epocas, semilla 42, CPU. El propio autor advierte que el conjunto de datos es muy pequeno y que los hiperparametros se seleccionaron sobre el mismo split reservado, por lo que estas cifras estan sesgadas de forma optimista y no establecen un rendimiento de nivel de produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (138.112 parametros en `model.pt`); el consumo real depende de la base de conocimiento y del entorno de Python.
- GPU recomendadas: no requiere GPU; el entrenamiento y la evaluacion se ejecutaron en CPU.
- Cabe en cualquier GPU de consumo y tambien en CPU sin aceleracion.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El uso previsto es mediante el paquete `gersnis_tiny` y `SemanticSearchEngine` en Python con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GERSNIS tiny | 138.112 | 32 tokens | Encoder desde cero, pooling medio y proyeccion lineal | MIT | Hugging Face (`mouadOJ/atlas-tiny`) |
| Encoders de recuperacion preentrenados tipo sentence-transformers | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Transformers preentrenados con ajuste contrastivo | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Linea base TF-IDF | No aplica (no neuronal) | No aplica | Recuperacion lexica por frecuencia de terminos | No disponible en la informacion proporcionada | Implementada en el propio repositorio |

No se dispone de datos verificados de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion medida es frente a TF-IDF y a la expectativa aleatoria, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Las puntuaciones de similitud no son probabilidades ni confianza factual.
- No existe mecanismo de abstencion: ante preguntas fuera de dominio el modelo devuelve igualmente la entrada mas cercana, y el aviso de baja confianza es una heuristica grosera.
- El pooling medio ignora el orden de las palabras y el modelo carece de conocimiento linguistico preentrenado.
- Solo ingles, vocabulario muy pequeno (951 tokens) y cobertura tematica limitada a 70 conceptos.
- Puede recuperar entradas plausibles pero no relacionadas para preguntas fuera de dominio.
- Los resultados de evaluacion estan sesgados de forma optimista porque los hiperparametros se eligieron sobre el mismo split reservado.
- El autor declara explicitamente fuera de alcance el uso en produccion, la respuesta factual a preguntas, la confianza calibrada, la recuperacion multilingue y las decisiones educativas de alto impacto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamano del repo figura como 0.0 GB; conviene verificar la integridad de los artefactos antes de reutilizarlos.
- La licencia MIT permite uso comercial, pero las limitaciones tecnicas descritas desaconsejan ese uso en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/mouadOJ/atlas-tiny
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.

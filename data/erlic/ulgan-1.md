# erlic/ulgan-1

## Resumen

ULGAN 1 es un modelo recurrente compacto desarrollado por erlic AI, orientado a la investigación en computación adaptativa sobre secuencias binarias sintéticas. No es un modelo de lenguaje: se trata de una red neuronal recurrente de 200.777 parámetros entrenada específicamente para tres tareas de clasificación binaria (paridad, mayoría y predicción del último bit), con un mecanismo de parada temprana que decide cuántos pasos de cómputo dedicar a cada entrada mediante un umbral de confianza de 0,95 y un máximo de 12 pasos de "pensamiento".

El repositorio contiene tres checkpoints independientes (semillas 11, 23 y 42), que son modelos separados y no un conjunto. El modelo se distribuye como paquete PyTorch personalizado (no como `AutoModel` de Transformers) e incluye código de carga estricta, inferencia por línea de comandos y configuración de arquitectura. Su relevancia es exclusivamente investigadora: sirve como banco de pruebas para estudiar cómputo adaptativo y generalización en longitud sobre tareas algorítmicas controladas.

La ventana de evaluación máxima es de 256 bits, con resultados reportados de 99,99% de precisión macro en el rango visto (1–128) y 99,74% en el rango retenido (129–256). El propio autor advierte que estos resultados sintéticos no constituyen evidencia de capacidad lingüística ni de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) con computación adaptativa y parada temprana |
| Parametros totales | 200.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias binarias de hasta 256 bits (máximo evaluado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | State dictionaries de PyTorch (carpeta `weights/`) |

## Arquitectura y entrenamiento

ULGAN 1 es una red recurrente de tipo adaptativo: el modelo procesa la secuencia de entrada en pasos recurrentes y, en cada paso, calcula una probabilidad de parada; cuando esta supera el umbral configurado (0,95), detiene el cómputo y emite la predicción. El número máximo de pasos de "pensamiento" es 12. Esta formulación permite que entradas fáciles se resuelvan con pocos pasos y entradas más complejas consuman más cómputo, lo que constituye el eje de la investigación.

El entrenamiento se realiza sobre tres tareas sintéticas de secuencias binarias: paridad (1 si el número de unos es impar), mayoría (1 si estrictamente más de la mitad de los bits son 1) y último bit (el bit final de la secuencia). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales más allá del mecanismo de parada adaptativa. Los tres checkpoints publicados corresponden a las semillas 11, 23 y 42 y son modelos independientes, no un ensemble.

## Capacidades

- Clasificación binaria de secuencias sobre tres tareas concretas: paridad, mayoría y último bit.
- Computación adaptativa con parada temprana basada en umbral de confianza (0,95) y hasta 12 pasos.
- Generalización en longitud: evaluación hasta 256 bits, incluyendo el rango retenido 129–256.
- Inferencia programática mediante `model.predict_one(bits, task, threshold)`, que devuelve predicción, número de pasos y probabilidad de parada.
- Inferencia por línea de comandos con `predict.py --bits ... --task ... --seed ...`.
- Carga estricta de checkpoints mediante `load_ulgan(seed=...)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, multilingüismo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en computación adaptativa: usar los tres checkpoints para medir cómo varía el número de pasos de parada según la dificultad de la entrada y comparar entre semillas.
- Estudio de generalización en longitud: evaluar el comportamiento del modelo en secuencias de 129–256 bits frente al rango visto de 1–128, midiendo la caída de precisión macro.
- Banco de pruebas de parada temprana: analizar la calibración del umbral de 0,95 y su efecto en el equilibrio entre precisión y coste computacional.
- Docencia y experimentación reproducible: el paquete incluye `model.py`, `load_ulgan.py`, `predict.py` y `config.json`, lo que facilita reproducir experimentos en entornos académicos.
- Comparación de arquitecturas recurrentes: emplear ULGAN 1 como línea base de bajo coste (200.777 parámetros) frente a RNN convencionales sin parada adaptativa en tareas algorítmicas.
- Validación de pipelines de carga de checkpoints: el cargador estricto sirve para probar flujos de serialización y verificación de pesos en PyTorch.
- Prototipado de tareas algorítmicas controladas: paridad y mayoría son tareas clásicas para estudiar límites de aprendizaje en modelos recurrentes.

## Benchmarks y rendimiento

| Rango de evaluacion | Precision macro |
|---|---:|
| Visto: 1–128 | 99,99% |
| Retenido: 129–256 | 99,74% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje. Los datos anteriores son benchmarks sintéticos reportados por el autor para las tres tareas descritas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 200.777 parámetros, los pesos en FP32 ocupan aproximadamente 0,8 MB.
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere aceleración dedicada.
- Cabe en cualquier GPU de consumo y también en CPU sin dificultad.
- Opciones de despliegue: PyTorch nativo mediante el código suministrado (`load_ulgan.py`, `predict.py`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint de Transformers.
- Latencia y throughput estimados: no disponibles; dado el tamaño y los hasta 12 pasos recurrentes, la latencia esperada es de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ULGAN 1 | 200.777 | 256 bits | Paridad, mayoría, último bit | Apache-2.0 | Hugging Face (paquete PyTorch) |
| RNN/LSTM convencional | Variable | Variable | Secuencias binarias | Según implementación | Frameworks estándar |
| Transformer pequeño para tareas algorítmicas | Variable | Variable | Paridad y similares | Según implementación | Frameworks estándar |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma general y no debe evaluarse con benchmarks de NLP.
- Los resultados reportados son sintéticos y el propio autor advierte que no constituyen evidencia de capacidad lingüística ni de razonamiento general.
- Los casos límite construidos artificialmente pueden fallar pese a la precisión reportada.
- El autor indica explícitamente que no debe usarse para decisiones con consecuencias.
- Ventana de evaluación limitada a 256 bits; el comportamiento más allá de esa longitud no está documentado.
- No es un checkpoint `AutoModel` de Transformers; requiere el código Python suministrado para cargarse.
- Los tres checkpoints son modelos independientes, no un ensemble; no deben combinarse como tal.
- Licencia Apache-2.0: permite uso comercial, pero el modelo carece de aplicaciones productivas reales fuera de la investigación.
- No se dispone de información sobre sesgos, alucinación o limitaciones idiomáticas, al no ser un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/erlic/ulgan-1
- Repositorio de código y registros de investigación: https://github.com/erlic-AI/ulgan

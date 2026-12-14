# fishmoon1234/Attention-Based-DAG-Learning

## Resumen

Attention-Based DAG Learning (ADAG) es una coleccion de checkpoints de PyTorch publicada por el usuario fishmoon1234 en Hugging Face, asociada al trabajo "ADAG: Attention-Based Pretraining for Unsupervised Amortized Causal Discovery" cuyo codigo vive en github.com/naiyuyin/ADAG. No es un modelo de lenguaje: es un conjunto de modelos de descubrimiento causal amortizado que, dado un conjunto de muestras de un dominio concreto, predicen la estructura de un grafo aciclico dirigido (DAG) entre las variables observadas.

El repositorio contiene 33 modelos entrenados para los escenarios sinteticos del paper (100 muestras por dominio) y 2 modelos adicionales que funcionan para cualquier DAG sobre 5 variables, uno con 1000 muestras y otro con 100. El autor advierte de forma explicita que cada checkpoint funciona unicamente sobre su propio dominio de datos, por lo que no son intercambiables ni generalizables a datos arbitrarios.

La relevancia del artefacto es de nicho: sirve como referencia reproducible para investigadores que trabajan en structure learning y causal discovery, y como material de partida para experimentos con el codigo del repositorio original. Con cero descargas y cero likes en el momento de la consulta, se trata de una publicacion de acompanamiento de un paper, no de un modelo listo para produccion. El tamano del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | basada en atencion (attention-based) para prediccion de DAG; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre conjuntos de muestras, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch (libreria pytorch); safetensors no confirmado |
| Numero de checkpoints | 35 (33 sinteticos + 2 para cualquier DAG de 5 variables) |
| Variables de entrada | 5 variables en los modelos de proposito general; variable en los sinteticos no disponible |
| Muestras por dominio | 100 en los sinteticos; 1000 y 100 en los dos modelos de 5 variables |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se apoya en mecanismos de atencion para el aprendizaje de estructura causal, en linea con el titulo del paper: "Attention-Based Pretraining for Unsupervised Amortized Causal Discovery". El enfoque es de descubrimiento causal amortizado: en lugar de optimizar un DAG por instancia, el modelo se preentrena para mapear muestras de un dominio a la estructura del grafo, de modo que la inferencia sea una pasada directa por la red.

No se dispone de detalles sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o muestras vistas, ni sobre si se emplearon tecnicas de refuerzo o preferencias (RLHF/DPO). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El codigo de referencia y los scripts de ejemplo (adag_model.py, example_synthetic.py, example_d5.py) se distribuyen junto a los pesos y constituyen la fuente principal para inspeccionar la arquitectura.

## Capacidades

- Prediccion de estructura causal: dado un conjunto de muestras de un dominio, estima un DAG sobre las variables observadas.
- Descubrimiento amortizado: la inferencia es una pasada por el modelo, sin optimizacion por instancia.
- Cobertura de dominios sinteticos: 33 checkpoints especializados, cada uno limitado a su propio dominio de datos.
- Generalizacion restringida a 5 variables: 2 checkpoints que cubren cualquier DAG sobre 5 variables, con regimenes de 1000 y 100 muestras.
- Carga programatica: funcion load_model incluida en adag_model.py.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural, capacidades multilingues, vision, audio ni modo thinking. Es un modelo de estructura causal, no un LLM.

## Casos de uso

- Investigacion en causal discovery: reproducir los experimentos del paper ADAG cargando los checkpoints sinteticos y comparando la estructura predicha con el DAG ground truth de cada escenario.
- Benchmarking de metodos de structure learning: usar los 33 dominios sinteticos como suite de evaluacion para contrastar algoritmos clasicos (PC, GES, NOTEARS) frente al enfoque amortizado.
- Prototipado de analisis causal en datos tabulares de 5 variables: emplear los dos checkpoints de proposito general para obtener una primera estructura candidata antes de un analisis mas profundo.
- Docencia y formacion: ilustrar el concepto de descubrimiento causal amortizado con un modelo pequeno y ejecutable en CPU, acompanado de scripts de ejemplo.
- Estudio de la sensibilidad al tamano muestral: comparar los checkpoints de 1000 y 100 muestras para analizar como degrada la calidad de la estructura recuperada al reducir datos.
- Base para fine-tuning o adaptacion: partir del codigo y los pesos para experimentar con nuevos dominios o con un mayor numero de variables, reentrenando el modelo de atencion.
- Analisis exploratorio en dominios cientificos acotados: aplicar el checkpoint correspondiente a un dominio sintetico que replique las condiciones de un experimento real de laboratorio con cinco variables medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a ADAG/README.md para consultar las puntuaciones de cada checkpoint, pero esos valores no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,5 GB, por lo que cada checkpoint individual es previsiblemente pequeno y cabe en GPU de consumo.
- GPU recomendadas: no disponibles. Dado el tamano, cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 en adelante) deberia ser suficiente; tambien es viable la ejecucion en CPU.
- Cabe en GPU de consumo: probablemente si, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: PyTorch nativo mediante la funcion load_model de adag_model.py; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAG (este) | Descubrimiento causal amortizado con atencion | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| NOTEARS | Optimizacion continua con restriccion de aciclicidad | no aplica (metodo) | no aplica | codigo abierto (MIT, segun su repositorio) | GitHub |
| PC algorithm | Test de independencia condicional | no aplica (metodo) | no aplica | implementaciones multiples | Bibliotecas como causal-learn |
| GES | Busqueda greedy sobre score | no aplica (metodo) | no aplica | implementaciones multiples | Bibliotecas academicas |

La comparacion directa con otros modelos neuronales de descubrimiento causal no esta disponible en la informacion proporcionada. Los metodos clasicos citados se incluyen como referencia conceptual, no como sustitutos equivalentes.

## Limitaciones y advertencias

- Especializacion estricta por dominio: el propio autor advierte de que cada modelo funciona solo sobre su dominio de datos; usarlo fuera de el invalida los resultados.
- Cobertura limitada a 5 variables en los modelos de proposito general; los sinteticos dependen del escenario del paper.
- Sin licencia declarada: no se especifican terminos de uso comercial, por lo que no debe asumirse permiso para produccion.
- Sin metricas publicas en la informacion disponible: no es posible evaluar la calidad esperada sin consultar el README interno o el paper.
- Riesgo de estructuras espurias: como todo metodo de descubrimiento causal a partir de datos observacionales, la salida no garantiza relaciones causales reales, solo compatibilidad estadistica.
- Sin soporte de texto ni de tareas de lenguaje: no debe confundirse con un LLM pese a estar alojado en Hugging Face.
- Procedencia: el repositorio es un espejo de huggingface.co/naiyuy/ADAG publicado por un tercero; conviene verificar la version canonica antes de citarlo.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fishmoon1234/Attention-Based-DAG-Learning
- Repositorio original en Hugging Face: https://huggingface.co/naiyuy/ADAG
- Codigo: https://github.com/naiyuyin/ADAG
- Model card interna: ADAG/README.md dentro del repositorio
- Scripts de ejemplo: ADAG/example_synthetic.py y ADAG/example_d5.py

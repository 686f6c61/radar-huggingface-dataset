# Carbon787/coilstellaration-learned-ae1ee5d60b28

## Resumen

Coilstellaration-learned-ae1ee5d60b28 es un modelo neuronal de prediccion directa de bobinas (coilsets) para reactores de fusion de tipo stellarator. Dado un contorno de plasma, cuatro requisitos de ingenieria, el numero de periodos de campo y el numero de bobinas por medio periodo, el modelo devuelve en una sola pasada los coeficientes de Fourier cartesianos de las bobinas activas junto con sus corrientes. Lo publica Carbon787 como extraccion y empaquetado en ONNX de los pesos aprendidos por phanerozoic en el modelo base `coilstellaration-direct`.

El modelo resuelve un problema de optimizacion inversa que tradicionalmente requiere bucles iterativos con evaluaciones fisicas costosas. Frente a ese enfoque, esta variante realiza una unica evaluacion de red neuronal por peticion, sin evaluaciones de fisica, sin actualizaciones de optimizador y sin reintentos, lo que reduce drasticamente el coste computacional del diseno preliminar de bobinas.

Se distribuye como grafo ONNX con licencia MIT y un tamano de repositorio de 0,1 GB, lo que lo hace ligero y facil de integrar en pipelines de diseno asistido. Su relevancia actual reside en la aplicacion de aprendizaje supervisado a un dominio cientifico de alta especialidad (diseno de stellarators) con un formato de despliegue estandarizado y verificable mediante hash SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (residual MLP) con enrutamiento por topologia; dos ramas (predictor de forma fija y primer predictor de la red variable) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada estructurada: contorno de plasma, requisitos de ingenieria, topologia) |
| Tipos de cuantizacion | no disponible (el modelo base figura como cuantizado; este artefacto se distribuye como grafo ONNX) |
| Idiomas soportados | no disponible (modelo de dominio cientifico, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (SHA-256 `ae1ee5d60b285db031de590518051a5937242c969e74b13577e4ee76712f7453`) |

## Arquitectura y entrenamiento

La arquitectura es un conjunto de redes MLP residuales especializadas por topologia. La topologia suministrada en la entrada selecciona una de las ramas: para tres periodos de campo con cinco bobinas por medio periodo se emplea el predictor de forma fija publicado; para el resto de topologias se usa el primer predictor extraido de la red variable con correccion de forma. Carbon787 realizo la extraccion del predictor variable, el empaquetado de ambas ramas y la evaluacion del enrutamiento; los pesos aprendidos proceden de phanerozoic.

El entrenamiento se llevo a cabo sobre el dataset `proxima-fusion/coilstellaration`. No se dispone de detalles sobre el numero de tokens o muestras, la composicion exacta del dataset ni el uso de RLHF o DPO, ya que la informacion proporcionada remite a los modelos y detalles de entrenamiento upstream sin desglosarlos. La innovacion principal es el caracter de una sola pasada: el perfilado con ONNX Runtime registro una unica evaluacion de red aprendida por peticion en las 17 topologias representadas, con cero evaluaciones de fisica, actualizaciones de optimizador o reintentos.

## Capacidades

- Prediccion directa de coilsets: genera los coeficientes de Fourier cartesianos de las bobinas activas y sus corrientes a partir de un contorno de plasma.
- Condicionamiento por requisitos de ingenieria: incorpora cuatro restricciones de ingenieria como parte de la entrada.
- Parametrizacion por topologia: soporta 17 topologias representadas, con enrutamiento automatico entre el predictor de forma fija y el predictor variable.
- Inferencia de una sola pasada: una evaluacion de red por peticion, sin optimizacion iterativa ni evaluaciones fisicas.
- Verificabilidad del artefacto: hash SHA-256 publicado para validar la integridad del grafo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo de regresion cientifica de dominio especifico.

## Casos de uso

- Diseno preliminar de stellarators: dado un contorno de plasma y los requisitos de ingenieria, obtener un coilset inicial en una sola pasada para acelerar la exploracion del espacio de diseno frente a optimizadores iterativos.
- Generacion de candidatos en barridos parametricos: evaluar rapidamente multiples combinaciones de numero de periodos de campo y bobinas por medio periodo, ya que el modelo enruta entre 17 topologias representadas.
- Filtrado previo a optimizacion fina: usar la prediccion neuronal como punto de partida para un optimizador fisico posterior, reduciendo el numero de iteraciones necesarias.
- Integracion en pipelines de CI de codigo cientifico: el grafo ONNX con hash publicado permite validar de forma reproducible que las predicciones no cambian entre versiones.
- Prototipado en entornos con recursos limitados: con 0,1 GB de repositorio y ejecucion via ONNX Runtime, puede desplegarse en estaciones de trabajo sin aceleradores de gran escala.
- Estudio de factibilidad de topologias: comparar la viabilidad de distintas configuraciones de bobinas evaluando el cumplimiento de las cuatro restricciones de ingenieria sobre los coilsets generados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion media en panel de desarrollo (tres dificultades) | 0,91531 |
| Casos que cumplen las cuatro restricciones | 362 de 512 (70,70%) |
| Evaluaciones de red por peticion | 1 (en las 17 topologias representadas) |
| Evaluaciones de fisica, actualizaciones de optimizador y reintentos | 0 |

El panel de desarrollo empleado para estos resultados se uso para seleccion de modelo; el benchmark oficial evalua la revision enviada de forma separada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida y compatible con GPU de gama baja y CPU.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090 o superiores); no se requiere A100 ni H100 para este grafo.
- Cabe en GPU de consumo: si, dado el tamano del artefacto; tambien es viable la ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime es el runtime de referencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el perfilado solo confirma una evaluacion de red por peticion.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Carbon787/coilstellaration-learned-ae1ee5d60b28 | MLP residual en ONNX | Prediccion en una pasada, 17 topologias | MIT | Hugging Face |
| phanerozoic/coilstellaration-direct | Modelo base (upstream) | Prediccion directa con red de forma fija y red variable | no disponible | Hugging Face |
| Optimizadores fisicos iterativos | Metodos numericos | Multiples evaluaciones de fisica por diseno | variable | Herramientas de dominio |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de 0,91531 de media y 70,70% de cumplimiento de restricciones procede de un panel de desarrollo usado para seleccion de modelo, no del benchmark oficial; el rendimiento en evaluacion independiente puede diferir.
- La cobertura se limita a las 17 topologias representadas; topologias fuera de ese conjunto no estan validadas.
- Es un modelo de regresion de dominio especifico: no procesa lenguaje natural ni soporta tareas generales.
- No se detallan sesgos del dataset de entrenamiento ni su composicion, lo que limita el analisis de robustez fuera de la distribucion de `proxima-fusion/coilstellaration`.
- Riesgo de predicciones fisicamente invalidas en configuraciones alejadas de los datos de entrenamiento; se recomienda validacion con evaluaciones fisicas antes de uso en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base upstream y del dataset.
- El artefacto es una extraccion de pesos de terceros empaquetada por Carbon787; la responsabilidad sobre los pesos originales recae en phanerozoic.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-learned-ae1ee5d60b28
- Modelo base: https://huggingface.co/phanerozoic/coilstellaration-direct
- Revision upstream con modelos y detalles de entrenamiento: https://huggingface.co/phanerozoic/coilstellaration-direct/tree/44c12b39e5e043fdb4a12a26170f1e03ad9867ec
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration

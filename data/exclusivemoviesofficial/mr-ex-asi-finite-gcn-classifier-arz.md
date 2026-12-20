# ExclusiveMoviesOfficial/MR-EX-ASI-Finite-GCN-Classifier-arz

## Resumen

MR-EX-ASI-Finite-GCN-Classifier-arz es una red neuronal de grafos (GCN) de dos capas densas entrenada desde cero para clasificación de nodos, publicada por ExclusiveMoviesOfficial dentro de su colección de modelos "MR EX ASI". No es un modelo de lenguaje: no procesa texto ni predice tokens, sino que recibe un grafo junto con características por nodo y asigna una clase a cada nodo. La implementación es autocontenida y depende únicamente de `math`, `copy` y `numpy`, con 152 parámetros en total (16 características de entrada, 8 unidades ocultas y 3 clases).

El modelo se entrenó sobre un modelo de bloques estocástico determinista de 200 nodos divididos en tres comunidades (67/67/66 nodos, probabilidad de arista intracomunidad 0,12 e intercomunidad 0,02, 1.078 aristas) con características gaussianas centradas por clase de 16 dimensiones y ruido 0,6. La partición fija es de 120 nodos de entrenamiento y 80 de validación. El propio autor advierte que las clases son linealmente separables de las características, por lo que el 100 % de precisión en validación refleja el techo de la tarea y no una ventaja arquitectónica.

Su relevancia es limitada y de carácter instrumental: sirve como verificación de que el módulo entrena, de que los gradientes son correctos y de que el pipeline de grafos funciona de extremo a extremo. No está pensado para producción ni es comparable con los modelos de lenguaje o regresores de la misma colección, que reportan métricas sobre tareas distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GCN de dos capas densas: `D^-1/2 (A+I) D^-1/2 X W`, ReLU entre capas y softmax con entropía cruzada enmascarada |
| Parametros totales | 152 (16 características de entrada, 8 ocultas, 3 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos de 200 nodos) |
| Tipos de cuantizacion | No disponible (pesos en precisión de numpy, sin cuantización documentada) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Exclusive Movies Ltd. (`exclusive-movies-ltd`, etiqueta `other` en Hugging Face) |
| Formato de pesos | Archivo numpy `.npz` con claves `w1`, `w2` y una cadena `config`; carga con `allow_pickle=False` |

## Arquitectura y entrenamiento

La arquitectura es una GCN clásica de dos capas con normalización simétrica de la matriz de adyacencia aumentada con auto-lazos: `D^-1/2 (A+I) D^-1/2 X W`. Entre ambas capas se aplica ReLU y la salida pasa por softmax con entropía cruzada calculada solo sobre la máscara de nodos seleccionada. El código fuente procede de `neural_networks/graph_neural/finite_gcn_classifier.py`, sin modificaciones, y el archivo complementario `finite_graph_ops.py` se incluye por completitud aunque no se importa.

El entrenamiento utiliza el método `fit()` del propio módulo, que ejecuta un paso por llamada, hace una copia profunda del conjunto de parámetros en cada llamada y limita `steps` a 100. La ejecución documentada realizó 4.000 llamadas de un paso sobre el grafo completo con tasa de aprendizaje 0,1, sin decaimiento de peso y semilla 0, en 13,6 segundos sobre CPU. La pérdida de entrenamiento descendió de 1,0677 a 0,0032. Los datos se generan de forma determinista en el arnés de pruebas: la adyacencia, las características y las etiquetas producen el hash `b84da3a46032efc3a350fe221bca2a15452251400b37e1a1d0b2d2f3740d178b`, y la partición el hash `932741ba1eca8101d3dd6705a9403877bf200d3b0ba84b7cae1274aaf792652d`. No se documenta uso de RLHF, DPO ni técnicas de ajuste por preferencias.

## Capacidades

- Clasificación de nodos en grafos: asigna una de tres clases a cada nodo a partir de sus características y de la estructura del grafo.
- Propagación de información por vecindad mediante convolución de grafo normalizada simétricamente con auto-lazos.
- Entrenamiento desde cero con código autocontenido basado solo en `math`, `copy` y `numpy`.
- Evaluación con métricas de entropía cruzada enmascarada y precisión sobre nodos no vistos durante el entrenamiento.
- Generación de texto, razonamiento, código, matemáticas, visión, audio: no soportado (no es un modelo de lenguaje ni multimodal).
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no aplica.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Verificación de pipelines de GNN en entornos de desarrollo: el modelo permite comprobar que la carga de grafos, la construcción de la matriz de adyacencia normalizada y el bucle de entrenamiento funcionan de extremo a extremo antes de escalar a datasets reales.
- Pruebas de regresión de código numérico: al ser determinista y reproducible (hashes de datos y partición documentados), sirve para validar que cambios en el código de entrenamiento no alteran los resultados esperados.
- Docencia y prototipado de clasificación de nodos: con 152 parámetros y 13,6 segundos de entrenamiento en CPU, es adecuado para demostrar el funcionamiento de una GCN en un curso o taller sin necesidad de GPU.
- Validación de gradientes en implementaciones propias: la convergencia de la pérdida de 1,0677 a 0,0032 sobre un problema separable permite detectar errores en la retropropagación de una implementación nueva.
- Referencia base para tareas de detección de comunidades en grafos sintéticos: el modelo aprende a separar tres comunidades de un modelo de bloques estocástico, lo que puede servir como línea base mínima en experimentos con grafos generados de forma similar.
- Integración en pruebas unitarias de infraestructura de grafos: al cargarse como archivo `.npz` sin objetos serializados (`allow_pickle=False`), puede incorporarse a suites de test que verifiquen la integridad de los artefactos de modelo.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (inicio con semilla) | Despues del entrenamiento | Cambio |
|---|---|---|---|
| Entropía cruzada en validación | 1,0959886661245772 | 0,004393405019215468 | -1,0915952611053619 |
| Precisión en validación | 26,25 % | 100 % | +73,75 puntos |

- Entrenamiento: 4.000 llamadas de un paso de `fit()` sobre el grafo completo, tasa de aprendizaje 0,1, sin decaimiento de peso, semilla 0, 13,6 segundos en CPU.
- Pérdida de entrenamiento: de 1,0677 a 0,0032 en la misma ejecución.
- El autor advierte explícitamente que la tarea es separable linealmente y que el 100 % de precisión en validación representa el techo de la tarea, no una ventaja sobre otra arquitectura. No hay segundo brazo de comparación ni ranking implícito.
- No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo tiene 152 parámetros y los pesos se almacenan en un archivo `.npz` de tamaño despreciable (el repositorio completo ocupa 0,0 GB).
- GPU recomendadas: no requiere GPU; la ejecución documentada se realizó íntegramente en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración; también cabe en microcontroladores y entornos embebidos.
- Opciones de despliegue: carga directa con `numpy.load("row9_gcn.npz", allow_pickle=False)`; no hay integración documentada con vLLM, llama.cpp, Ollama, TGI ni servidores de inferencia, al no ser un modelo de lenguaje.
- Latencia y throughput: el entrenamiento completo (4.000 pasos) tardó 13,6 segundos en CPU; no se documentan cifras de latencia de inferencia.

## Comparativa con modelos similares

No disponible. El autor indica explícitamente que este modelo no es comparable con otras filas de la misma colección (las filas 1-2 reportan bits por byte en validación y las filas 3-8 reportan error cuadrático medio sobre ventanas de bytes), al tratarse de tareas, datos e instrumentos distintos. No se han identificado en la información proporcionada modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No es un resultado de capacidad: la tarea es linealmente separable y el 100 % de precisión en validación es el techo alcanzado, no un margen sobre otro modelo. No hay segundo brazo de comparación ni ranking implícito.
- Una sola semilla y un solo grafo: semilla 0, semilla de grafo 0 y semilla de partición 0. No se midió la dispersión entre semillas, grafos o particiones.
- Sin prueba de aceptación: el estado del módulo (`state()`) incluye `trained_model_acceptance: False`, que es un literal del código fuente y no un resultado calculado.
- El entrenador hace una copia profunda del conjunto de parámetros en cada llamada a `fit()` y limita `steps` a 100, lo que restringe su uso en entrenamientos de mayor escala.
- No procesa texto ni datos secuenciales; no dispone de ventana de contexto, capacidades multilingües ni soporte de tool calling.
- Licencia propietaria de Exclusive Movies Ltd. (`exclusive-movies-ltd`, etiqueta `other` en Hugging Face): no se documentan términos de uso comercial; debe consultarse el enlace de licencia antes de cualquier uso en producción.
- No se documentan sesgos conocidos ni tasas de alucinación, al no ser un modelo generativo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Finite-GCN-Classifier-arz
- Licencia: https://huggingface.co/ExclusiveMoviesOfficial

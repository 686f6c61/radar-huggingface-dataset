# mohsenvand/cold-attention-scc-committee

## Resumen

Cold-attention-scc-committee es un bloque de atención "fría" de 135.928 parámetros entrenado por Mostafa Mohsenvand (mohsenvand) para resolver la tarea de componentes fuertemente conexas (strongly connected components, SCC) del benchmark CLRS-30. No es un modelo de lenguaje: es un módulo de razonamiento algorítmico que opera sobre grafos y que se lee de forma iterativa, una vez por nodo, hasta un máximo de 64 iteraciones. Se entrena con grafos de hasta 16 nodos y se evalúa con grafos de 64 nodos, lo que lo convierte en un caso de estudio de generalización en longitud.

La innovación principal está en el conjunto de entrenamiento: la mitad de los grafos de cada tamaño se eligen mediante un comité de tres modelos del mismo tipo que discrepan entre sí sobre grafos alterados con un cambio de arista aleatorio. Esta selección de ejemplos difíciles eleva la precisión en el test oficial de CLRS-30 del 90,02 % (entrenamiento solo con grafos de la librería) al 97,12 % de media en tres semillas.

El modelo forma parte del trabajo "Attention at absolute zero" (arXiv:2611.11937) y se distribuye con licencia Apache 2.0 en formato safetensors con pesos en float32, implementado en JAX. Su relevancia actual reside en demostrar que un bloque de atención de tamaño mínimo, sin pistas intermedias y con estado reconstruido en cada iteración, puede superar a modelos de hasta 215 millones de parámetros en una tarea algorítmica clásica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de atención "fría" con estado reconstruido por iteración; preguntas binarias aprendidas sobre nodos intermedios (witness) |
| Parametros totales | 135.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; se lee tras n iteraciones para n nodos, hasta 64 iteraciones |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), configuración en config.json, predicciones de referencia en NPZ |

## Arquitectura y entrenamiento

El bloque representa cada par ordenado de nodos (u, v) con 128 números. En cada iteración formula dos preguntas binarias aprendidas a cada nodo intermedio k; un elemento que supera ambas pruebas se convierte en testigo (witness) de (u, v). La salida del bloque son únicamente bits: qué recuento de testigos es mayor (o si son iguales) y si algún testigo supera ambas pruebas. El estado se reconstruye desde la entrada y esos bits en cada iteración. Las posiciones de los nodos, única entrada numérica de la tarea, residen en un registro y llegan al bloque solo como comparaciones. El bloque se lee tras n iteraciones para n nodos.

El entrenamiento consta de 80.000 actualizaciones con batch 32, con un número de iteraciones muestreado entre 8 y 32 por actualización, AdamW (learning rate 0,001, 2.000 pasos de warm-up, decaimiento coseno hasta el 1 %, weight decay 0,01) y gradientes recortados a norma 1. No se usan pistas intermedias. La mitad de cada tamaño de entrenamiento (4, 7, 11, 13 y 16 nodos; 80.000 grafos por tamaño) procede de los grafos de la librería CLRS-30; la otra mitad se selecciona por un comité de tres modelos entrenados solo con grafos de la librería, ejecutados sobre grafos alterados con un cambio de arista aleatorio, conservando aquellos en los que los tres discrepan.

## Capacidades

- Resolución de la tarea de componentes fuertemente conexas sobre grafos dirigidos.
- Generalización en longitud: entrenado con grafos de hasta 16 nodos, evaluado con grafos de 64 y 128 nodos.
- Razonamiento algorítmico iterativo con estado reconstruido en cada iteración.
- Lectura en reposo (read at rest) tras un número de iteraciones igual al número de nodos.
- Sin uso de pistas intermedias durante el entrenamiento ni la inferencia.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües.
- No es un modelo generativo de texto: no produce lenguaje natural.

## Casos de uso

- Investigación en generalización algorítmica: sirve como referencia reproducible para estudiar cómo un bloque de atención mínimo generaliza de grafos pequeños a grandes, con predicciones de referencia incluidas en el repositorio.
- Estudio de selección de datos por comité: permite replicar el experimento de elegir ejemplos difíciles mediante desacuerdo entre modelos y medir su impacto en precisión.
- Benchmark de arquitecturas de atención: al tener 135.928 parámetros, se puede comparar contra alternativas grandes (FloydNet con 20 a 215 millones de parámetros) con un coste computacional mínimo.
- Análisis de robustez en grafos: útil para estudiar el comportamiento en grafos de 128 nodos, donde el bloque alcanza el 78,17 % frente al 68,4 % del bloque entrenado solo con la librería.
- Docencia y divulgación: ejemplo compacto de atención con estado reconstruido y preguntas binarias aprendidas, ejecutable en una GPU modesta.
- Reproducción de experimentos: el repositorio companion incluye el código para regenerar los grafos elegidos por el comité y los splits oficiales de test y validación.

## Benchmarks y rendimiento

Precisión (%) en el split de test oficial de CLRS-30 (32 grafos de 64 nodos), leído tras 64 iteraciones, con el scorer de la librería.

| Modelo | seed 0 | seed 1 | seed 2 | media |
|---|---:|---:|---:|---:|
| Grafos elegidos por comité (este repositorio) | 96,58 | 97,31 | 97,46 | 97,12 |
| Mismo bloque solo con grafos de la librería | 88,53 | 91,31 | 90,23 | 90,02 |
| Bloque censo (ajuste general, leído tras 8 iteraciones) | | | | 90,61 |
| FloydNet (arXiv 2601.19094, tabla 9; 20 a 215 millones de parámetros) | | | | 90,07 |

En el split de validación (16 nodos) todas las semillas aciertan en todos los nodos. En grafos de 128 nodos, la semilla 0 alcanza el 78,17 % frente al 68,4 % del bloque entrenado solo con la librería.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos son 135.928 parámetros en float32 (aproximadamente 0,5 MB).
- GPU recomendadas: cualquier GPU con soporte JAX; el paper ejecutó el recorrido del comité en una NVIDIA L4.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con soporte JAX; también puede ejecutarse en CPU.
- Opciones de despliegue: JAX con el paquete `witness_clrs/` del repositorio companion; carga desde el Hub con `load_hub`.
- Latencia y throughput: no disponibles en la información proporcionada; el coste dominante es el número de iteraciones (hasta 64) sobre grafos de 32 a 128 nodos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Precisión test CLRS-30 SCC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cold-attention-scc-committee (este) | 135.928 | SCC en CLRS-30 | 97,12 % (media de 3 semillas) | Apache 2.0 | Hugging Face |
| Bloque solo con grafos de la librería | 135.928 | SCC en CLRS-30 | 90,02 % (media de 3 semillas) | no disponible | no disponible |
| Bloque censo (ajuste general) | no disponible | SCC en CLRS-30 | 90,61 % | no disponible | no disponible |
| FloydNet | 20 a 215 millones | SCC en CLRS-30 | 90,07 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se aplica una ronda de selección por comité; no se exploran rondas adicionales.
- Un comité de los nuevos modelos sigue discrepando en aproximadamente una cuarta parte de los grafos recién alterados (medido en la semilla 0).
- La precisión cae en grafos de 128 nodos (78,17 % en la semilla 0), aunque sigue por encima del bloque entrenado solo con la librería.
- Modelo específico para una única tarea algorítmica; no es transferible a generación de texto ni a otras tareas sin reentrenamiento.
- No se han documentado sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de un modelo no lingüístico.
- Licencia Apache 2.0: permite uso comercial, pero conviene citar el paper y verificar las dependencias del repositorio companion.
- Pesos en float32 sin cuantizaciones publicadas; el despliegue en producción requiere integrar el lector y el scorer del repositorio companion.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-scc-committee
- Paper (arXiv:2611.11937): https://arxiv.org/abs/2611.11937
- Repositorio de código: https://github.com/NeoVand/cold-attention
- Paquete `witness_clrs/`: https://github.com/NeoVand/cold-attention/tree/main/witness_clrs
- Script del comité: https://github.com/NeoVand/cold-attention/blob/main/witness_clrs/committee.py
- Referencia FloydNet (arXiv 2601.19094): no disponible en la información proporcionada

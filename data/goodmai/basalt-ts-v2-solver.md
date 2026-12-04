# goodmai/basalt-ts-v2-solver

## Resumen

goodmai/basalt-ts-v2-solver es un modelo de investigación publicado por el usuario goodmai bajo licencia Apache 2.0. Se presenta como un "solver" unificado basado en una arquitectura denominada TS-LAJEPA-MoE v2, etiquetada por el autor como "world-model". El modelo se ha entrenado mediante un currículo de 12 checkpoints (ckpt-01 a ckpt-12) con una estrategia de replay anti-olvido en proporción 70/30, cubriendo tres dominios de resolución de problemas: cubo de Rubik (de 2x2 a 5x5), damas internacionales (Draughts100, tablero 10x10 según reglas FMJD) y ajedrez rápido 8x8 junto con Chess960 (posiciones Scharnagl 0 a 959).

El modelo cuenta con 9.869.368 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos muy pequeños, y el repositorio ocupa 0,8 GB. El entrenamiento se realizó en Google Colab sobre una GPU Tesla T4. La librería declarada es "basalt", no disponible en el ecosistema estándar de transformers, lo que limita su uso directo con herramientas convencionales de inferencia.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y sin datos de benchmarks estándar de NLP. Su interés reside en la propuesta metodológica (currículo multi-dominio con replay anti-olvido y arquitectura MoE con especialización por familia de tareas) más que en su rendimiento como modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE v2 (MoE, segun etiquetas del autor; detalles internos no disponibles) |
| Parametros totales | 9.869.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se declara como TS-LAJEPA-MoE v2, una variante de mezcla de expertos (MoE) segun las etiquetas del autor. No se proporcionan detalles sobre el número de expertos, la estrategia de enrutamiento, el tipo de atención ni la dimensionalidad de las capas. El prefijo "TS" y el término "LAJEPA" no se explican en la model card, por lo que no es posible determinar si hacen referencia a un esquema de atención lineal, a un mecanismo de predicción en espacio latente o a otra innovación. Tampoco se especifica la longitud de contexto ni el tokenizador empleado.

El entrenamiento se realizó sobre un currículo de 12 checkpoints con replay anti-olvido en proporción 70/30, es decir, el 70 por ciento de los datos de cada fase corresponde al dominio nuevo y el 30 por ciento a repetición de dominios previos para mitigar el olvido catastrófico. Los dominios cubiertos son Rubik 2x2 a 5x5, Draughts100 (10x10 FMJD), ajedrez rápido 8x8 y Chess960 (posiciones Scharnagl 0 a 959). El cómputo se ejecutó en una Tesla T4 de Google Colab. No se indica el número de tokens, la composición exacta del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Resolución de cubos de Rubik de tamaños 2x2, 3x3, 4x4 y 5x5, según los dominios declarados de entrenamiento.
- Resolución de damas internacionales en tablero 10x10 bajo reglas FMJD (Draughts100).
- Resolución de ajedrez rápido 8x8 y ajedrez Chess960 en las 960 posiciones Scharnagl.
- Razonamiento multi-paso orientado a búsqueda: la model card reporta métricas de "search policy gain", "dead branch prune yield" y "subgoal shift recovery rate", lo que sugiere planificación con poda de ramas.
- Verificación de soluciones: se reportan métricas de distancia MAE y Brier score de un verificador interno.
- Enrutamiento por familia de tareas: se reporta una "MoE Family Specialization Gap" de 0,3981, indicando especialización de expertos por dominio.
- No se declaran capacidades de generación de texto general, código, matemáticas simbólicas fuera de los juegos, visión, audio ni tool calling.

## Casos de uso

- Investigación en olvido catastrófico: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del replay 70/30 en un currículo de 12 fases sobre tres dominios de juego distintos, comparando la retención entre checkpoints.
- Estudio de especialización en MoE: la métrica de "Family Specialization Gap" permite analizar cómo se distribuyen las activaciones de expertos entre Rubik, damas y ajedrez, útil para trabajos sobre enrutamiento en mezclas de expertos de pequeño tamaño.
- Benchmark de planificación con búsqueda: las métricas de "route optimality ratio" (0,9750) y "dead branch prune yield" (0,4410) permiten evaluar políticas de búsqueda en árbol frente a solvers clásicos en dominios de dificultad controlada.
- Reproducción de currículos multi-dominio: dado que el entrenamiento cabe en una Tesla T4, el modelo es adecuado para replicar experimentos de currículo en entornos con recursos limitados (Colab, GPUs de consumo).
- Evaluación de verificadores neuronales: el verificador interno con MAE de 1,3384 y Brier de 0,0075 puede estudiarse como componente de sistemas de verificación de soluciones en puzzles.
- Docencia y divulgación: por su tamaño de 9,87 millones de parámetros y su licencia Apache 2.0, es apto para demostraciones en cursos sobre MoE, currículos de entrenamiento y resolución de juegos.
- No se recomienda su uso en producción para atención al cliente, generación de código, agentes conversacionales ni ninguna tarea de NLP general, dado que no se declaran capacidades en esos ámbitos.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas internas del checkpoint final (ckpt-12) reportadas por el autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica (ckpt-12) | Valor |
|---|---|
| Solve Rate | 25,0 % |
| Solve Speed | 626,52 ms/ep (0,40 sol/s) |
| Route Optimality Ratio | 0,9750 |
| Verifier Distance MAE | 1,3384 |
| Verifier Value Brier | 0,0075 |
| Search Policy Gain KL | 0,9099 |
| Latent Tree Drift Ratio | 0,1825 |
| MoE Family Specialization Gap | 0,3981 |
| Subgoal Shift Recovery Rate | 0,5490 |
| Depth-Difficulty Correlation | -0,0362 |
| Dead Branch Prune Yield | 0,4410 |

No se dispone de comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 9,87 millones de parámetros en fp32, los pesos ocupan aproximadamente 39,5 MB; en fp16, unos 19,7 MB. El repositorio de 0,8 GB sugiere que incluye artefactos adicionales (checkpoints, imágenes, posiblemente estados de entrenamiento), no solo los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre debería poder alojar los pesos; el autor entrenó en una Tesla T4.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050 en adelante) por el tamaño de los pesos, siempre que la librería "basalt" sea compatible con el entorno.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería requerida es "basalt", no estándar, por lo que el despliegue exigiría el código del autor.
- Latencia y throughput: el autor reporta 626,52 ms por episodio (0,40 soluciones por segundo) en el entorno de evaluación, presumiblemente sobre Tesla T4.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo no encaja en la categoría de LLM generales ni en la de solvers de ajedrez o Rubik convencionales publicados con benchmarks comparables, y la model card no ofrece referencias a trabajos previos ni líneas base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/basalt-ts-v2-solver | 9,87 M | no disponible | Solve Rate 25,0 % (metricas internas) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de resolución baja: el propio autor reporta un Solve Rate del 25,0 % en el checkpoint final, lo que implica que falla en tres de cada cuatro episodios evaluados.
- Correlación profundidad-dificultad negativa (-0,0362): sugiere que el modelo no escala su esfuerzo de búsqueda con la dificultad del problema, un comportamiento contrario al deseado en solvers.
- Deriva del árbol latente (0,1825): indica desviación entre el árbol de búsqueda planificado y el ejecutado, con posible acumulación de error en horizontes largos.
- Sin datos de sesgo: no se han publicado evaluaciones de sesgo, toxicidad ni comportamiento en dominios fuera de los juegos entrenados.
- Riesgo de alucinación: no evaluado; el modelo no es un modelo de lenguaje conversacional, por lo que el concepto aplica de forma distinta, pero no hay garantías de corrección de soluciones fuera de la distribución de entrenamiento.
- Idiomas: no se declaran idiomas soportados; no hay evidencia de capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantías y la dependencia de la librería "basalt" (no estándar) complican su integración en producción.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin pipeline declarado; sin documentación sobre el tokenizador, el formato de entrada o el protocolo de evaluación.
- Reproducibilidad: el entrenamiento se hizo en Colab con una T4, pero no se publican hiperparámetros, semillas ni scripts de evaluación, lo que dificulta la replicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/basalt-ts-v2-solver
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

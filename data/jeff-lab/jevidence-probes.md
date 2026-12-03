# jeff-lab/jevidence-probes

## Resumen

Jevidence probes es un conjunto de pesos de sondas lineales (linear probes) publicado por el equipo de jeff-lab (Andrew Cheng, Jonathan Geuter, David Alvarez-Melis y Adityanarayanan Radhakrishnan). No se trata de un modelo de lenguaje: cada fichero contiene unos pocos cientos de numeros que, aplicados sobre los mapas de atencion de un modelo de decision concreto, generan una puntuacion de evidencia para cada frase, linea o fila de tabla del contexto de entrada. El objetivo es hacer trazable y auditable la decision de un modelo sobre que parte de un documento respalda una afirmacion.

El repositorio agrupa doce sondas, una por modelo de decision, con pesos de entre 256 y 768 dimensiones (2H) segun el numero de cabezas leidas. Cada sonda esta ligada de forma estricta a un modelo y a una revision concreta: no es transferible entre modelos. La propuesta es relevante porque permite anadir atribucion de evidencia a pipelines de respuesta a preguntas, verificacion de afirmaciones o RAG sin reentrenar el modelo base, leyendo directamente sus patrones de atencion.

La licencia es MIT y los pesos se distribuyen como ficheros JSON ligeros. Para cuatro de los doce modelos (los marcados como "weights only") el codigo publicado no incluye cargador, por lo que es necesario ejecutar el modelo con su propio stack y capturar la atencion manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre mapas de atencion de modelos transformer; no es un modelo generativo |
| Parametros totales | No aplica; cada sonda contiene entre 256 y 768 pesos (2H) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; depende del modelo de decision asociado |
| Tipos de cuantizacion | No disponible (pesos en JSON, precision nativa float32 al cargar) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON (un fichero por modelo de decision) |

## Arquitectura y entrenamiento

Cada sonda es un clasificador lineal sin sesgo. Para cada unidad del contexto (frase, linea o fila de tabla) se construye un vector de caracteristicas de atencion de dimension 2H: las H primeras corresponden a la atencion desde la ultima posicion del prompt (T) hacia los tokens de la unidad, y las H restantes son la media de la atencion desde las K posiciones anteriores (T-K a T-1). La puntuacion de evidencia se calcula como el producto escalar entre ese vector y el vector de pesos theta. Las puntuaciones no estan normalizadas: solo su orden dentro de una misma pregunta tiene significado.

Las sondas se ajustan sobre un modelo de decision concreto (Jeff-1.1, Gemma 4, Qwen 3.5/3.6, entre otros) en una revision fijada. La model card no detalla el numero de ejemplos de entrenamiento, la composicion del dataset ni si hubo ajuste supervisado adicional; esa informacion remite al paper. La innovacion tecnica es el uso directo de la atencion de las ultimas posiciones del prompt como senal de relevancia, sin necesidad de modificar ni reentrenar el modelo base.

## Capacidades

- Puntuacion de evidencia por unidad de contexto (frase, linea o fila de tabla) para una pregunta y un conjunto de opciones dadas.
- Ranking de las unidades del contexto por relevancia respecto a la decision del modelo.
- Decodificacion de la decision del modelo entre opciones predefinidas (por ejemplo, verdadero/falso).
- Integracion con doce modelos de decision distintos, incluyendo Jeff-1.1 (Large, Medium, Qwen-27B, Qwen-4B), Gemma 4 (31B, 12B), Qwen 3.6-27B, Qwen 3.5-4B, pplx-decider-flash-v1.3, vllm-sr/d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: atribucion interpretable de evidencia sin reentrenamiento del modelo base.

## Casos de uso

- Verificacion de afirmaciones (fact-checking): dado un documento y una afirmacion con opciones verdadero/falso, la sonda senala que frases del documento sustentan la decision, lo que permite auditar el veredicto de forma automatica.
- RAG con atribucion: en un pipeline de recuperacion aumentada, la sonda identifica que fragmentos recuperados fueron realmente utilizados por el modelo para responder, mejorando la trazabilidad de las citas.
- Revision de documentos legales o clinicos: sobre tablas y parrafos extensos, la sonda ordena las lineas por relevancia respecto a una pregunta concreta, facilitando la revision humana de las secciones decisivas.
- Evaluacion de modelos de decision: la sonda permite comparar como distintos modelos (Gemma 4, Qwen, Jeff) atienden a la evidencia en la misma tarea, util para seleccionar el modelo mas fiable en una tarea de clasificacion.
- Investigacion en interpretabilidad: los pesos permiten estudiar que cabezas y capas concentran la senal de evidencia, al ser ficheros JSON ligeros y legibles directamente.
- Deteccion de respuestas mal fundamentadas: si las puntuaciones de evidencia son bajas o se concentran en unidades irrelevantes, el sistema puede marcar la respuesta como no respaldada por el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: depende enteramente del modelo de decision asociado; la sonda en si ocupa unos pocos kilobytes.
- El modelo de decision mas pequeno referenciado (Qwen 3.5-4B) descarga aproximadamente 9 GB en el primer uso, segun la model card.
- GPU recomendadas: las del modelo de decision correspondiente (A100, H100 para los modelos de 27B-31B; RTX 4090 o similar para los de 4B-12B).
- Cabe en GPU de consumo para los modelos de decision de 4B y 12B con cuantizacion adecuada; no para los de 27B-31B en precision completa.
- Opciones de despliegue: el paquete `jevidence` incluye los ficheros y el cargador para ocho de los doce modelos; para los cuatro "weights only" hay que ejecutar el modelo con su propio stack y capturar la atencion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Jevidence probes | Sondas de atribucion genericas | Metodos de atencion post-hoc (p. ej. attention rollout) |
|---|---|---|---|
| Naturaleza | Pesos lineales por modelo | Requieren entrenamiento propio | Sin entrenamiento, heuristicos |
| Transferibilidad | No (ligada a modelo y revision) | Variable | Si |
| Coste de inferencia | Despreciable (producto escalar) | Bajo | Bajo |
| Interpretabilidad | Alta (ranking de unidades) | Media | Media |
| Licencia | MIT | Variable | Variable |

No se dispone de datos cuantitativos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas por si mismo; solo puntua unidades de contexto para un modelo de decision dado.
- Cada sonda esta ligada a un modelo y a una revision concreta y no se transfiere a otro modelo.
- Las puntuaciones no estan normalizadas; solo el orden dentro de una misma pregunta es interpretable.
- Solo soporta ingles.
- Cuatro de los doce modelos no tienen cargador en el codigo publicado; requieren captura manual de la atencion.
- Riesgo de que la atencion no refleje causalmente la decision del modelo (la sonda es correlacional, no causal).
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los modelos de decision subyacentes (Gemma, Qwen, etc.), que pueden tener restricciones propias.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real de las sondas no esta cuantificado aqui.

## Enlaces

- Hugging Face: https://huggingface.co/jeff-lab/jevidence-probes
- Paper: https://arxiv.org/abs/2611.36493
- Codigo: https://github.com/andrewncheng/jevidence
- Leaderboard: https://huggingface.co/spaces/jeff-lab/jevidence-leaderboard
- Ejemplos: https://huggingface.co/spaces/jeff-lab/jevidence-viewer
- Datos: https://huggingface.co/datasets/jeff-lab/jevidence-data
- Resultados: https://huggingface.co/datasets/jeff-lab/jevidence-results

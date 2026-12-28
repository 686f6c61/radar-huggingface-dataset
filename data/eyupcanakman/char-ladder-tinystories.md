# eyupcanakman/char-ladder-tinystories

## Resumen

`char-ladder-tinystories` es un repositorio que agrupa 13 modelos de lenguaje a nivel de carácter entrenados exclusivamente sobre el conjunto de datos TinyStories (creado por Ronen Eldan y Yuanzhi Li). Lo desarrolla el autor `eyupcanakman` como los primeros peldaños de una serie de experimentación descrita en su laboratorio y publicada bajo licencia MIT. El objetivo no es competir con modelos de escala industrial, sino servir como banco de pruebas controlado para estudiar cómo escala la perplejidad a nivel de carácter según el contexto observado, la capacidad de memoria y la profundidad arquitectónica.

Los modelos abarcan desde simples tablas de conteo de n-gramas (con 4.624 parámetros para contexto de 1 carácter y hasta 21,3 millones para contexto de 3 caracteres) hasta modelos con una capa oculta y embeddings compartidos (hasta 76.292 parámetros para contexto de 8 caracteres más posición). Todos devuelven una distribución de probabilidad sobre un vocabulario de 68 símbolos, con el índice 0 reservado para el fin de historia.

Su relevancia actual es didáctica y metodológica: muestra de forma reproducible y con pesos publicados una curva de mejora de la entropía cruzada (de 2,2904 a 1,0266 nats por carácter) sin necesidad de infraestructura de entrenamiento masiva. Es útil para quienes investigan el escalado de arquitecturas mínimas, la comparación entre memorización tabular y aprendizaje de representaciones, y el diseño de métricas de evaluación a nivel de carácter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea: tablas de conteo de n-gramas, tablas aprendidas, modelos de filas sumadas, MLP de una capa oculta y modelos con embeddings de caracter y posicion compartidos |
| Parametros totales | Desde 4.624 hasta 21.381.376, segun la variante (13 modelos en el repositorio) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | Depende de la variante: 1, 2, 3, 4 u 8 caracteres previos; los modelos con posicion aplican tope de posicion en 67 (posiciones 67 en adelante se tratan igual) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors con precision de coma flotante (tipo exacto no especificado en la documentacion) |
| Idiomas soportados | Ingles (conjunto de datos TinyStories) |
| Licencia | MIT para los pesos; el dataset TinyStories figura en Hugging Face con CDLA-Sharing-1.0 |
| Formato de pesos | safetensors (companado de `models.json`, `chars.json` y archivos de conteos sin procesar) |

## Arquitectura y entrenamiento

El repositorio contiene 13 variantes distintas que cubren un espectro de complejidad creciente. Las variantes `count_table_context{1,2,3}` almacenan recuentos brutos de n-gramas con suavizado aditivo (se suma 0,01 a cada conteo antes de normalizar). Las variantes `learned_table_context{1,3}` aprenden directamente las entradas de la tabla mediante optimizacion. Las variantes `added_rows_last{1,2,3,4}_position` suman embeddings indexados por caracter historico y posicion. Las variantes `hidden_layer_context2` y `hidden_layer_context4_position` introducen una capa oculta con activacion ReLU. Por ultimo, `shared_features_context4_position` y `shared_features_context8_position` emplean embeddings de caracter compartidos entre posiciones, un embedding de posicion y una MLP de dos capas densas (fc1 con ReLU seguida de fc2).

El entrenamiento se realizo exclusivamente sobre el primer 90 % de las historias de `TinyStories-valid.txt`, lo que suma 17.048.662 caracteres, reservando el 10 % restante como conjunto de evaluacion. Los modelos entrenados con gradiente ejecutaron 8.000 pasos de actualizacion, salvo `shared_features_context8_position`, que ejecuto 30.000. No se documenta en la informacion disponible el uso de RLHF, DPO, decodificacion especulativa ni tecnicas avanzadas similares. La metrica reportada es la negativa del logaritmo natural medio de la probabilidad asignada al caracter real, en nats por caracter, medida sobre los primeros 500.000 caracteres reservados.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, limitada a historias infantiles del dominio TinyStories.
- Asignacion de probabilidades condicionales al siguiente caracter dentro de un vocabulario de 68 simbolos (el indice 0 marca fin de historia).
- Modelado de contexto corto: de 1 a 8 caracteres previos segun la variante, con saturacion de posicion a partir del caracter 67.
- Muestreo autoregresivo con `numpy` y `safetensors`, segun el fragmento de codigo distribuido en la model card.
- Comparacion de perplejidad entre estrategias de representacion (conteo, tabla aprendida, embeddings sumados, capa oculta, embeddings compartidos).
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento explicito (no hay etiquetas think).
- No es multimodal: no acepta imagenes, audio ni video.
- No documenta capacidades de agente ni razonamiento multi-paso.
- Multilingue limitado al ingles (idioma del dataset).

## Casos de uso

- Investigacion sobre escalado de arquitecturas minimas: permiten trazar curvas de perplejidad frente a parametros y longitud de contexto con coste de computo irrisorio y sin depender de servicios externos.
- Docencia y formacion en machine learning: sirven para ilustrar la diferencia entre un modelo de conteo de n-gramas y un modelo neuronal de una sola capa, con pesos y codigo de carga incluidos en el propio repositorio.
- Evaluacion de tecnicas de suavizado: el campo `add_to_every_count` hace explicito el pseudoconteo de Laplace, ideal para practicas sobre regularizacion en modelos estadisticos.
- Prototipado de generadores de texto con vocabulario controlado: la naturaleza de 68 simbolos y el dominio TinyStories simplifican el analisis de distribuciones de salida sin tokenizadores BPE.
- Clasificacion o puntuacion de coherencia local en textos infantiles: calcular la probabilidad de un fragmento bajo el modelo sirve como heuristica de deteccion de anomalias ortograficas o caracteres mal formados.
- Construccion de pipelines de inferencia educativos con `numpy` puro: el snippet incluido evita dependencias pesadas y funciona en entornos de bajo recurso, como portatiles o entornos contenedores.
- Comparacion de estrategias de representacion (embeddings sumados frente a embeddings compartidos): el repositorio conserva modelos con ambas variantes para el mismo contexto de 4 caracteres, lo que facilita experimentos controlados.

## Benchmarks y rendimiento

| Variante | Contexto | Parametros | Pasos | Nats por caracter (held-out) |
|---|---|---|---|---|
| `count_table_context1` | 1 caracter, conteo | 4.624 | conteo | 2,2904 |
| `learned_table_context1` | 1 caracter, aprendido | 4.624 | 8.000 | 2,2908 |
| `added_rows_last1_position` | 1 caracter y posicion | 9.248 | 8.000 | 2,2646 |
| `added_rows_last2_position` | 2 caracteres y posicion | 13.872 | 8.000 | 1,9652 |
| `added_rows_last3_position` | 3 caracteres y posicion | 18.496 | 8.000 | 1,8658 |
| `added_rows_last4_position` | 4 caracteres y posicion | 23.120 | 8.000 | 1,8276 |
| `count_table_context2` | 2 caracteres, conteo | 314.432 | conteo | 1,6938 |
| `hidden_layer_context2` | 2 caracteres, una capa oculta | 52.548 | 8.000 | 1,6945 |
| `count_table_context3` | 3 caracteres, conteo | 21.381.376 | conteo | 1,3025 |
| `learned_table_context3` | 3 caracteres, aprendido | 21.381.376 | 8.000 | 1,3047 |
| `hidden_layer_context4_position` | 4 caracteres y posicion, capa oculta | 104.772 | 8.000 | 1,1342 |
| `shared_features_context4_position` | 4 caracteres y posicion, rasgos compartidos | 51.716 | 8.000 | 1,1513 |
| `shared_features_context8_position` | 8 caracteres y posicion, rasgos compartidos | 76.292 | 30.000 | 1,0266 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son las metricas de entropia cruzada a nivel de caracter recogidas en la tabla anterior. `models.json` amplia estas cifras con la puntuacion sobre el conjunto completo reservado.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para la variante mas pequena (4.624 parametros) y del orden de decenas de MB para la mayor (21.381.376 parametros en coma flotante de 32 bits ocupa aproximadamente 85 MB para el peso de la tabla). El repositorio completo ocupa 0,2 GB en disco.
- GPU recomendadas: innecesaria; cualquier CPU moderna ejecuta la inferencia. Una GPU A100, H100 o RTX 4090 desperdicia recursos para este modelo por su tamano.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, iGPU), asi como en Raspberry Pi o entornos sin GPU, porque la inferencia se hace con operaciones NumPy.
- Opciones de despliegue: la model card proporciona un fragmento con `numpy` y `safetensors` para carga y muestreo. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, que esperan arquitecturas transformer o tokenizadores estandar.
- Latencia y throughput: no disponibles en la documentacion. Dados los tamanos, cabria esperar milisegundos por caracter, pero el autor no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `char-ladder-tinystories` (mayor variante) | MLP a nivel de caracter | 76.292 (`shared_features_context8_position`) | 8 caracteres + posicion | MIT | Repositorio Hugging Face publico |
| `count_table_context3` | Tabla de conteo de n-gramas | 21.381.376 | 3 caracteres | MIT | Incluida en el mismo repositorio |
| Modelos TinyStories a nivel de subpalabra (p. ej. GPT-Neo 125M ajustado) | Transformer | ~125M | cientos o miles de tokens | Segun variante | Modelos comunitarios en Hugging Face |
| Modelos char-RNN clasicos (p. ej. Karpathy char-rnn) | RNN/LSTM a nivel de caracter | Millones | Decenas de caracteres | MIT | Repositorios publicos de investigacion |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a esas alternativas; las comparativas se limitan a tamano, contexto y licencia.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado unicamente con TinyStories, de modo que fuera de historias infantiles en ingles la prediccion degrada con rapidez.
- Contexto extremadamente corto: entre 1 y 8 caracteres previos, con saturacion de posicion a partir del caracter 67; no es adecuado para generacion coherente a nivel de parrafo o documento.
- Vocabulario reducido a 68 simbolos: cualquier texto con caracteres fuera de ese repertorio se descarta al muestrear, como muestra el snippet (`if c in char_id`).
- Riesgo de alucinacion: alto en terminos de contenido; el modelo no tiene conocimiento factual y solo reproduce regularidades statisticas de TinyStories.
- Sesgos: heredados del dataset TinyStories, con posibles sesgos de genero, roles narrativos o vocabulario limitado a cuentos infantiles.
- Restricciones de licencia: los pesos estan bajo MIT, pero el dataset de origen figura con licencia CDLA-Sharing-1.0, lo que conviene revisar antes de redistribuciones derivadas.
- Uso comercial: tecnicamente permitido por la licencia MIT de los pesos, si bien las limitaciones de dominio y contexto lo hacen inutil para produccion real fuera de nichos muy concretos de investigacion o docencia.
- No dispone de tokenizador BPE ni de servidor de inferencia estandar: su integracion depende de cargar manualmente las variables con `safetensors.numpy` y de reproducir la logica de `models.json` y `chars.json`.
- El autor indica que los modelos mas grandes de la serie, que incorporan atencion y se entrenan con texto adicional, no publican sus pesos en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/char-ladder-tinystories
- Proyecto y descripcion de la serie: https://lab.eyupcanakman.com/char-ladder/
- Codigo en GitHub: https://github.com/eyupcanakman/ai-ml-lab/tree/main/char-ladder
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories

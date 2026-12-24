# ducha2/ast-gtzan-logreg

## Resumen

`ducha2/ast-gtzan-logreg` es un clasificador de genero musical que combina embeddings extraidos de un modelo Audio Spectrogram Transformer (AST) con una regresion logistica. Lo publica el usuario `ducha2` como solucion del ejercicio de la unidad 4 del Hugging Face Audio Course, sobre el clasico dataset GTZAN (`marsyas/gtzan`, 1000 clips de 10 generos).

Tecnicamente no es una red neuronal end-to-end: las features son medias de la ultima capa oculta (`last_hidden_state`, 768 dimensiones) del modelo preentrenado `MIT/ast-finetuned-audioset-10-10-0.4593`, extraidas con ZeroGPU, y encima se entrena un `LogisticRegression(C=10)` sobre features estandarizadas. El artefacto se distribuye como archivo `joblib`, no como pesos de transformer.

Su relevancia es practica y pedagogica: demuestra un pipeline de clasificacion de audio con una accuracy reportada de 0,875 en held-out, una linea base util para comparar metodos, pero con alcance limitado a 10 generos y sin inferencia directa sin re-extraer features.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AST (Audio Spectrogram Transformer) como extractor de features, 768 dimensiones, seguido de regresion logistica |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; el clasificador es un `joblib` de `LogisticRegression`, sin conteo publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no aplica a clasificacion de audio) |
| Licencia | Apache-2.0 |
| Formato de pesos | `joblib` (scikit-learn) |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero se pasa cada clip de GTZAN por `MIT/ast-finetuned-audioset-10-10-0.4593`, un transformer de vision adaptado a espectrogramas de audio, y se toma la media del `last_hidden_state` (vector de 768 dimensiones). Las features se extrajeron con ZeroGPU en los 1000 clips; se indica que `jazz.00054` tenia una cabecera RIFF corrupta y fue reparado antes de la extraccion.

Despues se entreno un `LogisticRegression(C=10)` sobre dichas features normalizadas con `StandardScaler`, con particion estratificada 80/20 y `random_state=42`. No hay informacion sobre data augmentation, regularizacion adicional, epocas (la regresion logistica converge con optimizacion convexa) ni sobre el proceso de seleccion de hiperparametros.

## Capacidades

- Clasificacion de genero musical en 10 categorias del dataset GTZAN.
- Extraccion de embeddings de audio de 768 dimensiones a traves del modelo AST subyacente (requiere ejecutar el extractor por separado).
- Inferencia sobre clips de audio cuyo preprocesado respete el espectrograma esperado por `MIT/ast-finetuned-audioset-10-10-0.4593`.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni agentes.
- No tiene capacidades multilingues relevantes.
- No tiene modo razonamiento.

## Casos de uso

- Clasificacion de generos en catalogos musicales: se puede usar como linea base para etiquetar automaticamente pistas en 10 generos, sabiendo que el modelo no es end-to-end y hay que re-extraer features AST.
- Prototipado docente: servir como ejemplo reproducible de un pipeline features + clasificador lineal para cursos de audio.
- Comparacion de metodos: usar su accuracy de 0,875 como referencia frente a soluciones fine-tuned o modelos lineales sobre otras features.
- Filtrado rapido de bibliotecas privadas: aplicar el clasificador a embeddings precomputados para separar generos en lotes sin coste de inferencia del transformer en cada paso.
- Investigacion de paradojas y fallos: analizar errores de un clasificador lineal sobre embeddings AST para estudiar representaciones de audio.
- Integracion como baseline en experimentos: cargar el `joblib` en un notebook y medir la mejora frente a modelos mas complejos.

## Benchmarks y rendimiento

| Modelo | Dataset | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| ast-gtzan-logreg | marsyas/gtzan | Audio Classification | Accuracy | 0.8750 | No |

Solo se reporta el resultado anterior en la model-index; no hay otros benchmarks publicados.

## Requisitos de hardware

- Inferencia del clasificador linea: CPU, sin requisito de VRAM relevante; el `joblib` es de tamano muy reducido.
- Extraccion de features AST: requiere ejecutar `MIT/ast-finetuned-audioset-10-10-0.4593`, que puede ejecutarse en GPU consumer (por ejemplo RTX 3090 o superior) o en ZeroGPU.
- GPU recomendadas para el extractor: cualquier GPU con suficiente VRAM para un transformer de audio base; el modelo AST original es de tamano base (aprox. cientos de millones de parametros, dato no publicado en el repo).
- Despliegue: carga directa con `joblib.load` en Python; el extractor debe servirse con `transformers` o con un pipeline propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ast-gtzan-logreg | No disponible | No aplica | 0.875 (GTZAN, accuracy) | Apache-2.0 | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | No disponible en el repo | No aplica | No disponible en la informacion | No disponible | Hugging Face |
| Modelos fine-tuned de audio para GTZAN | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de comparativas adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un clasificador end-to-end: requiere ejecutar el extractor AST para obtener features nuevas.
- Solo cubre los 10 generos del dataset GTZAN; no generaliza fuera de esas etiquetas.
- La accuracy reportada (0.875) no esta verificada (`verified: false`).
- Posibles sesgos del dataset GTZAN (distribucion y duplicados conocidos) no se han analizado aqui.
- Hay riesgo de alucinacion no aplicable en el sentido de texto generativo, pero si de errores de clasificacion en generos ambiguos o no representados.
- La licencia Apache-2.0 cubre el artefacto publicado, pero conviene revisar las condiciones de uso del dataset GTZAN y del modelo AST de origen (no detalladas en el repo).
- Repositorio con 0 descargas y 0 likes; no hay evidencia de mantenimiento o soporte continuo.

## Enlaces

- [Hugging Face: ducha2/ast-gtzan-logreg](https://huggingface.co/ducha2/ast-gtzan-logreg)
- [Modelo base: MIT/ast-finetuned-audioset-10-10-0.4593](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593)
- [Dataset: marsyas/gtzan](https://huggingface.co/datasets/marsyas/gtzan)
- [Hugging Face Audio Course](https://huggingface.co/learn/audio-course)

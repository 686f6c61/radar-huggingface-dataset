# ducha2/ast-gtzan-logreg

## Resumen

`ducha2/ast-gtzan-logreg` es un clasificador de generos musicales que combina representaciones extraidas de un modelo Audio Spectrogram Transformer (AST) con una regresion logistica entrenada sobre el conjunto de datos GTZAN. Lo publica el usuario ducha2 como entrega practica de la Unidad 4 del Hugging Face Audio Course, y se distribuye como artefacto `joblib` (no como pesos de red neuronal completos) con licencia Apache 2.0.

El modelo resuelve una tarea acotada: asignar un clip de audio a uno de los generos musicales presentes en el subconjunto de GTZAN utilizado. La tuberia es en dos fases: primero se congelan las embeddings de 768 dimensiones del modelo `MIT/ast-finetuned-audioset-10-10-0.4593`, se aplica un pooling de medias sobre el `last_hidden_state` y, despues, un `LogisticRegression(C=10)` sobre caracteristicas estandarizadas con `StandardScaler` predice la clase.

Su relevancia es metodologica mas que de produccion: demuestra una tecnica de transferencia de caracteristicas con coste de entrenamiento minimo (un clasificador lineal sobre 736 clips) que alcanza una precision retenida de 0,9257 en 8 generos. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresion logistica) sobre embeddings de Audio Spectrogram Transformer (AST) |
| Parametros totales | No disponible (el artefacto publicado es un `joblib` con el clasificador; el extractor AST subyacente es `MIT/ast-finetuned-audioset-10-10-0.4593`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; la entrada es un clip de audio, no una secuencia de texto) |
| Tipos de cuantizacion | No disponible (no se publican pesos cuantizados; el artefacto es `joblib`) |
| Idiomas soportados | No disponibles (tarea de clasificacion de audio, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (clasificador); las embeddings provienen de un modelo AST en formato Hugging Face |

## Arquitectura y entrenamiento

La arquitectura efectiva es un pipeline de dos etapas. La primera etapa es el extractor `MIT/ast-finetuned-audioset-10-10-0.4593`, un Audio Spectrogram Transformer preentrenado en AudioSet. De el se toma el `last_hidden_state` y se aplica un pooling de medias para obtener un vector de 768 dimensiones por clip. La extraccion se realizo mediante ZeroGPU en el espacio `ducha2/audio-u4-feat`.

La segunda etapa es un `LogisticRegression` con regularizacion `C=10` entrenado sobre caracteristicas normalizadas con `StandardScaler`. El conjunto de entrenamiento es GTZAN (`marsyas/gtzan`), aunque la model card indica que solo estan presentes 8 generos en el conjunto de caracteristicas usado, sobre un total de 736 clips. La evaluacion emplea una particion estratificada 80/20 y la metrica reportada es la precision en el conjunto retenido. No se documenta el numero de tokens, la composicion detallada del dataset ni si hubo tecnicas de aumento de datos o ajuste fino del backbone AST.

## Capacidades

- Clasificacion de audio en generos musicales (8 clases presentes en el subconjunto de GTZAN utilizado).
- Extraccion de representaciones de audio de 768 dimensiones mediante el backbone AST congelado.
- Inferencia ligera: el clasificador es un modelo lineal, por lo que el coste de prediccion sobre embeddings precalculadas es minimo.
- No soporta generacion de texto, codigo, matematicas, vision ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (tarea de audio).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de generos musicales en catalogos: dado un clip de audio, el pipeline extrae embeddings AST y el clasificador lineal asigna uno de los 8 generos; es adecuado para etiquetado masivo de bibliotecas musicales con coste de inferencia bajo.
- Prototipado academico de transferencia de caracteristicas: sirve como referencia reproducible para comparar un clasificador lineal sobre embeddings congeladas frente a un ajuste fino completo del backbone.
- Filtrado previo en pipelines de recomendacion: el clasificador puede actuar como etapa rapida de etiquetado por genero antes de modelos de ranking mas costosos.
- Deteccion de contenido en archivos de audio: permite segmentar o descartar clips segun su genero estimado en procesos de curacion de datasets.
- Docencia y evaluacion en cursos de audio: el repositorio documenta explicitamente la asignatura (Unidad 4 del Hugging Face Audio Course) y sirve como ejemplo de evaluacion con particion estratificada 80/20.
- Analisis de colecciones musicales para investigacion: util para obtener etiquetas de genero aproximadas sobre muestras pequenas de GTZAN en estudios comparativos.
- Integracion en demos con Hugging Face Spaces: al ser un artefacto `joblib` pequeno y un pipeline `audio-classification`, se puede desplegar en un Space con GPU ZeroGPU para extraccion de caracteristicas.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Audio Classification | marsyas/gtzan | Accuracy | 0,9257 | No |

Los datos proceden del `model-index` declarado por el autor. La metrica corresponde a la precision en el conjunto retenido de una particion estratificada 80/20 sobre 736 clips y 8 generos. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El clasificador `joblib` es de tamano despreciable; el coste real lo marca el backbone AST (`MIT/ast-finetuned-audioset-10-10-0.4593`), que requiere GPU para extraccion de caracteristicas en lotes.
- GPU recomendadas: no disponibles en la informacion proporcionada. La extraccion de caracteristicas se realizo mediante ZeroGPU en el espacio `ducha2/audio-u4-feat`.
- Cabe en GPU consumer: si, siempre que se ejecute el backbone AST en una GPU con memoria suficiente para el modelo y el lote de espectrogramas; el clasificador lineal en si cabe en CPU.
- Opciones de despliegue: pipeline `audio-classification` de Hugging Face, carga del artefacto `joblib` con `joblib.load` y ejecucion del backbone AST con `transformers`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ducha2/ast-gtzan-logreg | Clasificador lineal sobre embeddings AST (768-dim) | No aplica (audio) | Accuracy 0,9257 en GTZAN (8 generos, 736 clips) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| MIT/ast-finetuned-audioset-10-10-0.4593 | Backbone AST | No aplica (audio) | Preentrenado en AudioSet; no se reporta accuracy en GTZAN en la informacion disponible | No disponible en la informacion proporcionada | Hugging Face (referenciado como extractor) |
| Alternativas de clasificacion de genero en GTZAN | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros clasificadores de genero musical concretos.

## Limitaciones y advertencias

- El conjunto de caracteristicas solo contiene 8 generos de GTZAN, no los 10 habituales del dataset; el modelo no puede predecir las clases ausentes.
- La evaluacion se realiza sobre 736 clips con particion 80/20, lo que implica un conjunto de test pequeno y alta varianza en la estimacion de la precision.
- El resultado de 0,9257 no esta verificado (`verified: false` en el `model-index`).
- El clasificador es lineal sobre embeddings congeladas: su capacidad de generalizacion a generos, dominios o condiciones de grabacion distintos de GTZAN es limitada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en clips ambiguos o con generos mezclados.
- Sesgos conocidos: no documentados en la model card; GTZAN tiene sesgos conocidos de etiquetado y duplicados, aunque no se detallan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone AST subyacente tiene su propia licencia que debe verificarse por separado.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y su proposito declarado es una asignatura de curso; no hay evidencia de validacion en entornos productivos.
- El artefacto publicado es un `joblib`, no un modelo de Hugging Face con pesos `safetensors`; la integracion requiere cargar el clasificador y el extractor por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ducha2/ast-gtzan-logreg
- Extractor AST referenciado: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Espacio de extraccion de caracteristicas: https://huggingface.co/spaces/ducha2/audio-u4-feat
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
- Hugging Face Audio Course (Unidad 4): no disponible como enlace en la informacion proporcionada

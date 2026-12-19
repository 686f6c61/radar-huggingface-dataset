# Dariushka/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

El modelo `Dariushka/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` es un clasificador de audio basado en Audio Spectrogram Transformer (AST), obtenido mediante ajuste fino del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593` sobre el conjunto de datos GTZAN. Lo publica el usuario Dariushka en Hugging Face y su proposito es clasificar generos musicales a partir de fragmentos de audio.

El modelo resuelve una tarea concreta de clasificacion de audio (etiquetado de genero musical) y se distribuye como un checkpoint de `transformers` en formato safetensors, con 86.196.490 parametros y un tamano de repositorio de 5,5 GB. Su relevancia practica es limitada pero clara: sirve como ejemplo reproducible de ajuste fino de AST sobre GTZAN y como base para prototipos de etiquetado musical automatico.

La model card es minima (generada automaticamente por el Trainer) y no documenta descripcion, usos previstos ni limitaciones, por lo que gran parte de las especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AST es un transformer de vision aplicado a espectrogramas de audio: la senal se convierte en un espectrograma mel y se parchea como si fuese una imagen, de modo que el encoder procesa parches con atencion global. El checkpoint base `MIT/ast-finetuned-audioset-10-10-0.4593` fue preentrenado y ajustado sobre AudioSet (527 clases de audio) con parches de 10x10 y una resolucion de entrada de 1024x128.

El ajuste fino sobre GTZAN se realizo con el Trainer de `transformers` durante 15 epocas, con `learning_rate=5e-05`, `train_batch_size=16`, `eval_batch_size=16`, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal con `warmup_steps=0.1`, semilla 42 y precision mixta nativa (AMP). El conjunto GTZAN contiene 1000 fragmentos de 30 segundos repartidos en 10 generos musicales. El entrenamiento se ejecuto con Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 3.6.0 y Tokenizers 0.23.3. No se documenta el numero de tokens de audio ni la composicion exacta del split utilizado.

## Capacidades

- Clasificacion de audio: etiquetado de fragmentos musicales en las 10 clases de genero de GTZAN.
- Extraccion de representaciones de audio mediante el encoder AST preentrenado en AudioSet.
- Inferencia con la pipeline `audio-classification` de `transformers`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni de capacidades de agente o razonamiento multi-paso.
- No es un modelo multilingue: opera sobre senal de audio, no sobre texto.
- No incluye modo de razonamiento (thinking) ni capacidades de audio generativo.

## Casos de uso

- Clasificacion de genero musical en catalogos: dado un fragmento de audio, el modelo devuelve la probabilidad de cada uno de los 10 generos de GTZAN, util para etiquetado automatico de bibliotecas musicales.
- Prototipado de pipelines de MIR (Music Information Retrieval): sirve como linea base reproducible para comparar tecnicas de preprocesado de espectrogramas o de ajuste fino.
- Filtrado previo en sistemas de recomendacion: como clasificador rapido para enrutar pistas hacia modelos o playlists especificos de genero.
- Docencia e investigacion: ejemplo completo de fine-tuning de AST con el Trainer de `transformers`, hiperparametros y curva de entrenamiento documentados.
- Deteccion de genero en emisoras o archivos radiofonicos: analisis por lotes de segmentos para segmentar programacion musical.
- Verificacion de calidad de datasets: comprobar si las etiquetas de genero de un corpus nuevo coinciden con las predicciones del modelo.
- Base para tareas derivadas: reemplazar la cabeza de clasificacion para adaptar el encoder a otras tareas de audio (deteccion de eventos, clasificacion de emociones) con un conjunto etiquetado propio.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (`marsyas/gtzan`, config `all`, split `train`) | Accuracy | 0,93 |

Evolucion declarada durante el entrenamiento (extracto de la model card):

| Epoca | Validation loss | Accuracy |
|---|---|---|
| 1 | 0,6028 | 0,81 |
| 5 | 0,5364 | 0,86 |
| 10 | 0,3831 | 0,92 |
| 11 | 0,3488 | 0,94 |
| 15 | 0,3462 | 0,93 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,35 GB solo para pesos (86,2 M de parametros), mas activaciones y espectrogramas; en la practica, entre 1 y 2 GB para lotes pequenos.
- En fp16/bf16 los pesos ocupan unos 0,17 GB; el cuello de botella es el preprocesado de audio y no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con pipeline `audio-classification`, exportacion a ONNX o TorchScript; no hay pesos GGUF publicados para llama.cpp u Ollama, y vLLM/TGI no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dariushka/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan | 86,2 M | espectrograma 1024x128 (parches 10x10) | Accuracy 0,93 en GTZAN (declarado) | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | no disponible en la informacion | espectrograma 1024x128 | no disponible | BSD-3-Clause (heredada) | Hugging Face |
| Otros clasificadores de genero musical (p. ej. CNN sobre mel-espectrogramas) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al checkpoint base del que deriva; no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, usos previstos ni limitaciones; la informacion disponible es minima.
- El accuracy de 0,93 esta declarado por el autor y marcado como no verificado; ademas se reporta sobre el split `train` de GTZAN en el model-index, lo que impide interpretarlo como rendimiento en test.
- GTZAN es un dataset pequeno (1000 fragmentos, 10 generos) con problemas conocidos de duplicados y artefactos; el modelo puede sobreajustar a esas particularidades y generalizar mal a musica real.
- El modelo solo distingue 10 generos; no cubre generos fuera de esa taxonomia ni tareas de deteccion de eventos.
- Riesgo de falsos positivos en fragmentos con silencio, ruido o mezclas de generos.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones del checkpoint base MIT/ast-finetuned-audioset-10-10-0.4593 y de AudioSet.
- No hay cuantizaciones publicadas ni soporte documentado fuera de `transformers`.
- El repositorio ocupa 5,5 GB pese a los 86,2 M de parametros, probablemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dariushka/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan

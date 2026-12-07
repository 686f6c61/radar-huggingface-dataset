# Arman-02/repodoc-transformer-scratch

## Resumen

RepoDoc Transformer scratch es un modelo seq2seq de generacion de resumenes de codigo desarrollado por el usuario Arman-02 como parte del proyecto de curso RepoDoc. Su funcion es generar una frase descriptiva (docstring) a partir de una funcion Python. Se trata de un transformer encoder-decoder pequeno, de 15,5 millones de parametros, entrenado desde cero sin preentrenamiento sobre 30.000 pares codigo-docstring del dataset CodeXGLUE.

El modelo se concibe explicitamente como linea base (baseline) frente a alternativas preentrenadas como CodeT5+ y Qwen2.5-Coder dentro del mismo proyecto RepoDoc, cuyo objetivo es generar un README.md limpio para cualquier repositorio de GitHub. Es, por tanto, una pieza de investigacion comparativa y no una herramienta de documentacion lista para produccion.

Con 3 capas de encoder y 3 de decoder, tamano oculto 384 y 6 cabezas de atencion, el modelo acepta hasta 384 tokens de codigo y produce hasta 64 tokens de resumen. Su relevancia es didactica y metodologica: muestra que un transformer entrenado desde cero con recursos minimos (una RTX 5060 de 8 GB, unos 5 minutos de entrenamiento) alcanza un BLEU de validacion en torno a 13, muy lejos de los modelos preentrenados de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parametros totales | 15.496.704 (15,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens de entrada de codigo; 64 tokens de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico con 3 capas en el encoder y 3 en el decoder, tamano oculto 384, 6 cabezas de atencion y capa feed-forward de 1536 dimensiones, con dropout de 0,2. Emplea Pre-LayerNorm, posiciones sinusoidales y una unica matriz de embeddings compartida entre la entrada del encoder, la entrada del decoder y la capa de salida. El tokenizador es un BPE a nivel de byte con un vocabulario de 8.000 tokens, compartido entre codigo y resumenes.

El entrenamiento se realizo exclusivamente sobre la particion compartida de RepoDoc del dataset google/code_x_glue_ct_code_to_text (Python): 30.000 ejemplos de entrenamiento y 1.000 de validacion, con los docstrings eliminados del codigo de entrada. Se uso AdamW con weight decay 0,01, 500 pasos de warmup seguidos de decaimiento coseno, label smoothing 0,1, recorte de gradiente 1,0, tamano de lote 64, precision bf16 y parada temprana sobre la perdida de validacion (paciencia 3). Todo el entrenamiento se ejecuto en una unica RTX 5060 de 8 GB en aproximadamente 5 minutos. No hubo preentrenamiento ni fases de RLHF o DPO. Se probaron siete configuraciones variando un hiperparametro cada vez; la elegida (run 5: 3+3 capas, oculto 384, LR 0,0008) obtuvo la menor perdida de validacion (4,2963).

## Capacidades

- Generacion de resumenes de una frase para funciones Python (pipeline `summarization`).
- Traduccion codigo-a-texto en el dominio especifico del dataset CodeXGLUE Python.
- Decodificacion con busqueda por haz (beam search, tamano 4, penalizacion de longitud 0,6) ademas de decodificacion voraz.
- Procesamiento de entradas de hasta 384 tokens de codigo.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Linea base de comparacion en experimentos academicos: sirve para cuantificar la ganancia que aporta el preentrenamiento frente a un transformer entrenado desde cero en tareas de resumen de codigo, usando el mismo split y la misma metrica BLEU.
- Generacion de docstrings preliminares en proyectos personales: dado que el modelo produce una frase por funcion, puede emplearse como borrador que el desarrollador revisa y corrige, especialmente en funciones cortas y autoexplicativas.
- Docencia y aprendizaje de arquitecturas seq2seq: el modelo, de 15,5 M de parametros, se entrena en minutos en una GPU de consumo, lo que lo hace idoneo para practicas sobre tokenizacion BPE, Pre-LayerNorm y decodificacion por haz.
- Prototipado rapido de pipelines de documentacion automatica: integrado en el repositorio RepoDoc mediante la variable de entorno `TRANSFORMER_SCRATCH_DIR`, permite validar el flujo completo de generacion de README antes de sustituir el modelo por uno preentrenado.
- Analisis de sensibilidad de hiperparametros: los siete runs documentados (capas, tamano oculto, tasa de aprendizaje, dropout) permiten estudiar el efecto de cada ajuste sobre la perdida de validacion y el BLEU.
- Pruebas de infraestructura de inferencia en hardware modesto: su reducido tamano permite desplegarlo en una GPU de 8 GB o incluso en CPU para validar integraciones de serving sin coste de computo relevante.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (1.000 ejemplos, BLEU-4 de frase suavizado de CodeXGLUE):

| Run | Capas | Oculto | LR | Dropout | Parametros | Mejor epoca | Perdida valid. | BLEU valid. |
|---|---|---|---|---|---|---|---|---|
| 1 | 3+3 | 384 | 0,0005 | 0,2 | 15,5 M | 8 | 4,32 | 13,06 |
| 2 | 2+2 | 256 | 0,0005 | 0,2 | 5,7 M | 12 | 4,4108 | 13,22 |
| 3 | 4+4 | 512 | 0,0005 | 0,2 | 33,5 M | 8 | 4,3586 | 12,56 |
| 4 | 3+3 | 384 | 0,0003 | 0,2 | 15,5 M | 12 | 4,3681 | 13,14 |
| 5 (elegido) | 3+3 | 384 | 0,0008 | 0,2 | 15,5 M | 8 | 4,2963 | 12,93 |
| 6 | 3+3 | 384 | 0,0008 | 0,1 | 15,5 M | 6 | 4,3525 | 12,91 |
| 7 | 3+3 | 384 | 0,0008 | 0,3 | 15,5 M | 11 | 4,3293 | 13,12 |

Decodificacion sobre validacion con el modelo elegido:

| Decodificacion | BLEU valid. |
|---|---|
| Voraz (greedy) | 12,93 |
| Beam 4, penalizacion 0,6 | 13,67 |
| Beam 4, penalizacion 1 | 13,67 |

No se han publicado resultados frente a CodeT5+ ni Qwen2.5-Coder en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (15,5 M de parametros, aproximadamente 62 MB en fp32 y 31 MB en bf16/fp16), mas el estado del decodificador durante la busqueda por haz.
- GPU recomendadas: cualquier GPU moderna; el propio autor entreno el modelo en una RTX 5060 de 8 GB en unos 5 minutos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso puede ejecutarse en CPU con latencias aceptables para uso interactivo.
- Opciones de despliegue: carga directa mediante `snapshot_download` de huggingface_hub y la funcion `load_summarizer` del repositorio RepoDoc. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, llama.cpp y Ollama no son opciones directas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepoDoc Transformer scratch | 15,5 M | 384 tokens entrada / 64 salida | No | no disponible | Hugging Face (Arman-02/repodoc-transformer-scratch) |
| CodeT5+ | no disponible en la informacion | no disponible | Si (multilenguaje de codigo) | no disponible en la informacion | Referenciado como comparador en el proyecto RepoDoc |
| Qwen2.5-Coder | no disponible en la informacion | no disponible | Si | no disponible en la informacion | Referenciado como comparador en el proyecto RepoDoc |

CodeT5+ y Qwen2.5-Coder se mencionan en la model card unicamente como terminos de comparacion del proyecto RepoDoc; no se aportan cifras de parametros, contexto ni BLEU para ellos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado sobre solo 30.000 ejemplos y sin preentrenamiento, tiende a producir resumenes genericos o repetitivos.
- Puede inventar palabras a partir de piezas de subpalabras del tokenizador BPE.
- El propio autor lo describe como linea base y no como herramienta de documentacion para produccion.
- Ventana de entrada limitada a 384 tokens: las funciones Python largas se truncan o no se procesan completas.
- Salida limitada a 64 tokens, insuficiente para docstrings detallados o documentacion multi-parrafo.
- Entrenado exclusivamente en Python e ingles; no se garantiza su comportamiento en otros lenguajes o idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion en la descripcion de la funcionalidad del codigo, especialmente en funciones con logica compleja o efectos secundarios.
- Sin datos publicados sobre sesgos; al derivarse de CodeXGLUE, puede heredar los sesgos de estilo y dominio de ese corpus.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arman-02/repodoc-transformer-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/google/code_x_glue_ct_code_to_text
- Hilo Show HN del proyecto RepoDoc: http://go/v1/AQSXhXd-EqGqaxcFPAH2dz3K6QjglQMYfqVAjxMGgZMW4WMtQ3HxTal4HglGwLufl-nsWwFGkcL9heZkDUwHvdjbLLXAncIBnE-18KqVKP8BXZuDqJDuvE9SzsGn72aKInTw0xy4CrMQbrv9m4j1i4jEhYZ4y6PuItAlbdbMgBhBBdWZVUO0ydDNtXshrvwxpc4eeON7yuk5LXd-ENTEAg

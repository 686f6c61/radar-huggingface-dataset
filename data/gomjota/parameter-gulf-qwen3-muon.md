# gomjota/parameter-gulf-qwen3-muon

## Resumen

Parameter Gulf Qwen3 Muon es un modelo de lenguaje de aproximadamente 97,5 millones de parametros entrenado desde cero con la arquitectura `Qwen3ForCausalLM` de Hugging Face Transformers. Lo desarrolla el usuario gomjota dentro del proyecto Parameter Gulf, una iniciativa de modelos pequenos entrenados con presupuesto de computo fijo sobre un dataset y un tokenizador propios del espanol y lenguas ibericas. Su objetivo es servir de punto de partida reproducible para comparar recetas de entrenamiento, en concreto el optimizador MuonEq-R frente a alternativas como AdamW.

El modelo se evalua con un examen oficial retenido de bits por byte (BPB) ponderado por idioma (40% espanol, 20% catalan, 20% gallego y 20% euskera). Con 500 millones de tokens de entrenamiento (499.968.000 exactamente), el checkpoint final obtiene un BPB ponderado medio de 1,0988 frente a una linea base de 1,1688, una mejora del 6,0%. Se publican dos semillas (101 y 2025) y cinco checkpoints intermedios por semilla, lo que permite estudiar la evolucion de la curva de aprendizaje.

Es relevante ahora por dos motivos: primero, porque documenta de forma muy detallada una receta de Muon con equilibrio previo a la ortogonalizacion (MuonEq-R) sobre matrices de bloques, un area activa de investigacion en optimizacion de transformers; y segundo, porque ofrece artefactos completamente reproducibles (configuraciones, logs, manifiestos SHA-256 y scripts de evaluacion) para un modelo multilingue iberico de escala movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 12 capas, anchura oculta 768, 12 cabezas de atencion de dimension 64, MLP SwiGLU con tamano intermedio 2.048 |
| Parametros totales | 97.538.304 (todos activos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16; el entrenamiento no uso cuantizacion) |
| Idiomas soportados | espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | no disponible (el autor indica que no se afirma licencia de modelo mas alla de los terminos del codigo y los datos del proyecto Parameter Gulf) |
| Formato de pesos | safetensors (`model.safetensors`, `config.json` y tokenizador oficial; sin codigo remoto) |

Otros detalles de configuracion: RoPE con theta 10.000, RMSNorm con epsilon 1e-5, QK-Norm con `q_norm.weight` inicializado a 5,0, embeddings de entrada y salida atados (tied) y sin sesgos en la atencion. Vocabulario de 16.384 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso estandar de la familia Qwen3: 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion de 64 dimensiones y un MLP SwiGLU con dimension intermedia de 2.048. Incorpora RoPE, RMSNorm, QK-Norm y embeddings atados, sin sesgos de atencion. El contexto maximo es de 1.000 tokens, coherente con el formato de bloques de entrenamiento.

El entrenamiento parte de cero (no hay inicializacion a partir de un modelo preentrenado) sobre el dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), usando las primeras 500.000 filas en orden fijo, lo que suma 499.968.000 tokens. Se emplea entropia cruzada uniforme a nivel de token, lotes de 128 bloques de 1.000 tokens (microbatch 32) durante 3.906 pasos, con un 2% de calentamiento lineal y decaimiento coseno hasta el 10% del pico, y recorte de gradiente de 1,0. El optimizador es MuonEq-R para las matrices en bloques 2D (learning rate 0,02, momento 0,95 con Nesterov, 5 iteraciones de Newton-Schulz, weight decay desacoplado de 0,05 y normalizacion por filas antes de Newton-Schulz) combinado con AdamW para embeddings, normas y escalares (learning rate 6e-4, betas 0,9 y 0,95, weight decay 0,1 en la matriz de embeddings y 0,0 en parametros 1D).

El entrenamiento se ejecuto con autocast BF16 y `torch.compile` en una unica NVIDIA L40S por semilla: 4.088 segundos (1,14 horas GPU) y 19,41 GiB de pico de VRAM para la semilla 101; 4.038 segundos y el mismo pico para la semilla 2025. Se estima un coste total de 2,992e17 FLOPs (2.926e17 de computo base mas 6.582e15 de sobrecoste de Newton-Schulz), por debajo del presupuesto de 3e17 FLOPs del proyecto. El modelo no aplica tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva con un contexto maximo de 1.000 tokens.
- Modelado de lenguaje multilingue en espanol, catalan, gallego y euskera, con calidad medida por el examen oficial de BPB (mejor en espanol, seguido de catalan, gallego y euskera).
- Continuacion de texto trabajo de modelado de lenguaje: adecuado para tareas de prediccion de siguiente token y para investigacion sobre optimizacion.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso: es un modelo base, no afinado por instrucciones.
- No tiene modo de pensamiento (thinking), vision ni audio.
- No se ha documentado un tokenizador especifico para euskera o gallego con capacidades adicionales mas alla del vocabulario de 16.384 tokens del proyecto.

## Casos de uso

- Investigacion sobre optimizadores: sirve para reproducir y comparar la receta de MuonEq-R con AdamW bajo un presupuesto fijo de computo, gracias a los checkpoints intermedios y los logs publicados.
- Estudio de curvas de aprendizaje: los cinco checkpoints por semilla (10%, 25%, 50%, 75% y 100%) permiten analizar la evolucion del BPB por idioma y estimar leyes de escalado a pequena escala.
- Prototipado y docencia: con menos de 100 millones de parametros y un contexto de 1.000 tokens, el modelo se puede cargar en una GPU de consumo para ejercicios de entrenamiento y evaluacion de transformers.
- Evaluacion de calidad por idioma: permite analizar el sesgo de representacion del espanol frente a catalan, gallego y euskera en un corpus iberico controlado.
- Pruebas de cuantizacion y despliegue: el modelo es lo bastante pequeno para validar pipelines de conversion a GGUF, cuantizacion a 4 u 8 bits y despliegue local con llama.cpp u Ollama, aunque el autor no publica versiones cuantizadas.
- Base para ajuste fino: al ser un modelo base denso y multilingue, puede emplearse como punto de partida para experimentos de ajuste supervisado en tareas de espanol, siempre que se respete el contexto corto de 1.000 tokens.
- Reproduccion de artefactos: los manifiestos SHA-256 y los tests incluidos (23 pruebas) permiten verificar la integridad de los pesos en entornos de evaluacion automatizada.

## Benchmarks y rendimiento

Examen oficial `spanislm_bpb_heldout` v1.2 (600 documentos retenidos, `lm-eval` 0.4.13, `transformers` 4.57.6, `prefix_token_id=1`, sin ejemplos few-shot). BPB ponderado = 0,40*ES + 0,20*CA + 0,20*GL + 0,20*EU; cuanto menor, mejor.

| Semilla | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| 101 | 0,9865 | 1,1001 | 1,1542 | 1,2671 | 1,0989 |
| 2025 | 0,9851 | 1,1000 | 1,1549 | 1,2685 | 1,0987 |
| Media | 0,9858 | 1,1001 | 1,1546 | 1,2678 | 1,0988 |
| Linea base | 1,0491 | 1,1735 | 1,2297 | 1,3424 | 1,1688 |

La mejora media sobre la linea base es de -0,0700 en BPB ponderado (6,0% menor).

Evolucion del BPB ponderado por checkpoint:

| Checkpoint | Tokens | Semilla 101 | Semilla 2025 |
|---|---:|---:|---:|
| ck_010 | 50.048.000 | 1,5593 | 1,5675 |
| ck_025 | 124.928.000 | 1,3184 | 1,3181 |
| ck_050 | 249.984.000 | 1,2110 | 1,2101 |
| ck_075 | 375.040.000 | 1,1393 | 1,1387 |
| ck_100 | 499.968.000 | 1,0989 | 1,0987 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras tareas de generacion en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 0,2 GB para los pesos (97,5 millones de parametros a 2 bytes), mas el coste de la cache KV para un contexto de 1.000 tokens; en la practica cabe comodamente en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU moderna con 2 GB o mas de VRAM. Para entrenamiento completo, el autor uso una NVIDIA L40S con un pico de 19,41 GiB, por el estado del optimizador, las activaciones y `torch.compile`.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con memoria compartida; tambien puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM`), `lm-eval` para la evaluacion oficial; es compatible con endpoints segun las etiquetas del repositorio. No se publican versiones GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no se han publicado mediciones de inferencia. Como referencia del entrenamiento, el autor reporta 122.292 tokens/s (semilla 101) y 123.821 tokens/s (semilla 2025) en una L40S con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Parameter Gulf Qwen3 Muon | 97,5 M | 1.000 | es, ca, gl, eu | no disponible | BPB ponderado 1,0988 |
| Linea base Parameter Gulf | no disponible | no disponible | es, ca, gl, eu | no disponible | BPB ponderado 1,1688 |
| Modelos de ~100 M de la familia Qwen3 | no disponible | no disponible | mayoritariamente multilingue | no disponible | no disponible |

La unica comparativa publicada por el autor es frente a la linea base del propio proyecto. No se dispone de datos de benchmarks de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base experimental, no afinado por instrucciones: no sigue instrucciones ni mantiene dialogos.
- Contexto muy corto: 1.000 tokens, insuficiente para conversaciones multi-turno largas, documentos extensos o tareas de razonamiento con cadenas largas.
- Vocabulario de 16.384 tokens: puede fragmentar mas que tokenizadores mas grandes en espanol, catalan, gallego y euskera, especialmente en euskera.
- Rendimiento desigual por idioma: el BPB de euskera (1,2678) es notablemente peor que el de espanol (0,9858), lo que refleja menor disponibilidad de datos o mayor dificultad morfologica.
- Solo dos semillas publicadas (101 y 2025); el autor indica que no se ha ejecutado una tercera.
- El autor no afirma ninguna licencia de modelo; el uso comercial queda sujeto a los terminos del codigo fuente y del dataset del proyecto Parameter Gulf, que deben consultarse en el repositorio.
- Riesgo de alucinacion inherente a un modelo de ~100 millones de parametros entrenado con ~500 millones de tokens: la calidad factual y la coherencia a largo plazo son limitadas.
- No se han publicado versiones cuantizadas ni mediciones de latencia en inferencia.
- Puede contener sesgos de los datos de entrenamiento (`rubenfb23/parametro-golfo-train`), que no se han documentado en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gomjota/parameter-gulf-qwen3-muon
- Repositorio del proyecto Parameter Gulf: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Paper de MuonEq (Chang et al., arXiv:2603.28254): https://arxiv.org/abs/2603.28254
- Receta de Muon en `modded-nanogpt` (Keller Jordan): https://github.com/KellerJordan/modded-nanogpt
- Implementacion de `Qwen3ForCausalLM` (Hugging Face Transformers, Apache-2.0): https://huggingface.co/docs/transformers

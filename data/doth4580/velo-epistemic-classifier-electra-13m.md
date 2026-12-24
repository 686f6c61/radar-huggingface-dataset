# doth4580/velo-epistemic-classifier-electra-13m

## Resumen

Velo Epistemic Classifier (electra-small-13m-kd) es un clasificador de secuencias compacto de 13,5 millones de parametros, desarrollado por doth4580 y afinado a partir de `google/electra-small-discriminator`. Su tarea es etiquetar fragmentos intermedios de razonamiento de un modelo de lenguaje en tres clases: no epistemico, requiere consulta externa (lookup) o requiere computo (compute).

El modelo esta disenado como componente auxiliar de VeloEngine dentro de un flujo de decodificacion con "cognitive lookup": detecta huecos de conocimiento factual, de API o de especificacion a mitad del razonamiento y activa una consulta externa o un calculo. Su relevancia practica reside en que ejecuta en CPU con una latencia indicada de 9-10 ms y 0 B de VRAM, lo que permite insertarlo en el bucle de inferencia sin desplazar al modelo generador.

Se entrenó mediante destilacion de conocimiento con la variante `prefix_plus_top5`, con backbone de 12 capas, dimension oculta 256 y embeddings de 128 dimensiones. La longitud maxima de entrada usada en calibracion es de 224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA (discriminador), 12 capas, hidden size 256, embedding size 128 |
| Parametros totales | 13.549.571 (~13,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 224 tokens (max_len de calibracion) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, ~52 MB) |

Otros datos: tokenizador WordPiece (`tokenizer.json`), tarea `text-classification`, calibracion con `temperature = 1.06` y umbral de disparo por defecto `--cognitive-lookup-threshold 0.55`.

## Arquitectura y entrenamiento

El modelo es un `ElectraForSequenceClassification` construido sobre `google/electra-small-discriminator`. ELECTRA se entrena como discriminador de tokens, pero aqui se reutiliza como encoder de secuencias con cabeza de clasificacion de tres etiquetas: `NON_EPISTEMIC`, `EPISTEMIC_LOOKUP` y `EPISTEMIC_COMPUTE`. El backbone tiene 12 capas, dimension oculta 256 y embeddings de 128 dimensiones, con un total de 13,5 M de parametros.

Segun la model card, el ajuste se realizo mediante destilacion de conocimiento con la estrategia `prefix_plus_top5`. No se detallan el volumen de datos, la composicion del dataset ni si se aplicaron tecnicas de refuerzo o preferencias (RLHF/DPO). La calibracion posterior aplica escalado de temperatura (1,06) y fija la longitud maxima en 224 tokens. El umbral de disparo recomendado es 0,55, evaluado tras una puerta previa de incertidumbre por token con condiciones `p1 <= 0.85` y `H >= 0.45`.

## Capacidades

- Clasificacion de texto en tres clases orientadas a incertidumbre epistemica: no epistemico, consulta externa y computo.
- Deteccion de huecos de conocimiento factual, de API y de especificacion en fragmentos intermedios de razonamiento (mid-thought).
- Integracion nativa con VeloEngine mediante la opcion `--cognitive-lookup`, con control de umbral, numero maximo de consultas (`--cognitive-lookup-max 2`) y visibilidad de la consulta.
- Ejecucion en CPU con latencia declarada de ~9-10 ms y 0 B de VRAM, lo que permite incorporarlo al bucle de decodificacion sin GPU adicional.
- Salida numerica compatible con `transformers` (`text-classification`), ademas de los ficheros de calibracion (`calibration.json`) para el ajuste de probabilidades.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su funcion es auxiliar de enrutamiento y control.
- No se documentan capacidades multilingues, de vision, audio, tool calling ni razonamiento multi-paso propias del modelo.

## Casos de uso

- Aumentacion de un motor de inferencia con consultas externas bajo demanda: el clasificador se ejecuta sobre fragmentos intermedios del razonamiento y, si la etiqueta es `EPISTEMIC_LOOKUP`, VeloEngine dispara una busqueda (por ejemplo con Brave) antes de continuar la generacion. Es adecuado por su coste minimo en CPU y su latencia de milisegundos.
- Enrutado a herramienta de computo: cuando la etiqueta es `EPISTEMIC_COMPUTE`, el motor puede derivar la operacion a un interprete o calculadora en lugar de dejar que el modelo invente el resultado.
- Filtro previo de alucinacion en pipelines RAG: clasificar los pasos intermedios para distinguir entre conocimiento que el modelo ya tiene y conocimiento que debe recuperarse, reduciendo respuestas no fundamentadas.
- Monitorizacion y depuracion de trazas de razonamiento: etiquetar automaticamente segmentos de un chain-of-thought o de un log de agente para estudiar donde aparecen lagunas de conocimiento o cálculos no verificados.
- Orquestacion de agentes con presupuesto de consultas: usar la salida del clasificador como senal para limitar a un maximo de dos consultas por generacion (`--cognitive-lookup-max 2`), controlando coste y latencia.
- Prototipado en entornos sin GPU: al requerir 0 B de VRAM y admitir ejecucion en CPU, permite validar arquitecturas de "cognitive lookup" en portatiles o contenedores de bajo presupuesto.
- Anotacion de datasets para investigacion sobre incertidumbre epistemica: el modelo puede preetiquetar fragmentos de razonamiento en las tres categorias como paso previo a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medida de rendimiento declarada es operativa: ~9-10 ms de latencia por inferencia en CPU y 0 B de VRAM, sin cifras de precision, recall ni F1 sobre conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 B, el modelo esta pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier GPU serviria en caso de querer acelerar, pero no es el objetivo de diseno.
- Cabe en GPU consumer: si, aunque el despliegue declarado es CPU-only; los pesos FP32 ocupan ~52 MB.
- Memoria en CPU: el repositorio ocupa ~0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier maquina actual.
- Opciones de despliegue: inferencia nativa con `velo_inference` (flags `--cognitive-classifier-dir`, `--cognitive-lookup-threshold`, `--cognitive-lookup-max`, `--cognitive-lookup-visible`), y carga directa con la libreria `transformers` (`ElectraForSequenceClassification`). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia estimada: ~9-10 ms por clasificacion en CPU segun la model card.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| doth4580/velo-epistemic-classifier-electra-13m | 13,5 M | 224 tokens | Clasificacion de incertidumbre epistemica (3 clases) | Apache 2.0 | Publicado en Hugging Face |
| google/electra-small-discriminator | ~13,5 M | 512 tokens (config original) | Encoder preentrenado base | Apache 2.0 | Publicado |
| Clasificadores de incertidumbre o abstenido (p. ej. modelos de "selective prediction") | No disponible | No disponible | Deteccion de necesidad de busqueda o abstenido | Variable | No disponible |

No se dispone de datos de rendimiento comparativos entre estas alternativas; la comparacion se limita a parametros, contexto, tarea y licencia. El modelo base `google/electra-small-discriminator` comparte backbone, pero no es un clasificador de tres etiquetas ni incluye calibracion de temperatura.

## Limitaciones y advertencias

- Ventana de entrada muy corta: 224 tokens de longitud maxima en calibracion, insuficiente para fragmentos de razonamiento largos sin trocear.
- El modelo no genera texto ni respuestas: cualquier uso que espere una salida generativa es incorrecto; solo devuelve etiquetas y probabilidades.
- No se documentan idiomas soportados, ni datos de entrenamiento, ni volumen o composicion del dataset, por lo que no es posible evaluar sesgos de idioma ni de dominio.
- No se publican metricas de evaluacion (exactitud, F1, matriz de confusion); no hay evidencia cuantitativa de calidad fuera del entorno declarado por el autor.
- Las probabilidades dependen del ajuste de temperatura (1,06) y del umbral 0,55; cambiar el umbral sin recalibrar puede alterar de forma sustancial la tasa de disparo de consultas.
- Depende de una puerta previa de incertidumbre por token (`p1 <= 0.85`, `H >= 0.45`) definida en VeloEngine; fuera de ese motor esas condiciones deben reimplementarse.
- La integracion con VeloEngine presupone claves de servicios externos (por ejemplo `BRAVE_API_KEY`), lo que introduce coste y dependencia de terceros en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene conservar el aviso de licencia y la atribucion a `google/electra-small-discriminator`.
- El repositorio muestra 0 descargas y 0 "likes" en el momento de la consulta: no hay evidencia publica de uso ni de validacion por terceros.
- Riesgo de clasificacion erronea en fragmentos ambiguos entre "consulta" y "computo", dado el caracter linguistico y no verificable de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/velo-epistemic-classifier-electra-13m
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Descarga con `hf`: `hf download doth4580/velo-epistemic-classifier-electra-13m --local-dir ./velo-epistemic-classifier-electra-13m`
- Paper de ELECTRA: no disponible en la informacion proporcionada
- Repositorio de VeloEngine: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada

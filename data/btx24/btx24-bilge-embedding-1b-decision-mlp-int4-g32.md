# BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32

## Resumen

BTX24 Bilge Embedding 1B Decision MLP INT4-G32 es un modelo experimental de seleccion multiple en turco desarrollado por BTX24. No es un modelo generativo: se compone de un codificador de texto congelado (Bilge Embedding 1B en formato INT4-G32) y una cabeza MLP entrenable de 1.999.168 parametros que puntua opciones candidatas para una pregunta condicionada por un estado o contexto. El modelo devuelve la opcion con mayor puntuacion y la distribucion de probabilidades sobre todas las opciones; no produce texto libre ni justificaciones.

La propuesta resuelve un problema acotado pero frecuente en produccion: clasificar o elegir entre alternativas discretas (intencion, subdominio, seguridad, sentimiento, FAQ) sin coste de decodificacion autoregresiva. Al congelar el codificador y entrenar solo una MLP pequena, el coste de inferencia se reduce a un forward pass del encoder mas una pasada por una red de dos capas ocultas (192 y 64 unidades), lo que permite desplegarlo en CPU o GPUs modestas.

El modelo es relevante como pieza de investigacion reproducible: publica curvas de entrenamiento, metricas de calibracion (NLL, Brier, ECE), comparacion contra la regla trivial "elegir siempre la primera opcion" y advertencias explicitas sobre desequilibrios del dataset. Su alcance es limitado: solo turco, sin licencia declarada, sin benchmarks publicos comparables y con un rendimiento global modesto (43,31% en el Turkish Decision Benchmark frente al 42,08% de la regla "primera opcion"), lo que exige cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer congelado + cabeza MLP (2 capas ocultas de 192 y 64 unidades, GELU, LayerNorm, dropout) |
| Parametros totales | 1.999.168 parametros entrenables en la MLP; el codificador base no se detalla en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codificador en INT4-G32 (grupos de 32); pesos de la MLP en FP32 |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch; el codificador se descarga por separado como INT4-G32; el repositorio incluye `predict_mlp.py` y `mlp.json` con verificacion SHA-256 |
| Dimension del embedding | 2048 (vectores unitarios) |
| Tamano del repositorio | 0.0 GB (solo cabeza MLP y codigo) |

## Arquitectura y entrenamiento

El codificador congelado transforma el par estado-pregunta en un vector unitario de 2048 dimensiones y cada opcion candidata en otro vector unitario de la misma dimension. La MLP aplica los mismos pesos a cada opcion y construye la entrada combinando el vector de estado-pregunta, el vector de la opcion, su diferencia absoluta, el producto elemento a elemento escalado y la desviacion respecto a la media de las opciones. Tras LayerNorm pasa por dos capas ocultas (192 y 64 unidades) con GELU y dropout, y la softmax se calcula unicamente sobre las opciones validas.

El entrenamiento uso 5.969 preguntas: 4.769 del dataset Max19K y 1.200 de SNLI-TR. Se reservaron 862 preguntas para validacion y 393 para calibracion de temperatura. La optimizacion fue AdamW con learning rate inicial 0,0003, weight decay 0,05, dropout de 0,30 y 0,12, gradient clipping de norma 1, batch de 64 y semilla 42. La seleccion de checkpoint se hizo por menor NLL de validacion en la segunda epoca, con un limite de 30 epocas y paciencia de 7; la ejecucion registrada duro 9 epocas. La separacion de Max19K se hizo por grupos de documentos para evitar fuga de informacion. La revision del codificador fijada es `4d89bc2f7aa7365d8eca444a11158065928c1dfd`.

## Capacidades

- Seleccion multiple en turco: dado un estado y una pregunta, puntua un conjunto de opciones y devuelve la mas probable junto con las probabilidades de todas ellas.
- Clasificacion de intencion y subdominio en conversaciones o consultas.
- Deteccion de tematicas de seguridad y moderacion (con las reservas indicadas en limitaciones).
- Clasificacion de sentimiento y de dominio tematico.
- Respuesta a preguntas tipo FAQ y de conocimiento acotado.
- Discriminacion de spam en textos turcos.
- Calibracion de confianza: expone probabilidades por opcion, con metricas ECE y Brier publicadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo recibe el estado de la conversacion y la ultima consulta del usuario, y elige entre un conjunto cerrado de intenciones (consulta de pedido, devolucion, queja, informacion). Su coste es bajo porque no genera texto.
- Clasificacion de tickets de soporte por subdominio: con un estado que resume el ticket y opciones como "facturacion", "envio" o "cuenta", el modelo devuelve la categoria mas probable y permite priorizar la cola de atencion.
- Moderacion de contenido en turco: puntuar opciones de seguridad sobre un texto permite un primer filtro automatico, siempre que se combine con revision humana por el desequilibrio documentado en el dataset de seguridad.
- Seleccion de respuesta en sistemas FAQ: dado un estado con la consulta del cliente y opciones que son respuestas candidatas preexistentes, el modelo elige la mas adecuada sin necesidad de generar texto nuevo.
- Filtro de spam en formularios o comentarios: clasificar entre "spam" y "no spam" con la probabilidad asociada para decidir si se envia a revision.
- Analisis de sentimiento en encuestas o resenas: elegir entre opciones de polaridad sobre un texto corto, con la ventaja de exponer una distribucion de probabilidad calibrable.
- Etiquetado semiautomatico de datasets turcos: usar el modelo como preanotador de seleccion multiple y reservar la revision humana para los casos de baja confianza.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre subconjuntos de eleccion multiple. No son comparables con benchmarks oficiales agregados.

| Conjunto | Correctas / total | Precision | Azar | Regla "primera opcion" | NLL | Brier | ECE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validacion | 432 / 862 | 50,12% | 21,47% | No disponible | 1,3848 | 0,4638 | 0,0534 |
| HakemBench | 884 / 1.605 | 55,08% | 20,50% | 21,68% | 1,3262 | 0,6625 | 0,1448 |
| Turkish Decision Benchmark | 4.801 / 11.085 | 43,31% | 17,67% | 42,08% | 1,4903 | 0,6849 | 0,0345 |

Desglose por tarea:

| Tarea | Correctas / total | Modelo | Regla "primera opcion" |
|---|---:|---:|---:|
| HakemBench - Educacion | 270 / 320 | 84,38% | 12,50% |
| HakemBench - Legal | 193 / 308 | 62,66% | 25,00% |
| HakemBench - FAQ | 328 / 670 | 48,96% | 24,63% |
| HakemBench - Spam | 93 / 307 | 30,29% | 21,50% |
| Turkish Decision - Intencion | 1.471 / 2.194 | 67,05% | 28,94% |
| Turkish Decision - Subdominio | 1.259 / 2.194 | 57,38% | 24,75% |
| Turkish Decision - Pregunta especifica | 63 / 115 | 54,78% | 73,91% |
| Turkish Decision - Seguridad | 1.112 / 2.194 | 50,68% | 93,62% |
| Turkish Decision - Sentimiento | 505 / 2.194 | 23,02% | 52,37% |
| Turkish Decision - Dominio | 391 / 2.194 | 17,82% | 9,07% |

En el Turkish Decision Benchmark el modelo supera la regla "primera opcion" en solo 136 preguntas (1,23 puntos porcentuales), y en sentimiento y seguridad queda por debajo de esa regla trivial. La temperatura de calibracion sugerida era 1,2599, pero se mantuvo T = 1 porque la ECE de validacion empeoraba de 0,0534 a 0,0668.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion publicada. El repositorio pesa 0.0 GB porque solo contiene la cabeza MLP y el codigo; el codificador INT4-G32 se descarga aparte.
- El codificador esta cuantizado en INT4-G32, lo que reduce el peso en memoria respecto a un modelo de 1B en FP16, pero el autor no publica cifras de VRAM ni latencia.
- GPU recomendadas: no disponible. Por el tamano del codificador y la cabeza MLP (2M parametros en FP32), es plausible que quepa en GPUs de consumo, pero no hay datos que lo confirmen.
- Despliegue: el autor proporciona `predict_mlp.py` con la funcion `load_mlp` y un entorno `requirements.txt`; no menciona vLLM, llama.cpp, Ollama ni TGI.
- El cargador verifica el SHA-256 de los archivos del codificador contra `mlp.json`, lo que anade un paso de comprobacion en el arranque.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio autor compara el modelo contra dos baselines triviales (seleccion aleatoria y "elegir siempre la primera opcion"), pero no contra otros clasificadores o encoders turcos.

| Modelo | Parametros | Contexto | Licencia | Precision (Turkish Decision) |
|---|---|---|---|---|
| BTX24 Bilge Embedding 1B Decision MLP INT4-G32 | 1.999.168 entrenables en la MLP | No disponible | No disponible | 43,31% |
| Regla "primera opcion" | 0 | No aplica | No aplica | 42,08% |
| Seleccion aleatoria | 0 | No aplica | No aplica | 17,67% |

## Limitaciones y advertencias

- Modelo marcado como experimental y version 0.1.0; el autor indica que no ha sido aprobado por TUBITAK ni por TUBITAK BILGEM.
- Uso previsto exclusivamente de investigacion: no debe usarse como unico sistema para decisiones que afecten a personas, bloqueo de seguridad, evaluacion legal o sancion automatica.
- Rendimiento global modesto: en el Turkish Decision Benchmark solo supera la regla "primera opcion" en 1,23 puntos porcentuales, y en sentimiento (23,02% frente a 52,37%) y seguridad (50,68% frente a 93,62%) queda por debajo de esa regla.
- Fuerte desequilibrio en el subconjunto de seguridad: en 2.054 de las preguntas la primera opcion es la correcta, por lo que la precision total no refleja el rendimiento real en seguridad.
- Calibracion irregular: la ECE en HakemBench es 0,1448, muy superior a la de validacion (0,0534); un umbral de confianza valido en un conjunto puede no serlo en otro.
- Solo turco; no hay soporte multilingue declarado.
- No genera texto libre ni justificaciones, lo que limita su auditabilidad en entornos regulados.
- El numero de opciones afecta a las probabilidades: anadir o quitar opciones cambia la distribucion.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- El codificador se descarga por separado y puede ejecutar codigo Python personalizado al cargarse; conviene revisar el codigo y los terminos de acceso del modelo base antes de usarlo.
- El repositorio no incluye los pesos del codificador (0.0 GB), por lo que el despliegue depende de un segundo repositorio y de su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32
- Codificador base (INT4-G32): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G32
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Max19K: https://huggingface.co/datasets/cisimcik/turkish-decisions-max-19k
- Dataset SNLI-TR: https://huggingface.co/datasets/yilmazzey/sdp2-nli
- Metricas del autor: metrics.json (incluido en el repositorio del modelo)

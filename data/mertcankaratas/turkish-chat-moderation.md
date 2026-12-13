# mertcankaratas/turkish-chat-moderation

## Resumen

Turkish chat moderation es una coleccion de cinco clasificadores binarios (clean/offensive) para mensajes de chat en turco, publicada por mertcankaratas como proyecto academico (SWE015, caso de uso 4). El paquete incluye desde una linea base basada en lexico y distancia de edicion hasta un BERTurk fine-tuneado y su version cuantizada dinamicamente a INT8, pasando por un modelo tf-idf con regresion logistica y una red feedforward sobre word2vec propio. El objetivo declarado es etiquetar un mensaje en menos de 50 ms de media en un solo nucleo de CPU, lo que condiciona toda la seleccion de modelos.

El modelo principal es un fine-tune de `dbmdz/bert-base-turkish-uncased` (arquitectura BERT base, 12 capas, 110 millones de parametros, vocabulario turco) sobre el split de entrenamiento de OffensEval-TR 2020. La version INT8, obtenida con cuantizacion dinamica de PyTorch sobre las capas `nn.Linear`, es la que usa la aplicacion de referencia: reduce el tamano de 422 MB a 177 MB y la latencia media de 63,97 ms a 32,78 ms, entrando dentro del presupuesto de 50 ms con una perdida de macro-F1 de 0,0067 puntos.

Es relevante como ejemplo reproducible de moderacion de bajo coste para un idioma con pocos recursos: no requiere GPU, publica umbrales de decision ajustados en validacion y compara cinco enfoques con latencias medidas. Ahora bien, se entrena con tuits, no con chat de videojuegos, y el propio autor lo desaconseja para moderacion no supervisada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) fine-tuneado para clasificacion; incluye tambien tf-idf + regresion logistica, word2vec + red feedforward y lexico con distancia de edicion |
| Parametros totales | 110 millones (BERTurk base, no confirmado explicitamente en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERTurk base usa 512 tokens; la model card no lo declara) |
| Tipos de cuantizacion | FP32 (BERTurk), INT8 dinamica de PyTorch sobre `nn.Linear`, FP64 (tf-idf + LR), FP32 (word2vec + FFN), reglas (lexico) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors y `config.json` para BERTurk FP32; `model_int8.pt` (state dict) para INT8; `joblib` para tf-idf; `w2v.model` y `ffn.pt`; `lexicon.json` |

## Arquitectura y entrenamiento

El componente central es un BERT base multilingue adaptado al turco por dbmdz (BERTurk, sin casing), fine-tuneado como clasificador de secuencias con dos etiquetas. La model card no detalla hiperparametros de entrenamiento, numero de epocas ni composicion exacta del dataset; solo indica que el split oficial de entrenamiento de OffensEval-TR 2020 se divide 90/10 de forma estratificada con semilla 42, y que el split de test oficial (3528 tuits) se reserva para la comparacion final. Cada carpeta de BERTurk incluye un `threshold.json` con el umbral de decision ajustado sobre validacion, lo que evita usar 0,5 por defecto.

La innovacion practica no esta en la arquitectura sino en el pipeline: normalizacion previa del texto (minusculizacion turca, leetspeak, letras repetidas) en `src/chatmod/normalize.py`, cinco predictores comparables bajo el mismo protocolo de latencia y una cuantizacion dinamica INT8 que solo afecta a capas lineales. El resto de modelos son lineas base deliberadamente simples: tf-idf con n-gramas de palabra 1-2 y de caracter 2-5 mas regresion logistica, y un word2vec entrenado sobre el propio split de entrenamiento conectado a una red feedforward. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto turco en dos etiquetas: clean y offensive.
- Deteccion de lenguaje ofensivo en publicaciones de redes sociales (dominio de entrenamiento: tuits).
- Normalizacion de texto previa: minusculizacion especifica del turco, sustitucion de leetspeak y colapso de letras repetidas.
- Umbral de decision configurable y ajustado por validacion para cada variante de BERTurk.
- Inferencia en CPU sin GPU, con latencias medidas por modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No es un modelo generativo: no produce texto, solo puntuaciones de probabilidad.

## Casos de uso

- Moderacion de chat en vivo en turco con presupuesto de CPU: la variante INT8 procesa un mensaje en 32,78 ms de media en un nucleo, lo que permite filtrar en tiempo real dentro de un servidor sin GPU dedicada.
- Prefiltrado en pipelines de moderacion por capas: usar tf-idf + regresion logistica (0,81 ms, macro-F1 0,7726) como primera pasada barata y escalar a BERTurk INT8 solo los mensajes dudosos.
- Investigacion academica reproducible: el repositorio GitHub incluye scripts de entrenamiento y evaluacion, util para comparar lineas base clasicas frente a transformers en turco.
- Prototipado de sistemas de reputacion o sanciones: el umbral ajustado en validacion permite calibrar la tasa de falsos positivos segun la politica del foro o juego.
- Analisis de toxicidad en corpus de redes sociales turcas: el modelo FP32 ofrece el mejor macro-F1 (0,8224) cuando la latencia no es critica y se procesa por lotes.
- Filtrado previo a un LLM generativo: descartar mensajes ofensivos antes de pasarlos a un modelo mayor reduce coste y riesgo de respuestas toxicas.
- Educacion y demos de NLP turco: el paquete de cinco modelos con metricas homogeneas sirve como material didactico de evaluacion comparativa.

## Benchmarks y rendimiento

Resultados sobre el test oficial de OffensEval-TR 2020 (3528 tuits), CPU Intel Core i7-13700H, 1 hilo de PyTorch, batch size 1, media de 300 ejecuciones tras 20 de calentamiento:

| Modelo | Precision | Macro-F1 | Tamano (MB) | Latencia media (ms) | Latencia p95 (ms) | Cumple 50 ms |
|---|---|---|---|---|---|---|
| Lexico + distancia de edicion | reglas | 0,6703 | 0,0009 | 0,03 | 0,06 | si |
| tf-idf + regresion logistica | FP64 | 0,7726 | 3,88 | 0,81 | 1,09 | si |
| word2vec + red feedforward | FP32 | 0,6806 | 44,3 | 0,10 | 0,16 | si |
| BERTurk fine-tuneado | FP32 | 0,8224 | 422 | 63,97 | 117,54 | no |
| BERTurk cuantizacion dinamica | INT8 | 0,8157 | 177 | 32,78 | 62,97 | si |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no aplica; todos los modelos estan disenados para inferencia en CPU. En GPU, BERTurk FP32 ocuparia aproximadamente 0,5 GB de VRAM y la version INT8 alrededor de 0,25 GB, pero no se han publicado mediciones en GPU.
- GPU recomendadas: no disponibles; el autor no reporta resultados en GPU. Cualquier GPU consumer reciente (RTX 3060 o superior) podria ejecutar BERTurk sin problema por tamano, aunque no este medido.
- Cabe en GPU consumer: si, por tamano (110 millones de parametros), aunque el caso de uso declarado es CPU.
- Despliegue: PyTorch con `transformers` (carga por subcarpeta con `subfolder="berturk-fp32"`), `joblib` para el modelo tf-idf, y el pipeline propio en `src/chatmod/predictors.py`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador BERT, vLLM y llama.cpp no son aplicables, y TGI requeriria verificacion no documentada.
- Latencia y throughput: medidos en CPU de un solo hilo con batch size 1 (ver tabla). El throughput agregado con batching no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (OffensEval-TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BERTurk INT8) | 110 M (no confirmado) | no disponible | 0,8157 | MIT | Hugging Face |
| Este modelo (BERTurk FP32) | 110 M (no confirmado) | no disponible | 0,8224 | MIT | Hugging Face |
| tf-idf + LR incluido en el repo | no aplica | no aplica | 0,7726 | MIT | Hugging Face |
| Otros fine-tunes de BERTurk para ofensivo en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables en la informacion proporcionada para comparar con alternativas externas de la misma categoria; la unica comparacion solida es interna, entre los cinco modelos del propio repositorio.

## Limitaciones y advertencias

- Entrenado con tuits, no con chat de videojuegos ni mensajeria: el dominio de aplicacion declarado no coincide con el de entrenamiento.
- Los insultos implicitos o sarcasticos suelen pasar sin detectar, segun reconoce el autor.
- El lexico aprendido hereda los sesgos del dataset OffensEval-TR 2020.
- El autor lo define como proyecto de curso y de investigacion, no apto para moderacion no supervisada.
- Riesgo de alucinacion no aplica (no es generativo), pero si de falsos positivos y negativos en la clasificacion.
- Solo turco; no hay soporte multilingue.
- La licencia MIT permite uso comercial, pero la licencia de las anotaciones del corpus original es CC-BY y conviene verificar los terminos de redistribucion de los datos derivados.
- La cuantizacion INT8 reduce el macro-F1 en 0,0067 puntos y eleva la latencia p95 a 62,97 ms, por encima del presupuesto de 50 ms en cola.
- El repo pesa 0,7 GB y contiene varios submodelos; la carga por subcarpeta es obligatoria y el snippet generico de Hugging Face no funciona.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertcankaratas/turkish-chat-moderation
- Repositorio GitHub del proyecto: https://github.com/mertcankaratass/LLM-HW-Turkish-Chat-Moderation
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-uncased
- Corpus de lenguaje ofensivo en turco (Coltekin, LREC 2020): https://coltekin.github.io/offensive-turkish/
- Referencia BERTurk (Schweter, 2020): https://huggingface.co/dbmdz/bert-base-turkish-uncased

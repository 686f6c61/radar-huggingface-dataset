# Hooshaai/bert-comp-faq-quantizer-sst2

## Resumen
`Hooshaai/bert-comp-faq-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` ajustado en GLUE SST-2 y comprimido con el motor `faq_quantizer` (`FAQQuantizer`, cuantizacion sensible a activaciones de caracteristicas) de la libreria NeuralOps. Lo publica el usuario Hooshaai, con codigo vinculado al repositorio `tahamajs/NeuralOps`, y esta pensado como pieza de un zoo de modelos comprimidos orientado a evaluar tecnicas de compresion fisica de transformers.

La propuesta es clasica: BERT-Base (12 capas, dimension oculta 768, unos 109,5 millones de parametros) afinado para clasificacion binaria de sentimiento. La compresion se aplica a rango `k=32` y reduce el recuento de parametros en un 2,42 %, hasta 112.137.986 parametros, con una ratio fisica de 0,976x. El resultado no es una mejora de eficiencia sustancial: el proyecto se presenta como banco de pruebas reproducible de cuantizacion con evaluacion Pareto en varios rangos (`k=256, 128, 64, 32`).

Es relevante ahora como referencia metodologica mas que como modelo listo para produccion: documenta de forma transparente la perdida de precision (76,03 % de exactitud en SST-2 frente al 91,63 % del modelo profesor) y expone el pipeline completo con artefactos y telemetria, algo poco habitual en publicaciones de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (`bert-base-uncased`), 12 capas, dimension oculta 768 |
| Parametros totales | 112.137.986 (checkpoint comprimido); 109.483.778 en el modelo base |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, no declarada en la ficha) |
| Tipos de cuantizacion | `faq_quantizer` (FAQQuantizer, cuantizacion canal a canal guiada por activaciones de caracteristicas); rangos evaluados k=256, 128, 64, 32 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de baja dimension, buffers de cuantizacion y adaptadores LoRA integrados); assets de tokenizador estandar BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768, 109.483.778 parametros) afinado en la tarea GLUE SST-2. Sobre ese checkpoint se aplica `FAQQuantizer`: una cuantizacion que recoge estadisticas de activaciones para escalar los pasos de cuantizacion a nivel de canal y minimizar la distorsion de reconstruccion ponderada por activaciones. El proceso se evalua fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras) y se repite para cuatro rangos: k=256, 128, 64 y 32.

NeuralOps incluye un mecanismo de "LoRA healing" que se activa cuando la compresion en zero-shot degrada mas de 2,0 puntos de exactitud con una reduccion superior a 1,10x (adaptadores `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s). En este caso no se activo: la ratio de compresion es de solo 0,976x y todos los rangos arrojan exactamente la misma exactitud (76,03 %), por lo que las metricas coinciden entre zero-shot y "healed". El checkpoint empaquetado corresponde al rango `k=32` y registra `LoRA Recovery Applied: False`. No se documentan detalles del dataset de afinado adicional, del numero de tokens ni de si hubo fases de RLHF o DPO, ya que no se aplican a una tarea de clasificacion.

## Capacidades
- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre texto corto, en el dominio de SST-2.
- Razonamiento linguistico y representaciones contextuales derivados de BERT-Base (12 capas, 768 dimensiones).
- No soporta generacion de texto: es un encoder con cabeza de clasificacion.
- No se documenta tool calling ni function calling.
- No se documenta uso como agente ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de "thinking".
- Multilinguismo limitado al ingles (el vocabulario `bert-base-uncased` es de ingles en minusculas).
- Compatible con el flujo de reconstruccion de NeuralOps (`compress_model`) y con la API `load_surgeried_model` del hub de NeuralOps.

## Casos de uso
- Analisis de sentimiento sobre resenas de producto en ingles: clasificar opiniones cortas en positivo o negativo como filtro previo en pipelines de moderacion o de business intelligence, partiendo de un encoder entrenado en SST-2.
- Monitorizacion de menciones en redes sociales: clasificar en lote tuits o comentarios en ingles de hasta unas decenas de palabras, donde BERT-Base con tokenizador uncased ofrece inferencia rapida en CPU o GPU pequena.
- Evaluacion de tecnicas de compresion: usar el checkpoint y la telemetria de `compression_summary.json` como linea base reproducible frente a otras tecnicas de cuantizacion o destilacion en el zoo de NeuralOps.
- Investigacion academica sobre cuantizacion sensible a activaciones: estudiar por que los cuatro rangos evaluados producen exactitud identica (76,03 %) y analizar la interaccion entre rango k y el esquema FAQQuantizer.
- Comparacion de "LoRA healing" en escenarios de compresion agresiva: replicar el pipeline con otros modelos base para medir cuando se dispara el presupuesto de 45 s de recuperacion.
- Enrutado de consultas de soporte: preclasificar tickets en ingles como queja o felicitacion antes de pasar a un chatbot generativo, reduciendo el coste de LLM por llamada.
- Deteccion inicial de toxicidad o enfado en foros en ingles: el clasificador puede marcar negativos para revision humana dentro de un flujo de moderacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (`verified: false`):

| Modelo | Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|---|
| `bert-comp-faq-quantizer-sst2` | Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 76,03 % |

Datos comparativos del mismo checkpoint segun la model card:

| Rango k | Ratio fisico | Parametros comprimidos (reduccion) | Acc zero-shot | Acc healed | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 128 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 64 | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |
| 32 (publicado) | 0,98x | 112.137.986 (-2,4 %) | 76,03 % | 76,03 % | -15,60 % |

Profesor de referencia: `google-bert/bert-base-uncased` afinado, 91,63 % en SST-2 segun la model card. No se publican otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: ~430 MB en fp32 (112 M parametros x 4 bytes), ~215 MB en fp16/bf16; con los buffers de cuantizacion integrados el consumo real dependerá del runtime elegido, no disponible.
- Tamano fisico del repositorio: 0,2 GB, y el binario `pytorch_model.bin` pesa 214,0 MB segun la model card.
- GPU recomendadas: no hay recomendaciones publicadas; la evaluacion se hizo en una NVIDIA GeForce RTX 3090 (24 GB) y cualquier GPU con mas de 1 GB de VRAM es sobrada para inferencia.
- Cabe en GPU consumer y tambien en CPU: el modelo cabe incluso en portatiles modestos; una RTX 4090, RTX 3090 o RTX 3060 lo ejecutan sin problema.
- Opciones de despliegue: la via documentada es la libreria `neuralops` (paquete propio); es estructuralmente un `BertForSequenceClassification`, por lo que puede cargarse con `transformers` reconstruyendo primero la topologia con `compress_model` y despues `load_state_dict(strict=False)`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; solo se describe un presupuesto de 45 s para LoRA healing, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-faq-quantizer-sst2` | 112.137.986 (comprimido) | no disponible | 76,03 % | MIT | Hugging Face (41 descargas al consultar) |
| `google-bert/bert-base-uncased` afinado SST-2 (profesor) | 109.483.778 | 512 tokens (estandar BERT) | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (alternativa tarea SST-2) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| `distilbert-base-uncased-finetuned-sst-2-english` (alternativa destilada) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el propio profesor: el checkpoint comprimido pierde 15,60 puntos de exactitud a cambio de solo un 2,42 % de reduccion de parametros, lo que lo hace inadecuado como sustituto del profesor. Frente a otras tecnicas de compresion no se dispone de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Perdida de exactitud considerable: 76,03 % frente al 91,63 % del profesor (-15,60 puntos) para una reduccion de solo 2,4 % de parametros. No merece la pena utilizar este checkpoint como clasificador de produccion si se dispone del original.
- Resultados sindicados como `verified: false` en el `model-index`: las metricas las declara el autor sin verificacion externa.
- Los cuatro rangos evaluados (k=256 a k=32) reportan exactitud identica y el mismo recuento de parametros, lo que sugiere que el rango k apenas altera la arquitectura desplegada; conviene no interpretar los datos como una curva de compresion real.
- La model card menciona un repo de ejemplo (`tahamajs/bert-comp-faq-quantizer-sst2`) distinto del ID real (`Hooshaai/bert-comp-faq-quantizer-sst2`); los scripts de carga deben sustituir el identificador.
- Requiere reconstruir la topologia con `neuralops` antes de cargar el `state_dict` (`strict=False`); no es un checkpoint cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- Idioma: solo ingles; el tokenizador `bert-base-uncased` normaliza a minusculas y elimina acentos, con cobertura pobre fuera del ingles.
- Dominio: clasificacion binaria de sentimiento en resenas cortas al estilo SST-2; el rendimiento fuera de dominio es incierto.
- Riesgo de alucinacion no aplicable (no genera texto), pero si riesgo de clasificaciones erroneas con confianza alta por la degradacion de exactitud.
- Licencia MIT declarada con enlace a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`; el modelo base es Apache 2.0, por lo que se debe respetar la atribucion correspondiente al derivado.
- El autor no publica el numero de tokens de entrenamiento, el dataset exacto de afinado ni hiperparametros de la fase SST-2.
- Uso comercial legalmente posible bajo MIT, pero tecnicamente desaconsejado por la caida de exactitud.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-faq-quantizer-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de FAQQuantizer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/faq_quantizer.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805

# maxipetro/deberta-v3-large-natural-logic

## Resumen

`deberta-v3-large-natural-logic` es un cross-encoder de tipo clasificador de pares de frases desarrollado por el usuario de Hugging Face maxipetro, publicado junto al articulo *Cross Encoders for Natural Logic: Data and Models*. A diferencia de los modelos habituales de inferencia de lenguaje natural (NLI), que clasifican un par (A, B) en tres etiquetas (entailment, contradiction, neutral), este modelo predice las siete relaciones de la logica natural de MacCartney y Manning: equivalencia, forward entailment, reverse entailment, negacion, alternancia, cobertura e independencia. Esto permite distinguir una equivalencia de una simple implicacion, o la negacion de una frase de una mera incompatibilidad.

El modelo parte del encoder `microsoft/deberta-v3-large` (434,5 millones de parametros) y anade dos cabezas MLP sobre el estado `[CLS]` final: una cabeza de relacion que predice las siete clases y una cabeza de primitivas que predice las cuatro primitivas de la logica natural y se decodifica a las siete relaciones. Se entreno sobre el corpus `maxipetro/natural-logic-corpus`, que agrega pares de MNLI, WANLI, LingNLI, ANLI, SICK, MRPC y PAWS-Wiki, pares fabricados y un corpus sintetico.

Su relevancia radica en que cubre una tarea mas fina que el NLI estandar y mejora de forma notable a los cross-encoders NLI de referencia en benchmarks de inferencia logica (FraCaS, MED, SICCK y SICK-7), aunque queda por detras en los conjuntos NLI clasicos como MNLI-mm o LingNLI. El modelo es de licencia MIT, solo soporta ingles y requiere el codigo del autor para cargarse, ya que no es compatible con `transformers` de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder transformer) con dos cabezas MLP sobre el estado `[CLS]` final (DualHead) |
| Parametros totales | 434.539.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens (los pares se truncan a 96 tokens, igual que en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de `natural_logic.model.architectures.DualHead`), con `config.json`, `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en el encoder `microsoft/deberta-v3-large`. Sobre la representacion `[CLS]` final se colocan dos cabezas MLP: la cabeza de relacion, que predice las siete relaciones de la logica natural, y la cabeza de primitivas, que predice las cuatro primitivas (inclusion forward, inclusion reverse, exclusion y exhaustion) y se decodifica a las siete relaciones. La cabeza de primitivas se entrena junto a la de relacion pero no se usa en la prediccion final. El modelo se carga mediante el paquete del autor (`pip install git+https://github.com/maxipetro/natural-logic-cross-encoders`), no con `transformers` de forma aislada.

El entrenamiento usa el corpus `maxipetro/natural-logic-corpus`, compuesto por pares de MNLI, WANLI, LingNLI, ANLI, SICK, MRPC y PAWS-Wiki, pares fabricados y un corpus sintetico. Como la anotacion humana de un par NLI solo fija un conjunto de relaciones posibles (por ejemplo, un entailment puede ser equivalencia o forward entailment), un LLM (gpt-6-luna) decidio que miembro del conjunto se cumple; los pares cuya respuesta del LLM caia fuera del conjunto humano se descartaron (politica *drop*), salvo en MRPC, donde se acepta la respuesta del LLM. La funcion de perdida combina una perdida de conjunto sobre las relaciones posibles mas 0,3 veces la entropia cruzada sobre la etiqueta del LLM; los pares definidos usan entropia cruzada directa. Se uso AdamW con learning rate 1e-5 para el encoder y 3e-5 para las cabezas, weight decay 0,01, schedule lineal con 10 % de warm-up, batch size 64, 3 epocas, truncado a 96 tokens y bf16. Cada relacion se muestrea con igual frecuencia y cada par se intercambia a su conversa con probabilidad 1/2. El checkpoint seleccionado es la epoca con mejor macro-F1 de siete clases en el split de desarrollo. Se entrenaron tres semillas (13, 42 y 7); la raiz del repositorio contiene la semilla 13 y cada semilla tiene su propia carpeta.

## Capacidades

- Clasificacion de pares ordenados de frases en las siete relaciones de la logica natural: equivalencia, forward entailment, reverse entailment, negacion, alternancia, cobertura e independencia.
- Inferencia de lenguaje natural en sentido amplio: al predecir las siete clases, permite derivar las tres etiquetas NLI clasicas (entailment, contradiction, neutral) agrupando relaciones.
- Distincion fina entre relaciones que el NLI de tres clases confunde: equivalencia frente a implicacion direccional, negacion frente a incompatibilidad.
- Simetria por conversa: por defecto promedia las probabilidades en ambos ordenes del par, de modo que (A, B) y (B, A) reciben relaciones conversas (forward y reverse se intercambian, el resto se mantiene).
- Salida con probabilidades por relacion, no solo la etiqueta predicha.
- Capacidad de reentrenamiento sobre datos propios en formato JSONL (campos `a`, `b`, `relation` y, opcionalmente, `relation_set`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un clasificador puro de pares de frases.
- Multilingue: no, solo ingles.

## Casos de uso

- Deteccion de contradicciones y negaciones en verificacion de hechos: el modelo distingue una negacion explicita de una simple incompatibilidad, lo que permite clasificar afirmaciones de un articulo frente a una fuente como contradictorias, incompatibles o meramente independientes.
- Analisis de consistencia en bases de conocimiento: al comparar definiciones o descripciones de entidades, el modelo identifica si dos frases son equivalentes, si una implica a la otra o si son incompatibles, util para deduplicar y detectar conflictos.
- Filtrado de pares de entrenamiento para otros modelos NLI: el modelo puede etiquetar con siete clases pares candidatos y descartar los que son equivalentes o incompatibles antes de usarlos como datos de entrenamiento de un clasificador de tres clases.
- Sistemas de respuesta a preguntas con verificacion de premisas: dado un contexto y una respuesta candidata, el modelo indica si la respuesta esta implicada, es equivalente, es contradictoria o es independiente del contexto, lo que permite descartar respuestas no soportadas.
- Analisis de argumentacion y parafrasis: la distincion entre equivalencia y forward entailment permite separar parafrasis reales de frases que solo implican parcialmente a la otra, util en tareas de normalizacion de texto o de deteccion de reformulaciones.
- Evaluacion de coherencia en generacion de texto: al comparar frases consecutivas de un resumen o de una traduccion con el original, el modelo detecta si se ha introducido una contradiccion, una negacion o una relacion de cobertura (no pueden ser ambas falsas).
- Investigacion en logica natural: el modelo y su cabeza de primitivas sirven como linea base para experimentos sobre las cuatro primitivas de MacCartney y Manning y su decodificacion a las siete relaciones.

## Benchmarks y rendimiento

Resultados de precision en porcentaje, tomados del articulo del autor. En los conjuntos de prueba de tres clases, una prediccion de siete clases cuenta como correcta si cae en la clase de la etiqueta dorada ({≡, ⊏} para entailment, {^, |} para contradiction, el resto para neutral). La fila "this model" es la media ± desviacion estandar sobre tres semillas.

| Modelo | MNLI-mm | ANLI | WANLI | LingNLI | FraCaS (1 premisa) | FraCaS (todas) | SICK-7 | MED | SICCK |
|---|---|---|---|---|---|---|---|---|---|
| this model (media ± sd, 3 semillas) | 86,8 ± 0,1 | 65,1 ± 0,2 | 75,6 ± 0,1 | 81,8 ± 0,3 | 78,0 ± 1,1 | 74,9 ± 0,6 | 86,2 ± 0,3 | 75,8 ± 1,9 | 69,6 ± 0,5 |
| its philosophy finetune | 85,2 ± 0,1 | 63,8 ± 0,4 | 74,8 ± 0,2 | 80,1 ± 0,2 | 77,0 ± 0,0 | 76,4 ± 0,9 | 86,6 ± 0,3 | 74,9 ± 1,0 | 70,1 ± 1,0 |
| cross-encoder/nli-deberta-v3-large | 90,4 | 42,8 | 65,5 | 84,6 | 67,2 | 62,9 | 49,5 | 47,4 | 54,5 |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | 90,7 | 67,9 | 77,0 | 88,1 | 74,9 | 73,7 | 55,1 | 55,8 | 58,2 |

La ventaja del modelo se concentra en los benchmarks de inferencia logica (FraCaS, MED, SICCK y SICK-7), donde supera con claridad a los cross-encoders NLI de referencia del mismo tamano, mientras que en los conjuntos NLI clasicos (MNLI-mm, LingNLI) queda por detras del modelo de MoritzLaurer.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 434,5 millones de parametros; en fp16/bf16 ocupa aproximadamente 0,9 GB de pesos, y en fp32 unos 1,7 GB. El repositorio completo ocupa 5,2 GB porque incluye las tres semillas y el optimizador/estado de entrenamiento; para inferencia solo hace falta `model.safetensors` de una semilla.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre en fp16 para inferencia con batch pequeno; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para entrenamiento o fine-tuning con batch 64 y bf16 conviene una GPU de 24 GB o superior (RTX 4090, A10, A100).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: el modelo no se carga con `transformers` de forma aislada; se usa el paquete `natural_logic` del autor (`pip install git+https://github.com/maxipetro/natural-logic-cross-encoders`), con API Python (`Classifier`) y CLI (`python -m natural_logic.classify`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al truncarse los pares a 96 tokens, la latencia por par es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxipetro/deberta-v3-large-natural-logic | 434,5 M | 96 tokens (truncado) | 7 relaciones de logica natural (derivable a NLI de 3 clases) | MIT | Hugging Face, requiere paquete del autor |
| cross-encoder/nli-deberta-v3-large | ~435 M (no confirmado en la informacion) | no disponible | NLI de 3 clases | no disponible | Hugging Face, compatible con `transformers` |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | ~435 M (no confirmado en la informacion) | no disponible | NLI de 3 clases | no disponible | Hugging Face, compatible con `transformers` |

El modelo de maxipetro es el unico de los tres que predice las siete relaciones de la logica natural; los otros dos son clasificadores NLI de tres clases. En los benchmarks NLI clasicos (MNLI-mm, LingNLI) los modelos de tres clases obtienen mejores resultados, mientras que en los benchmarks de inferencia logica (FraCaS, MED, SICCK, SICK-7) el modelo de siete clases supera ampliamente a ambos.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- La longitud de contexto efectiva es de 96 tokens por par: los pares mas largos se truncan, lo que puede perder informacion relevante en frases largas.
- El modelo no es compatible con `transformers` de forma aislada; requiere el paquete `natural_logic` del autor, lo que anade una dependencia externa y complica su integracion en pipelines estandar.
- El orden de las frases importa: por defecto se promedian ambos ordenes, pero si se usa `both_orders=False` o `--one-order` hay que tener en cuenta la direccionalidad de forward y reverse.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar relaciones erroneas en pares ambiguos o fuera de dominio; las probabilidades de salida deben calibrarse antes de usarlas en produccion.
- Sesgos: el corpus de entrenamiento combina datasets NLI con anotaciones humanas y etiquetas de un LLM (gpt-6-luna); los pares descartados por la politica *drop* pueden introducir sesgo hacia relaciones mas definidas, y los pares MRPC usan directamente la etiqueta del LLM.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base `microsoft/deberta-v3-large` tiene su propia licencia, que debe verificarse antes de uso comercial.
- El repositorio contiene tres semillas; la raiz corresponde a la semilla 13 y las demas estan en carpetas `seed13/`, `seed42/` y `seed7/`. Hay que seleccionar explicitamente la semilla deseada.
- No se publican cifras de latencia ni throughput, y no hay versiones cuantizadas (GGUF, etc.) documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic
- Dataset de entrenamiento: https://huggingface.co/datasets/maxipetro/natural-logic-corpus
- Codigo, corpus y experimentos del articulo: https://github.com/maxipetro/natural-logic-cross-encoders
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Modelo comparable 1: https://huggingface.co/cross-encoder/nli-deberta-v3-large
- Modelo comparable 2: https://huggingface.co/MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli

# maxipetro/deberta-v3-large-natural-logic

## Resumen

`maxipetro/deberta-v3-large-natural-logic` es un cross-encoder basado en `microsoft/deberta-v3-large` (434,5 millones de parametros) afinado para clasificar pares ordenados de frases (A, B) en las siete relaciones de la logica natural de MacCartney y Manning, en lugar de las tres etiquetas clasicas de NLI (entailment, contradiction, neutral). Distingue equivalencia de implicacion directa, y negacion de mera alternancia, lo que aporta una granularidad logica que los modelos NLI de tres clases no capturan.

Lo publica el autor `maxipetro` junto al articulo *Cross Encoders for Natural Logic: Data and Models* (arXiv:2612.30435), con codigo, corpus y experimentos en un repositorio de GitHub. El modelo se entrena sobre el corpus `maxipetro/natural-logic-corpus` (MNLI, WANLI, LingNLI, ANLI, SICK, MRPC, PAWS-Wiki, pares manufacturados y un corpus sintetico) y se distribuye en tres semillas (13, 42 y 7).

Es relevante porque demuestra que un cross-encoder de tamano estandar puede resolver inferencia logica de siete clases con precision competitiva frente a modelos NLI de tres clases en benchmarks logicos (FraCaS, MED, SICCK), a costa de un rendimiento algo menor en MNLI-mm. Licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con dos cabezas MLP sobre el estado `[CLS]` final (relation head y primitive head) |
| Parametros totales | 434.539.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Pares truncados a 96 tokens en entrenamiento e inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer en `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte del encoder `microsoft/deberta-v3-large` y anade dos cabezas MLP sobre el estado `[CLS]` final: una cabeza de relacion que predice las siete relaciones de logica natural (equivalencia, forward, reverse, negacion, alternacion, cover e independencia) y una cabeza de primitivas que predice las cuatro primitivas logicas (inclusion directa, inclusion inversa, exclusion y agotamiento), decodificadas a las siete relaciones. La cabeza de primitivas se entrena junto a la de relacion con un peso de 0,3 y no se usa en la prediccion final.

El entrenamiento usa AdamW con learning rate 1e-5 para el encoder y 3e-5 para las cabezas, weight decay 0,01, schedule lineal con 10% de warm-up, batch size 64, 3 epocas, pares truncados a 96 tokens y bf16. Cada relacion se muestrea con igual frecuencia y cada par se intercambia a su conversa con probabilidad 1/2. La perdida sobre un par con conjunto de etiquetas S y etiqueta de LLM y es la perdida de conjunto -log sum_{r en S} p(r) mas 0,3 veces la entropia cruzada sobre y (Set+LLM 0.3 en el articulo); los pares definidos usan entropia cruzada. El checkpoint seleccionado es la epoca con mejor macro-F1 de siete clases en el split de desarrollo. Se entrenan tres semillas: 13, 42 y 7.

## Capacidades

- Clasificacion de pares de frases en siete relaciones de logica natural: equivalencia, forward, reverse, negacion, alternacion, cover e independencia.
- Inferencia de lenguaje natural (NLI) de tres clases derivable de las siete relaciones: entailment = {equivalencia, forward}, contradiction = {negacion, alternacion}, neutral = resto.
- Evaluacion simetrica por defecto: promedia p(r | A, B) y p(conversa de r | B, A), de modo que (A, B) y (B, A) reciben relaciones conversas; se puede desactivar con `both_orders=False` o `--one-order`.
- Clasificacion por lotes desde linea de comandos con `python -m natural_logic.classify` sobre ficheros JSONL.
- Reentrenamiento sobre datos propios con `python -m natural_logic.train` (rows `a`, `b`, `relation`, opcionalmente `relation_set`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Deteccion fina de contradicciones en bases de conocimiento: el modelo distingue una negacion explicita (^) de una mera incompatibilidad (|), lo que permite etiquetar conflictos logicos entre afirmaciones de un grafo de conocimiento con mayor precision que un NLI de tres clases.
- Verificacion de consistencia en pipelines de fact-checking: dado un par (afirmacion, evidencia), la salida de siete clases indica si la evidencia implica la afirmacion, la contradice, es equivalente o es independiente, facilitando reglas de agregacion posteriores.
- Filtrado de pares de preguntas y respuestas duplicadas: la relacion de equivalencia (≡) identifica parafrasis bidireccionales, util para deduplicar FAQ o corpus de entrenamiento.
- Analisis de negacion en textos legales o clinicos: la relacion de negacion (^) aisla pares donde exactamente una de las dos frases es verdadera, escenario frecuente al comparar clausulas o informes.
- Reentrenamiento para dominios especificos: el script `natural_logic.train` permite afinar el modelo sobre pares propios con etiquetas de siete clases o conjuntos de etiquetas, por ejemplo para un dominio cientifico o financiero con anotacion parcial.
- Evaluacion de coherencia en resumenes o traducciones: comparar frases del texto fuente con frases del resumen mediante la relacion forward o reverse para detectar omisiones o anadidos logicos.
- Investigacion en semantica formal: el modelo sirve como baseline reproducible (tres semillas publicadas) para experimentos de logica natural y comparacion con modelos NLI de tres clases.

## Benchmarks y rendimiento

Precision en %, del articulo. Los conjuntos de test de tres clases cuentan una prediccion de siete clases como correcta si cae en la clase de la etiqueta dorada ({≡, ⊏} para entailment, {^, |} para contradiction, el resto para neutral). FraCaS, MED y SICCK son benchmarks de inferencia logica. SICK-7 es la precision de siete clases sobre los pares de test de SICK cuyas dos direcciones anotadas fijan la relacion.

| Modelo | MNLI-mm | ANLI | WANLI | LingNLI | FraCaS (1 premisa) | FraCaS (todas) | SICK-7 | MED | SICCK |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo (media ± sd, 3 semillas) | 86,8 ± 0,1 | 65,1 ± 0,2 | 75,6 ± 0,1 | 81,8 ± 0,3 | 78,0 ± 1,1 | 74,9 ± 0,6 | 86,2 ± 0,3 | 75,8 ± 1,9 | 69,6 ± 0,5 |
| Su finetune de filosofia | 85,2 ± 0,1 | 63,8 ± 0,4 | 74,8 ± 0,2 | 80,1 ± 0,2 | 77,0 ± 0,0 | 76,4 ± 0,9 | 86,6 ± 0,3 | 74,9 ± 1,0 | 70,1 ± 1,0 |
| cross-encoder/nli-deberta-v3-large | 90,4 | 42,8 | 65,5 | 84,6 | 67,2 | 62,9 | 49,5 | 47,4 | 54,5 |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | 90,7 | 67,9 | 77,0 | 88,1 | 74,9 | 73,7 | 55,1 | 55,8 | 58,2 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB para los 434,5 millones de parametros; en bf16/fp16, alrededor de 0,9 GB; el repositorio ocupa 5,2 GB por incluir las tres semillas y el tokenizer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en bf16; A100, H100, L4 o RTX 4090 para lotes grandes o reentrenamiento.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria para bf16; en CPU es viable con lotes pequenos.
- Opciones de despliegue: el modelo se carga con el codigo del articulo (`pip install git+https://github.com/maxipetro/natural-logic-cross-encoders`), no con `transformers` solo, porque las cabezas no siguen la interfaz estandar de `AutoModelForSequenceClassification`. No hay variantes GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxipetro/deberta-v3-large-natural-logic | 434,5 M | 96 tokens por par | 7 relaciones de logica natural | MIT | Hugging Face, safetensors |
| cross-encoder/nli-deberta-v3-large | mismo tamano (DeBERTa-v3-large) | no disponible | 3 (NLI) | no disponible | Hugging Face |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | mismo tamano (DeBERTa-v3-large) | no disponible | 3 (NLI) | no disponible | Hugging Face |
| its philosophy finetune (variante del articulo) | 434,5 M | 96 tokens por par | 7 relaciones de logica natural | MIT | no disponible como modelo independiente en la informacion |

En rendimiento, este modelo supera a los dos cross-encoders NLI de referencia en los benchmarks logicos (FraCaS, SICK-7, MED, SICCK) con diferencias de entre 10 y 37 puntos, pero queda por debajo en MNLI-mm (86,8 frente a 90,4 y 90,7) y en LingNLI (81,8 frente a 84,6 y 88,1). En ANLI y WANLI queda por encima de `cross-encoder/nli-deberta-v3-large` y por debajo de MoritzLaurer.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay evaluacion multilingue.
- Pares truncados a 96 tokens, lo que limita el uso con frases largas o documentos.
- Requiere el codigo del articulo para cargar el modelo; no es compatible con `transformers` de forma directa por las cabezas personalizadas.
- El orden de las frases importa: por defecto se promedian ambas direcciones, pero el comportamiento cambia si se usa `both_orders=False`.
- La cabeza de primitivas se entrena pero no se usa en la prediccion; no debe interpretarse como salida principal.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si hay riesgo de etiquetas erroneas en pares ambiguos o fuera de distribucion.
- La anotacion del corpus usa un LLM (`gpt-6-luna`) para desambiguar dentro del conjunto de relaciones permitido por la anotacion humana, con politica *drop* excepto en MRPC; esto introduce sesgo del LLM anotador.
- Licencia MIT permite uso comercial, pero conviene revisar las licencias de los datasets de origen (MNLI, ANLI, SICK, MRPC, PAWS-Wiki) antes de redistribuir derivados.
- El modelo se publico en diciembre de 2026 y tiene 32 descargas y 0 likes; no hay validacion independiente fuera del articulo.
- No se han publicado variantes cuantizadas ni soporte en motores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic
- Articulo: https://arxiv.org/abs/2612.30435
- Codigo y experimentos: https://github.com/maxipetro/natural-logic-cross-encoders
- Corpus de entrenamiento: https://huggingface.co/datasets/maxipetro/natural-logic-corpus
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large

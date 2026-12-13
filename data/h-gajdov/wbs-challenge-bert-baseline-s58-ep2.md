# h-gajdov/wbs-challenge-bert-baseline-s58-ep2

## Resumen

wbs-challenge-bert-baseline-s58-ep2 es un modelo de clasificacion de texto obtenido por fine-tuning de google-bert/bert-base-uncased sobre el conjunto de datos FactKG, una tarea de verificacion de afirmaciones (fact verification) que combina texto en lenguaje natural con evidencia estructurada extraida de DBpedia. Dado un claim y una lista linearizada de tripletas conocimiento-grafo, el modelo predice si la afirmacion es verdadera (TRUE) o refutada (FALSE). Lo desarrolla el usuario h-gajdov en el contexto de un reto WBS (wbs-challenge), y se publica como baseline oficial del reto.

El modelo tiene 109.483.778 parametros (practicamente los 110M de bert-base-uncased, mas la cabeza de clasificacion de dos etiquetas) y una ventana de contexto efectiva de 512 tokens, que es el limite del tokenizador BERT. El repositorio ocupa 0,4 GB e incluye pesos en safetensors. Es relevante porque sirve como punto de referencia reproducible para tareas de fact verification con evidencia de grafo de conocimiento, y porque su formato de entrada (claim mas representacion textual de tripletas) es reutilizable en pipelines de verificacion automatica.

Se trata de un checkpoint concreto (epoca 2 de 3, semilla 58) seleccionado por tener la mayor exactitud de validacion dentro de su ejecucion. No es un modelo de proposito general: es un clasificador binario especializado en el dominio de FactKG/DBpedia, en ingles, y su uso fuera de ese formato de entrada degrada el rendimiento de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-uncased) con cabeza de clasificacion de secuencias (2 etiquetas) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado por el tokenizador) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16/fp32; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | text-classification (fact verification binaria: 0 = FALSE, 1 = TRUE) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estandar (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, aproximadamente 110M de parametros) al que se anade una capa lineal de clasificacion sobre el token [CLS] con dos salidas. La entrada es una unica secuencia de la forma `claim + " | " + str(triples)`, donde `triples` es una lista Python de tripletas `[head, relation, tail]` procedentes de una recuperacion de un solo paso sobre DBpedia. Los nombres de nodos y relaciones son nombres crudos de DBpedia (por ejemplo `Meyer_Werft`, `birthDate`), el simbolo `~` marca relaciones invertidas y los literales conservan sus comillas (por ejemplo `'"1912-03-17"'`). El tokenizador trunca a 512 tokens.

El entrenamiento se realizo sobre el split de entrenamiento de FactKG partiendo de bert-base-uncased, con AdamW (learning rate 5e-6, weight decay 0.01), 50 pasos de warmup seguidos de decaimiento coseno aplicado por batch, tamano de batch 4, 3 epocas, longitud maxima 512, autocast en bf16 y semilla 58 (una de tres semillas, 57/58/59, por formato de entrada). Se guardo un checkpoint tras cada epoca y se selecciono la epoca 2 por tener la mayor exactitud de validacion dentro de la ejecucion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado convencional de clasificacion.

## Capacidades

- Clasificacion binaria de afirmaciones: predice TRUE (soportada) o FALSE (refutada) a partir de un claim y evidencia linearizada de DBpedia.
- Razonamiento sobre evidencia estructurada: interpreta tripletas conocimiento-grafo con relaciones directas e invertidas y literales.
- Verificacion de hechos en ingles con evidencia de un solo paso (single-step retrieval).
- Salida probabilistica: la softmax sobre dos logits permite obtener P(TRUE) y aplicar umbrales de decision ajustables.
- Integracion con el ecosistema transformers: compatible con AutoModelForSequenceClassification y AutoTokenizer, y con text-embeddings-inference / endpoints compatibles segun los tags del repositorio.
- Capacidades multilingues: no, solo ingles.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para evidencia de un solo paso.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion automatica de afirmaciones en pipelines de fact-checking: el modelo recibe un claim y las tripletas recuperadas de DBpedia y devuelve una etiqueta TRUE/FALSE con probabilidad, lo que permite priorizar revisiones humanas por umbral de confianza (por ejemplo, derivar a revision manual las predicciones con P(TRUE) entre 0,4 y 0,6).
- Baseline reproducible en investigacion sobre fact verification: al estar entrenado con un formato de entrada y unas semillas documentadas, sirve como punto de comparacion controlado para nuevas tecnicas de recuperacion o de representacion de evidencia.
- Enriquecimiento de bases de conocimiento: dado un grafo de tripletas candidatas, el modelo puede filtrar afirmaciones inconsistentes antes de insertarlas en un almacen curado, reduciendo la propagacion de errores.
- Moderacion de contenido factual en foros o wikis: clasificacion de afirmaciones de usuarios contra evidencia estructurada para marcar posibles inexactitudes, con intervencion humana posterior.
- Evaluacion de sistemas de recuperacion de evidencia: al fijar el modelo, se puede medir como afecta la calidad del retrieval (single-step frente a multi-step) a la exactitud final de la verificacion.
- Deteccion de contradicciones en datos tabulares derivados de grafos: el formato de tripletas con literales entre comillas permite verificar atributos como fechas o lugares (por ejemplo, fechas de nacimiento) frente a afirmaciones textuales.
- Docencia y experimentacion con BERT: por su tamano (110M) y su coste de inferencia bajo, es adecuado para laboratorios donde se ensenan tecnicas de fine-tuning y evaluacion en clasificacion.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes (porcentajes, TRUE como clase positiva):

| Checkpoint | Val acc | Val F1 | Test acc | Test P | Test R | Test F1 | Synth acc | Synth F1 |
|---|---|---|---|---|---|---|---|---|
| wbs-challenge-bert-baseline-s58-ep2 (este modelo) | 91,41 | 91,02 | 94,25 | 94,07 | 94,11 | 94,09 | 79,37 | 81,19 |
| wbs-challenge-bert-v2-evidence-s59-ep3 | 93,25 | 92,95 | 94,51 | 95,69 | 92,91 | 94,28 | 81,03 | 81,12 |
| wbs-challenge-bert-baseline-s58-ep1-synth-selected | 90,39 | 89,77 | 93,57 | 93,92 | 92,79 | 93,35 | 83,81 | 84,23 |

Val = validacion de FactKG (13.266 claims); Test = test de FactKG (9.041 claims); Synth = conjunto de test sintetico del reto WBS (10.000 claims). Cada modelo se evalua con la evidencia y el formato de entrada con los que fue entrenado. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, y no procede inventarlos dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB para los pesos (109,5M parametros x 4 bytes); en bf16, aproximadamente 0,22 GB. Con activaciones y overhead del runtime, el consumo tipico se situa en torno a 1-2 GB por instancia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y tambien en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (segun los tags del repositorio), endpoints compatibles, ONNX Runtime si se exporta, y FastAPI/TorchServe para servir el clasificador. No se documentan variantes GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma oficial. Por el tamano del modelo, en una GPU moderna se espera un throughput alto (cientos a miles de secuencias por segundo con batch), pero no se aportan cifras medidas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wbs-challenge-bert-baseline-s58-ep2 (este) | 109,5M | 512 tokens | BERT fine-tuned en FactKG con tripletas DBpedia | no disponible | Hugging Face |
| wbs-challenge-bert-v2-evidence-s59-ep3 | no disponible (deriva de bert-base-uncased) | 512 tokens | Variante con evidencia mejorada; mejores metricas en validacion y test FactKG | no disponible | Hugging Face |
| wbs-challenge-bert-baseline-s58-ep1-synth-selected | no disponible (deriva de bert-base-uncased) | 512 tokens | Epoca 1 seleccionada por rendimiento sintetico; mejor en Synth | no disponible | Hugging Face |
| bert-base-uncased (modelo base) | 110M | 512 tokens | Encoder generico sin fine-tuning para fact verification | Apache 2.0 (segun el modelo base original) | Hugging Face |

La comparativa directa con modelos generativos de verificacion (por ejemplo, LLMs con tool calling sobre grafos) no esta disponible en la informacion proporcionada. Dentro de la familia publicada por el mismo autor, este checkpoint queda por debajo de la variante v2-evidence en validacion y test FactKG, y por debajo de la variante ep1-synth-selected en el conjunto sintetico del reto.

## Limitaciones y advertencias

- Dominio restringido: solo funciona bien con el formato exacto de entrada (claim mas lista Python de tripletas DBpedia con nombres crudos y `~` para relaciones invertidas); otros formatos degradan el rendimiento.
- Idioma: solo ingles. No se ha entrenado ni evaluado en castellano.
- Contexto limitado a 512 tokens: claims o listas de tripletas largas se truncan, lo que puede eliminar evidencia relevante y provocar errores.
- Evidencia de un solo paso: no razona sobre cadenas de evidencia multi-paso; afirmaciones que requieren composicion de varias relaciones pueden clasificarse incorrectamente.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir falsos positivos (marcar como TRUE afirmaciones no soportadas) cuando la evidencia recuperada es incompleta o el retrieval falla.
- Sesgos: hereda los sesgos de bert-base-uncased y de la distribucion de DBpedia/FactKG, que no cubre de forma uniforme entidades, paises ni temas.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido; es un caveat importante para produccion.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, sin documentacion de mantenimiento; no debe tratarse como un artefacto estable de produccion sin validacion propia.
- Seleccion de checkpoint: es la epoca 2 de 3 de una unica ejecucion con semilla 58; el rendimiento puede variar con otras semillas y no se reportan intervalos de confianza.
- Sin datos de calibracion: no se documenta si las probabilidades estan calibradas, por lo que los umbrales de decision deben validarse en el dominio de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h-gajdov/wbs-challenge-bert-baseline-s58-ep2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio FactKG: https://github.com/jiho283/FactKG
- Codigo del formato de entrada (Opsahl, FEVER 2024, "Fact or Fiction?"): https://github.com/Tobias-Opsahl/Fact-or-Fiction
- Checkpoint comparativo v2-evidence-s59-ep3: https://huggingface.co/h-gajdov/wbs-challenge-bert-v2-evidence-s59-ep3
- Checkpoint comparativo baseline-s58-ep1-synth-selected: https://huggingface.co/h-gajdov/wbs-challenge-bert-baseline-s58-ep1-synth-selected

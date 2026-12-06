# Akirayasha/gpt2-xl-nli-sutd-poe

## Resumen

GPT-2 XL NLI SUTD PoE es un ajuste fino de GPT-2 XL (1.500 millones de parametros) para inferencia de lenguaje natural (NLI), es decir, clasificar la relacion entre una premisa y una hipotesis como implicacion, contradiccion o neutralidad. Lo desarrolla el usuario Akirayasha como entrega final del reto academico SUTD 50.040 NLP Build-it-Break-it (otono de 2026), en el que quedo en sexta posicion. El problema que aborda es el sesgo de solapamiento lexico de MultiNLI: los modelos entrenados en ese corpus aprenden que "muchas palabras compartidas implican implicacion", una regla que falla en casos dificiles.

La innovacion principal es el uso de una perdida Product of Experts (PoE) durante el entrenamiento: se suma a los logits del modelo un clasificador logistico que solo usa caracteristicas de atajo (solapamiento de palabras, subcadena contigua, negaciones, longitudes). Asi el modelo recibe gradientes pequenos en los ejemplos que el atajo ya explica y gradientes grandes donde el atajo se equivoca. En inferencia el clasificador de sesgo se descarta y GPT-2 predice por si solo.

El modelo es relevante como ejemplo reproducible de debiasing en NLI y como caso practico de implementacion propia de GPT-2 en PyTorch. No es un checkpoint de `transformers`: los pesos son un `state_dict` plano en fp32 (unos 6,2 GB) que requiere cargar el codigo del autor. Solo soporta ingles y su uso esta pensado para clasificacion de pares premisa-hipotesis, no como modelo generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 XL), implementacion propia en PyTorch, NLI formulada como prediccion del siguiente token |
| Parametros totales | 1.500 millones (hidden_size 1600, 48 capas, 25 cabezas, intermediate_size 6400) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 XL base: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; la model card menciona `model.half()` y autocast bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch, fp32); no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

Se parte de los pesos oficiales de `gpt2-xl` (1.500 millones de parametros) cargados en una implementacion propia de GPT-2 en PyTorch (`model.py`, `config.py`, `utils.py`). El NLI se plantea como prediccion del siguiente token: el prompt es `Premise: {premise}\nHypothesis: {hypothesis}\nLabel:` y la salida es uno de los tokens `0` (implicacion), `1` (contradiccion) o `2` (neutral). Los datos de entrenamiento son exclusivamente los pares de entrenamiento de MultiNLI (`multinli.train.en`), 390.902 pares tras reservar 1.800 pares de alto solapamiento como conjunto de validacion dificil (600 por etiqueta, cada uno con al menos el 80 % de las palabras de la hipotesis presentes en la premisa).

El debiasing sigue el esquema Product of Experts (Clark et al. 2019, He et al. 2019). Primero se ajusta una regresion logistica solo con caracteristicas de atajo: solapamiento de palabras, contencion total de la hipotesis en la premisa, subcadena contigua, numero de palabras nuevas, negaciones en premisa o hipotesis, y longitudes. Ese clasificador alcanza por si solo un 53,6 % de exactitud global y un 73,9 % en pares de alto solapamiento. Durante el entrenamiento se suman sus log-probabilidades a los logits de GPT-2 para los tres tokens de etiqueta (`logits = logits_GPT2 + log p_bias`) y se calcula la entropia cruzada sobre la prediccion combinada; en inferencia el clasificador de sesgo no se usa. Los hiperparametros son AdamW con weight decay 0,01, learning rate 2e-5 con 500 pasos de calentamiento y decaimiento lineal, batch de 16, recorte de gradiente 1,0, autocast bf16 con pesos fp32, una epoca (24.432 pasos) y perdida media combinada de 0,44. El checkpoint se elige cada 3.000 pasos por la media de exactitud en XNLI dev y en el conjunto dificil; el mejor fue el ultimo paso.

## Capacidades

- Clasificacion de inferencia de lenguaje natural en tres clases: implicacion, contradiccion y neutralidad.
- Prediccion mediante generacion de un unico token de etiqueta (`0`, `1`, `2`) a partir de un prompt con formato fijo.
- Mayor robustez ante el atajo de solapamiento lexico que un ajuste fino convencional, gracias al entrenamiento con PoE.
- Capacidad de manejar casos dificiles con verbos de creencia ("believes that"), cambios de cuantificador ("at least" frente a "exactly") y reordenaciones de quien hace que.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles (aunque se entreno con MultiNLI en ingles y se evalua en XNLI ingles).
- No es un modelo generativo de proposito general: su uso previsto es la clasificacion de pares.

## Casos de uso

- Moderacion de afirmaciones y verificacion de consistencia: dado un texto fuente y una afirmacion derivada, el modelo clasifica si la afirmacion se sigue de la fuente, la contradice o es neutral; util en pipelines de fact-checking asistido por humanos.
- Deteccion de contradicciones en documentacion tecnica: comparar pares de fragmentos de manuales o especificaciones para senalar inconsistencias antes de publicar.
- Evaluacion de resumenes automaticos: usar el par (documento original, frase del resumen) como premisa e hipotesis para medir fidelidad factual a nivel de frase.
- Control de calidad en atencion al cliente: comprobar que la respuesta propuesta por otro sistema no contradice la politica o el contexto recuperado, usando NLI como filtro de seguridad.
- Generacion aumentada por recuperacion (RAG) con filtro de fidelidad: verificar que cada afirmacion de la respuesta esta implicada por los documentos recuperados antes de mostrarla al usuario.
- Investigacion sobre sesgos en NLP: el modelo y su contrapartida sin debiasing sirven como caso controlado para estudiar el atajo de solapamiento lexico; los ficheros `training_progress.json` y `results.json` facilitan la reproducibilidad.
- Docencia y practicas de implementacion: ejemplo completo de GPT-2 en PyTorch con carga de `state_dict`, util para asignaturas de NLP y para entender el esquema Product of Experts.

## Benchmarks y rendimiento

| Split | Ejemplos | GPT-2 XL PoE | GPT-2 XL ajuste fino plano (referencia del autor) |
|---|---|---|---|
| XNLI ingles dev | 2.490 | 87,03 % | no disponible |
| XNLI ingles test | 5.010 | 87,03 % | 87,78 % |
| Conjunto dificil reservado (MultiNLI alto solapamiento, balanceado) | 1.800 | 83,39 % | no disponible |
| Test set de la clase Build-it-Break-it (Kaggle) | 298 | 71,14 % | 65,44 % |

El clasificador de sesgo por si solo alcanza un 53,6 % de exactitud global y un 73,9 % en pares de alto solapamiento. El modelo PoE cede 0,75 puntos en XNLI test frente al ajuste fino plano, pero gana 5,7 puntos en el test de la clase, lo que refleja el objetivo del debiasing: sacrificar algo de rendimiento en el dominio de entrenamiento para generalizar mejor ante atajos.

## Requisitos de hardware

- VRAM estimada: unos 6,5 GB en fp32 (cifra indicada por el autor); aproximadamente 3,3 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 8 GB para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 solo si se necesita throughput alto en lote.
- Cabe en GPU de consumo: si, en fp16 o bf16 desde una RTX 3060 Ti en adelante; en fp32 requiere 8 GB o mas.
- Opciones de despliegue: no hay soporte nativo en vLLM, TGI, llama.cpp ni Ollama, porque los pesos son un `state_dict` propio y no un checkpoint de `transformers`. El despliegue requiere cargar `model.py`, `config.py` y `utils.py` del repositorio y servir el modelo con un wrapper propio (por ejemplo, FastAPI o TorchServe).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | XNLI test (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 XL NLI SUTD PoE (este modelo) | 1.500 M | no disponible (base 1.024) | 87,03 % | MIT | Hugging Face, requiere codigo propio |
| GPT-2 XL NLI SUTD debiased | 1.500 M | no disponible (base 1.024) | no disponible | no disponible | Hugging Face (mismo autor) |
| GPT-2 XL ajuste fino plano (referencia del autor) | 1.500 M | no disponible (base 1.024) | 87,78 % | no disponible | no disponible como checkpoint publico |
| Modelos NLI basados en BERT/RoBERTa | 110-355 M | 512 | no disponible en la informacion | variable | amplia en Hugging Face |

La comparativa con modelos NLI de la familia BERT o RoBERTa no puede completarse con datos de la informacion proporcionada; sus cifras en XNLI no se han verificado aqui y no se incluyen para no inventar numeros.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas, aunque el corpus XNLI sea multilingue.
- Formato de entrada rigido: el prompt debe seguir exactamente `Premise: ...\nHypothesis: ...\nLabel:`; desviarse degrada la prediccion.
- No es un checkpoint de `transformers`: cargarlo exige el codigo del autor y un `state_dict`; no funciona con `AutoModelForSequenceClassification` ni con herramientas estandar de despliegue.
- Riesgo de alucinacion: al formularse como prediccion del siguiente token, el modelo podria generar tokens fuera de las etiquetas si se le da un prompt mal formado; conviene restringir la decodificacion a los tres tokens de etiqueta.
- Sesgos residuales: el debiasing reduce el atajo de solapamiento lexico, pero no lo elimina; el modelo puede seguir fallando en casos con negaciones complejas o cuantificadores sutiles.
- Entrenado unicamente con MultiNLI: el dominio y el estilo de los pares de entrenamiento condicionan su generalizacion; el rendimiento en el test de la clase (71,14 %) es notablemente inferior al de XNLI (87,03 %).
- Licencia MIT: permite uso comercial, pero no hay garantias del autor ni auditoria externa del modelo.
- Modelo academico con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akirayasha/gpt2-xl-nli-sutd-poe
- Version debiased por reponderacion de ejemplos: https://huggingface.co/Akirayasha/gpt2-xl-nli-sutd-debiased
- Baseline GPT-2 small: https://huggingface.co/Akirayasha/gpt2-nli-sutd-baseline
- Variante GPT-2 small lr 2e-5: https://huggingface.co/Akirayasha/gpt2-nli-sutd-lr2e-5
- Variante GPT-2 small bs16 lr1e-4: https://huggingface.co/Akirayasha/gpt2-nli-sutd-bs16_lr1e-4
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Referencia Product of Experts (Clark et al. 2019): https://arxiv.org/abs/1902.02918
- Referencia de debiasing en NLI (He et al. 2019): https://arxiv.org/abs/1903.00543

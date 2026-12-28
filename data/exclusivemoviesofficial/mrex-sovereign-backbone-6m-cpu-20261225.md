# ExclusiveMoviesOfficial/mrex-sovereign-backbone-6m-cpu-20261225

## Resumen

`mrex-sovereign-backbone-6m-cpu-20261225` es un modelo de lenguaje de pequeno tamano (6,6 millones de parametros) desarrollado por ExclusiveMoviesOfficial bajo una licencia propietaria de EXCLUSIVE MOVIES LTD. Se trata de un backbone autoregresivo de tipo decoder-only entrenado desde cero sobre texto en arabe mediante prediccion del siguiente token, con un vocabulario de 8.738 tokens, 4 capas y 8 cabezas de atencion. No es un modelo conversacional: sus cabezas de clasificacion no estan entrenadas y permanecen en sus valores iniciales.

Su relevancia no radica tanto en su rendimiento como en su funcion de demostracion: el autor publica una trazabilidad completa del entrenamiento (hashes SHA-256 del corpus y de los checkpoints, recetas, curvas de perdida y recibos de reproducibilidad) ejecutado integramente en CPU en un equipo con 2 GB de RAM, en 101 segundos para 200 pasos. La model card documenta tres ejecuciones (200, 210 y 1.000 pasos) midiendo bits por caracter (bpc) sobre una porcion retenida del corpus.

El propio autor advierte que el bpc de 0,0244 alcanzado tras 1.000 pasos indica memorizacion del corpus, ya que la porcion "retenida" del 2 % procede del mismo fichero, y que la metrica de clasificacion (accuracy 0,0312 frente a un baseline de mayoria de 0,7771) esta por debajo de un predictor constante. Es, por tanto, una pieza de investigacion de infraestructura de entrenamiento, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo decoder-only (preset `small` de SovereignArabicLLM) |
| Parametros totales | 6.641.964 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de secuencia usada en entrenamiento; no se declara ventana mayor) |
| Tipos de cuantizacion | No disponible (pesos en precision nativa PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Arabe (corpus de entrenamiento en texto arabe); no se detallan dialectos |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd` (`license: other`) |
| Formato de pesos | Checkpoint PyTorch (`backbone.pt`, `backbone-210steps.pt`, `backbone-1000steps.pt`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only con 6.641.964 parametros, vocabulario de 8.738 tokens, 4 capas y 8 cabezas de atencion. Fue entrenado con un trainer propio del autor (`exclusivemoviess-ai-core/benchmarks/mrex-bench/train/train_sslm.py`), recuperado de un notebook privado de Kaggle y fijado archivo por archivo en un `RUN-RECORD.md`. El objetivo de entrenamiento es prediccion del siguiente token en modo autosupervisado sobre texto arabe real. Las cabezas de clasificacion existen en la arquitectura pero no fueron entrenadas y estan en sus valores iniciales.

El corpus es un unico `train.txt` con SHA-256 `155e5191c50938980cb8d0bc900fae9d60543552e3f03084a30ceeb459ec7f5f`: 1.529.190 caracteres leidos, 1.498.606 para entrenamiento y 30.584 retenidos (2 %). La receta: batch 8, secuencia 128, AdamW con lr 3e-4 y warmup de 100 pasos, grad clip 1.0, semilla 13, ejecutado en CPU en un equipo de 2 GB. La primera ejecucion de 200 pasos tardo 101,0 s y redujo el bpc retenido de 2,3114 a 1,1844 (-48,8 %); la curva de perdida fue 9,1323 (paso 1) -> 8,4548 (50) -> 7,6051 (100) -> 5,7953 (150) -> 4,1625 (200). La segunda ejecucion de 210 pasos (108,1 s) alcanzo bpc 1,1126 y es comparable, no acumulativa, porque el trainer original carece de bandera de reanudacion.

Para la tercera ejecucion se escribio `train_sslm_resume.py`, que guarda y restaura el modelo, el estado de AdamW, el estado de `random.Random` y el contador de pasos, con un autotest que demuestra que 20 pasos ininterrumpidos producen pesos identicos bit a bit a 10 + 10 con una parada intermedia. Con este mecanismo se ejecutaron 1.000 pasos en cinco llamadas, obteniendo bpc retenido de 0,3452 (400), 0,0698 (600), 0,0322 (800) y 0,0244 (1.000). El propio autor advierte que esa cifra refleja memorizacion del corpus y no generalizacion.

## Capacidades

- Prediccion del siguiente token sobre texto arabe (modelo de lenguaje base).
- Capacidad de modelado estadistico de texto arabe adquirida tras 200-1.000 pasos sobre 1,5 millones de caracteres.
- No dispone de cabezas de clasificacion entrenadas: la evaluacion en `arsarcasm-v2` arroja accuracy 0,0312, por debajo del baseline de mayoria (0,7771).
- No es un modelo de chat; no hay formato de conversacion ni plantilla documentada.
- No tiene soporte documentado de tool calling, function calling ni agentes.
- No tiene modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues: solo se declara corpus en arabe; no hay evaluacion por dialectos ni otras lenguas.
- Salida de 31 indices de etiqueta distintos en la evaluacion de clasificacion, sin correlacion aparente con las clases objetivo.

## Casos de uso

- Demostracion de reproducibilidad de infraestructura de entrenamiento: el caso de uso principal es verificar que el trainer propio ejecuta de extremo a extremo en una caja de CPU de 2 GB con trazas de hash y recibos completos; sirve como prueba de concepto en pipelines de auditoria de entrenamiento.
- Validacion de mecanismos de reanudacion (resume): `train_sslm_resume.py` y su autotest (20 pasos frente a 10+10 con pesos identicos bit a bit) permiten usar el modelo como banco de pruebas para validar checkpoints incrementales antes de escalar a modelos mayores.
- Experimentos de tokenizacion y modelado de caracteres en arabe: con 8.738 tokens de vocabulario y bpc como instrumento de medida, puede emplearse como testbed para comparar tokenizadores sobre corpus arabes pequenos.
- Desarrollo de pipelines de evaluacion de bits por caracter: la pareja modelo + instrumento de bpc permite calibrar perplejidad y detectar memorizacion frente a generalizacion antes de lanzar entrenamientos mayores.
- Pruebas de integracion de librerias PyTorch en entornos sin GPU: al cargar en CPU con un checkpoint de 26,6 MB, es util para comprobar carga de pesos, serializacion y compatibilidad de versiones en CI.
- Pruebas de deteccion de sesgos y de comportamiento en clasificacion no entrenada: la evaluacion en `arsarcasm-v2` (accuracy 0,0312 frente a baseline 0,7771) sirve como caso de estudio de lo que ocurre cuando se evalua una cabeza sin entrenar.

## Benchmarks y rendimiento

| Ejecucion | Pasos | bpc retenido antes | bpc retenido despues | Tiempo (CPU 2 GB) | Checkpoint (bytes) |
|---|---|---|---|---|---|
| Run 1 | 200 | 2,3114 | 1,1844 (-48,8 %) | 101,0 s | 26.597.649 |
| Run 2 | 210 | 2,3114 | 1,1126 | 108,1 s | 26.597.649 |
| Run 3 (resume) | 1.000 | 2,3114 | 0,0244 | No disponible | 26.596.945 |

Curvas de perdida:
- Run 1: 9,1323 (1) -> 8,4548 (50) -> 7,6051 (100) -> 5,7953 (150) -> 4,1625 (200).
- Run 2: 9,1323 -> 7,9118 (70) -> 6,4122 (140) -> 4,1406 (210).
- Run 3: bpc 1,1844 (200), 0,3452 (400), 0,0698 (600), 0,0322 (800), 0,0244 (1.000).

Evaluacion en clasificacion (`arsarcasm-v2/testing_data.csv`, primeras 1.216 filas con dialecto mapeable):

| Metrica | Modelo | Baseline mayoria |
|---|---|---|
| Accuracy | 0,0312 | 0,7771 |
| Macro-F1 (clases soportadas) | 0,0543 | No disponible |
| Indices de etiqueta emitidos | 31 | No disponible |

Desglose por clase (soporte / recall / F1): `msa` 945 / 0,022 / 0,043; `egyptian` 130 / 0,023 / 0,039; `gulf` 121 / 0,116 / 0,08; `levantine` 19 / 0,0 / 0,0; `maghrebi` 1 / 0,0 / 0,0. Delta de accuracy frente al baseline: -0,7459.

No hay comparaciones con modelos como MMLU, HumanEval o GSM8K: el unico instrumento publicado es el bpc retenido y la evaluacion de clasificacion descrita.

## Requisitos de hardware

- VRAM/GPU: no se requiere GPU. El entrenamiento se ejecuto integramente en CPU en un equipo con 2,0 GB de RAM.
- Checkpoint de 26,6 MB: cabe holgadamente en cualquier equipo, incluso en Raspberry Pi o portatiles de gama baja.
- GPUs recomendadas: no aplica; cualquier CPU moderno es suficiente. En GPU (RTX 4090, A100, H100) el modelo queda subutilizado.
- Despliegue: carga directa con PyTorch (`torch.load`). No se publican formatos GGUF, ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 101 s para 200 pasos (batch 8, secuencia 128) en CPU de 2 GB equivalen a ~0,5 s por paso de entrenamiento; no se documenta latencia de inferencia.
- Throughput: no disponible para inferencia.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la informacion proporcionada; el autor no incluye referencias a modelos competidores en la model card. A modo orientativo, la categoria (modelos base pequenos en arabe) incluiria alternativas del orden de 100M-1B como AraBERT, CAMeLBERT o Jais, pero no hay datos en la informacion disponible para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `mrex-sovereign-backbone-6m-cpu-20261225` | 6,64 M | 128 | Propietaria | Publicado, 0 descargas |
| Alternativas arabes de ~100M-1B | No disponible | No disponible | No disponible | No evaluadas en esta ficha |

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: el propio autor lo describe como "una demostracion de que el trainer funciona", no un modelo terminado.
- Cabeza de clasificacion sin entrenar: la accuracy de 0,0312 en `arsarcasm-v2` es inferior a predecir siempre la clase mayoritaria (0,7771). Cualquier uso de clasificacion requiere reentrenar la cabeza.
- Memorizacion: el bpc de 0,0244 tras 1.000 pasos indica memorizacion del corpus; la porcion retenida del 2 % procede del mismo fichero y no es un conjunto de test independiente.
- Contexto muy limitado: solo se ha entrenado con secuencias de 128 tokens.
- Corpus diminuto: 1,5 millones de caracteres; la generalizacion a texto arabe en produccion no esta acreditada.
- Sin idiomas adicionales documentados ni evaluacion dialectal; el autor declara explicitamente que no emite afirmaciones sobre dialectos, sentimiento o cumplimiento normativo.
- Sin modelo conversacional ni plantilla de chat; no apto para atencion al cliente ni generacion de codigo sin etapas adicionales.
- Licencia propietaria `proprietary-exclusive-movies-ltd`: uso comercial restringido y sujeto a los terminos de EXCLUSIVE MOVIES LTD; los pesos y la model card son propiedad de esa empresa.
- Riesgo de alucinacion inherente a un modelo base entrenado apenas 1.000 pasos sobre 1,5 M de caracteres.
- Un solo run reproducible con semilla 13; no hay evaluacion de estabilidad entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-backbone-6m-cpu-20261225
- Model card del autor (contenido de referencia): https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-backbone-6m-cpu-20261225/raw/main/README.md
- Repositorio de entrenamiento referenciado en la model card: `exclusivemoviess-ai-core/benchmarks/mrex-bench/train/train_sslm.py` (sin URL publica proporcionada)
- Notebook privado de origen: `mrexai/mrex-gpu-probe` v6 (sin URL publica proporcionada)
- Recibos de reproducibilidad mencionados: `repro/receipt_20261225.json`, `repro/receipt_1000steps_20261225.json` (sin URL publica proporcionada)
- Dataset de evaluacion mencionado: `arsarcasm-v2/testing_data.csv` (sin URL publica proporcionada)

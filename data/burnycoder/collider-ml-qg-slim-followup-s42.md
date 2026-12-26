# BurnyCoder/collider-ml-qg-slim-followup-s42

## Resumen

`BurnyCoder/collider-ml-qg-slim-followup-s42` es un clasificador neuronal experimental para etiquetado de jets (jet tagging) en fisica de colisionadores, concretamente para distinguir jets de quark ligero (etiqueta 1) frente a jets de gluon (etiqueta 0). Lo publica el autor independiente Libor "Burny" Burian (Hypercurious Lab) como parte de su coleccion "collider-physics ML hillclimbing", y es un ajuste local desde cero de la arquitectura L-GATr-slim descrita en el articulo arXiv:2512.17011.

El modelo es deliberadamente pequeno: 2.014.786 parametros entrenables (2.031.202 totales), entrenado con entropia cruzada, semilla 42 y 100.000 actualizaciones de optimizador sobre una muestra de Pythia 8.226 dividida localmente por ficheros. La entrada son hasta 128 constituyentes por jet con momentos adimensionales, categoria de particula y carga, mas vectores fijos de haz y tiempo; la salida son dos logits que se normalizan con softmax.

Su relevancia es metodologica mas que de producto: se trata de un baseline de anchura comparable ("same-width") frente a la configuracion previa M4a, con comparaciones emparejadas y evidencia de reproducibilidad publicada. El mejor paso fue el 95.000, con AUC de validacion 0,913104 sobre los primeros 64.000 jets de validacion. En 200.000 jets Pythia alcanza AUC 0,914699 y en 200.000 jets Herwig 0,809370.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (Lorentz-equivariant Graph Attention Transformer, segun arXiv:2512.17011) |
| Parametros totales | 2.031.202 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; la entrada es un conjunto de hasta 128 constituyentes por jet |
| Tipos de cuantizacion | no disponible; pesos en PyTorch (`model_weights.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la model card; el material derivado de jets se declara adaptado de Komiske, Metodiev y Thaler y de Pathak et al. bajo CC BY 4.0 |
| Formato de pesos | PyTorch state dict (`model_weights.pt`), acompanado de `config.yaml`, `fit.json` y `examples.json` |

Datos adicionales: SHA-256 de `model_weights.pt` = `758d5316e08624c40fa1e75be82173d0df52f02539d9f324aa15742faa87ddad`; tamano del repositorio 0,0 GB; 124 descargas y 0 likes en el momento de la ficha; creado el 2026-12-23 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

La red corresponde a la arquitectura L-GATr-slim, una variante de Graph Attention Transformer con simetria de Lorentz aplicada a conjuntos de constituyentes de jet. El modelo consume hasta 128 constituyentes por jet con momentos sin masa, categoria de particula y carga, junto con vectores fijos de haz y de tiempo, y produce dos logits (gluon frente a quark). Las probabilidades en bruto se obtienen con softmax y las puntuaciones de quark se ordenan restando el primer logit al segundo.

El entrenamiento se hizo desde cero con entropia cruzada, semilla 42 y 100.000 actualizaciones de optimizador sobre una muestra de Pythia 8.226 de sabor ligero, dividida localmente por ficheros. El paso 95.000 maximizo el AUC de validacion (0,913104) sobre los primeros 64.000 jets de validacion. El autor advierte de que un reinicio de la aplicacion interrumpio el entrenamiento antes de la primera validacion, con ultimo paso registrado 2.400 tras 392,91 segundos de entrenamiento; al reproducir desde la inicializacion coincidieron los 9 campos comprobados en las 13 entradas de log a la precision registrada, y ese tiempo interrumpido es adicional. No se distribuye estado de optimizador.

## Capacidades

- Clasificacion binaria de jets en dos clases: gluon (0) y quark (1), etiquetadas por simulacion.
- Salida de dos logits y probabilidad de quark derivada mediante softmax.
- Procesamiento de conjuntos de hasta 128 constituyentes por jet con caracteristicas cinematicas, categoria de particula, carga y vectores de haz y tiempo.
- Equivariancia de Lorentz integrada en la arquitectura (L-GATr).
- Evaluacion con metricas de calibracion y eficiencia: AUC, NLL, NLL con temperatura, R50, R30, Brier, ECE y ECE con temperatura.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, vision, audio, tool calling, function calling ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Estudios de simulacion de QCD en colisionadores: usar el modelo como baseline rapido para comparar arquitecturas de jet tagging con anchura de red controlada, aprovechando que se publican intervalos de reajuste emparejados y evidencia de reproducibilidad.
- Evaluacion de transferencia entre generadores: entrenado con Pythia, puede medirse en muestras de Herwig para cuantificar la degradacion por cambio de generador (AUC 0,914699 en Pythia frente a 0,809370 en Herwig), un caso de uso tipico en validacion de robustez de clasificadores.
- Analisis de calibracion de probabilidades: al proporcionar NLL, Brier y ECE con y sin temperatura, sirve para estudiar tecnicas de calibracion de clasificadores fisicos antes de integrarlos en pipelines de analisis.
- Docencia y formacion en ML para fisica de altas energias: con 2 millones de parametros, pesos en PyTorch y estado del optimizador omitido, es un ejemplo reproducible y ligero para ilustrar redes equivariantes y evaluacion estadistica rigurosa.
- Control de calidad de pipelines de simulacion: utilizar las tablas de ejemplos de validacion (recuento de constituyentes, masa en GeV, P(quark) por fila) como comprobacion de regresion tras cambios en la definicion de entradas o en el preprocesado.
- Prototipado de seleccion de eventos en estudios de sensibilidad: aunque no valida su aplicacion a datos reales, permite explorar el efecto de priors de clase, seleccion de eventos y respuesta del detector sobre el rendimiento antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200.000 jets por generador. En la comparativa, "M4a" es la extension del autor y "Slim" es este modelo. Las cifras de T son los parametros de temperatura empleados en NLL(T) y ECE(T); los intervalos entre corchetes son intervalos puntuales del 95 % por remuestreo para clasificadores fijos, y excluyen incertidumbre de entrenamiento y de simulacion.

| Pythia | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M4a | 0,843015 | 0,914528 | 0,370976 | 0,370205 | 41,88 | 105,15 | 1,078389 | 0,114686 | 0,011986 | 0,003101 |
| Slim | 0,843090 | 0,914699 | 0,370019 | 0,369864 | 42,00 | 109,29 | 1,039211 | 0,114503 | 0,006288 | 0,002675 |

| Herwig | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M4a | 0,713760 | 0,809190 | 0,610429 | 0,596302 | 12,92 | 39,11 | 1,078389 | 0,200418 | 0,102902 | 0,091409 |
| Slim | 0,713100 | 0,809370 | 0,603566 | 0,596615 | 12,93 | 39,79 | 1,039211 | 0,199314 | 0,098744 | 0,092838 |

Diferencias reportadas: en 200.000 jets Pythia, M4a menos Slim fue +0,000957 [+0,000538, +0,001411] nats por jet, contradiciendo la prediccion direccional pero favoreciendo a Slim en ambos extremos. Aplicando los mismos pesos de M4a a 200.000 jets Herwig, la perdida en bruto cambio +0,239453 [+0,234955, +0,243910] nats respecto a Pythia, lo que si coincide con la prediccion direccional. En Herwig, M4a menos Slim fue +0,006863 [+0,006260, +0,007466] nats, y el cambio en esa brecha fue +0,005906 [+0,005161, +0,006631] nats.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 2.031.202 parametros, los pesos en precision completa ocupan del orden de 8 MB (menos si se guardan en precision reducida), por lo que el coste dominante es el grafo de computo de hasta 128 constituyentes por jet y el tamano del lote, no el numero de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada. El tamano del modelo permite ejecutarlo con holgura en cualquier GPU consumer moderna; tambien es viable en CPU para inferencia por lotes pequenos, aunque el rendimiento no se ha publicado.
- Cabe en GPU consumer: si, por numero de parametros; la memoria real dependera del tamano de lote y de la implementacion de atencion sobre el grafo.
- Opciones de despliegue: no se documentan servidores de inferencia tipo vLLM, TGI u Ollama, ni formatos GGUF. La restauracion prevista es cargar `model_weights.pt` junto con `config.yaml` usando la implementacion de entrenamiento del repositorio del autor, con carga estricta del state dict.
- Latencia y throughput: no disponibles. Solo se conocen 392,91 segundos de entrenamiento hasta el paso 2.400 en el episodio interrumpido, dato que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (AUC Pythia / Herwig) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slim (este modelo) | 2.014.786 entrenables (2.031.202 totales) | Hasta 128 constituyentes por jet | 0,914699 / 0,809370 | no disponible | Hugging Face, 124 descargas |
| M4a (extension del mismo autor) | no disponible (anchura comparable segun la model card) | Hasta 128 constituyentes por jet | 0,914528 / 0,809190 | no disponible | Repositorio del autor, no se indica publicacion en Hugging Face |
| L-GATr-slim original (upstream Heidelberg HEPML) | no disponible | Conjuntos de constituyentes | no disponible en la informacion | no disponible | GitHub `heidelberg-hepml/lgatr` |

No hay datos publicados en la informacion disponible para comparar con otros clasificadores de jet tagging de la literatura.

## Limitaciones y advertencias

- Modelo destinado exclusivamente a estudios de simulacion; no se ha validado su aplicacion a datos reales.
- Las etiquetas de gluon y quark provienen de la simulacion, no de observaciones.
- El rendimiento depende de los priors de clase, la seleccion de eventos, el generador, la definicion de entradas y la respuesta del detector.
- Una sola semilla (42) no permite medir la variabilidad del entrenamiento.
- Los resultados de test de Pythia para M4a ya eran conocidos antes de este estudio, lo que introduce un riesgo de sesgo de seleccion metodologica.
- La perdida observada en Pythia favorece a Slim en contra de la prediccion direccional del estudio; el autor lo senala explicitamente.
- Los intervalos publicados son puntuales y por remuestreo para clasificadores fijos: excluyen la incertidumbre de entrenamiento y de simulacion.
- Degradacion notable al cambiar de generador: la perdida en bruto sube +0,239453 nats en Herwig frente a Pythia y el AUC cae de 0,914699 a 0,809370.
- Licencia del modelo no indicada en la model card: debe consultarse con el autor antes de cualquier uso, incluido el academico, y tenerse en cuenta que el material derivado de jets se declara bajo CC BY 4.0 con atribucion a Komiske, Metodiev y Thaler y a Pathak, Komiske, Metodiev y Schwartz.
- No se distribuye estado del optimizador, por lo que no es posible reanudar el entrenamiento original de forma exacta.
- La evidencia de reproducibilidad cubre una unica inicializacion y un episodio de recuperacion tras reinicio.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K ni usarse para tareas de texto, codigo o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-qg-slim-followup-s42
- Coleccion del autor: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Estudio y repositorio: https://github.com/BurnyCoder/collider-physics-machine-learning
- Revision independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Metodo y resultados del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Reproducibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Evidencia de recuperacion tras reinicio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-precheckpoint.md
- Lecturas emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/paired-readouts.md
- Implementacion de entrenamiento (commit fijado): https://github.com/BurnyCoder/collider-physics-machine-learning/tree/bc10096241620177e6103325a7f476c589f97310
- Articulo de la arquitectura original: https://arxiv.org/abs/2512.17011
- Repositorio upstream L-GATr: https://github.com/heidelberg-hepml/lgatr
- Pythia 8.226: https://doi.org/10.5281/zenodo.3164691
- Material de jets de Komiske, Metodiev y Thaler: https://doi.org/10.5281/zenodo.3164691
- Material de jets de Pathak, Komiske, Metodiev y Schwartz: https://doi.org/10.5281/zenodo.3066475
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

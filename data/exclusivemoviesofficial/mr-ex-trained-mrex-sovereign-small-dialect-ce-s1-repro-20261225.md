# ExclusiveMoviesOfficial/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-repro-20261225

## Resumen

MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-repro-20261225 es una reproduccion del modelo ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1, publicada por el mismo autor (ExclusiveMoviesOfficial) el 25 de diciembre de 2026. Se trata de un clasificador de dialectos arabigos de escala minima (6.638.481 parametros) entrenado sobre el corpus ArSarcasm-v2 (tweets en arabe, licencia MIT) para predecir cinco clases dialectales: msa (arabe estandar moderno), egypt, gulf, levant y magreb.

El modelo es un transformer compacto con vocabulario de 8.738 tokens, dimension de embedding 256, 4 capas, 8 cabezas de atencion y longitud de secuencia 64. Sustituye la cabeza dialectal de 32 clases del modulo original por una de 5 clases. Su proposito principal es la identificacion de dialecto arabe en texto corto (tweets), aunque por su escala (6,6M parametros) funciona como artefacto de prueba de concepto mas que como clasificador desplegable.

La relevancia de esta ficha radica en que documenta una reproduccion independiente con mediciones propias (modo eval()) y las compara honestamente con las cifras de la tarjeta original. El mejor resultado en test es un macro-F1(3) de 0,40 y un macro-F1(5) de 0,24, con las clases gulf, levant y magreb en cero o casi cero: un resultado esperable dado que levant (47 filas) y magreb (2 filas) no tienen masa suficiente en el conjunto de test para ser medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SovereignArabicLLM, preset "small"), 4 capas, 8 cabezas, embedding 256, seq 64, cabeza dialectal de 5 clases |
| Parametros totales | 6.638.481 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en punto flotante) |
| Idiomas soportados | Arabe (dialectos: msa, egypt, gulf, levant, magreb); la tarjeta indica "no disponibles" en metadatos |
| Licencia | Propietaria: proprietary-exclusive-movies-ltd (pesos) / MIT (datos ArSarcasm-v2) |
| Formato de pesos | checkpoint.pt (diccionario PyTorch con model_state_dict, config, step, metrics); sha256 974f1501a08f2d248a6ddbfaa70df021f638d3bcbb06e315e04d726cc19dc0b4 |

## Arquitectura y entrenamiento

El modelo es una instancia de SovereignArabicLLM con el preset de tamano "small" y un tokenizador arabe de vocabulario 8.738. La configuracion es de 4 capas transformer, 8 cabezas de atencion, dimension de embedding 256 y longitud de secuencia maxima de 64 tokens. Sobre el tronco se anade una cabeza de clasificacion dialectal (dialect_head) de 5 salidas, que sustituye a la de 32 salidas del modulo original; el cargador debe reconstruirla a partir del propio checkpoint porque el campo config no la describe.

El entrenamiento se realizo durante 4 epocas, con batch de 32, tasa de aprendizaje 0,001, funcion de perdida de entropia cruzada (`ce`), semilla 1, sobre CPU y con el corpus ArSarcasm-v2 (12.548 filas totales, particion de desarrollo estratificada del 10% con semilla 13). La receta se completa con weight decay 0,01, sin warmup y sin recorte de gradiente. La seleccion de epoca fue por macro-F1(3) en desarrollo: la epoca 4 (paso 1412) obtuvo el mejor valor (0,4948). Todas las mediciones se hicieron en modo eval(). El entorno fue torch 2.16.0+cpu con Python 3.12 y un nucleo de CPU; la tarjeta original se genero en torch 2.11 sobre Kaggle con cuatro nucleos, y el propio autor documenta una variacion de 0,04 entre ambos entornos con los mismos datos.

## Capacidades

- Clasificacion de dialecto arabe en textos cortos (tweets) en cinco clases: msa, egypt, gulf, levant y magreb.
- Generacion de logits y predicciones de clase por token/ejemplo; el uso es de inferencia de clasificacion, no de generacion de texto libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada al arabe en sus distintas variedades; no se documentan otros idiomas.
- Capacidad analitica limitada por la ventana de contexto de 64 tokens, adecuada solo para frases o fragmentos muy cortos.

## Casos de uso

- Experimentacion academica con clasificacion de dialectos: el modelo sirve como linea base de 6,6M parametros para comparar tecnicas de fine-tuning o cambios de cabeza en tareas de dialect identification sobre tweets arabes.
- Validacion de pipelines de datos arabes: usar la prediccion dialectal para etiquetar o auditar automaticamente lotes pequenos de tweets y verificar la distribucion dialectal de un corpus antes de entrenar un modelo mayor.
- Pruebas unitarias y de regresion de infraestructura: el checkpoint y su receta reproducible permiten testear cargadores, conversores y servidores de inferencia con un artefacto minimo que cabe en cualquier maquina.
- Docencia y formacion en NLP: ilustra de forma compacta el ciclo completo de fine-tuning supervisado (tokenizador, configuracion, particion estratificada, seleccion por metrica de desarrollo y evaluacion en test).
- Analisis de sesgo y calibrate de clasificadores: sirve para estudiar desbalance de clases y comportamiento de macro-F1 frente a accuracy en corpus con clases de 2 a 2.323 ejemplos.
- Prototipado de filtrado dialectal en redes sociales: para escenarios de investigacion con volumen bajo y textos muy cortos, permite separar arabe estandar de variedades egipcia o del golfo con precision limitada (F1 de 0,29 y 0,13 en las clases medidas).

## Benchmarks y rendimiento

Los datos proceden de la reproduccion publicada en la tarjeta (entorno torch 2.16.0+cpu, modo eval) y de las cifras que el autor cita de la tarjeta original de 2026-12-16.

| Metrica | Esta reproduccion (2026-12-25) | Tarjeta original (2026-12-16) |
|---|---|---|
| macro-F1(3) antes del entrenamiento (dev, init aleatoria) | 0,2481 | 0,1639 |
| macro-F1(5) antes del entrenamiento (dev, init aleatoria) | 0,1593 | 0,1197 |
| macro-F1(3) tras entrenamiento (test, epoca seleccionada) | 0,4000 | 0,3380 |
| macro-F1(5) tras entrenamiento (test, epoca seleccionada) | 0,2400 | 0,2028 |
| Epoca y paso seleccionados | 4 / 1412 | 3 / 1059 |

Desglose por clase en test (3.000 filas), reproduccion frente a tarjeta:

| Clase | Filas en test | F1 (reproduccion) | F1 (tarjeta) |
|---|---|---|---|
| msa | 2.323 | 0,7767 | 0,7434 |
| egypt | 306 | 0,2904 | 0,2705 |
| gulf | 322 | 0,1330 | 0,0000 |
| levant | 47 | 0,0000 | 0,0000 |
| magreb | 2 | 0,0000 | 0,0000 |

Curva de desarrollo de la reproduccion:

| Epoca | Paso | Loss | Dev macro-F1(3) | Dev macro-F1(5) | Dev loss |
|---|---|---|---|---|---|
| 1 | 353 | 0,8429 | 0,4294 | 0,2576 | 0,8287 |
| 2 | 706 | 1,3212 | 0,4223 | 0,2534 | 0,8575 |
| 3 | 1059 | 0,5807 | 0,4151 | 0,2491 | 0,8912 |
| 4 | 1412 | 0,8058 | 0,4948 | 0,2969 | 1,0091 |

El propio autor advierte que las cifras "antes" no son comparables entre entornos (dependen del flujo de inicializacion) y que levant (47 filas) y magreb (2 filas) no constituyen mediciones validas: un cero con dos ejemplos no es una puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 26.580.341 bytes (unos 25,3 MiB); con 6,6M parametros en punto flotante de 32 bits el modelo requiere menos de 30 MB de memoria mas el coste de activaciones de secuencia 64, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: innecesaria; el entrenamiento y la evaluacion documentados se ejecutaron en CPU (un nucleo, torch 2.16.0+cpu). Cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU antigua es suficiente.
- Cabe en GPU consumer: si, en todas, con uso de memoria despreciable.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el unico formato publicado es un checkpoint PyTorch (`checkpoint.pt`) que requiere el paquete `sovereign_arabic_llm` y reconstruir la cabeza dialectal de 5 clases al cargar.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de resultados comparativos con otros modelos dentro de la informacion proporcionada. La tarjeta solo compara la reproduccion consigo misma y con la tarjeta original del mismo autor. Se puede indicar estructuralmente que existen clasificadores de dialecto arabe basados en transformers preentrenados (como variantes de MARBERT, CAMeLBERT o AraBERT) de escala muy superior (cientos de millones de parametros), pero no se han publicado cifras de comparacion en la informacion disponible, por lo que no se incluyen numeros.

## Limitaciones y advertencias

- El autor califica explicitamente el artefacto como "smoke-scale": 6,6M parametros no constituyen un clasificador de dialecto desplegable en produccion.
- El rendimiento depende casi por completo de la clase msa (F1 0,7767); egypt se queda en 0,2904 y gulf en 0,1330.
- levant (47 filas en test) y magreb (2 filas) no son medibles; no deben interpretarse sus ceros como rendimiento real.
- Entrenado exclusivamente con ArSarcasm-v2, sobre tweets: no hay garantia de generalizacion a otros dominios, registros formales ni textos mas largos que 64 tokens.
- Las 3.000 filas de test no son un corpus independiente, sino la particion que distribuye ArSarcasm-v2; una evaluacion independiente requeriria otro corpus.
- La particion de desarrollo difiere en una fila respecto a la tarjeta original (1.255 frente a 1.254 filas), consecuencia de una implementacion de split distinta.
- La tarjeta original no declara tres hiperparametros de la receta (weight decay, warmup, gradient clipping); esta reproduccion eligio y registro weight decay 0,01, sin warmup y sin clipping.
- Las cifras previas al entrenamiento no son comparables entre entornos por depender de la inicializacion aleatoria.
- Licencia propietaria (proprietary-exclusive-movies-ltd) sobre los pesos: el uso comercial no esta permitido sin autorizacion expresa del titular; los datos de entrenamiento son MIT.
- El cargador debe reconstruir la cabeza dialectal de 5 clases desde el checkpoint porque `config` no la describe; un `load_state_dict` con `strict=True` fallara si no se hace.
- Riesgo de sobreajuste a la distribucion de tweets y sesgos derivados del corpus ArSarcasm-v2 (anotacion subjetiva, ruido de redes sociales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-repro-20261225
- Tarjeta original citada (ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1): enlace no disponible en la informacion proporcionada
- Corpus ArSarcasm-v2 (MIT): enlace no disponible en la informacion proporcionada

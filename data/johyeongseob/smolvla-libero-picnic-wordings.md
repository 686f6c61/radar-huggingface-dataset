# johyeongseob/smolvla-libero-picnic-wordings

## Resumen

SmolVLA LIBERO, picnic wordings, es un ajuste fino del modelo vision-language-action `lerobot/smolvla_libero`, publicado por el usuario johyeongseob. El objetivo concreto del ajuste es que un robot de manipulacion tipo LIBERO-Object pueda recoger cuatro objetos de picnic (sopa de letras, queso crema, mantequilla y zumo de naranja) cuando se le pide con formulaciones linguisticas nuevas, no solo con la frase original con la que fue entrenado el modelo base. El modelo parte de SmolVLA, un VLA compacto presentado en el paper arXiv:2506.01844, y se distribuye con licencia Apache-2.0 en formato safetensors dentro de la libreria LeRobot.

La relevancia del trabajo es metodologica mas que de escala: el autor demuestra que con una sola demostracion por objeto (cuatro en total, aproximadamente 1,50 dolares de tiempo de GPU A100 alquilada) la tasa de exito con formulaciones ensenadas sube del 31% al 80%, y con formulaciones nunca vistas del 29% al 78%. Es un experimento de generalizacion linguistica en politica robotica, no un modelo de proposito general.

El repositorio pesa 5,4 GB e incluye varios checkpoints correspondientes a distintos numeros de demostraciones por objeto (N = 1, 3, 5, 10, 20, 40) y a distintos pasos de entrenamiento. El checkpoint publicado como modelo principal es `n1-s1000`, elegido en el paso 3000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), derivada de `lerobot/smolvla_libero` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso corre en CPU) |
| Idiomas soportados | no disponible; entrenado con instrucciones en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (whole model) de `lerobot/smolvla_libero`, que a su vez implementa la arquitectura SmolVLA descrita en arXiv:2506.01844: un modelo vision-language-action que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para producir comandos motores a partir de observaciones e instrucciones en lenguaje natural. No se dispone en la informacion proporcionada de detalles adicionales sobre el numero de parametros, la composicion del corpus multimodal o el contexto maximo.

El entrenamiento usa el dataset `lerobot/libero` (revision `a1aaacb`), tomando las primeras N demostraciones de cada uno de los cuatro objetos. Cada muestra se etiqueta de forma aleatoria con la frase original o con una de las formulaciones A-D. Se entrenan 3000 pasos con batch 32, learning rate 2,5e-5, 200 pasos de warmup, schedule coseno y semilla 1000. El checkpoint se selecciona entre los pasos 1000, 2000 y 3000 evaluando sobre los estados de validacion 10 a 14 con las formulaciones A-D. El coste computacional es de una A100 SXM de 80 GB, unos 28 GB de memoria y aproximadamente 48 minutos por ejecucion.

## Capacidades

- Control robotico de manipulacion: genera acciones para recoger un objeto y depositarlo en una cesta en el entorno LIBERO-Object.
- Seguimiento de instrucciones en lenguaje natural con generalizacion a formulaciones no vistas (parafrasis como "toss the {item} into the basket" o "the basket still needs the {item}").
- Percepcion visual integrada: consume observaciones del entorno simulado para condicionar la accion.
- Especializacion en cuatro objetos concretos: sopa de letras, queso crema, mantequilla y zumo de naranja.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; las instrucciones de entrenamiento y evaluacion estan en ingles.

## Casos de uso

- Investigacion en generalizacion linguistica de politicas roboticas: usar los distintos checkpoints (N = 1 a 40) para medir como escala la tasa de exito con parafrasis ensenadas y no ensenadas, replicando las curvas publicadas por el autor.
- Reproduccion de experimentos con LeRobot: el repositorio incluye instrucciones para lanzar `eval/rollout.py` con LeRobot 0.6.1 y los extras `smolvla` y `libero`, lo que permite validar resultados en simulacion con bajo coste.
- Prototipado de interfaces de voz o texto para robots de servicio: el modelo demuestra que un robot puede aceptar ordenes reformuladas por el usuario sin reentrenar desde cero, util en entornos domesticos donde cada persona habla distinto.
- Docencia y divulgacion en robotica con aprendizaje: el coste de una sola demostracion por objeto y 48 minutos de A100 lo hace viable como practica de laboratorio o tutorial.
- Base para ajustes finos sobre nuevos objetos o entornos: al ser un fine-tune de `lerobot/smolvla_libero` con licencia Apache-2.0, sirve como punto de partida para anadir vocabulario o items adicionales.
- Evaluacion de robustez ante variacion de instrucciones: util para comparar estrategias de aumento de datos linguisticos frente a simplemente anadir mas demostraciones, dado que el autor muestra que mas demos no mejoran las formulaciones no vistas.

## Benchmarks y rendimiento

Resultados de exito en LIBERO-Object (estados de test 0 a 9), segun la model card. "Ensenadas A-D" y "no vistas E-H" se miden sobre los cuatro objetos entrenados (160 y 160 episodios respectivamente); "original" sobre 40 episodios; "otros 6 objetos" con la frase original, 60 episodios.

| Checkpoint | Demos por objeto | Paso elegido | Ensenadas A-D | No vistas E-H | Original | Otros 6 objetos |
|---|---|---|---|---|---|---|
| Base `lerobot/smolvla_libero` | 0 | - | 31% | 29% | 100% | 87% |
| `n1-s1000` | 1 | 3000 | 80% | 78% | 95% | 60% |
| `n3-s1000` | 3 | 1000 | 86% | 74% | 90% | 70% |
| `n5-s1000` | 5 | 2000 | 84% | 74% | 88% | 70% |
| `n10-s1000` | 10 | 3000 | 86% | 77% | 92% | 72% |
| `n20-s1000` | 20 | 1000 | 92% | 79% | 98% | 68% |
| `n40-s1000` | 40 | 3000 | 92% | 78% | 98% | 68% |

El autor advierte que `s1000` es la semilla de entrenamiento, no el paso. Los resultados por objeto e intervalos de confianza al 95% estan en el fichero `tables.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el ejemplo oficial de evaluacion se ejecuta con `--device cpu`, lo que sugiere que la inferencia es viable sin GPU.
- Entrenamiento: una A100 SXM de 80 GB con aproximadamente 28 GB de memoria en uso y unos 48 minutos por ejecucion.
- GPU recomendadas: A100 80 GB para reentrenamiento; para inferencia no se especifica, pero al ser un modelo SmolVLA de tipo compacto es probable que quepa en GPU de consumo, aunque este dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.1 con los extras `smolvla` y `libero`; el script `eval/rollout.py` del repositorio de GitHub es la via documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LIBERO-Object | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `johyeongseob/smolvla-libero-picnic-wordings` | no disponible | no disponible | 80% ensenadas, 78% no vistas (N=1) | Apache-2.0 | Hugging Face |
| `lerobot/smolvla_libero` (base) | no disponible | no disponible | 31% ensenadas, 29% no vistas, 100% original | Apache-2.0 | Hugging Face |
| SmolVLA (paper arXiv:2506.01844) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los seis objetos no entrenados empeoran con el ajuste fino: pasan del 87% del modelo base al 60-72%, con independencia de N. Es un olvido catastrofico parcial y debe tenerse en cuenta si se reutiliza el modelo en un entorno con mas objetos.
- Anadir mas demostraciones no mejora las formulaciones nunca vistas: la tasa se mantiene en el rango 74-79% para todos los valores de N, lo que sugiere un techo de generalizacion linguistica con esta estrategia.
- Solo se entreno una semilla por valor de N, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Resultados exclusivamente en simulacion (LIBERO-Object); no hay evidencia de transferencia a un robot fisico.
- El modelo esta especializado en cuatro objetos y en una unica tarea (recoger y depositar en cesta); no es un modelo de proposito general.
- Las instrucciones de entrenamiento y evaluacion estan en ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion o de ejecucion de acciones incorrectas ante instrucciones ambiguas o fuera de distribucion: no se han publicado analisis de fallos mas alla de las tasas agregadas.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y el dataset tambien son Apache-2.0 segun la model card; conviene verificar las condiciones del dataset `lerobot/libero` antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johyeongseob/smolvla-libero-picnic-wordings
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Articulo divulgativo (DEV): https://dev.to/johyeongseob/for-the-price-of-a-coffee-my-picnic-robot-learned-how-i-talk-11n9
- Codigo y resultados (GitHub, semana 2): https://github.com/johyeongseob/hacktoberfest-2026/tree/main/dev-challenge/week-2
- Tablas detalladas e intervalos: https://github.com/johyeongseob/hacktoberfest-2026/blob/main/dev-challenge/week-2/results/tables.md
- Benchmark LIBERO: https://libero-project.github.io/

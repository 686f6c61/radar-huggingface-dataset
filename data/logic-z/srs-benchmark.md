# Logic-z/srs-benchmark

## Resumen

Logic-z/srs-benchmark es un repositorio de checkpoints preentrenados para los cuatro modelos neuronales de memoria de repeticion espaciada (spaced repetition) evaluados en el proyecto Logiquo/srs-benchmark, una adaptacion de open-spaced-repetition/srs-benchmark. No es un modelo de lenguaje generativo, sino un conjunto de ocho pesos de redes neuronales pequenas (Transformer, NN-17, GRU y LSTM, cada uno en variante "day" y "sec") disenados para predecir la probabilidad de recuerdo de un usuario en funcion de su historial de repasos, el proposito tipico de los algoritmos de scheduling en aplicaciones como Anki.

La relevancia del repositorio es metodologica: todos los checkpoints se han reentrenado desde cero sobre particiones de usuarios estrictamente disjuntas del conjunto de evaluacion (1.000 usuarios) y del conjunto de desarrollo (10 usuarios), eliminando la fuga de datos entre preentrenamiento y evaluacion que afectaba a los pesos originales. Los tamanos van de 39 parametros (NN-17) a 8.873 parametros (LSTM), lo que los hace extremadamente ligeros y desplegables en cualquier entorno.

La model card no proporciona informacion sobre licencia, idiomas ni pipeline de Hugging Face, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias: Transformer, NN-17 (MLP), GRU y LSTM |
| Parametros totales | 39 (NN-17), 127 (Transformer), 505 (GRU), 8.873 (LSTM) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (secuencias de historial de repasos, longitud no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`weights.pt`, `opt_weights.pt` en GRU y LSTM) mas `config.toml` y `meta.json` |

## Arquitectura y entrenamiento

El repositorio agrupa ocho checkpoints correspondientes a cuatro arquitecturas de prediccion de recuerdo: un Transformer (127 parametros, autor original Jarrett Ye), una red NN-17 de tipo MLP (39 parametros, Jarrett Ye), una GRU (505 parametros, Expertium) y una LSTM (8.873 parametros, Jarrett Ye). Cada arquitectura tiene dos variantes, "day" y "sec", que corresponden a dos formulaciones del objetivo de prediccion (horizonte en dias o en segundos, segun la nomenclatura del proyecto upstream). Las arquitecturas y las implementaciones originales pertenecen a los autores de open-spaced-repetition/srs-benchmark.

El entrenamiento se ha rehecho integramente para evitar fuga de datos: Transformer y NN-17 se reentrenaron sobre la particion `pretrain_500_50` (500 usuarios de entrenamiento, 50 de validacion, 32 epocas), mientras que GRU y LSTM, que usan meta-aprendizaje Reptile, se reentrenaron sobre `pretrain_100_30` (100 usuarios de entrenamiento, 30 de validacion, 100 epocas). En todos los casos los usuarios de entrenamiento cumplen `user_id >= 5000` dentro del pool de entrenamiento de 8.000 usuarios de anki-rwkv, con solapamiento nulo con `eval.txt` (1.000 usuarios) y `dev.txt` (10 usuarios). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con el caracter no generativo de los modelos.

## Capacidades

- Prediccion de probabilidad de recuerdo (retrievability) de un item de memoria dado el historial de repasos del usuario.
- Evaluacion de calidad de scheduling mediante las metricas LogLoss, AUC y Scheduling@90% / Scheduling@80%.
- Soporte de ajuste fino por usuario (`fine_tune=True` en la verificacion sobre `dev.txt`).
- Dos variantes de objetivo por arquitectura ("day" y "sec") para distintos horizontes temporales.
- Meta-aprendizaje (Reptile) en las variantes GRU y LSTM para adaptacion rapida a nuevos usuarios.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Planificacion de repasos en aplicaciones tipo Anki: el modelo predice la probabilidad de recuerdo de cada tarjeta y permite elegir el intervalo optimo; su tamano (39 a 8.873 parametros) permite ejecutarlo en el propio dispositivo del usuario sin coste apreciable.
- Investigacion reproducible en algoritmos de spaced repetition: los checkpoints reentrenados sin fuga de datos sirven como linea base limpia para comparar nuevas arquitecturas o funciones de perdida frente a los resultados publicados en el proyecto upstream.
- Ajuste fino personalizado por usuario: con `fine_tune=True` sobre el historial individual, el modelo se adapta al patron de memoria de un estudiante concreto, algo viable por el reducido numero de parametros.
- Evaluacion comparativa de arquitecturas: el repositorio permite reproducir la tabla de verificacion sobre `dev.txt` y contrastar Transformer, NN-17, GRU y LSTM bajo las mismas condiciones de entrenamiento.
- Integracion en sistemas de tutoria adaptativa: la prediccion de recuerdo puede alimentar un motor de recomendacion que decida que contenido repasar y cuando, dentro de una plataforma educativa.
- Analisis de retencion a gran escala: al ser modelos de pocos miles de parametros, se pueden desplegar en lote sobre historiales de miles de usuarios para estimar curvas de olvido y calibrar parametros de scheduling.
- Validacion de pipelines de datos: la particion estricta por `user_id` documentada en la model card sirve como referencia para disenar splits sin fuga en experimentos de modelado de comportamiento.

## Benchmarks y rendimiento

Resultados de verificacion sobre `dev.txt` (10 usuarios, `fine_tune=True`), segun la model card:

| Modelo | LogLoss ↓ | AUC ↑ | Scheduling@90% ↑ | Scheduling@80% ↑ |
|---|---:|---:|---:|---:|
| `transformer_day(jarrett)` | 0.4379 | 0.5234 | -0.1916 | +0.1658 |
| `transformer_sec(jarrett)` | 0.6099 | 0.5275 | -0.4334 | +0.0210 |
| `nn_17_day(jarrett)` | 0.3156 | 0.6862 | +0.0836 | +0.2516 |
| `nn_17_sec(jarrett)` | 0.3156 | 0.6653 | -0.0000 | +0.0707 |
| `gru_day(expertium)` | 0.2932 | 0.7508 | +0.2942 | +0.4158 |
| `gru_sec(expertium)` | 0.2872 | 0.7585 | +0.2951 | +0.3897 |
| `lstm_day(jarrett)` | 0.2910 | 0.7541 | +0.2654 | +0.3887 |
| `lstm_sec(jarrett)` | 0.2833 | 0.7651 | +0.2746 | +0.3728 |

Las variantes GRU y LSTM obtienen el mejor equilibrio (AUC entre 0.7508 y 0.7651, LogLoss entre 0.2833 y 0.2932), mientras que el Transformer muestra el peor rendimiento en esta verificacion (AUC 0.5234-0.5275) y Scheduling@90% negativo. No se han publicado en la informacion disponible resultados sobre el conjunto `eval` completo de 1.000 usuarios.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 39 a 8.873 parametros, los pesos ocupan del orden de kilobytes, por lo que caben en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier modelo consumer (incluso integradas) sirve.
- Cabe en consumer GPU: si, en todas, y tambien en dispositivos moviles y navegador.
- Opciones de despliegue: inferencia directa con PyTorch cargando `weights.pt` y `config.toml`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el numero de parametros se espera latencia de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC (dev.txt) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Transformer (Logic-z, day) | 127 | No disponible | 0.5234 | No disponible | Hugging Face (0 descargas) |
| NN-17 (Logic-z, day) | 39 | No disponible | 0.6862 | No disponible | Hugging Face (0 descargas) |
| GRU (Logic-z, day) | 505 | No disponible | 0.7508 | No disponible | Hugging Face (0 descargas) |
| LSTM (Logic-z, day) | 8.873 | No disponible | 0.7541 | No disponible | Hugging Face (0 descargas) |
| Checkpoints originales de open-spaced-repetition/srs-benchmark | Mismos ordenes de magnitud | No disponible | No disponible en esta ficha | No disponible | GitHub upstream |

La comparativa relevante es frente a los pesos originales del proyecto open-spaced-repetition/srs-benchmark: la diferencia principal es que los de Logic-z se han reentrenado sin fuga de datos, por lo que sus metricas no son directamente comparables con las publicadas originalmente. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde instrucciones; cualquier uso fuera de la prediccion de recuerdo en spaced repetition es inadecuado.
- Los resultados de la tabla de verificacion proceden de solo 10 usuarios (`dev.txt`), por lo que la varianza estadistica es alta y no deben extrapolarse sin validacion adicional.
- El Transformer muestra un rendimiento pobre en la verificacion (AUC cercano a 0.52 y Scheduling@90% negativo); no se recomienda su uso en produccion sin reentrenamiento o ajuste.
- La licencia no esta declarada en la model card ni en los metadatos de Hugging Face; antes de cualquier uso comercial debe consultarse con el autor y con los autores upstream de open-spaced-repetition/srs-benchmark.
- Los modelos se entrenaron sobre datos de un pool concreto (`anki-rwkv`, usuarios con `user_id >= 5000`); su generalizacion a otras poblaciones o aplicaciones no esta documentada.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de calibracion deficiente de las probabilidades de recuerdo fuera de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes y fue creado en noviembre de 2026; no hay evidencia de mantenimiento continuado ni de soporte de la comunidad.
- No se documentan tipos de cuantizacion ni formatos alternativos a PyTorch `.pt`, lo que limita su uso en runtimes que no sean PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Logic-z/srs-benchmark
- Repositorio de evaluacion (Logiquo): https://github.com/Logiquo/srs-benchmark
- Repositorio upstream (open-spaced-repetition): https://github.com/open-spaced-repetition/srs-benchmark

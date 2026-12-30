# eng7mi/dance-challenge-model

## Resumen

El modelo `eng7mi/dance-challenge-model`, publicado por eng7mi (Abdulaziz Mohammed Alqudimi), es una red GRU de muy pequeno tamano (187.528 parametros) disenada para clasificar movimientos de baile a partir de secuencias de angulos articulares. Convierte una ventana de 32 fotogramas x 12 canales de caracteristicas de pose a logits de 8 clases de movimiento: `side_step`, `arm_wave`, `squat_pulse`, `twist`, `jump_clap`, `high_kick`, `lunge_reach` y `bob`. Se integra en un juego de imitacion de baile: el modelo muestra la accion detectada durante el turno del jugador, mientras un motor independiente de DTW y similitud coseno califica el desempeno.

La arquitectura consta de una capa GRU con 2 capas y 128 unidades ocultas sobre 12 caracteristicas de entrada, seguida de una cabeza de clasificacion sobre el ultimo estado oculto y la media temporal. El modelo esta pensado para reconocimiento de gestos y partidas en tiempo real, con exportacion a ONNX con opset 17 y unos 0,23 ms de latencia p50 para batch 1. Su relevancia ahora es practica: abarca hardware muy modesto, la ingesta de caracteristicas viene de landmarks de MediaPipe, y la documentacion una vez revisada introduce la idea de clasificar gestos olvidando la identidad, que es precisamente lo que permite pipelines como este.

La documentacion del autor declara como metrica principal una exactitud de 99,69 % y un macro-F1 de 0.9969 en el split de prueba por bailarines de 10 personas retenidas. No obstante, el autor avisa de que el dataset es sintetico y generado de forma parametrica, por lo que estos resultados no deben interpretarse como listos para video real sin ajuste. El bornado de etiquetas no coincide: la metadata de Hugging Face indica licencia MIT, mientras que la model card declara CC BY 4.0 para el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, 128 unidades ocultas) + cabeza de clasificacion sobre el estado oculto final y la media temporal |
| Parametros totales | 187.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 32 fotogramas x 12 canales (entrada `float32 [batch, 32, 12]`) |
| Tipos de cuantizacion | No disponible (el autor solo menciona pesos PyTorch y exportacion ONNX en float32) |
| Idiomas soportados | arabe y ingles (etiquetas y documentacion) |
| Licencia | MIT en metadata de Hugging Face; la model card declara CC BY 4.0 para el modelo |
| Formato de pesos | PyTorch y ONNX (opset 17) |
| Salida | Logits de 8 clases |
| Tarea | Clasificacion de movimientos de baile |
| Rendimiento | Accuracy 0.9969, macro-F1 0.9969 (dancer-split test), verificacion 100 %, max diff torch vs ONNX 1,19e-06 en batches 1/7/64, latencia ONNX batch 1 p50 = 0,23 ms |

## Arquitectura y entrenamiento

El modelo es una red recurrente pura, no un transformer. La entrada es una ventana de 32 fotogramas y 12 canales derivados de los 33 puntos clave de MediaPipe (numero 0 para nariz; 11/12 hombros; 13/14 codos; 15/16 munecas; 23/24 caderas; 25/26 rodillas; 27/28 tobillos). Los 12 canales agrupan angulos de hombro, codo, cadera y rodilla (izquierda y derecha), la inclinacion del torso, la relacion de altura de cadera y dos indicadores binarios de "muneca por encima de la cabeza". Una GRU de dos capas con 128 unidades procesa la secuencia; la prediccion combina el estado oculto final con la media temporal antes de proyectar a 8 logits.

El entrenamiento se realizo sobre el dataset `eng7mi/dance-challenge-dataset`, generado de forma completamente parametrica y agrupado en 50 clusters de bailarines sinteticos; el 20 % de los clusters quedo retenido para test, de modo que ningun bailarin aparece en dos splits. La semilla usada fue 42 y los totales indicados son 6.144 muestras de entrenamiento, 1.536 de validacion y 1.920 de prueba (1.200 por movimiento). No se mencionan RLHF, DPO ni tecnicas de ajuste por preferencias; la naturaleza es puramente supervisada sobre etiquetas de movimiento. El proceso de exportacion a ONNX y la reproducibilidad del codigo de entrenamiento se documentan en los scripts `scripts/train.py` y `scripts/export_onnx.py` del repositorio optimizado.

## Capacidades

- Clasificacion en tiempo real de 8 clases de movimiento de baile a partir de secuencias de 32 fotogramas.
- Consumo de caracteristicas de pose extraidas con MediaPipe (33 puntos clave) sin procesar imagen bruta.
- Inferencia por lotes dinamicos en ONNX Runtime, incluida ejecucion en CPU.
- Coherencia numerica entre PyTorch y ONNX (diferencia maxima documentada de 1,19e-06).
- Entrada de 12 caracteristicas derivadas que resumen angulos articulares y postura.
- Documentacion en arabe e ingles.
- No soporta tool calling, function calling, vision nativa, audio, generacion de texto ni razonamiento multi-paso. No es un modelo de lenguaje.

## Casos de uso

- Juego de imitacion de baile: la GRU clasifica la ventana de pose del jugador y muestra la accion detectada al instante con 0,23 ms de latencia en ONNX y batch 1, lo que permite una interfaz en tiempo real sobre CPU.
- Aplicacion movil de danza en navegador o WebView: como el modelo ocupa 187.528 parametros y existe una exportacion ONNX, puede ejecutarse en dispositivos de gama baja junto con MediaPipe para reconocimiento de movimientos.
- Deteccion basica de gestos deportivos: las 8 clases cubren acciones como `squat_pulse`, `lunge_reach` o `jump_clap` que se pueden reasignar a ejercicios de entrenamiento funcional con un fine-tuning minimo.
- Prototipado de interaccion AR: combinado con un motor de juego y un calificador DTW independiente, se puede integrar en demos de realidad aumentada que precisen saber que movimiento ejecuta el usuario.
- Analisis de rutinas en tiempo real en aplicaciones de fitness: el modelo actua como clasificador de alto nivel y se apoya en el motor de similitud para la puntuacion.
- Educacion en programacion y vision por computador: sirve como ejemplo reproducible y autocontenido con scripts de entrenamiento, exportacion ONNX y evaluacion documentada.
- Etiquetado asistido de secuencias de pose: clasifica ventanas de gestos de forma rapida en CPU para alimentar conjuntos de datos mayores con movimiento etiquetado, siempre tras validacion humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index. El autor indica en la documentacion que han sido verificados: `verified: false`.

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Dance move classification (8 clases, dancer split) | eng7mi/dance-challenge-dataset | Dancer-split test accuracy (10 bailarines retenidos) | 0.9969 | no |
| Dance move classification (8 clases, dancer split) | eng7mi/dance-challenge-dataset | Dancer-split macro-F1 | 0.9969 | no |

Otros valores declarados en la model card: exactitud de validacion 100,00 %, diferencia maxima entre PyTorch y ONNX de 1,19e-06 para batches 1, 7 y 64, y latencia ONNX p50 de 0,23 ms con batch 1. No hay otros benchmarks (MMLU, HumanEval, GSM8K) ni resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos son 187.528 parametros en float32, menos de 1 MB; no requiere GPU.
- GPU recomendadas: no hay datos. Cualquier GPU integrada o CPU es suficiente; el autor mide es latencia en CPU con ONNX Runtime.
- Ejecucion en consumer GPU: innecesaria; el modelo cabe holgadamente en cualquier dispositivo, incluso en microcontroladores con pesos cuantizados si se hiciera una cuantizacion no documentada.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado). No se documentan vLLM, llama.cpp, Ollama ni TGI, y no aplican para una GRU de clasificacion.
- Latencia y throughput estimados: 0,23 ms p50 por inferencia en batch 1 con ONNX; el rendimiento es ampliamente superado por la captura de fotogramas del juego. No se ofrecen numeros para batch 64 ni throughput en streaming continuo.

## Comparativa con modelos similares

No se han encontrado alternativas comparables en la informacion proporcionada. La clasificacion de movimientos de baile sobre secuencias de pose puede realizarse con transformadores temporales (por ejemplo, arquitecturas de accion basadas en landmarks) o con modelos de reconocimiento de accion como los disponibles en publicaciones de vision por computador, pero no se dispone de fichas ni datos de comparacion dentro de esta informacion para construir una tabla fiable. Se recomienda comparar contra cualquier pipeline basado en ST-GCN u otros clasificadores de pose si la aplicacion pasa a video real.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eng7mi/dance-challenge-model | 187.528 | 32 fotogramas x 12 canales | MIT (metadata) / CC BY 4.0 (model card) | Hugging Face | Clasificador GRU de 8 clases |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Dominio sintetico: los movimientos son parametricos y los bailarines son simulados; la exactitud del 99,69 % no garantiza rendimiento sobre video real con iluminacion, ropa o angulos arbitrarios.
- Requiere una pose de MediaPipe razonable; personas cubiertas, lejanas o con ropa holgada degradan la deteccion de puntos clave. El autor recomienda un umbral de deteccion de 0,3-0,4 o acercar la camara.
- Aplicacion puramente de ocio: el autor prohibe expresamente usar las salidas para decisiones medicas, de seguridad o criticas operativas.
- Recomendaciones de produccion: reentrenar con grabaciones de bailarines reales y recalibrar los umbrales de puntuacion (gamma = 3,0, Sakoe-Chiba = 0,15, umbrales S/A/B/C) antes de usar el sistema con usuarios reales.
- Restriccion de idioma e interfaz: el modelo no procesa texto; el soporte "arabe e ingles" se refiere a etiquetas y documentacion, no a capacidades linguisticas.
- Inconsistencia de licencia: la metadata de Hugging Face indica MIT pero la model card declara CC BY 4.0 para el modelo. Conviene verificar con el autor antes de un uso comercial.
- Existe una discrepancia del autor: el README declara la metrica "no verificada" en el model-index y la model card la presenta como verificada.
- Repositorio vacio en metadata de Hugging Face (tamano de repo 0,0 GB, 0 descargas y 0 likes en la fecha de la ficha), por lo que conviene confirmar la disponibilidad real de los artefactos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/dance-challenge-model
- Dataset: https://huggingface.co/eng7mi/dance-challenge-dataset
- Repositorio de codigo (segun la model card): https://github.com/Alqudimi/ai-vision-suite
- Metrics del model-index: https://huggingface.co/eng7mi/dance-challenge-model (seccion del README; datos sin verificacion del autor)

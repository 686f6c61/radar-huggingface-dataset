# mikechu2006/DCR-beta

## Resumen

DCR (Difficulty Comparison Representation) es un sistema de prediccion de dificultad relativa para mapas ("charts") del modo osu!mania 4K, un juego de ritmo de cuatro carriles. Lo desarrolla el usuario mikechu2006 y se distribuye como un checkpoint en fase beta en Hugging Face bajo licencia MIT. El modelo no es un modelo de lenguaje: predice una puntuacion escalar de dificultad a partir de los datos de notas y temporizacion del mapa, comparando el rendimiento de jugadores.

La arquitectura combina un codificador data2vec preentrenado de forma auto-supervisada sobre mapas sin etiquetar con una "readout" (cabeza de prediccion) entrenada por comportamiento a partir de comparaciones dentro de un mismo jugador. El sistema principal fusiona dos escalas temporales, ventanas de 16 segundos y de 60 segundos, junto con metadatos del mapa, y aplica una calibracion de probabilidad ajustada sobre comparaciones de validacion.

Es relevante porque aborda una tarea de dominio especifico (estimacion objetiva de dificultad en juegos de ritmo) mediante aprendizaje auto-supervisado sobre datos no etiquetados y senal debil de comparacion entre jugadores, un enfoque poco habitual que evita depender de clasificaciones manuales de dificultad. El repositorio ocupa 1,1 GB y contiene solo parte del inventario de pesos descrito en el manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador data2vec (transformer auto-supervisado) con cabezas de prediccion ("readouts") entrenadas por comportamiento; sistema dual de ventanas de 16 s y 60 s |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 16 s y 60 s de datos de mapa (no es contexto de tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints nativos de PyTorch (`encoder.pt`, `head_s*/head_p2.pt`) con la configuracion original del modelo |

## Arquitectura y entrenamiento

Cada rama del sistema preentrena un codificador data2vec sobre mapas de osu!mania 4K sin etiquetar, aplicando el objetivo de prediccion de representaciones enmascaradas propio de data2vec. Sobre ese codificador se entrena una readout guiada por comportamiento: en lugar de etiquetas absolutas de dificultad, se usan comparaciones dentro de un mismo jugador para estimar la dificultad relativa del mapa. El sistema principal combina dos escalas temporales (ventanas de 16 s y de 60 s) y metadatos del mapa, escalando cada puntuacion por su media de validacion y ajustando una pila de metadatos y una calibracion de probabilidad sobre las comparaciones de validacion.

El bundle subido contiene el codificador preentrenado de 16 s, el codificador afinado de 16 s con sus cinco readouts, y las cinco readouts del punto final de afinado de 60 s. El manifiesto (`manifest.json`) lista tamanos, hashes SHA-256 y los archivos que faltan; segun la model card, el sistema dual completo descrito en el informe requiere el codificador de 60 s seleccionado en validacion y sus readouts correspondientes, que no estan incluidos en esta subida. El entrenamiento y la evaluacion se realizan a velocidad normal del juego.

## Capacidades

- Prediccion de una puntuacion escalar de dificultad relativa de un mapa de osu!mania 4K a partir de datos de notas y temporizacion.
- Extraccion de representaciones de mapas mediante codificador data2vec preentrenado de forma auto-supervisada.
- Fusion de dos escalas temporales (16 s y 60 s) y metadatos del mapa en la prediccion final.
- Calibracion de probabilidad sobre comparaciones de jugadores en validacion.
- Inferencia por ventanas: puntuar todas las ventanas con cada cabeza, aplicar la media cuadratica ponderada por inicios de nota por cabeza y promediar las cinco puntuaciones del mapa.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de mapas por dificultad: el sistema puntua cada mapa y permite ordenar o agrupar mapas de osu!mania 4K sin depender de etiquetas manuales, usando la fusion de ventanas de 16 s y 60 s.
- Recomendacion de mapas a jugadores: la prediccion de dificultad relativa calibrada sobre comparaciones de jugadores permite sugerir mapas ajustados al nivel del usuario.
- Deteccion de discrepancias en la dificultad declarada: comparar la puntuacion del modelo con la dificultad oficial o comunitaria para detectar mapas mal etiquetados.
- Investigacion sobre representaciones de datos de juego de ritmo: el codificador data2vec preentrenado sobre mapas sin etiquetar sirve como base para otras tareas (generacion de mapas, analisis de patrones) mediante fine-tuning.
- Evaluacion de tecnicas de aprendizaje auto-supervisado en dominios no linguisticos: las ramas congeladas (`ssl16/`, `ssl60/`) permiten ablaciones de fine-tuning frente a preentrenamiento congelado.
- Analisis de progresion de jugadores: usar las comparaciones dentro de un mismo jugador como senal para estimar mejoras relativas de rendimiento entre mapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de codigo y a la guia de reproduccion para las entradas de evaluacion, metricas, configuracion de entrenamiento e informe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,1 GB y el codificador data2vec es de tamano moderado, pero no se especifican parametros ni requisitos.
- GPU recomendadas: no disponibles; al ser un modelo de dominio especifico y de tamano contenido, es probable que quepa en GPU de consumo, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante el codigo fuente DCR (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros modelos comparables de prediccion de dificultad para osu!mania 4K u otros juegos de ritmo con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Checkpoint beta incompleto: faltan 18 pesos segun el manifiesto, incluido el codificador de 60 s seleccionado en validacion, necesario para el sistema dual completo descrito en el informe.
- Dominio muy restringido: solo osu!mania 4K a velocidad normal; no aplica a otros modos, numeros de carriles ni velocidades.
- La prediccion es una puntuacion de dificultad relativa bajo el protocolo de comparacion de jugadores del informe, no una dificultad absoluta ni una clasificacion estandar.
- Depende de la calibracion y de la pila de metadatos ajustadas sobre el conjunto de validacion; su comportamiento fuera de esa distribucion no esta caracterizado.
- Sin datos publicados de benchmarks, sesgos ni evaluacion de robustez.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; al ser un beta con 0 descargas y 0 likes, no hay validacion externa de la comunidad.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval u otros benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/mikechu2006/DCR-beta
- Codigo fuente y guia de reproduccion: https://github.com/mikechu-2006/DCR

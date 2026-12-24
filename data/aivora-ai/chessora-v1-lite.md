# aivora-ai/chessora-v1-lite

## Resumen

Chessora V1 Lite es una red neuronal personalizada de tipo policy/value para ajedrez, desarrollada por aivora-ai. Dada una posicion de ajedrez, la red puntua movimientos candidatos y predice logits de victoria, tablas o derrota, por lo que no es un modelo de lenguaje ni un transformer de proposito general, sino un modulo de evaluacion pensado para integrarse en un motor de ajedrez que gestione la legalidad de movimientos y anada busqueda.

El modelo emplea una arquitectura convolucional residual propia (`ChessNet`) con un adaptador de politica, recibe 18 planos de entrada que codifican piezas, turno, derechos de enroque y casilla de paso y se distribuye en un unico fichero `model.safetensors` de aproximadamente 0,1 GB. El repositorio del Hub declara 25.470.280 parametros en sus metadatos, mientras que la model card indica 50,1 millones, una discrepancia que conviene tener en cuenta al planificar recursos.

Su relevancia ahora es limitada pero concreta: se publica como pieza reutilizable bajo licencia MIT para quien quiera construir o experimentar con motores de ajedrez neuronales sin partir de cero. No declara Elo verificado, no ofrece benchmarks publicados ni widget de inferencia en Hugging Face, y su biblioteca de carga es PyTorch con pesos en Safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional residual personalizada (`ChessNet`) con adaptador de politica |
| Parametros totales | 25.470.280 segun metadatos del Hub; la model card indica 50,1 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de ajedrez, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`model.safetensors`), con configuracion de arquitectura en los metadatos del fichero |
| Entrada | 18 planos (piezas, turno, derechos de enroque y casilla de paso) |
| Salidas | Logits de politica por clase de movimiento y 3 logits de valor (victoria, tablas, derrota) |
| Tamano del repositorio | 0,1 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La model card describe una red convolucional residual denominada `ChessNet` con un adaptador de politica. La entrada son 18 planos que codifican el estado del tablero: piezas, lado al que le toca mover, derechos de enroque y casilla de paso. La salida se divide en dos cabezas: una politica que emite logits para las clases de movimiento definidas por el modelo y una cabeza de valor que emite tres logits correspondientes a victoria, tablas y derrota.

No se han publicado en la informacion disponible datos sobre el numero de tokens, posiciones o partidas de entrenamiento, la composicion del dataset, si se aplico aprendizaje por refuerzo o destilacion desde un motor, ni el esquema de relacion con la politica y el valor. Tampoco se detalla si la red usa decodificacion especulativa, atencion u otro mecanismo. La model card indica que el modelo funciona junto al proyecto Chess-Engine, que se encarga de generar y filtrar movimientos legales y puede anadir busqueda sobre la red; el checkpoint ha de cargarse con la configuracion almacenada en los metadatos del Safetensors (`model_config`).

## Capacidades

- Puntuacion de movimientos candidatos a partir de una posicion de ajedrez: genera logits de politica que deben restringirse siempre a movimientos legales.
- Evaluacion posicional: predice tres logits de valor (victoria, tablas, derrota) para una posicion dada.
- Integracion como funcion de evaluacion en un motor de busqueda: el proyecto Chess-Engine aplica `choose_move` con profundidad configurable (por ejemplo, `depth=3`).
- Tarea personalizada de tipo ajedrez etiquetada como `other` en el Hub, ya que no existe un pipeline especifico de prediccion de movimientos de ajedrez.
- No soporta tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso en el sentido de los LLM.
- No declara capacidades multilingues ni de generacion de texto, vision o audio.
- No dispone de widget de inferencia en Hugging Face y no es un modelo de Transformers.

## Casos de uso

- Motor de ajedrez experimental: cargar `model.safetensors` en `ChessNet` mediante Safetensors y PyTorch, obtener logits de politica y valor y combinarlos con busqueda de profundidad configurable (por ejemplo, profundidad 3) para seleccionar el movimiento legal con mejor puntuacion.
- Banco de pruebas de politicas de busqueda: usar la red como evaluador fijo mientras se comparan heuristicas de busqueda (profundidad fija, tiempo fijo, poda) y medir su efecto sobre el rendimiento en posiciones controladas.
- Analisis de posiciones en herramientas de estudio: para una posicion dada, consultar los logits de valor para obtener una estimacion cuantitativa de victoria, tablas o derrota y los logits de politica para ordenar los movimientos legales por preferencia.
- Procesamiento por lotes de posiciones historicas: leer posiciones de ficheros PGN o FEN, convertir cada una a los 18 planos de entrada y ejecutar inferencia por lotes en GPU o CPU para generar senales de evaluacion masivamente.
- Educacion y prototipado de redes neuronales para juegos: reutilizar la arquitectura `ChessNet` y el formato Safetensors con metadatos `model_config` como base para entrenar o ajustar variantes de menor o mayor tamano.
- Integracion en pipelines de analisis de partidas: combinar la prediccion de logits con reglas de legalidad de `python-chess` para producir informes automatizados de errores o cambios bruscos de evaluacion entre jugadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se declara ningun Elo verificado ni resultado de benchmark, y que la fuerza de juego depende de la profundidad de busqueda, el control de tiempo y la evaluacion del motor circundante.

## Requisitos de hardware

- VRAM estimada para inferencia: con los 25,5 millones de parametros declarados en los metadatos, un checkpoint en precision de 32 bits ocupa aproximadamente 0,10 GB y en 16 bits unos 0,05 GB; con los 50,1 millones indicados en la model card, unos 0,20 GB en 32 bits y 0,10 GB en 16 bits. El tamano del repositorio (0,1 GB) es coherente con un modelo de este orden.
- GPU recomendadas: al ser una red convolucional pequena, cualquier GPU con al menos 1 GB de VRAM libre puede ejecutarla; GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 son sobradas, y tambien GPUs de centro de datos como A100 o H100.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo actual e incluso en tarjetas integradas o en CPU.
- Opciones de despliegue: el modelo no usa Transformers, por lo que no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje. El despliegue previsto es PyTorch (`torch.load`/`load_state_dict`) con lectura de Safetensors mediante `safetensors` y llamadas desde el proyecto Chess-Engine.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La model card solo indica que `choose_move` acepta un parametro de profundidad (por ejemplo, `depth=3`), sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para construir una comparativa con cifras de parametros, contexto o rendimiento. La model card no menciona alternativas ni referencias comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chessora V1 Lite | 25,47 M (metadatos) / 50,1 M (model card) | No aplica | Sin benchmarks publicados | MIT | Hugging Face (`aivora-ai/chessora-v1-lite`) |
| Alternativas de ajedrez neuronal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se declara ningun Elo verificado ni resultado de benchmark; la fuerza real de juego es desconocida.
- Los logits de politica no son movimientos de ajedrez por si mismos: la seleccion debe restringirse siempre a movimientos legales mediante una libreria como `python-chess`.
- La fuerza de juego depende de la busqueda, el control de tiempo y la evaluacion del motor anfitrion; la red por si sola no garantiza calidad de juego.
- Discrepancia numerica entre el numero de parametros de los metadatos del Hub (25.470.280) y la model card (50,1 millones); conviene verificar el checkpoint antes de dimensionar recursos.
- No es un modelo de Transformers, no tiene widget de inferencia y se etiqueta como tarea personalizada `other` en el Hub, por lo que las herramientas estandar de despliegue de LLM no aplican.
- Licencia MIT para el repositorio, pero la model card advierte de revisar los terminos del proyecto y del dataset antes de redistribuir un paquete combinado o los datos de entrenamiento.
- No se informa de sesgos conocidos ni de riesgos de alucinacion en el sentido de los modelos de lenguaje, ya que el modelo no genera texto libre; el riesgo principal es de evaluacion incorrecta de posiciones fuera de la distribucion de entrenamiento.
- No se publican datos de entrenamiento, por lo que no pueden evaluarse sesgos derivados del dataset ni cobertura de aperturas, finales o posiciones poco frecuentes.
- El ejemplo de carga de la model card usa la ruta `chess-model5.safetensors`, distinta del fichero publicado `model.safetensors`; debe ajustarse la ruta al descargar desde el Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aivora-ai/chessora-v1-lite
- Fichero de pesos: https://huggingface.co/aivora-ai/chessora-v1-lite/blob/main/model.safetensors
- Proyecto Chess-Engine: mencionado en la model card sin enlace disponible

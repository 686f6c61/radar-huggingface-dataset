# ExclusiveMoviesOfficial/MR-EX-ASI-Finite-GRU-Regressor-arz

## Resumen

MR-EX-ASI-Finite-GRU-Regressor-arz es una red recurrente tipo GRU de tamano minimo (3.393 parametros) entrenada desde cero con NumPy por el usuario ExclusiveMoviesOfficial, sin uso de frameworks de deep learning. Su tarea no es la generacion de texto ni el modelado de lenguaje: predice el valor del siguiente byte como una regresion en el intervalo [0, 1] (byte / 255) a partir de una ventana de 64 bytes de texto en arabe argelino (arz), y se evalua con error cuadratico medio (MSE) sobre un conjunto reservado.

El modelo es relevante no por su rendimiento, sino por su caracter de demostracion reproducible: documenta el MSE antes y despues del entrenamiento (0,2459 frente a 0,0523, una reduccion relativa del 78,7 %) con el mismo instrumento, las mismas ventanas y el mismo codigo de evaluacion. El checkpoint se publica como un archivo `.npz` de NumPy de 29.110 bytes, cargable con `allow_pickle=False`, lo que elimina la ejecucion de codigo al abrirlo.

Se trata de un artefacto experimental de un solo seed (seed 0), con 5.000 actualizaciones de SGD plano, entrenado solo en CPU y sin prueba de aceptacion ejecutada. No debe interpretarse como un modelo de lenguaje utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente, byte-level), implementada en NumPy con BPTT completo |
| Parametros totales | 3.393 (hidden 32, ventana de entrada 64 bytes, vocabulario de 256 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes de entrada para predecir el byte siguiente |
| Tipos de cuantizacion | no disponible (pesos en float64) |
| Idiomas soportados | arabe argelino (arz) |
| Licencia | exclusive-movies-ltd (licencia personalizada de Exclusive Movies Ltd.) |
| Formato de pesos | archivo NumPy `.npz` (`row3_gru.npz`, 29.110 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de una sola capa con estado oculto de 32 unidades, vocabulario de 256 bytes y ventana de entrada de 64 bytes. La implementacion procede del modulo `neural_networks/recurrent/finite_gru_regressor.py` del repositorio del autor, con retropropagacion completa a traves del tiempo (BPTT) y SGD plano, sin framework de deep learning. El entrenamiento vendio los modulos `gru_architecture.py` y `lstm_architecture.py` del repositorio junto con dos stubs delgados para `NeuralBase` y `ModuleConfig`; no se edito ningun archivo del repositorio.

El entrenamiento consistio en 200 llamadas x 25 actualizaciones = 5.000 actualizaciones con SGD plano, tasa de aprendizaje 0,1, seed 0, batch de 16 y ventana de 64 bytes, solo en CPU con NumPy (853,6 segundos de tiempo de pared en un host compartido). El kernel asociado es `midom80802000/row3-gru-byte-regression`, version 4. El checkpoint publicado es el archivo que escribio el kernel, con sha256 `e106e27390d0e226efbef02122ee5e33745d74a8d6e3f29337dad1791ff8ac53`, verificado contra la linea de log del kernel tras la descarga.

La tarea es una regresion: dado el byte t+1 como objetivo en [0, 1] (byte / 255), se minimiza el error cuadratico medio. No se utiliza entropia cruzada ni se reporta bits por byte (BPB). El conjunto reservado son 4.774 ventanas de 64 bytes de Tatoeba Arabic (sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`).

## Capacidades

- Prediccion del siguiente byte como valor continuo en [0, 1] sobre texto en arabe argelino (arz).
- Modelado de dependencias locales de hasta 64 bytes de contexto.
- Entrenamiento y evaluacion reproducibles en NumPy puro, sin dependencias de frameworks.
- Carga segura del checkpoint con `allow_pickle=False` (siete arrays float64: `Wx`, `Wh`, `bx`, `bh`, `head`, `bias`, mas contadores `shape` y `updates`).
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es un modelo de lenguaje y no reporta bits por byte.

## Casos de uso

- Demostracion educativa de BPTT en NumPy: el modelo sirve para ilustrar el entrenamiento end-to-end de una GRU sin frameworks, con una metrica medida antes y despues del entrenamiento y un checkpoint verificable por hash.
- Prueba de infraestructura de entrenamiento: al ser un artefacto de 29.110 bytes con un kernel y un log asociados, permite validar pipelines de ejecucion, versionado de checkpoints y verificacion de integridad (sha256) en un entorno de investigacion.
- Referencia de linea base para regresion byte-level: su MSE de 0,0523 sobre las 4.774 ventanas reservadas puede usarse como punto de partida interno para comparar otras arquitecturas recurrentes evaluadas con el mismo instrumento.
- Analisis de seguridad de checkpoints: el archivo `.npz` sin objetos pickled sirve como ejemplo de formato de pesos cargable de forma segura en procesos aislados.
- Estudio de convergencia con SGD plano: la curva de 5.000 actualizaciones con tasa 0,1 y seed 0 permite analizar el comportamiento de SGD sin momentum en redes recurrentes pequenas.
- Prototipado de modelos de bytes para arabe argelino: puede integrarse en experimentos exploratorios de modelado de texto a nivel de byte en un dominio linguistico concreto, siempre que se respete que la salida es una regresion y no una distribucion de probabilidad.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento | Despues del entrenamiento | Cambio |
|---|---|---|---|
| MSE en conjunto reservado (4.774 ventanas de 64 bytes) | 0,24593447017537653 | 0,052262396201221015 | 0,19367207397415553 (reduccion relativa del 78,7 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que estas cifras no son comparables con las filas de bits por byte publicadas en la misma organizacion, porque el instrumento es distinto (un modelo sin entrenar puntua aproximadamente 0,246 en MSE, mientras que una fila BPB parte de cerca de 8,0).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el checkpoint ocupa 29.110 bytes y los siete arrays son float64 con 3.393 parametros.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la evaluacion se ejecutaron solo en CPU con NumPy.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; no hay requisito de VRAM relevante.
- Opciones de despliegue: carga directa con `numpy.load(..., allow_pickle=False)`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje ni usa formatos GGUF o safetensors.
- Latencia y throughput: no disponibles; el unico dato de computo es el tiempo de entrenamiento (853,6 segundos de pared para 5.000 actualizaciones en CPU, aproximadamente 81 segundos por cada 1.000 actualizaciones).

## Comparativa con modelos similares

No disponible. El autor no publica comparaciones con otros modelos, y por su naturaleza (regresor de bytes de 3.393 parametros entrenado desde cero en NumPy) no existe una categoria estandar de modelos comparables con metricas equivalentes.

## Limitaciones y advertencias

- Un solo seed (seed 0): la dispersion entre seeds no se ha medido, por lo que el par antes/despues es el resultado de una unica ejecucion y no una distribucion.
- Sin prueba de aceptacion: el JSON del kernel incluye `"trained_model_acceptance": false`, un campo literal que registra que no se ejecuto ninguna prueba de aceptacion; no es un veredicto sobre el modelo.
- No es un modelo de lenguaje: es un regresor del siguiente byte con instrumento de error cuadratico; cualquier comparacion con filas de bits por byte de la misma organizacion compara dos mediciones distintas.
- Tamano deliberadamente minimo: 3.393 parametros y 5.000 actualizaciones; es una demostracion de que la arquitectura recurrente del estate entrena end-to-end con medicion en ambos lados, no una afirmacion de capacidad.
- Contexto muy limitado: 64 bytes de ventana, insuficiente para tareas que requieran dependencias de mayor alcance.
- Idioma unico: entrenado solo con Tatoeba Arabic en arabe argelino (arz); no hay soporte multilingue.
- Licencia restrictiva: licencia personalizada `exclusive-movies-ltd` de Exclusive Movies Ltd.; el autor indica que se publico primero en privado y que la licencia no cambia con la visibilidad. No se detallan los terminos de uso comercial en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que el modelo no genera texto; su salida es un valor continuo en [0, 1] sin interpretacion linguistica directa.
- Sin cuantizacion documentada: los pesos estan en float64 y no se ofrecen variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Finite-GRU-Regressor-arz
- Licencia (enlace del autor): https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento citado en la model card: `midom80802000/row3-gru-byte-regression`, version 4 (no se proporciona URL directa en la informacion disponible)
- Modulo de arquitectura citado: `neural_networks/recurrent/finite_gru_regressor.py` (repositorio del autor, sin URL directa en la informacion disponible)

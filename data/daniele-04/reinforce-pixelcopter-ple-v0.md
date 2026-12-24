# Daniele-04/Reinforce-Pixelcopter-PLE-v0

## Resumen

Reinforce-Pixelcopter-PLE-v0 es una politica de aprendizaje por refuerzo entrenada con el algoritmo REINFORCE sobre el entorno PixelCopter de la libreria PyGame Learning Environment (PLE). Lo desarrolla el usuario Daniele-04 como extension del laboratorio de la Unidad 4 del curso Deep RL de Hugging Face, donde la politica base recibe siete entradas numericas y aqui se amplia con un extractor de caracteristicas basado en fisica que combina el fotograma RGB actual, la observacion numerica y memoria a corto plazo.

La arquitectura es un hibrido entre un representacion model-based (planificador de horizonte corto que proyecta continuaciones de trayectoria sobre alturas y empujes discretizados) y una politica neuronal aprendida de dos capas ReLU (64 y 128 unidades) que puntua nueve caracteristicas por accion y aplica softmax sobre dos logits. El modelo no tiene parametros de lenguaje ni contexto textual: es un agente de control para un unico videojuego de 48 x 48 pixeles.

Su relevancia es metodologica: demuestra como anadir planificacion determinista sobre un entorno simulado mejora drasticamente una politica REINFORCE muy pequena, logrando 256 de 256 vuelos completos en evaluacion independiente con una recompensa media de 1.760,77. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal feedforward (2 capas ReLU de 64 y 128 unidades) sobre extractor de caracteristicas hibrido con planificador lookahead |
| Parametros totales | no disponible (red de 9 entradas x 2 acciones, tamano exacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | state dict de PyTorch (libreria pytorch) |

## Arquitectura y entrenamiento

El agente observa la altura actual, la velocidad vertical, las distancias al terreno, el siguiente bloque y las paredes visibles, reteniendo brevemente el bloque anterior porque la observacion numerica cambia antes de que el bloque salga completamente de pantalla. Para cada una de las dos acciones posibles, el extractor proyecta continuaciones candidatas a traves de un conjunto discretizado de alturas y conteos de empuje, estimando el margen en el cuello de botella, su transformada inversa y el espacio medio disponible en tres horizontes: 42 pasos con terreno visible y 16 pasos con una estimacion conservadora del espacio necesario para frenar. No se clona ni avanza el estado del simulador para estas proyecciones.

Las nueve caracteristicas resultantes alimentan una red compartida con dos capas ReLU de 64 y 128 unidades; un softmax sobre los dos logits produce la distribucion de la que se muestrea la accion. No hay mascara de acciones, intervencion scriptada, busqueda por semilla ni acceso a fotogramas futuros. Es una representacion hibrida model-based con politica aprendida que asume la pantalla de 48 x 48, la velocidad de scroll, los tamanos de sprite y la dinamica del entorno fijado.

El entrenamiento usa Monte Carlo REINFORCE en PyTorch desde pesos aleatorios: trayectorias de hasta 1.000 pasos, retorno descontado con gamma = 0,99, estandarizacion de retornos por lote de seis trayectorias, optimizador Adam con tasa de aprendizaje 0,003, temperatura 1 y recorte de gradiente. Sin trayectorias expertas, sin pesos externos y sin recompensas adicionales. La ejecucion cubrio 56 actualizaciones; los pesos seleccionados son de la actualizacion 28, tras 168 episodios y 61.219 pasos. Repetir el entrenamiento desde cero hasta esa actualizacion produjo un state dict identico en la configuracion CPU de referencia.

## Capacidades

- Control de politica en el entorno PixelCopter-PLE-v0 (dos acciones discretas: aletear o no aletear).
- Planificacion lookahead determinista de horizonte corto (42 + 16 pasos) sobre un modelo fisico aproximado del entorno.
- Combinacion de observacion visual (fotograma RGB), observacion numerica y memoria a corto plazo del bloque anterior.
- Muestreo estocastico de acciones con temperatura configurable (temperatura 0,01 en evaluacion).
- No soporta tool calling, function calling, agentes multi-paso genericos ni capacidades multilingues: es un agente especifico de un videojuego.
- No dispone de modo de razonamiento textual ni de etiquetas think.

## Casos de uso

- Investigacion docente en RL: reproducir el laboratorio de la Unidad 4 del curso Deep RL de Hugging Face y estudiar el efecto de anadir planificacion basada en fisica a una politica REINFORCE pequena.
- Estudio de hibridos model-based y model-free: comparar el rendimiento del extractor de caracteristicas con proyecciones deterministas frente a la politica de siete entradas numericas del laboratorio original.
- Validacion de pipelines de evaluacion RL: el repositorio incluye scripts y ficheros de resultados (results.json, holdout.json, validation.json) que sirven como referencia para disenar evaluaciones con semillas independientes y control de fugas de informacion.
- Investigacion sobre reproducibilidad en RL: el autor documenta que el state dict de la actualizacion 28 es identico al repetir el entrenamiento desde cero en CPU, lo que permite validar tecnicas de reproducibilidad.
- Desarrollo de extractores de caracteristicas para entornos PLE: el codigo pixel.py y horizon.py puede reutilizarse como base para otros juegos con observaciones visuales y numericas.
- Analisis de politicas de RL en entornos de simulacion arcade: util para estudiar la brecha entre rendimiento en desarrollo (101/104 vuelos) y en prueba independiente (256/256 vuelos).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Pixelcopter-PLE-v0 | mean_reward | 1761,40 +/- 2,01 |

Resultados adicionales reportados en la model card:

| Grupo | Vuelos completos | Recompensa media | Desv. tip. poblacional | Media menos DT |
|---|---:|---:|---:|---:|
| Desarrollo, agente seleccionado | 101 / 104 | 1.741,65 | 129,15 | 1.612,50 |
| Curso, primeros diez vuelos consecutivos | 10 / 10 | 1.761,40 | 2,01 | 1.759,39 |
| Semillas independientes de entorno y accion | 256 / 256 | 1.760,77 | 1,85 | 1.758,92 |

El limite del evaluador es de 10.000 pasos. Un vuelo completo suma un punto por cada columna de terreno que sale de pantalla y por cada bloque que supera al jugador; un choque resta cinco puntos. Los diez vuelos del curso obtuvieron entre 1.757 y 1.765 puntos.

## Requisitos de hardware

- VRAM estimada: minima, el modelo es una red pequeña (dos capas ReLU de 64 y 128 unidades) y cabe en cualquier GPU consumer actual; el tamano del repositorio es de 0,0 GB.
- GPU recomendadas: cualquiera; el autor reporta entrenamiento y evaluacion en CPU con reproducibilidad exacta del state dict.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: PyTorch directo, usando el state dict del repositorio junto con pixel.py y horizon.py; el entorno requiere gym-games y la implementacion de PLE de PyGame Learning Environment.
- Latencia y throughput: no disponible; el coste dominante es la simulacion del entorno PLE, no la inferencia de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reinforce-Pixelcopter-PLE-v0 (este) | Red 9 entradas x 2 acciones, tamano no declarado | Pixelcopter-PLE-v0 | 1.761,40 +/- 2,01 (curso); 1.760,77 (256 vuelos) | no disponible | Hugging Face, 0 descargas |
| Politica base del laboratorio Unidad 4 | 7 entradas numericas, tamano no disponible | Pixelcopter-PLE-v0 | no disponible en esta informacion | no disponible | Curso Deep RL de Hugging Face |
| Variante con lookahead mas corto (mencionada por el autor) | no disponible | Pixelcopter-PLE-v0 | 100 / 104 vuelos en desarrollo | no disponible | no disponible |

No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La recompensa de 1.761,40 +/- 2,01 es una muestra; el autor advierte explicitamente de que no hay garantia universal de supervivencia ni maximo fijo de recompensa.
- El planificador asume la pantalla estandar de 48 x 48, la velocidad de scroll, los tamanos de sprite y la dinamica del entorno fijado; cambios en el entorno invalidan las proyecciones.
- Las proyecciones de holgura son aproximadas: las oclusiones cerca de las uniones del terreno pueden introducir discrepancias pequenas y la region de recuperacion mas alla de las paredes visibles es una heuristica.
- El agente es especifico de PixelCopter-PLE-v0 y no generaliza a otras tareas ni a modelos de lenguaje.
- El estado del entorno depende de la secuencia de semillas: el vuelo del curso arranca con la instancia por defecto de PLE inicializada con 24 y el generador de la politica en 0; llamar a env.seed(24) por separado cambia la secuencia de inicializacion.
- La evaluacion usa temperatura 0,01 para concentrar la probabilidad cerca del logit mayor; a temperatura 1 el comportamiento puede diferir.
- La licencia no esta declarada en el repositorio, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Los resultados de benchmarks estan marcados como no verificados (verified: false) en el model-index.
- El control con pesos sin entrenar y el mismo extractor completo 0 de 40 vuelos en desarrollo; el autor senala que las ejecuciones difieren tambien en semillas de entrenamiento, por lo que no aislan el efecto causal de cada cambio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0
- Laboratorio de la Unidad 4 del curso Deep RL: https://huggingface.co/learn/deep-rl-course/en/unit4/hands-on
- Registro de gym-games (version fijada): https://github.com/simoninithomas/gym-games/tree/f31695e4ba028400628dc054ee8a436f28193f0b
- Implementacion de PLE para PixelCopter: https://github.com/ntasfi/PyGame-Learning-Environment/blob/3dbe79dc0c35559bb441b9359948aabf9bb3d331/ple/games/pixelcopter.py
- Course checker en Hugging Face Spaces: https://huggingface.co/spaces/ThomasSimonini/Check-my-progr (enlace truncado en la informacion proporcionada)

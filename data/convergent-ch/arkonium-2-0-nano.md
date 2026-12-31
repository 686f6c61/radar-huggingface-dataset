# Convergent-ch/Arkonium-2.0-Nano

## Resumen

Arkonium 2.0 Nano es una red neuronal para motores de ajedrez desarrollada por Convergent, un laboratorio de IA independiente con sede en Suiza. Con 79.565 parámetros y un fichero ONNX de 0,2 MB, el modelo evalúa posiciones de ajedrez y propone jugadas, pensado para ser integrado en un motor de búsqueda PUCT Monte Carlo tree search (MCTS) que se ejecuta íntegramente en CPU, sin necesidad de GPU.

Su relevancia radica en la relación entre tamaño y rendimiento: con menos de 80.000 parámetros alcanza una fuerza medida de 2574 Elo en la escala `UCI_Elo` de Stockfish 18 a 1 segundo por jugada, gracias a que combina una red muy ligera con búsqueda intensiva. Esto lo convierte en un caso útil para investigar motores de ajedrez de bajo coste computacional y despliegue en entornos con recursos limitados.

Los pesos se inicializaron de forma aleatoria y se entrenaron desde cero en dos fases: primero con posiciones de Lichess etiquetadas por Stockfish y después mediante destilación del modelo mayor Arkonium 1.6-Max (58,3M de parámetros). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet (trunk de 24 canales y 6 bloques residuales) con cabeza de política from-to attention (dimensión de clave 16) y cabeza de valor |
| Parametros totales | 79.565 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: entrada de 18 planos de 8 x 8 desde el lado al que le toca mover |
| Tipos de cuantizacion | FP16 (ONNX); el repositorio incluye pesos en safetensors para el motor en Python |
| Idiomas soportados | no disponible (modelo específico de ajedrez, no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) y safetensors |

## Arquitectura y entrenamiento

La red es un SE-ResNet reducido a 24 canales y 6 bloques residuales. La entrada son 18 planos de 8 x 8 desde la perspectiva del bando que mueve. La cabeza de política utiliza atención from-to con dimensión de clave 16 y produce 4168 logits: 4096 correspondientes a `from*64+to` más 72 para promociones menores. La cabeza de valor devuelve un logit, y la puntuación esperada para el bando que mueve se calcula como `tanh(logit / 2)`. Las interfaces ONNX usan una entrada `planes` de forma [B,18,8,8] y salidas `policy` [B,4168] y `value` [B].

Antes del entrenamiento completo se compararon tres configuraciones de unos 79,5K parámetros entrenadas con 5M de posiciones: 32 canales x 3 bloques (79.489 parámetros, entropía cruzada de política en holdout 2,452, BCE de valor 0,601, top-1 31,2 %), 28 x 4 (79.685, 2,441, 0,602, 31,3 %) y 24 x 6 (79.565, 2,439, 0,601, 31,5 %). Ganó la más profunda y estrecha por un margen pequeño.

El entrenamiento completo empleó aproximadamente 83M de posiciones en una sola RTX 3060 Ti en menos de una hora de tiempo de GPU. La fase 1 (16 minutos) usó 40M de posiciones del dataset `Lichess/chess-position-evaluations` (CC0) con evaluaciones de Stockfish como objetivos, con planificador WSD, learning rate 2e-3 y batch 1024. La fase 2a (11 minutos) añadió 29M de posiciones mediante destilación de Arkonium 1.6-Max, mezclando su política y valor con los objetivos de Stockfish a learning rate 1e-3. La fase 2b (unos 5 minutos) añadió 13,7M de posiciones más de destilación a learning rate 4e-4, con ganancias marginales (top-1 pasó de 37,63 % a 37,69 %). En el holdout compartido de Arkonium (200.000 posiciones), Nano tras la fase 1 obtuvo top-1 37,0 %, MSE de valor 0,093 y CE de política 2,160; tras la fase 2, top-1 37,7 %, MSE 0,089 y CE 2,129.

## Capacidades

- Evaluación de posiciones de ajedrez y predicción de jugada mediante política de 4168 logits.
- Búsqueda mediante PUCT Monte Carlo tree search integrada en el motor C++ de Arkonium 2.0 Lightning.
- Funcionamiento íntegro en CPU con ONNX Runtime (`UseGPU=false`).
- Integración como motor UCI en cualquier interfaz de ajedrez compatible con UCI.
- Opciones UCI de búsqueda: `CPuct`, `FPU`, `PolicyTemp`, `Batch` y `Move Overhead`.
- Inferencia en Python mediante `uci.py` (más lenta) y juego en terminal con `play.py`.
- No dispone de generación de texto, razonamiento general, visión, audio ni tool calling: es un modelo específico de ajedrez.

## Casos de uso

- Motor de ajedrez local en equipos sin GPU: al ejecutarse en CPU con ONNX Runtime, puede integrarse en portátiles, Raspberry Pi o servidores sin acelerador y utilizarse desde una interfaz UCI como analizador doméstico.
- Análisis de partidas y estudio de aperturas: la cabeza de política y el valor permiten evaluar posiciones durante la revisión de partidas propias o de terceros con un coste computacional mínimo.
- Entrenamiento y docencia de motores de ajedrez: el código de entrenamiento y los registros permiten reproducir un pipeline completo de entrenamiento desde cero en una única GPU consumer en menos de una hora.
- Investigación en destilación de modelos pequeños: sirve como caso de estudio de destilación de un modelo de 58,3M de parámetros a uno de 79,5K con ganancia medida en el holdout.
- Benchmarking de MCTS en CPU: los datos de nodos por segundo (unos 7.000 en tres partidas en paralelo y unos 12.700 en solitario) sirven para calibrar motores de búsqueda en hardware modesto.
- Generación de datasets y partidas de entrenamiento para reinforcement learning: un oponente de 2574 Elo en CPU y bajo coste puede generar partidas de forma masiva sin consumir GPU.
- Integración en bots de ajedrez para entornos con límites de recursos: al ser un fichero ONNX de 0,2 MB, encaja en contenedores ligeros y servicios con restricciones de memoria.

## Benchmarks y rendimiento

Resultados en el holdout compartido de Arkonium (200.000 posiciones):

| Modelo | Parametros | Top-1 | Value MSE | Policy CE |
|---|---|---|---|---|
| Nano tras fase 1 | 79.565 | 37,0 % | 0,093 | 2,160 |
| Nano tras fase 2 | 79.565 | 37,7 % | 0,089 | 2,129 |
| Arkonium 2.0 Lightning | 5,4M | 52,8 % | 0,036 | 1,536 |

Partidas frente a Stockfish 18 con `UCI_LimitStrength`, Threads 1, Hash 16 MB, 1 segundo por jugada en ambos bandos, 6 pares de aperturas por ajuste (semilla 57501, colores intercambiados) y 200 plies tras la apertura:

| Ajuste de Stockfish 18 | Victorias | Tablas | Derrotas | Sin terminar |
|---|---|---|---|---|
| 1900 | 9 | 2 | 1 | 0 |
| 2200 | 8 | 1 | 2 | 1 |
| 2500 | 6 | 1 | 5 | 0 |
| 2800 | 5 | 2 | 3 | 2 |

Estimación de fuerza: 2574 Elo con intervalo del 95 % de [2437, 2708], en la escala `UCI_Elo` de Stockfish 18.

## Requisitos de hardware

- Modelo diseñado para inferencia en CPU; no requiere GPU. El repositorio especifica que el motor C++ incluye únicamente la build de CPU de ONNX Runtime.
- Tamaño de fichero ONNX: 0,2 MB en FP16, por lo que la memoria necesaria para los pesos es despreciable.
- Rendimiento de búsqueda medido: aproximadamente 7.000 nodos por segundo por partida con tres partidas en paralelo en la misma CPU, y unos 12.700 nodos por segundo en solitario.
- Entrenamiento completo realizado en una RTX 3060 Ti en menos de una hora de tiempo de GPU.
- Despliegue: motor C++ `bin/lightning.exe` (Windows, con `bin/lightning.onnx` cargado por defecto) e implementación en Python (`python/uci.py` con `arkonium-2.0-nano.safetensors`).
- Integración con interfaces de ajedrez mediante el protocolo UCI.
- No consta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Escala de fuerza | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arkonium 2.0 Nano | 79.565 | 2574 [2437, 2708] en escala `UCI_Elo` de Stockfish 18 a 1 s por jugada | Apache 2.0 | ONNX y safetensors en Hugging Face |
| Arkonium 2.0 Lightning | 5,4M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Arkonium 1.6-Max | 58,3M | 3096 en escala Stockfish 18 a 1,5 s por jugada | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- La nota de 2574 Elo corresponde a la escala `UCI_Elo` de Stockfish 18 y no es comparable con ratings FIDE ni con ratings de plataformas en línea.
- La muestra de partidas es pequeña (48 partidas), por lo que el intervalo de confianza es amplio [2437, 2708].
- El resultado depende de la CPU y del control de tiempo; la medición se hizo con tres partidas compartiendo una CPU.
- La red por sí sola es mucho más débil que los modelos mayores de la familia (top-1 37,7 % frente a 52,8 % de Lightning); la mayor parte de la fuerza proviene de la búsqueda.
- El campo `player_device` de `results/rate-sf18-1s.json` indica "cuda" por ser un valor por defecto fijo del script de rating, aunque las partidas se jugaron en CPU según el campo `search`.
- El repositorio ocupa 0,0 GB y el fichero ONNX requiere la build de CPU de ONNX Runtime incluida en el paquete.
- Licencia Apache 2.0: se permite el uso comercial, pero debe conservarse el aviso de copyright y la licencia, y en caso de redistribución modificada aplicar las obligaciones estándar de Apache 2.0 (indicación de cambios y aviso de la licencia).
- No procesa lenguaje natural, por lo que no puede usarse como asistente conversacional ni en tareas fuera del ajedrez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Nano
- Arkonium 2.0 Lightning: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Arkonium 1.6-Max: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Dataset Lichess/chess-position-evaluations: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Página del modelo en Convergent: https://convergent-web.vercel.app/models/arkonium-2-0-nano
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about

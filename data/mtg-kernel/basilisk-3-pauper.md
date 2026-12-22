# mtg-kernel/basilisk-3-pauper

## Resumen

Basilisk 3 for Magic: The Gathering Pauper es una red neuronal de politica y valor entrenada mediante aprendizaje por refuerzo para jugar al formato Pauper de Magic: The Gathering. La publica el proyecto mtg-kernel y corresponde a los parametros entrenados del reproductor nativo de Spellbench (version 1.4.0 para Windows). El modelo puntua movimientos legales y estima el valor de una posicion desde la perspectiva del jugador que actua, tarea clasica de un agente de juego de informacion imperfecta.

Tecnicamente es una red pequena: 1.230.994 parametros, embeddings de carta de 16 dimensiones y 64 unidades ocultas, empaquetada en un unico fichero Safetensors en float32 con 33 tensores. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que consume tensores de caracteristicas producidos por el codificador FlatV7 y devuelve logits por accion candidata mas un escalar de valor.

Su interes practico esta en que el fichero de pesos es autonomo y verificable byte a byte frente al reproductor original, con un ejemplo en NumPy que corre en CPU. El alcance esta acotado a seis barajas Pauper concretas (Affinity, Burn, CawGates, Faeries, Rally y Spy) y al reglamento implementado por el motor de reglas del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica y valor `kernel-policy-value-net-8` (pooling de objetos de juego y sus relaciones, puntuacion de acciones y cabeza de valor escalar) |
| Parametros totales | 1.230.994 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la entrada es un tensor de caracteristicas FlatV7 por decision) |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (33 tensores float32 con nombres y formas originales); checkpoint nativo JSON con valores float32 como patrones de bits de 32 bits |

## Arquitectura y entrenamiento

La red `kernel-policy-value-net-8` recibe del codificador FlatV7 las caracteristicas del jugador que actua y una fila por cada eleccion legal determinada por el motor de reglas. Internamente agrupa (pool) los objetos de juego y sus relaciones, puntua cada accion candidata contra el estado codificado y produce ademas un valor escalar independiente. Los hiperparametros publicados son 16 dimensiones de embedding de carta y 64 unidades ocultas, para un total de 1.230.994 parametros.

El entrenamiento es de aprendizaje por refuerzo, segun la etiqueta `reinforcement-learning` y la documentacion del reproductor. El export publicado es solo de inferencia: no incluye trayectorias de entrenamiento ni estado de optimizador reanudable (los campos de optimizador del checkpoint nativo son marcadores en cero). Los ficheros en `weights/init-generated-b/` describen la inicializacion original que requiere el cargador nativo. No se detallan en la informacion disponible el numero de episodios, la composicion del dataset ni si se emplearon tecnicas de ajuste adicionales.

## Capacidades

- Puntuacion de acciones legales: devuelve logits por cada movimiento candidato (por ejemplo, `keep` frente a `mulligan` en una mano inicial de Burn con logits cercanos a `[4.3484, -16.5655]`).
- Estimacion de valor de posicion: produce un escalar de valor desde la perspectiva del jugador que actua; en el ejemplo publicado el valor es aproximadamente `0.6454`.
- Soporte de mulligan de Londres y de seis barajas Pauper: Affinity, Burn, CawGates, Faeries, Rally y Spy.
- Integracion con busqueda: el reproductor puede anadir busqueda "Fast" sobre esta politica.
- Muestreo opcional: el ejemplo nativo permite `--sampled` con semilla; por defecto elige la fila de mayor puntuacion.
- Ejecucion en CPU mediante un forward pass en NumPy incluido en el repositorio.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Evaluacion de agentes de juego: usar los logits y el valor para comparar decisiones de Basilisk 3 frente a otros agentes o frente a jugadores humanos en las seis barajas soportadas, aprovechando que el checkpoint coincide bit a bit con el reproductor original.
- Analisis de decisiones en manos iniciales: el ejemplo publicado permite puntuar `keep` frente a `mulligan` en una mano de Burn y estudiar la calibracion del valor estimado en ese tipo de decisiones.
- Integracion en un motor de busqueda propio: emplear la politica como funcion de evaluacion o como prior de expansion dentro de un buscador (el propio reproductor anade busqueda Fast sobre ella) para explorar lineas de juego en Pauper.
- Investigacion en RL para juegos de informacion imperfecta: al ser una red de 1,2 millones de parametros con export de inferencia limpio y verificable, sirve como caso de estudio reproducible de politica y valor en un juego de cartas coleccionables.
- Desarrollo de herramientas de analisis de partidas: cargar los pesos con `safetensors.numpy.load_file` y puntuar estados intermedios generados por el motor de reglas para detectar errores de linea en partidas grabadas.
- Prototipado de reproductores alternativos: el contrato de entrada FlatV7 y el ejemplo en NumPy permiten portar la inferencia a otros lenguajes o entornos sin depender del ejecutable nativo de Windows.
- Comparacion de versiones del modelo: Basilisk 4 comparte contrato de entrada y disposicion de ficheros, lo que facilita evaluar la evolucion entre versiones con el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una comprobacion de inferencia concreta (logits cercanos a `[4.3484, -16.5655]`, valor aproximado `0.6454` y eleccion `keep` en una mano inicial de Burn) y la verificacion de que los 33 tensores Safetensors coinciden bit a bit con los parametros nativos.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, inferior a 10 MB para los pesos en float32 (el fichero descargable pesa 4,9 MB); el ejemplo en NumPy se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para un forward pass de 1,2 millones de parametros.
- Cabe en cualquier GPU consumer, integrada o incluso en entornos sin GPU.
- Opciones de despliegue: forward pass en NumPy con `safetensors` (ejemplo oficial), o el ejecutable nativo `spellbench_scorer_v1` del reproductor de Spellbench (con instrucciones de compilacion fijadas en el repositorio). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; por el tamano de la red y la ejecucion en CPU del ejemplo, la inferencia por decision es de milisegundos o menos, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basilisk 3 Pauper | 1.230.994 | no aplica | sin benchmarks; ejemplo de inferencia verificado | MIT | Hugging Face, pesos Safetensors y checkpoint nativo |
| Basilisk 4 Pauper | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face, mismo contrato de entrada y disposicion de ficheros |
| Otros agentes de juego para Pauper | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance restringido a seis barajas Pauper (Affinity, Burn, CawGates, Faeries, Rally y Spy); el rendimiento en otras barajas, reglamentos o codificaciones de caracteristicas se considera desconocido.
- Algunas elecciones no estan soportadas, incluidos los costes X en las listas de Elves y Wildfire.
- La entrada debe provenir del codificador FlatV7 y de las acciones legales determinadas por el motor de reglas; una lista de barajas o nombres de cartas por si solos no son suficientes.
- El valor estimado puede estar mal calibrado, segun advierte el propio autor.
- Los resultados en coma flotante varian ligeramente segun la plataforma.
- El ejemplo publicado omite simulacion de partida, propuestas agrupadas y busqueda; para un reproductor completo hay que anadir esos componentes.
- El export es solo de inferencia: no contiene trayectorias de entrenamiento ni estado de optimizador reanudable, por lo que no sirve para reanudar entrenamiento.
- La licencia MIT cubre pesos y codigo de ejemplo; el proyecto es contenido no oficial de fans y Wizards of the Coast no esta afiliada ni lo respalda. Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de modelos de lenguaje, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/basilisk-3-pauper
- Pesos en Safetensors: https://huggingface.co/mtg-kernel/basilisk-3-pauper/resolve/main/model.safetensors?download=true
- Ficheros del reproductor nativo: https://huggingface.co/mtg-kernel/basilisk-3-pauper/tree/main/weights
- Demo para jugar contra Basilisk: https://jackmaiorino.github.io/spellbench/play/
- Repositorio Spellbench (release play-v1.4.0): https://github.com/jackmaiorino/spellbench/releases/tag/play-v1.4.0
- Codificador FlatV7: https://github.com/mtg-kernel/mtg-kernel/blob/279c17bd1f78f063e6a27f2c34fc31bbfb9f8fc9/mtg-kernel/src/native_flat_tensorizer_v7.rs
- Arquitectura kernel-policy-value-net-8: https://github.com/mtg-kernel/mtg-kernel/blob/d11d986d9db790425584512de1757d240a8553ff/mtg-kernel/src/native_policy_value_net_v1.rs
- Instrucciones de compilacion del scorer: https://github.com/jackmaiorino/spellbench/blob/3f0b829955758314255695f614955267007e46db/tools/basilisk/README.md
- Script de export de inferencia: https://github.com/jackmaiorino/spellbench/blob/3f0b829955758314255695f614955267007e46db/tools/basilisk/inference.py
- Ejemplo en NumPy: https://huggingface.co/mtg-kernel/basilisk-3-pauper/blob/main/example.py
- Checkpoint nativo: https://huggingface.co/mtg-kernel/basilisk-3-pauper/resolve/main/weights/df8328677cfa1a067facb4656fb55b752a2e411cc56b1a3746c660f2ef6abb85.json?download=true
- Sumas SHA256: https://huggingface.co/mtg-kernel/basilisk-3-pauper/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/mtg-kernel/basilisk-3-pauper/blob/main/LICENSE
- Basilisk 4 Pauper: https://huggingface.co/mtg-kernel/basilisk-4-pauper

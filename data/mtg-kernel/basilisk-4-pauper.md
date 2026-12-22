# mtg-kernel/basilisk-4-pauper

## Resumen

Basilisk 4 es una red neuronal de politica y valor entrenada mediante aprendizaje por refuerzo para jugar a Magic: The Gathering en el formato Pauper. Lo desarrolla el proyecto mtg-kernel, en el contexto del motor y entorno de investigacion Spellbench, y se publica como los parametros entrenados del reproductor nativo de Spellbench para Windows v1.4.0. Su funcion es puntuar las acciones legales disponibles en una posicion dada y estimar el valor de esa posicion desde la perspectiva del jugador que actua.

El modelo es muy pequeno: 1.230.994 parametros en float32 (unos 4,9 MB de pesos), con embeddings de carta de 16 dimensiones y 64 unidades ocultas. No es un modelo de lenguaje ni procesa texto libre: consume tensores de caracteristicas generados por el codificador FlatV7 a partir del estado del motor de reglas, y devuelve logits por accion candidata mas un escalar de valor. Su relevancia radica en que demuestra que un agente de refuerzo compacto puede jugar un juego de cartas complejo con reglas deterministas y ejecutarse en CPU, sirviendo como referencia reproducible para investigacion en IA para juegos.

El alcance es deliberadamente acotado: cubre seis mazos de Pauper (Affinity, Burn, CawGates, Faeries, Rally y Spy) y las reglas de mulligan de Londres. No hay informacion sobre idiomas, ya que el modelo no opera sobre lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | kernel-policy-value-net-8 (red de politica y valor con pooling de objetos y relaciones) |
| Parametros totales | 1.230.994 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de texto; la ventana la define el estado codificado por FlatV7) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (33 tensores en float32); tambien checkpoint nativo en JSON con valores float32 como patrones de bits de 32 bits |

## Arquitectura y entrenamiento

La arquitectura kernel-policy-value-net-8 es una red de politica y valor disenada especificamente para el estado de Magic: The Gathering. Utiliza embeddings de carta de 16 dimensiones y 64 unidades ocultas, aplica pooling sobre los objetos del juego y sus relaciones, puntua cada accion candidata contra el estado codificado y produce por separado un escalar de valor. La entrada la genera el codificador FlatV7, que aporta caracteristicas del jugador que actua y una fila por cada eleccion legal determinada por el motor de reglas; el mapeo de filas a acciones se realiza mediante `row_candidate_ids`.

El modelo se entrena con aprendizaje por refuerzo dentro de Spellbench, segun indica la etiqueta `reinforcement-learning` del repositorio. No se han publicado en la informacion disponible el numero de tokens, episodios ni la composicion del dataset de entrenamiento, ni detalles sobre tecnicas como RLHF o DPO (que no aplican a un modelo de este tipo). El checkpoint publicado es una exportacion de inferencia: los campos de optimizador son marcadores a cero y no incluye trayectorias de entrenamiento ni estado reanudable. Los 33 arrays de safetensors coinciden bit a bit con los parametros nativos, verificables con el archivo SHA256SUMS.

## Capacidades

- Puntuacion de acciones legales: asigna un logit a cada movimiento candidato (por ejemplo, keep frente a mulligan en la mano inicial).
- Estimacion de valor de posicion: devuelve un escalar con el valor esperado desde la perspectiva del jugador que actua.
- Juego en Pauper: cubre seis mazos (Affinity, Burn, CawGates, Faeries, Rally y Spy) con reglas de mulligan de Londres.
- Inferencia en CPU: el forward pass de ejemplo se implementa en NumPy y no requiere GPU.
- Integracion con busqueda: los pesos se usan como base para los modos Fast (por defecto), Deep y Branching de 25 minutos del reproductor nativo.
- Muestreo opcional: el scorer nativo admite `--sampled` para muestreo con semilla; por defecto elige la fila de mayor puntuacion.
- No soporta tool calling, function calling, agentes genericos, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en IA para juegos de cartas: usar la red como politica de referencia en experimentos de refuerzo o de busqueda sobre el entorno Spellbench, comparando politicas entrenadas con la linea base.
- Reproduccion de resultados: cargar los pesos en NumPy con el ejemplo publicado y verificar que los logits de una mano inicial de Burn se aproximan a `[-3.9437, -4.7075]` y el valor a `0.4406`, como control de integridad del pipeline.
- Evaluacion de agentes rivales: enfrentar politicas propias contra Basilisk 4 en los seis mazos soportados para medir win rate y detectar debilidades del agente propio.
- Prototipado de motores de reglas: integrar la red en un motor de Magic propio que reproduzca la interfaz FlatV7 y usar sus puntuaciones como senal de validacion del codificador de caracteristicas.
- Analisis de decisiones: extraer los logits por accion candidata en posiciones concretas para estudiar que jugadas prioriza el agente y con que margen, util en analisis de partidas.
- Despliegue ligero en entornos sin GPU: ejecutar el scorer nativo o el forward pass en NumPy en maquinas modestas, ya que el modelo ocupa 4,9 MB y no necesita aceleracion por hardware.
- Educacion y divulgacion: usar el ejemplo minimo de Python como caso practico de inferencia de una red de politica y valor en un dominio de reglas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los 1.230.994 parametros en float32 ocupan unos 4,9 MB y caben en RAM de cualquier equipo.
- GPU recomendadas: no aplica; la inferencia de ejemplo corre en CPU con NumPy.
- Cabe en cualquier GPU de consumo, aunque no es necesaria.
- Opciones de despliegue: forward pass en Python con NumPy y safetensors (ejemplo incluido), o el scorer nativo `spellbench_scorer_v1` del reproductor de Spellbench (ejecutable propio, con instrucciones de compilacion fijadas en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante en el reproductor es la busqueda (modos Fast, Deep y Branching), no la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basilisk 4 (Pauper) | 1.230.994 | no aplica (estado FlatV7) | sin benchmarks publicados | MIT | Hugging Face, pesos safetensors y checkpoint nativo |
| Basilisk 3 (Pauper) | no disponible | mismo contrato de entrada y estructura de archivos | sin benchmarks publicados | no disponible | Hugging Face (mtg-kernel/basilisk-3-pauper) |

No se dispone de datos sobre otros modelos comparables de IA para Magic: The Gathering en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido a seis mazos de Pauper; el rendimiento en otros mazos, formatos o codificaciones de caracteristicas es desconocido.
- Algunas elecciones no estan soportadas, incluidos los costes X en las listas Elves y Wildfire.
- Requiere el motor de reglas y el codificador FlatV7: una lista de mazos o nombres de cartas por si solos no bastan para construir la entrada.
- El valor estimado puede estar mal calibrado; los logits son puntuaciones antes de softmax y no probabilidades.
- Los resultados en coma flotante varian ligeramente segun la plataforma.
- El ejemplo publicado omite simulacion de partida, propuestas agrupadas y busqueda, por lo que no reproduce el comportamiento completo del reproductor.
- El checkpoint es solo de inferencia: no contiene trayectorias ni estado de optimizador reanudable.
- Riesgo de sesgo hacia el meta de Pauper y las lineas de juego presentes en los datos de entrenamiento; no se han documentado analisis de sesgo.
- La licencia MIT cubre los pesos y el codigo de ejemplo, pero el proyecto es contenido no oficial de fans: Wizards of the Coast no esta afiliado ni respalda el proyecto, y Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/basilisk-4-pauper
- Pesos (safetensors, 4,9 MB): https://huggingface.co/mtg-kernel/basilisk-4-pauper/resolve/main/model.safetensors?download=true
- Archivos nativos del reproductor: https://huggingface.co/mtg-kernel/basilisk-4-pauper/tree/main/weights
- Demo para jugar contra Basilisk: https://jackmaiorino.github.io/spellbench/play/
- Repositorio Spellbench: https://github.com/jackmaiorino/spellbench
- Release del reproductor Windows v1.4.0: https://github.com/jackmaiorino/spellbench/releases/tag/play-v1.4.0
- Codificador FlatV7: https://github.com/mtg-kernel/mtg-kernel/blob/279c17bd1f78f063e6a27f2c34fc31bbfb9f8fc9/mtg-kernel/src/native_flat_tensorizer_v7.rs
- Arquitectura kernel-policy-value-net-8: https://github.com/mtg-kernel/mtg-kernel/blob/d11d986d9db790425584512de1757d240a8553ff/mtg-kernel/src/native_policy_value_net_v1.rs
- Instrucciones de compilacion del scorer: https://github.com/jackmaiorino/spellbench/blob/3f0b829955758314255695f614955267007e46db/tools/basilisk/README.md
- Exportacion de inferencia: https://github.com/jackmaiorino/spellbench/blob/3f0b829955758314255695f614955267007e46db/tools/basilisk/inference.py
- Checkpoint nativo (JSON): https://huggingface.co/mtg-kernel/basilisk-4-pauper/resolve/main/weights/a7dd5e070f710bb2d217b96b1ce6d1c83526b42ed8742f00473bfcb61cdd7f1c.json?download=true
- Sumas SHA256: https://huggingface.co/mtg-kernel/basilisk-4-pauper/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/mtg-kernel/basilisk-4-pauper/blob/main/LICENSE
- Basilisk 3 (Pauper): https://huggingface.co/mtg-kernel/basilisk-3-pauper

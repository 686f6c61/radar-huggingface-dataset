# alinalabaz/microduck-tug-rating-v15

## Resumen

`alinalabaz/microduck-tug-rating-v15` es una politica de control para robots simulados dentro de la competicion Microduck Arena, en concreto para la modalidad Tug of War (tira y afloja). Lo desarrolla el usuario alinalabaz y se publica como un unico fichero ONNX que recibe 61 observaciones y emite 14 acciones. No es un modelo de lenguaje: es una politica de robotica entrenada mediante aprendizaje por refuerzo (PPO) sobre redes neuronales de cuatro capas.

La entrada combina dos mecanismos: cinco cintas de acciones en bucle abierto (las cinco "rating bouts" de la evaluacion) que la politica reconoce por los angulos articulares de la pose inicial y reproduce, y una red afinada que actua desde el primer paso en cualquier otro combate, incluidos todos los combates de copa. La red parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y fue afinada con PPO durante 575 iteraciones (56 millones de pasos de control, 26 minutos en una GPU).

Es relevante por su caracter de remezcla incremental: respecto a su entrada anterior `tug-rating-v14` solo cambian las cintas de rating (mejora de 169,001843 cm a 169,001877 cm), mientras que la red subyacente es identica respuesta por respuesta. El modelo esta declarado explicitamente como solo simulacion y no como controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (politica de control para robotica simulada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (un unico fichero) |
| Libreria | microduck |
| Pipeline | robotics |
| Region | us |

## Arquitectura y entrenamiento

La politica es una red de cuatro capas con 61 entradas (observaciones del robot) y 14 salidas (acciones). Incluye un normalizador de observaciones heredado sin modificar de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revision `916771bd`. Para las cinco rating bouts, la politica detecta el inicio a partir de los angulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la accion emitida en el paso anterior. En cualquier otro combate actua la red directamente desde el primer paso.

El afinado se realizo con PPO en el entorno de entrenamiento oficial `microduck_challenges.tug_of_war`, con 4096 combates simulados en paralelo contra entradas publicadas de la copa congeladas y redibujadas en cada reinicio: peso 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; peso 1 para otras siete entradas; peso 0,5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. Durante las primeras 40 iteraciones solo aprendio el critico. La recompensa se baso principalmente en ganar o perder el combate, con los terminos de estilo del entorno al 0,3 de su peso, sin penalizacion por caida y sin aleatorizacion del robot. El fichero publicado corresponde a la iteracion 575, elegida entre 25 checkpoints. Ningun peso cambio mas de 0,014 respecto al punto de partida.

Las cintas de rating se obtuvieron por busqueda local estocastica sobre las cintas grabadas de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2@214749ed` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd@a3b5dcff`, modificando unas pocas acciones cerca del final del combate y conservando los cambios que mejoraban la puntuacion en el evaluador de la Arena.

## Capacidades

- Control de un robot simulado en la modalidad Tug of War de Microduck Arena.
- Reproduccion determinista de cinco cintas de acciones en bucle abierto para las rating bouts, identificadas por la pose inicial.
- Politica reactiva de red neuronal para combates de copa con semilla aleatoria secreta.
- Aprendizaje por refuerzo (PPO) afinado contra un campo de entradas publicadas de la copa.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingues.

## Casos de uso

- Evaluacion comparativa en Microduck Arena: la entrada puede enviarse a la Arena para medir su puntuacion en las cinco rating bouts y en combates de copa frente a otras entradas publicadas, gracias a que el evaluador `arena.tug.run_bout` es el mismo usado en el entrenamiento.
- Combates de copa en simulacion: la red afinada actua desde el primer paso contra semillas aleatorias, lo que permite usarla como participante en torneos de la Arena sin necesidad de cintas pregrabadas.
- Banco de pruebas de politicas de robotica: sirve como oponente congelado para evaluar otras politicas de Tug of War, ya que su comportamiento esta fijado en un unico fichero ONNX.
- Estudio de busqueda local sobre cintas de acciones: las cinco cintas y su metodo de generacion documentado permiten reproducir y comparar mejoras de 0,00014 a 0,00549 cm sobre las cintas originales de jrubiosainz.
- Analisis de transferencia entre entradas: al derivar de `rumezhak/tug-cup7-tug14-search-own` y de `DenRakEiw/songkran-duck-tug14`, permite estudiar como un afinado PPO de 56 millones de pasos mejora el rendimiento frente a sus antecesores.
- Referencia de documentacion de remezclas: la model card detalla que parte procede de cada modelo base, lo que resulta util para auditar cadenas de derivacion en entradas de la Arena.

## Benchmarks y rendimiento

Resultados medidos en combates de copa con `arena.tug.run_bout`, semillas aleatorias nuevas no usadas en entrenamiento ni en la seleccion de checkpoint, 40 combates por emparejamiento con lados intercambiados (victorias-derrotas; el resto termino en reinicio del solver):

| Oponente | Esta entrada (pato de copa) | Punto de partida (rumezhak) |
|---|---|---|
| rumezhak `tug-cup7-tug14-search-own` | 22-8 | no disponible |
| jrubiosainz `tug-c7-lastre008` | 32-4 | 19-12 |
| DenRakEiw `songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuacion en las cinco rating bouts: 169,04801 cm (semilla 1), 169,12542 cm (semilla 2), 168,81890 cm (semilla 3), 169,46293 cm (semilla 4) y 168,55413 cm (semilla 5). La puntuacion global de rating indicada en la model card es 169,001877 cm, frente a 169,001843 cm en `tug-rating-v14`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un unico fichero ONNX de red de cuatro capas, por lo que la huella es minima.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una sola GPU durante 26 minutos para 56 millones de pasos de control.
- Compatibilidad con GPU de consumo: no disponible de forma explicita, aunque por el tamano descrito (red de cuatro capas en ONNX) es previsible que quepa en cualquier GPU de consumo.
- Opciones de despliegue: runtime ONNX y el entorno `microduck_challenges.tug_of_war` / `arena.tug.run_bout` de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en copa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v15` | no disponible | no aplica | 318-12 frente a nueve entradas | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | 301-26 frente a nueve entradas; 8-22 frente a esta entrada | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | no disponible | no aplica | 4-32 frente a esta entrada | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no aplica | 4-31 frente a esta entrada | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulacion: la model card indica explicitamente que no es un controlador para un robot real.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica a una politica de control; si aplica el riesgo de sobreajuste al campo de entradas de la copa usado en el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Las cintas de rating solo se activan en las cinco rating bouts; en combates de copa con semilla aleatoria nunca se reproducen.
- La red subyacente es identica a la de `tug-rating-v14`, `tug-rating-v7` y `tug-rating-v8`; la unica diferencia respecto a `v14` son las cintas de rating, con una mejora de 0,000034 cm en la puntuacion global.
- El autor declara no saber si las cintas de `jrubiosainz/tug-cup7-rocm-2c9884b2` o la entrada "Tug Norris" de GinDuck se registraron primero, ya que ambas puntuan igual en las cinco rating bouts hasta cinco decimales.
- Los resultados de copa provienen de 40 combates por emparejamiento; parte de los combates termina en reinicio del solver y no cuenta como victoria ni derrota.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v15
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd

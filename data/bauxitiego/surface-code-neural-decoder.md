# Bauxitiego/surface-code-neural-decoder

## Resumen

`Bauxitiego/surface-code-neural-decoder` es un repositorio de pesos en PyTorch publicado por el usuario Bauxitiego que contiene cuatro redes neuronales entrenadas para decodificar el codigo de superficie (surface code), el esquema de correccion de errores cuantica mas extendido en la actualidad. El objetivo del trabajo es comparar estos decodificadores neuronales con minimum-weight perfect matching (MWPM), el decodificador estandar, en escenarios donde el modelo de ruido que se le proporciona a MWPM es incorrecto (crosstalk, tasas de error heterogeneas entre qubits).

Las cuatro arquitecturas son un perceptron multicapa (MLP), una ConvGRU, una red neuronal de grafos (GNN) y un transformer recurrente inspirado en AlphaQubit (Bausch et al., Nature, 2024), con atencion entre los detectores de una ronda y un estado recurrente por estabilizador entre rondas. La red mas grande tiene 1,17 veces los parametros de la mas pequena, y todas comparten optimizador y numero de pasos de entrenamiento, lo que permite una comparacion controlada.

El repositorio tiene un tamano de 0,1 GB, licencia MIT y esta orientado a investigacion en correccion de errores cuantica, no a inferencia de lenguaje. No se trata de un modelo de lenguaje: no hay pipeline, ni idiomas, ni contexto en el sentido habitual de la IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro redes: MLP, ConvGRU, GNN y transformer recurrente (estilo AlphaQubit) |
| Parametros totales | No disponible (la red mayor tiene 1,17x los parametros de la menor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` cargados con `torch.load(..., weights_only=False)` |
| Biblioteca | PyTorch |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | `Bauxitiego/surface-code-syndromes` |
| Distancias del codigo | d = 3 y d = 5 |
| Rondas | 3, 5 y 25 segun experimento |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro arquitecturas distintas que reciben sindromes (eventos de deteccion) del codigo de superficie y producen una decision de correccion. El MLP actua sobre la representacion completa del sindrome; la ConvGRU introduce convoluciones y recurrencia; la GNN modela el grafo de detectores y estabilizadores; y el transformer recurrente replica la idea de AlphaQubit con atencion entre los detectores de una misma ronda y un estado recurrente por estabilizador propagado entre rondas, aunque con un tamano mucho menor que el modelo original de Google. Cada checkpoint incluye los pesos, un umbral de decision seleccionado sobre datos de validacion y una mascara de padding, y el nombre del fichero codifica arquitectura, tipo de ruido, distancia, numero de rondas y tasa de error fisica (por ejemplo `mlp_A_d3_r3_p0.003.pt`).

El entrenamiento se realizo con el mismo optimizador y el mismo numero de pasos para todas las arquitecturas, con 400.000 shots y 12 epocas en la comparativa principal. Se evaluaron distintos modelos de ruido manteniendo constante el numero total de eventos de deteccion: ruido uniforme, crosstalk, tasas de error heterogeneas entre qubits (factores 1,0 y 1,75) y combinaciones de ambos. Ademas, se entrenaron redes con mediciones reales publicadas por Google en 2023 (datos de Sycamore) y se estudio el efecto del volumen de datos de entrenamiento con 120.000, 400.000 y 800.000 shots.

## Capacidades

- Decodificacion de sindromes del codigo de superficie a distancias 3 y 5.
- Comparacion controlada frente a MWPM con modelo de ruido correcto e incorrecto.
- Manejo de modelos de ruido no uniformes: crosstalk y tasas de error heterogeneas entre qubits.
- Evaluacion con datos experimentales reales de Google Sycamore (d = 3 y d = 5, 5 y 25 rondas).
- Cuatro arquitecturas alternativas para analisis comparativo de sesgos inductivos.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en correccion de errores cuantica: comparar decodificadores neuronales frente a MWPM bajo modelos de ruido mal especificados, que es precisamente el experimento para el que se publicaron estos pesos.
- Decodificacion en presencia de crosstalk: a distancia 3, las redes igualan a MWPM con el modelo de ruido correcto mientras MWPM con modelo uniforme empeora hasta 2,0x, lo que hace a estos decodificadores utiles cuando el ruido real no coincide con el asumido.
- Analisis de escalado con la distancia: los resultados a d = 3 y d = 5 permiten estudiar como degrada el rendimiento relativo de las redes neuronales al aumentar el tamano del codigo.
- Estudio del efecto del volumen de datos: la tabla de 120.000 a 800.000 shots permite planificar experimentos de entrenamiento y estimar cuantos sindromes hacen falta para acercarse a MWPM.
- Evaluacion con datos de hardware real: los pesos entrenados con mediciones de Sycamore sirven para probar decodificadores sobre trazas experimentales en lugar de simulaciones.
- Reproduccion de resultados: el codigo y el diseno de experimentos estan en GitHub, lo que permite reproducir las tablas publicadas y extenderlas a otras arquitecturas o modelos de ruido.
- Docencia y formacion: comparar MLP, ConvGRU, GNN y transformer recurrente sobre la misma tarea con presupuesto de entrenamiento identico es un caso de estudio util en cursos de machine learning aplicado a fisica.

## Benchmarks y rendimiento

Ruido no uniforme (mismo numero total de eventos de deteccion; ratio = error de MWPM con modelo uniforme / error de MWPM con modelo correcto):

| Distancia | Ruido | MWPM correcto | MWPM uniforme | Ratio | Mejor red | Mejor que MWPM uniforme |
|---|---|---|---|---|---|---|
| 3 | uniforme | 0,00652 | 0,00652 | 1,00x | 0,00617 | sin diferencia clara |
| 3 | crosstalk | 0,01531 | 0,02835 | 1,85x | 0,01536 | si |
| 3 | tasas 1,75 | 0,00639 | 0,00656 | 1,03x | 0,00591 | si |
| 3 | ambos, maximo | 0,01974 | 0,03949 | 2,00x | 0,02006 | si |
| 3 | tasas 1,0 | 0,00695 | 0,00702 | 1,01x | 0,00646 | si |
| 3 | tasas + crosstalk | 0,01229 | 0,02002 | 1,63x | 0,01195 | si |
| 5 | uniforme | 0,00334 | 0,00334 | 1,00x | 0,01111 | no, peor |
| 5 | crosstalk | 0,01603 | 0,02194 | 1,37x | 0,03611 | no, peor |
| 5 | tasas 1,75 | 0,00290 | 0,00335 | 1,16x | 0,01052 | no, peor |
| 5 | ambos, maximo | 0,02515 | 0,03575 | 1,42x | 0,04158 | no, peor |
| 5 | tasas 1,0 | 0,00317 | 0,00356 | 1,12x | 0,01507 | no, peor |
| 5 | tasas + crosstalk | 0,01117 | 0,01439 | 1,29x | 0,02854 | no, peor |

Ruido uniforme (modelo de MWPM correcto):

| Distancia | p | Sin correccion | MWPM | Mejor red | Arquitectura | Mejor |
|---|---|---|---|---|---|---|
| 3 | 0,001 | 0,02308 | 0,00072 | 0,00092 | MLP | sin diferencia clara |
| 3 | 0,003 | 0,06567 | 0,00641 | 0,00617 | MLP | sin diferencia clara |
| 3 | 0,005 | 0,10454 | 0,01668 | 0,01609 | MLP | sin diferencia clara |
| 3 | 0,01 | 0,18744 | 0,06056 | 0,05562 | MLP | red |
| 5 | 0,001 | 0,05801 | 0,00010 | 0,00262 | GNN | MWPM |
| 5 | 0,003 | 0,15393 | 0,00338 | 0,01111 | GNN | MWPM |
| 5 | 0,005 | 0,22917 | 0,01401 | 0,03736 | GNN | MWPM |
| 5 | 0,01 | 0,35625 | 0,08121 | 0,15477 | GNN | MWPM |

Efecto del volumen de datos (MLP a distancia 5):

| Shots de entrenamiento | Epocas | Tasa de error logico | Ratio frente a MWPM |
|---|---|---|---|
| 120.000 | 8 | 0,04079 | 12,1x |
| 400.000 | 25 | 0,01814 | 5,4x |
| 800.000 | 40 | 0,01118 | 3,3x |

Datos de Google Sycamore:

| Distancia | Rondas | Sin correccion | MWPM | Correlated matching | Mejor red |
|---|---|---|---|---|---|
| 3 | 5 | 0,29340 | 0,14790 | 0,13760 | 0,14090 (transformer) |
| 3 | 25 | 0,49010 | 0,43020 | 0,42410 | 0,48640 (transformer) |
| 5 | 5 | 0,38690 | 0,14730 | 0,12750 | 0,26430 (GNN) |
| 5 | 25 | 0,50520 | 0,43180 | 0,40650 | 0,50520 (transformer) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que los checkpoints individuales son muy pequenos y caben en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte PyTorch es suficiente (RTX 3060 o superior, A100/H100 no necesarias).
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bauxitiego/surface-code-neural-decoder | MLP, ConvGRU, GNN y transformer recurrente para decodificar surface code | No disponible (red mayor = 1,17x la menor) | MIT | Pesos en Hugging Face, codigo en GitHub |
| AlphaQubit (Bausch et al., Nature, 2024) | Transformer recurrente para decodificacion de surface code | No disponible; el transformer de este repo es "mucho mas pequeno" | No disponible | Paper publicado; pesos no disponibles en la informacion |
| MWPM (decodificador clasico) | Algoritmo de matching de peso minimo | No aplica (no neuronal) | No aplica | Implementaciones abiertas (p. ej. PyMatching) |

## Limitaciones y advertencias

- A distancia 5, MWPM con el modelo de ruido correcto supera a todas las redes en todos los casos evaluados; los decodificadores neuronales solo son competitivos a distancia 3.
- El rendimiento a distancia 5 depende fuertemente del volumen de datos: con 800.000 shots la ratio frente a MWPM sigue bajando (3,3x), por lo que los resultados no deben usarse para comparar arquitecturas con MWPM de forma general.
- Los resultados con datos de Sycamore muestran que las redes quedan por detras de MWPM y de correlated matching en la mayoria de configuraciones, salvo a d = 3 con 5 rondas, donde la diferencia esta dentro de los intervalos de confianza.
- Los checkpoints se cargan con `weights_only=False`, lo que permite ejecucion de codigo arbitrario al abrir el fichero; solo deben cargarse si la fuente es de confianza.
- Las definiciones de los modelos estan en el repositorio de GitHub, no en el de Hugging Face; sin ese codigo los pesos no son utilizables directamente.
- No hay informacion sobre cuantizacion, latencia ni despliegue en produccion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Bauxitiego/surface-code-neural-decoder
- Dataset: https://huggingface.co/datasets/Bauxitiego/surface-code-syndromes
- Codigo y diseno de experimentos: https://github.com/Bauxitiego/qec-neural-decoder
- AlphaQubit (Bausch et al., Nature, 2024): no se proporciona enlace en la informacion disponible; referencia citada en la model card.

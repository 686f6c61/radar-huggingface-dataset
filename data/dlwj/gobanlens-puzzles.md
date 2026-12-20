# dlwj/gobanlens-puzzles

## Resumen

GobanLens v5 es un banco de problemas de Go (weiqi) publicado por el usuario dlwj en Hugging Face, no un modelo de lenguaje ni una red neuronal entrenada. Se presenta como un conjunto de 1.440 puzzles verificados al 100% en cuanto a legalidad de jugadas, distribuidos de forma uniforme entre tableros de 9x9, 13x13 y 19x19 (480 por tamano). Su relevancia radica en que combina generacion mediante MCTS con KataGo y calibracion por nivel humano (HumanSL), lo que permite ofrecer problemas etiquetados por rango desde 20k hasta 5d.

El banco cubre seis categorias tematicas (tsumego de vida y muerte, tesuji y tactica, final sente, evitacion de trampas para kyu, direccion de apertura y forma/sabaki), con 240 problemas por categoria. La calibracion por rango incluye etiquetas 20k (671), 12k (116), 6k (192), 18k (52), 1d (204) y 5d (205), lo que lo hace util como recurso de entrenamiento y evaluacion para jugadores humanos y para pipelines de entrenamiento de agentes de Go.

No se dispone de informacion sobre arquitectura de red, parametros, contexto ni pesos descargables: el repositorio contiene un manifest con hash SHA-256 y los datos del banco de problemas, no un modelo ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; banco de datos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de datos con manifest SHA-256) |

## Arquitectura y entrenamiento

El repositorio describe un banco de 1.440 problemas de Go generados y verificados mediante una combinacion de MCTS (Monte Carlo Tree Search) con KataGo y calibracion HumanSL (Supervised Learning sobre partidas humanas). La verificacion de legalidad es del 100% segun la model card. No se detallan el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

La innovacion tecnica destacable es el uso de MCTS con KataGo como oraculo de correccion de jugadas y de HumanSL para asignar niveles de dificultad calibrados a rangos humanos reales (de 20k a 5d). El manifest incluido tiene el hash SHA-256 `ff995803ce5b0c728fc1828cf1a1fca3983cd15cd278ac9de523b57e5bd83525`, lo que permite verificar la integridad del conjunto.

## Capacidades

- Banco de 1.440 problemas de Go verificados legalmente al 100%.
- Cobertura equilibrada de tres tamanos de tablero: 9x9 (480), 13x13 (480) y 19x19 (480).
- Seis categorias tematicas con 240 problemas cada una: tsumego de vida y muerte, tesuji y tactica, final sente, evitacion de trampas para kyu, direccion de apertura y forma/sabaki.
- Calibracion por rango humano: 20k (671), 12k (116), 6k (192), 18k (52), 1d (204) y 5d (205).
- Generacion y validacion mediante MCTS con KataGo.
- Calibracion de dificultad mediante HumanSL.
- No incluye capacidades de generacion de texto, codigo, vision, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de jugadores humanos por nivel: los problemas etiquetados por rango (de 20k a 5d) permiten construir planes de estudio progresivos y asignar ejercicios adecuados a cada nivel sin revision manual.
- Evaluacion de agentes de Go: el banco sirve como conjunto de test para medir la tasa de acierto de un agente en categorias concretas (tsumego, tesuji, final) y por tamano de tablero.
- Generacion de material didactico: las categorias tematicas y los rangos permiten crear cuadernos de ejercicios impresos o digitales organizados por tema y dificultad.
- Validacion de pipelines de MCTS: al estar generados con MCTS y KataGo, los problemas pueden usarse para comprobar que un solver reproduce las soluciones esperadas y respeta la legalidad de jugadas.
- Investigacion sobre calibracion de dificultad: la combinacion de etiquetas HumanSL con rangos humanos permite estudiar como se distribuye la dificultad percibida en funcion del tamano de tablero y la categoria.
- Benchmark de modelos de Go: un conjunto con 1.440 problemas y manifest verificable por SHA-256 es adecuado como referencia reproducible en articulos y comparativas entre agentes.
- Filtrado de datos de entrenamiento: los problemas verificados legalmente pueden usarse como datos de alta calidad para entrenar o afinar redes de politica y valor en Go.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio contiene datos, no pesos de un modelo.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (no es un modelo ejecutable); el consumo se realiza descargando el repositorio de Hugging Face y verificando el manifest SHA-256.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre bancos de problemas comparables en la informacion proporcionada.

| Caracteristica | GobanLens v5 | Alternativas |
|---|---|---|
| Tipo | Banco de 1.440 problemas de Go | no disponible |
| Tamanos de tablero | 9x9, 13x13, 19x19 | no disponible |
| Categorias | 6 tematicas, 240 cada una | no disponible |
| Calibracion por rango | 20k a 5d (HumanSL) | no disponible |
| Licencia | MIT | no disponible |
| Verificacion | 100% legalidad, manifest SHA-256 | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no genera texto, codigo ni respuestas; es un conjunto de datos.
- No se dispone de informacion sobre sesgos, composicion exacta del dataset de entrenamiento ni procedencia de las partidas humanas usadas para HumanSL.
- La calibracion por rango depende de HumanSL y de KataGo; pueden existir sesgos derivados de la distribucion de niveles en los datos humanos de origen.
- La licencia MIT permite uso comercial y modificacion, pero no se especifican condiciones adicionales sobre atribucion ni sobre los datos subyacentes de KataGo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se detalla el formato exacto de los ficheros de problemas ni el esquema de campos, lo que puede requerir inspeccion manual del repositorio antes de integrarlo en produccion.
- La fecha de creacion indicada (2026-12-20) es posterior a la fecha actual, lo que sugiere un posible error de metadatos o una fecha programada; conviene verificarlo antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-puzzles
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

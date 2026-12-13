# JoshChomps/chesster

## Resumen

Chesster es un motor de ajedrez UCI escrito en Rust por JoshChomps que combina una evaluacion neuronal de tipo NNUE con una busqueda alfa-beta clasica. No es un modelo de lenguaje: es un motor de juego especializado que calcula jugadas, no texto. Su interes tecnico radica en la compactitud de su red de evaluacion (3,2 MB) y en el uso de capas ocultas con pesos ternarios, lo que reduce drasticamente los requisitos de computo frente a las NNUE convencionales de 8 bits.

La red tiene una forma de 768 entradas (caracteristicas pieza-casilla desde la perspectiva del bando que mueve), dos capas ocultas de 32 neuronas y una salida escalar interpretada como logit de probabilidad de victoria. La primera capa usa pesos enteros de 16 bits con actualizacion incremental por jugada, mientras que las dos capas ocultas emplean pesos ternarios (-1, 0, +1) con una escala por grupo de 64 y activaciones de 8 bits.

El motor se distribuye con binarios para Windows (AVX2) y Linux (x86-64 generico), la red integrada en el ejecutable y un informe tecnico de seis paginas. Su fuerza declarada es de aproximadamente 2600 en la escala `UCI_Elo` de Stockfish 19, una cifra que el propio autor advierte que no equivale a una calificacion CCRL ni FIDE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de evaluacion tipo NNUE (768 → 1024 → 32 → 32 → 1) con busqueda alfa-beta |
| Parametros totales | no disponible (red de 3,2 MB en formato `.chnet`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (motor de ajedrez, no modelo de lenguaje) |
| Tipos de cuantizacion | Primera capa: enteros de 16 bits; capas ocultas: pesos ternarios (-1, 0, +1) con escala por grupo de 64; activaciones de 8 bits |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | `.chnet` (formato propio, version 1) |
| Interfaz | Protocolo UCI |
| Lenguaje de implementacion | Rust |
| Hilos | 1 (sin ponderacion) |
| Comando `stop` | no soportado |

## Arquitectura y entrenamiento

La evaluacion se basa en una red de cuatro capas con forma 768 → 1024 → 32 → 32 → 1. Las entradas son caracteristicas pieza-casilla calculadas desde el punto de vista del bando que tiene el turno, y la salida es un valor escalar que se interpreta como logit de probabilidad de victoria. La primera capa, de 1024 neuronas, mantiene pesos enteros de 16 bits y se actualiza de forma incremental a medida que se realizan jugadas, una tecnica habitual en las NNUE para evitar recalcular la red completa en cada nodo de busqueda. Las dos capas ocultas de 32 neuronas usan pesos ternarios (-1, 0, +1) con una unica escala por cada grupo de 64 pesos, lo que permite sustituir multiplicaciones por sumas y restas y reduce el coste computacional.

El entrenamiento se realizo en PyTorch sobre una unica GPU T4 durante 8 epocas, con cuantizacion consciente (quantisation-aware) para las capas ternarias. Los datos proceden de la base de datos de evaluaciones de Lichess: 40 millones de posiciones con evaluaciones de Stockfish bajo licencia CC0. Solo se emplearon posiciones tranquilas (sin jaque y cuya mejor jugada no es una captura), descartando las puntuaciones de mate. La funcion de perdida combina una perdida de valor con una pequena perdida de politica de peso 0,02. El motor ejecuta una busqueda alfa-beta sobre esta evaluacion; el informe tecnico documenta la metodologia de prueba de cada cambio.

## Capacidades

- Calculo de jugadas de ajedrez mediante busqueda alfa-beta con evaluacion neuronal.
- Interfaz UCI compatible con cualquier GUI de ajedrez que soporte este protocolo.
- Ajuste de fuerza mediante la opcion `UCI_Elo` (medida contra Stockfish 19).
- Carga de redes alternativas mediante el argumento `--net` o la opcion UCI `EvalFile`.
- Comando `bench` con una firma de compilacion de 886815 nodos para verificar la build.
- Ejecucion en un solo hilo, sin ponderacion (no pondering).
- No soporta el comando `stop` de UCI.
- No procesa lenguaje natural, vision, audio ni tool calling: es exclusivamente un motor de ajedrez.

## Casos de uso

- Analisis de partidas en GUI de ajedrez: el motor se integra como cualquier engine UCI y sirve para revisar partidas, sugerir jugadas y detectar errores, con una fuerza de unos 2600 en la escala `UCI_Elo` de Stockfish 19.
- Entrenamiento de jugadores de nivel intermedio-avanzado: la opcion `UCI_Elo` permite fijar una fuerza cercana a la del jugador humano para practicar sin la presion de un motor de elite.
- Investigacion sobre redes NNUE compactas: la combinacion de primera capa de 16 bits con capas ocultas ternarias y una red de solo 3,2 MB constituye un caso de estudio reproducible para quienes investigan cuantizacion extrema en evaluacion de juegos.
- Desarrollo de motores de ajedrez: el codigo fuente en Rust, el entrenamiento en PyTorch y el informe tecnico permiten reutilizar la metodologia (datos de Lichess, perdida valor+politica, cuantizacion consciente) en proyectos propios.
- Pruebas de integracion UCI: el comando `bench` con firma fija de 886815 nodos facilita verificar que una build funciona correctamente en pipelines de CI.
- Despliegue en hardware modesto: al ser un binario unico con la red integrada y requerir solo CPU x86-64 (con AVX2 para el rendimiento completo), puede ejecutarse en servidores sin GPU o en equipos de escritorio convencionales.
- Comparacion de motores en torneos locales: su licencia AGPL-3.0 permite su uso en competiciones y pruebas internas siempre que se respeten las obligaciones de la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor contra Stockfish 19 en su ajuste `UCI_Elo`, a 10 s + 0,1 s por jugada, un hilo por motor, aperturas UHO con colores invertidos:

| Ajuste `UCI_Elo` de Stockfish | Puntuacion de Chesster | Partidas |
|---|---|---|
| 2500 | 72,3% | 500 |
| 2600 | 58,9% | 500 |
| 2700 | 45,4% | 500 |

Ejecuciones posteriores del mismo motor puntuaron entre 48,7% y 51,6% en los tres ajustes combinados, por lo que el autor situa la fuerza en torno a 2600 en esta escala. No se han publicado resultados en benchmarks estandar de ajedrez (CCRL, FIDE, etc.) en la informacion disponible; el propio autor advierte que la cifra no es una calificacion CCRL ni FIDE.

## Requisitos de hardware

- VRAM: no aplica; el motor se ejecuta en CPU y la red de 3,2 MB cabe en cache.
- CPU recomendada: x86-64 con AVX2 (binario `windows-x86-64-v3` y ruta rapida del binario Linux).
- CPUs sin AVX2: funcionan con el binario Linux generico, pero aproximadamente 6 veces mas lentas.
- Apple Silicon y otras CPUs ARM: usan la ruta lenta (no medida en esas plataformas por el autor).
- GPU: no necesaria para inferencia; solo se uso una T4 para el entrenamiento.
- Despliegue: binario autonomo con la red integrada; se integra en cualquier GUI o entorno que hable UCI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de ajedrez.
- Latencia y throughput: no disponibles; el unico dato de rendimiento es la firma de `bench` (886815 nodos).

## Comparativa con modelos similares

| Motor | Tipo de evaluacion | Tamano de red | Fuerza declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chesster | NNUE ternaria + alfa-beta | 3,2 MB | ~2600 en escala `UCI_Elo` de Stockfish 19 | AGPL-3.0-or-later | Binarios Windows/Linux y fuente en GitHub |
| Stockfish | NNUE + busqueda avanzada | no disponible | Muy superior (referencia de elite) | GPL-3.0 | Codigo abierto, multiplataforma |
| Motores NNUE genericos de ajedrez | NNUE convencional de 8 bits | variable | variable | variable | variable |

No se dispone de datos de benchmarks comparativos directos con otros motores en la informacion proporcionada; la comparacion con Stockfish se limita a los resultados de fuerza descritos en la seccion anterior.

## Limitaciones y advertencias

- La fuerza de ~2600 se mide contra el ajuste `UCI_Elo` de Stockfish 19 y no equivale a una calificacion CCRL ni FIDE; las ejecuciones posteriores mostraron variaciones de 48,7% a 51,6% en los tres ajustes combinados.
- Ejecuta un solo hilo y no soporta ponderacion, lo que limita su rendimiento en hardware multinucleo frente a motores que paralelizan la busqueda.
- El comando `stop` de UCI no esta implementado, lo que puede afectar a la integracion con algunas GUIs.
- En CPUs sin AVX2 el rendimiento cae aproximadamente 6 veces; en Apple Silicon y ARM usa la ruta lenta, no medida por el autor.
- Licencia AGPL-3.0-or-later: quien ejecute una version modificada de Chesster como servicio en red debe ofrecer el codigo fuente a sus usuarios, lo que condiciona su uso en productos comerciales cerrados.
- Al ser un motor de ajedrez, no tiene capacidades de lenguaje, vision, audio ni tool calling; no debe evaluarse como un modelo de IA generativa.
- No se han publicado resultados de sesgos, alucinacion o comportamiento en dominios fuera del ajedrez porque no aplican a su proposito.

## Enlaces

- Hugging Face: https://huggingface.co/JoshChomps/chesster
- Repositorio GitHub (codigo fuente, builds y LaTeX del informe): https://github.com/JoshChomps/chesster-engine-public
- Informe tecnico (PDF, 6 paginas): `chesster-report.pdf` en el repositorio de Hugging Face
- Dataset de evaluaciones de Lichess: https://huggingface.co/datasets/Lichess/chess-position-evaluations

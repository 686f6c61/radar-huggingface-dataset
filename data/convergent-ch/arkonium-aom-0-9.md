# Convergent-ch/Arkonium-AoM-0.9

## Resumen

Arkonium-AoM 0.9 es un motor de ajedrez neuronal publicado por Convergent, un laboratorio de IA independiente con sede en Suiza. Se construye sobre Arkonium 0.9 (una red residual de 20 bloques con 256 canales) mediante una arquitectura de "ejercito de modelos" (Army of Models): un divisor de entrada enruta cada posicion hacia especialistas por tipo de pieza, un especialista de mate y un especialista de finales. El tronco compartido permanece congelado y los especialistas se inicializan a partir de el.

El modelo resuelve el problema de la evaluacion y seleccion de jugadas en ajedrez combinando una politica y un valor neuronales con una busqueda PUCT de Monte Carlo (MCTS) equivalente a la de Arkonium 0.9, con salida compatible con el protocolo UCI. Cuenta con 44.471.665 parametros totales (25.234.441 del tronco y 19.237.224 de los especialistas) y se distribuye en un repositorio de 0,2 GB en formato PyTorch.

Su relevancia actual es experimental: con el mismo numero de visitas de busqueda iguala practicamente a Arkonium 0.9 (29,5 : 30,5 en 60 partidas) y resuelve mas puzzles dificiles (887/1050 frente a 874/1050 a 400 visitas), pero requiere aproximadamente 1,5 veces mas computo por posicion, por lo que a tiempo fijo es claramente mas debil (18 : 42 a 0,5 s por jugada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (20 bloques x 256 canales) con enrutado Mixture-of-Experts: divisor de entrada, 6 especialistas por tipo de pieza (peon, caballo, alfil, torre, dama, rey), especialista de mate y especialista de finales; busqueda PUCT MCTS |
| Parametros totales | 44.471.665 (25.234.441 tronco + 19.237.224 especialistas) |
| Parametros activos | No disponible (el enrutado es por posicion, no se publica el numero de parametros activos por inferencia) |
| Longitud de contexto | No disponible (no aplica en el sentido de LLM; el estado es la posicion de ajedrez) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de ajedrez, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria `pytorch`, repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El tronco es Arkonium 0.9, una red residual de 20 bloques con 256 canales que se mantiene congelada. Sobre el se anade un divisor de entrada (una cabeza pequena que predice que tipo de pieza juega la mejor jugada, partiendo de la estimacion del propio tronco y aprendiendo una correccion), seis especialistas de pieza (un bloque residual adicional mas una cabeza de jugadas cada uno, que solo ordenan las jugadas de su tipo de pieza), un especialista de mate (copia propia de los ultimos 4 bloques residuales con cabezas de politica y valor, para posiciones ya decididas con valor del tronco >= 0,95 en valor absoluto) y un especialista de finales (misma estructura, para posiciones donde el material no de peon de ambos bandos suma 12 o menos).

La combinacion de respuestas sigue tres rutas: ruta de pieza (aproximadamente el 78 % de las posiciones), donde `P(move) = P_divisor(tipo de pieza) x P_especialista(move | tipo de pieza)` y el valor procede del tronco; ruta de mate (aproximadamente el 10 %), donde el especialista de mate aporta politica y valor; y ruta de finales (aproximadamente el 12 %), donde los aporta el especialista de finales. Antes del entrenamiento se verifico numericamente que el conjunto reproduce exactamente la politica y el valor de Arkonium 0.9.

Los datos son las mismas 55,6 millones de posiciones de Lichess con evaluaciones de Stockfish usadas para Arkonium 0.9 (`Lichess/chess-position-evaluations`, CC0). Solo se entrenaron los especialistas y el divisor. El entrenamiento consistio en 20.000 pasos de 1.024 posiciones (20,5 millones de posiciones) en una RTX 3060 Ti durante aproximadamente 1,6 horas, con AdamW, tasa de aprendizaje 3e-4 y decaimiento coseno. Las perdidas fueron entropia cruzada sobre el tipo de pieza de las jugadas candidatas de Stockfish para el divisor, entropia cruzada sobre las jugadas del tipo de pieza ponderada por la fraccion del objetivo que recae en ese tipo para los especialistas de pieza, y entropia cruzada de politica mas entropia cruzada de valor en sus posiciones para los especialistas de mate y finales.

## Capacidades

- Generacion de jugadas de ajedrez con politica y evaluacion de posicion (valor) mediante red neuronal.
- Busqueda en arbol PUCT de Monte Carlo (MCTS) equivalente a la de Arkonium 0.9.
- Interfaz compatible con el protocolo UCI para motores de ajedrez.
- Enrutado dinamico por tipo de posicion: ruta de pieza, ruta de mate y ruta de finales.
- Resolucion de puzzles de ajedrez, con mejora en puzzles de nivel 2400+.
- Juego de partidas completas bajo reloj o con presupuesto fijo de visitas.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.
- No dispone de capacidades multilingues.

## Casos de uso

- Analisis de posiciones en herramientas de ajedrez: el modelo puede integrarse como motor UCI en interfaces de analisis para evaluar posiciones y sugerir jugadas, aprovechando la combinacion de politica y valor con busqueda MCTS.
- Resolucion de problemas tacticos y puzzles: con 400 visitas resuelve 887 de 1050 puzzles dificiles, lo que lo hace adecuado para entrenadores que generan ejercicios tacticos y verifican soluciones.
- Estudio de finales: el especialista de finales (activo en posiciones con material no de peon total <= 12) mejora la precision en esa fase (error MSE 0,0845 frente a 0,0860 de Arkonium 0.9), por lo que es util en modulos de analisis de finales.
- Deteccion de posiciones decididas: el especialista de mate se activa cuando el valor del tronco es >= 0,95 en valor absoluto, lo que permite acelerar la confirmacion de mates en posiciones ya ganadas o perdidas.
- Investigacion en arquitecturas Mixture-of-Experts para juegos: sirve como banco de pruebas reproducible para estudiar enrutado por especialistas con tronco congelado, con un coste de entrenamiento de 1,6 horas en una GPU consumer.
- Comparacion de estrategias de busqueda y presupuesto de computo: el modelo permite medir el compromiso entre visitas por jugada y fuerza de juego (29,5 : 30,5 a 400 visitas frente a 18 : 42 a 0,5 s por jugada), util para calibrar configuraciones de motor.
- Generacion de aperturas y partidas de entrenamiento: las partidas cabeza a cabeza se generaron con aperturas filtradas por Stockfish (profundidad 18, ventaja maxima de 0,8 peones), un flujo replicable para crear conjuntos de partidas etiquetadas.

## Benchmarks y rendimiento

Posiciones reservadas (200.000 posiciones no usadas en entrenamiento, mismo split que Arkonium 0.9):

| Ruta | Posiciones | Top-1 jugada, Arkonium 0.9 | Top-1 jugada, AoM | Error de valor (MSE), Arkonium 0.9 | Error de valor (MSE), AoM |
|---|---:|---:|---:|---:|---:|
| Todas | 200.000 | 51,82 % | 51,90 % | 0,0387 | 0,0385 |
| Pieza | 155.590 | 50,75 % | 50,82 % | 0,0358 | 0,0358 |
| Mate | 19.722 | 60,47 % | 60,57 % | 0,0025 | 0,0026 |
| Finales | 24.688 | 51,64 % | 51,83 % | 0,0860 | 0,0845 |

Enfrentamiento directo contra Arkonium 0.9 (60 partidas por ajuste, aperturas filtradas con Stockfish a profundidad 18 y ventaja maxima de 0,8 peones, cada apertura jugada con ambos colores):

| Ajuste | Victorias AoM | Tablas | Derrotas AoM | Marcador | Diferencia Elo (intervalo 95 %) |
|---|---:|---:|---:|---:|---:|
| 400 visitas por jugada | 16 | 27 | 17 | 29,5 : 30,5 | -6 (-58 a +47) |
| 0,5 s por jugada | 4 | 28 | 28 | 18 : 42 | -147 (-207 a -95) |

Estimacion de rating (escala `UCI_Elo` de Stockfish 18, Stockfish a un hilo, 0,5 s por jugada):

| Motor | Rating | Obtencion |
|---|---:|---|
| Arkonium 0.9 | 2910 (intervalo 95 % 2827 a 2990) | Medido: 96 partidas contra Stockfish 18 a niveles `UCI_Elo` fijos |
| Arkonium-AoM 0.9 | aproximadamente 2780 | Estimado a partir del enfrentamiento a 0,5 s por jugada |

Puzzles: 887/1050 resueltos frente a 874/1050 de Arkonium 0.9 a 400 visitas, principalmente en puzzles con rating 2400+. El rating de aproximadamente 2780 es una estimacion derivada del enfrentamiento contra Arkonium 0.9, no una medida directa contra Stockfish; no es un rating FIDE.

## Requisitos de hardware

- Entrenamiento: los especialistas y el divisor se entrenaron en una unica RTX 3060 Ti en aproximadamente 1,6 horas (20.000 pasos de 1.024 posiciones).
- Inferencia: el repositorio ocupa 0,2 GB en formato PyTorch; el modelo cabe holgadamente en GPUs consumer, incluida la RTX 3060 Ti usada en las pruebas.
- Rendimiento observado: aproximadamente 1.400 visitas por segundo para AoM frente a aproximadamente 2.100 visitas por segundo para Arkonium 0.9 en una RTX 3060 Ti.
- Coste computacional: aproximadamente 1,5 veces el computo por posicion de Arkonium 0.9.
- Uso con reloj: en el enfrentamiento a 0,5 s por jugada se compartio la GPU entre tres partidas simultaneas, lo que amplio la diferencia a favor de Arkonium 0.9; con una sola partida en GPU la brecha probablemente es menor.
- Otras GPUs (A100, H100, RTX 4090): no se han publicado datos especificos.
- Opciones de despliegue: el modelo declara interfaz UCI y busqueda MCTS, pero no se especifican en la informacion disponible integraciones concretas con vLLM, llama.cpp, Ollama ni TGI, ni otros frameworks de servicio para motores de ajedrez.
- Latencia y throughput: solo se conocen las visitas por segundo indicadas para la RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkonium-AoM 0.9 | 44,47 M (25,23 M tronco + 19,24 M especialistas) | No aplica | Top-1 51,90 %; MSE 0,0385; 887/1050 puzzles; ~2780 Elo estimado a 0,5 s | Apache 2.0 | Hugging Face (Convergent-ch) |
| Arkonium 0.9 | Tronco de 25,23 M indicado en la ficha de AoM | No aplica | Top-1 51,82 %; MSE 0,0387; 874/1050 puzzles; 2910 Elo medido a 0,5 s | No disponible en la informacion | Hugging Face (Convergent-ch/Arkonium-0.9) |
| Stockfish 18 | No disponible | No aplica | Motor de referencia para la escala `UCI_Elo` empleada en la evaluacion | No disponible en la informacion | No disponible en la informacion |

Otras alternativas de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras frente a Arkonium 0.9 son pequenas: los especialistas aprenden de los mismos datos que el tronco ya ha visto (ganancia de 0,08 puntos porcentuales en Top-1 sobre 200.000 posiciones).
- A tiempo fijo por jugada es peor que Arkonium 0.9: requiere aproximadamente 1,5 veces mas computo por posicion y pierde 18 : 42 a 0,5 s por jugada.
- Para jugar bajo reloj, el autor recomienda Arkonium 0.9 como motor mas fuerte.
- El rating de aproximadamente 2780 es una estimacion indirecta a partir del enfrentamiento contra Arkonium 0.9, aliviando parcialmente el efecto de compartir GPU entre tres partidas; no se ha evaluado directamente contra Stockfish y no es un rating FIDE.
- Riesgo de alucinacion: no disponible en la informacion; en el dominio de ajedrez el riesgo equivalente es la evaluacion erronea de posiciones, con un MSE de 0,0385 en posiciones reservadas.
- Sesgos conocidos: no disponible en la informacion.
- Limitaciones de contexto o idioma: el modelo no tiene capacidades linguisticas ni de contexto textual; se limita al dominio del ajedrez.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la model card no documenta restricciones adicionales. El dataset de entrenamiento (`Lichess/chess-position-evaluations`) se declara CC0.
- Caveats para produccion: el repositorio muestra 77 descargas y 0 likes, lo que indica un modelo poco validado por la comunidad; la fecha de creacion es el 26 de noviembre de 2026 y la ultima actualizacion el 25 de diciembre de 2026. Las cifras de rendimiento proceden de 60 partidas por ajuste, con intervalos de confianza amplios (-58 a +47 Elo a 400 visitas).
- No se han documentado cuantizaciones ni vias de despliegue alternativas; solo se menciona el formato PyTorch con interfaz UCI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-AoM-0.9
- Arkonium 0.9 (tronco): https://huggingface.co/Convergent-ch/Arkonium-0.9
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/arkonium-aom-0-9
- Lista de modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Dataset de entrenamiento: `Lichess/chess-position-evaluations` (CC0)
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.

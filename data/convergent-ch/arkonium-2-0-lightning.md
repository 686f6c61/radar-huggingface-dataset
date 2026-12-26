# Convergent-ch/Arkonium-2.0-Lightning

## Resumen
Arkonium 2.0 Lightning es una red neuronal para ajedrez de 5,4 millones de parametros desarrollada por Convergent, un laboratorio de IA independiente con sede en Suiza. No es un modelo de lenguaje: es el motor de evaluacion y politica de un motor de ajedrez completo, escrito en C++, que combina la red con una busqueda PUCT MCTS (Monte Carlo tree search) y expone una interfaz UCI estandar.

El modelo esta optimizado para tiempos de pensamiento muy cortos (0,01 s, 0,1 s y 1 s por jugada). Segun las mediciones del autor, alcanza los 2922 puntos en la escala `UCI_Elo` de Stockfish 18 con 0,1 s por jugada (intervalo del 95 %: 2863 a 2986, sobre 64 partidas), lo que lo convierte en una alternativa ligera y de baja latencia para ajedrez por ordenador, analisis de posiciones y entrenamiento de motores propios.

Su relevancia tecnica radica en la combinacion de una arquitectura squeeze-and-excitation ResNet de solo 10 bloques x 160 canales con cuantizacion FP16 y CUDA graphs, que logra 0,85 ms por evaluacion con batch 1 en una RTX 3060 Ti. Los pesos se inicializan aleatoriamente y se entrenan desde cero en dos fases (supervisado con evaluaciones de Stockfish de Lichess y destilacion de Arkonium 1.6-Max), sin partir de checkpoints de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con bloques squeeze-and-excitation, 10 bloques x 160 canales; cabeza de politica con atencion from-to y cabeza de valor |
| Parametros totales | 5.398.425 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; es un motor de ajedrez) |
| Tipos de cuantizacion | FP16 (ONNX Runtime con CUDA); no se documentan otras |
| Idiomas soportados | No disponible (no aplica; modelo especializado en ajedrez) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`lightning.onnx`), junto a binario `bin/lightning.exe` para Windows x64 |

## Arquitectura y entrenamiento
La red es un ResNet con 18 planos de entrada de 8x8 codificados desde la perspectiva del bando al que le toca mover, bloques squeeze-and-excitation y 10 bloques residuales de 160 canales. La cabeza de politica es una atencion from-to con 4168 logits de movimiento (incluye promociones menores) y la cabeza de valor devuelve un logit cuya puntuacion esperada es `tanh(logit / 2)`. Esta arquitectura es identica en diseno a la de Arkonium 1.6; el tamano 10 x 160 se eligio tras evaluar 8x128, 10x128, 10x160 y 12x192, buscando el mayor que mantuviera baja la latencia por llamada.

El entrenamiento se hizo desde cero en dos fases. La fase 1 utilizo la base de evaluaciones de Lichess (`Lichess/chess-position-evaluations`, CC0): 117,9 millones de posiciones durante 220.821 pasos y 226 millones de posiciones presentadas, con tasa de aprendizaje 2e-3 y 7,5 h en una RTX 3060 Ti; los objetivos eran los movimientos candidatos de Stockfish ponderados por la brecha de evaluacion y la puntuacion esperada de la mejor linea. La fase 2 destilo Arkonium 1.6-Max sobre 62,3 millones de posiciones durante 101.521 pasos y 104 millones de posiciones presentadas, con tasa 4e-4 y 3,2 h; la funcion de perdida de politica mezclaba 0,5 x objetivos de Stockfish + 0,5 x probabilidades de Max, y el valor 0,7 x Stockfish + 0,3 x Max. Se excluyeron las 200.000 posiciones reservadas de Arkonium 0.9. Un detalle destacable es que los datos etiquetados por 1.6-Max (top 8 de probabilidades y evaluacion por posicion) se generaron en Kaggle con 2x T4 y se protegieron con checksums para garantizar la correspondencia posicion-etiqueta.

## Capacidades
- Evaluacion de posiciones de ajedrez mediante cabeza de valor y politica entrenadas sobre analisis de Stockfish y destilacion.
- Generacion de jugadas: la cabeza de politica emite 4168 logits que cubren movimientos legales, incluidas promociones menores.
- Busqueda PUCT MCTS con batching, virtual loss y reutilizacion del arbol, que convierte las evaluaciones de red en seleccion de jugada a partir de un tiempo asignado.
- Control de tiempo preciso: margen de seguridad de como mucho una decima del tiempo fijo de jugada, tamano de batch adaptativo segun la latencia medida (unos seis batches por jugada) y descarte de batches que no terminarian a tiempo.
- Exploracion adaptativa: `CPuct` de 1,8 por defecto, rebajado a `CPuctShort` 1,4 para tiempos inferiores a 50 ms por jugada.
- Interfaz UCI completa con opciones configurables (`NetFile`, `UseGPU`, `CudaGraphs`, `Batch`, `CPuct`, `CPuctShort`, `FPU`, `PolicyTemp`).
- Catalogo de movimientos generado por codigo propio probado con perft y codificacion de entrada verificada en 519 posiciones frente al codigo Python.
- No dispone de capacidad de lenguaje natural, vision, tool calling, agentes ni razonamiento multilingue; el uso es exclusivamente por protocolo UCI.

## Casos de uso
- Motor de ajedrez para aplicaciones moviles y de escritorio: la red de 5,4 M de parametros con 0,85 ms por evaluacion permite integrar el motor en hardware modesto y ofrecer jugadas solidas con 0,1 s por jugada, sin dependencia de servicios en la nube.
- Ajedrez por ordenador a gran velocidad: el modo de 0,01 s y la constante `CPuctShort` de 1,4 optimizada para tiempos cortos lo hacen adecuado para pruebas exsulse de partidas rapidas, entrenamiento de agentes de ajedrez o evaluacion masiva de posiciones.
- Analisis interactivo offline: un usuario puede usar el motor como soporte de analisis de partidas en herramientas UCI (por ejemplo GUIs de ajedrez) sin conexion, recibiendo evaluaciones de valor y lineas de busqueda.
- Generacion de datasets etiquetados de ajedrez: la cabeza de politica y la de valor permiten anotar posiciones nuevas a razon de unos 6.400 evaluaciones de red por segundo en partida, funcional como alternativa economica a motores tradicionales para etiquetado a baja profundidad.
- Entrenamiento y validacion de motores propios: al ser un proyecto con codigo de entrenamiento y registro de las dos fases, sirve como base reproducible para experimentar con destilacion de motores mas grandes o con el esquema de mezcla de objetivos de Stockfish y de un modelo mayor.
- Benchmark de infraestructura de inferencia ONNX: el despliegue con ONNX Runtime 1.23.2, FP16 y CUDA graphs por tamano de batch (1 a 32) funciona como prueba de rendimiento realista para medir latencias con modelos pequenos en GPUs de consumo.
- Pruebas de integracion UCI en pipelines: el motor expone opciones y tiempos deterministas en parte, util para pruebas automaticas de interfaces de motor (dominios de ajedrez, aplicaciones didacticas, orquestadores de torneos).

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks en el sentido de MMLU o HumanEval; los datos disponibles son de fuerza de juego y de tareas de prediccion sobre posiciones reservadas. Se presentan a continuacion.

| Metrica | Lightning fase 1 | Lightning fase 2 (publicado) | Arkonium 1.6-Lite | Arkonium 1.6-Max |
|---|---:|---:|---:|---:|
| Top-1 coincidente con la mejor jugada de Stockfish | 51,86 % | 52,75 % | 48,96 % | 56,69 % |
| Error de valor (MSE) | 0,0389 | 0,0363 | 0,0477 | 0,0268 |
| Entropia cruzada de politica | 1,5626 | 1,5361 | 1,6598 | 1,4136 |

| Enfrentamiento | Resultado |
|---|---|
| Lightning vs Stockfish 18 en escala `UCI_Elo` a 0,1 s | 2922 Elo (95 %: 2863 a 2986), 64 partidas contra Stockfish 18 a 2400, 2600, 2800 y 3000 |
| Lightning vs Arkonium 1.6-Max (mismo motor C++) a 0,01 s | +173 Elo (95 %: +116 a +240), 100 partidas |
| Lightning vs Arkonium 1.6-Max a 0,1 s | +168 Elo (95 %: +110 a +237), 60 partidas |
| Lightning vs Arkonium 1.6-Lite a 0,01 s | +135 Elo |
| Lightning vs Arkonium 1.6-Lite a 0,1 s | +154 Elo |
| Lightning vs Arkonium 1.6-Lite a 1 s | +56 Elo (44 partidas, 95 %: -15 a +131, no significativo) |
| Lightning vs Arkonfish 1.0 (Stockfish 19) a 0,1 s | 0,5 : 19,5 (derrota) |
| Lightning fase 2 vs fase 1 a 0,1 s | 31,5 : 18,5 en 50 partidas (+92 Elo, 95 %: +15 a +180) |

| Metrica de rendimiento | Valor (RTX 3060 Ti) |
|---|---|
| Latencia por llamada, batch 1, C++ engine (FP16, CUDA graphs) | 0,85 ms |
| Latencia, batch 16 | 1,98 ms (Lightning); 1,29 ms (1.6-Lite); 8,47 ms (1.6-Max) |
| Evaluaciones de red por segundo en partida | ~6.400 |

## Requisitos de hardware
- VRAM estimada: no disponible con precision, pero con 5,4 M de parametros el peso en FP16 ocupa del orden de decenas de MB; el consumo dominado por el motor sera el de los CUDA graphs y del batching (hasta 32 por diseno).
- GPU recomendada del autor: RTX 3060 Ti para las mediciones publicadas (0,85 ms batch 1). No se han publicado mediciones en A100, H100 ni 4090.
- Compatibilidad con GPU de consumo: si, la red es lo bastante pequena para GPUs de gama media y baja modernas; el cuello de botella real es el numero de evaluaciones que el MCTS puede absorber dentro del tiempo asignado, no la memoria.
- Opciones de despliegue: el propio binario C++ `bin/lightning.exe` para Windows x64 con ONNX Runtime 1.23.2 (CUDA, FP16, CUDA graphs para batch 1 a 32). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje. La ejecucion sin GPU es posible desactivando `UseGPU`, aunque no se publican cifras de rendimiento en CPU.
- Latencia: 0,85 ms por evaluacion (batch 1) y 1,98 ms (batch 16) en RTX 3060 Ti; en 1.6-Max, 3,42 ms (batch 1) y 8,47 ms (batch 16).
- Throughput: aproximadamente 6.400 evaluaciones de red por segundo en partida.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Latencia batch 1 (RTX 3060 Ti) | Top-1 (held-out) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Arkonium 2.0 Lightning | 5.398.425 | SE-ResNet 10 x 160 + atencion from-to | 0,85 ms | 52,75 % | Apache-2.0 | Hugging Face (repo 0,4 GB) |
| Arkonium 1.6-Lite | 3.655.753 | SE-ResNet 10 x 128 | 0,75 ms | 48,96 % | No disponible en la informacion | Familia Arkonium de Convergent |
| Arkonium 1.6-Max | 58.311.785 | SE-ResNet 30 x 320 | 3,42 ms | 56,69 % | No disponible en la informacion | Familia Arkonium de Convergent |
| Stockfish 18 | No disponible | Motor clasico con busqueda alfa-beta | No disponible | No disponible | No disponible | Referencia externa del autor |
| Arkonfish 1.0 (Stockfish 19) | No disponible | Motor clasico con busqueda alfa-beta | No disponible | No disponible | No disponible | Referencia externa del autor |

La comparativa de fuerza relativa documentada es: Lightning supera a 1.6-Lite de forma significativa a 0,01 y 0,1 s (+135 y +154 Elo) pero no a 1 s, supera a 1.6-Max a 0,01 y 0,1 s en fuerza pese a tener 10 veces menos parametros, y pierde 0,5 : 19,5 contra Arkonfish 1.0 a 0,1 s.

## Limitaciones y advertencias
- Alcance: es un motor de ajedrez para ajedrez estandar, no un modelo de proposito general; no tiene idiomas, vision ni texto natural.
- Fuerza contra motores clasicos: el propio autor advierte que contra Stockfish completo "no tiene ninguna posibilidad": pierde 0,5 : 19,5 contra Arkonfish 1.0 a 0,1 s. La metrica 2922 en escala `UCI_Elo` de Stockfish 18 no es una puntuacion FIDE.
- Tiempo de reflexion: a 1 s por jugada la ventaja sobre 1.6-Lite deja de ser clara (+56 Elo, intervalo que cruza cero, 44 partidas). El modelo rinde sobre todo a tiempos muy cortos.
- Alucinacion: no aplica en el sentido de modelos de lenguaje, pero la cabeza de politica puede proponer jugadas suboptimas; el resultado depende del MCTS y del tiempo asignado. La cabeza de valor tiene un error cuadratico medio de 0,0363 en las posiciones reservadas.
- Inestabilidad estadistica: buena parte de los resultados se basan en muestras moderadas (44 a 100 partidas), con intervalos amplios; tratar los valores de Elo como estimaciones, no como cifras exactas.
- Plataforma: el binario incluido (`bin/lightning.exe`) es solo para Windows x64; para otros sistemas habria que portar el motor C++ o integrar el archivo ONNX en un motor propio. No se documentan rutas de ejecucion en Linux o macOS.
- Requiere GPU para el rendimiento anunciado: las cifras de latencia presuponen CUDA, FP16 y CUDA graphs; el modo sin GPU se ofrece pero sin metricas publicadas.
- Licencia: el modelo se publica con Apache-2.0, pero hay que verificar la licencia del codigo del motor y de los datos de Lichess (CC0) por separado; no se detalla en la informacion disponible la de Arkonium 1.6-Max, usado como destilador.
- Popularidad reducida: 55 descargas y 0 enlaces me gusta en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- Sesgos potenciales: los datos proceden de evaluaciones de Stockfish en Lichess, con la distribucion de posiciones de esa base y sus filtros propios; el sesgo de esa fuente (posiciones de partidas humanas y de nubes de evaluacion de Lichess) no se cuantifica.
- Se ha de comprobar si la informacion sobre el bucle de entrenamiento (`training/`) y los registros (`results/`) se incluye en el repositorio de 0,4 GB; el README los menciona.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/arkonium-2-0-lightning
- Catalogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations

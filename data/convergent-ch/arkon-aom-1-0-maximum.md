# Convergent-ch/Arkon-AoM-1.0-Maximum

## Resumen

Arkon-AoM 1.0 Maximum es un motor de ajedrez modular desarrollado por Convergent, construido sobre el checkpoint congelado de la época seis de Arkon 1.0 Maximum. No es un modelo de lenguaje generativo, sino una red neuronal especializada en evaluar y ordenar jugadas de ajedrez, combinada con una busqueda alfa-beta con limite de tiempo. El sistema emplea dos "Input-Divisors" que enrutan cada posicion hacia diez roles especialistas, los cuales comparten siete cabezas de ranking de jugadas (una por tipo de pieza mas una cabeza de jugada de mate).

La red base tiene 30.021.906 parametros y se entreno desde cero con un corpus de 7.000.000 de posiciones distintas (6.704.158 de entrenamiento y 295.842 de validacion). Las cabezas especialistas anaden 147.679 parametros entrenados con la red base congelada. El modelo se distribuye en formato safetensors junto con un paquete de juego local en Python que incluye un tablero en navegador ejecutable en CPU.

Su relevancia radica en que combina una arquitectura de red neuronal compacta (unos 30 millones de parametros, repo de 0,2 GB) con busqueda clasica, alcanzando una fuerza estimada de 1.941 Elo en la escala de Stockfish con limitacion de fuerza, lo que lo situa como un motor neural ligero y desplegable en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal modular con dos Input-Divisors, diez roles especialistas y siete cabezas de ranking de jugadas (una por tipo de pieza mas una de mate); busqueda alfa-beta con limite de tiempo |
| Parametros totales | 30.021.906 (red base) + 147.679 (cabezas especialistas) = 30.169.585 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un motor de ajedrez, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` y `specialists.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal de evaluacion de ajedrez con un diseno modular. Dos Input-Divisors procesan la posicion de entrada y la enrutan hacia diez roles especialistas. Estos roles comparten siete cabezas de ranking de jugadas entrenadas: una por cada tipo de pieza (peon, caballo, alfil, torre, dama, rey) mas una cabeza dedicada a jugadas de mate. Sobre las jugadas propuestas por la red, una busqueda alfa-beta con limite de tiempo compara y selecciona la respuesta final del motor.

El entrenamiento se realizo desde cero sobre un corpus de 7.000.000 posiciones distintas, dividido en 6.704.158 posiciones de entrenamiento y 295.842 de validacion. Las cabezas especialistas se entrenaron posteriormente con la red base congelada (147.679 parametros adicionales). No se especifica en la informacion disponible si hubo tecnicas de refuerzo o preferencia (RLHF/DPO), ni la composicion detallada del dataset mas alla del numero de posiciones.

## Capacidades

- Evaluacion y ordenacion de jugadas de ajedrez mediante siete cabezas de ranking por tipo de pieza.
- Deteccion de jugadas de mate mediante una cabeza especialista dedicada.
- Enrutamiento de posiciones a diez roles especialistas mediante dos Input-Divisors.
- Busqueda alfa-beta con limite de tiempo configurable (`--search-seconds`).
- Explicabilidad parcial: el tablero en navegador muestra que especialistas contribuyeron a la ultima respuesta.
- Ejecucion local en CPU, sin conexion, mediante paquete Python (Python 3.10 o superior).
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; no dispone de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Entrenamiento y analisis de aperturas: el motor puede usarse como sparring de fuerza intermedia (1.941 Elo estimado) para estudiar lineas de apertura con diferentes presupuestos de tiempo via `--search-seconds`, permitiendo comparar el efecto de la profundidad de busqueda en la calidad de las jugadas.
- Partidas locales sin conexion: el paquete incluye un tablero web en `http://127.0.0.1:8806/` que funciona en CPU y offline, adecuado para jugar contra el motor en entornos sin internet o con hardware modesto.
- Analisis de contribucion de especialistas: al mostrar el tablero que especialistas intervinieron en cada respuesta, es util para investigar como la red descompone la evaluacion por tipo de pieza en posiciones concretas.
- Benchmarking de motores neurales ligeros: sus informes de rating (`rating.json`) y de duelo (`duel-vs-max05.json`) sirven como referencia reproducible para comparar motores compactos de ~30 millones de parametros.
- Prototipado de pipelines de busqueda hibrida: la combinacion de red neuronal de ranking y busqueda alfa-beta con limite de tiempo permite experimentar con presupuestos de computo y medir el compromiso fuerza/latencia.
- Integracion en aplicaciones educativas de ajedrez: al ser un paquete Python autocontenido con tablero web, puede incrustarse en herramientas didacticas que necesiten un oponente de nivel intermedio y comportamiento explicable.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Rating estimado (escala Stockfish con limitacion de fuerza) | 1.941 Elo |
| Intervalo de confianza al 95% (bootstrap de pares de apertura) | 1.871–2.020 |
| Partidas contra Stockfish con presupuesto de 0,5 s/jugada en CPU | 35,5/48 (31 victorias, 9 tablas, 8 derrotas) |
| Configuraciones de Stockfish usadas | 1.320, 1.600, 1.800 y 2.000 |
| Duelo en GPU contra Arkon 0.5 Max | 19,5–4,5 (16 victorias, 7 tablas, 1 derrota) |
| Condiciones del duelo | 12 aperturas jugadas dos veces con colores intercambiados; todas las jugadas medidas dentro del limite de 0,5 s |

Nota: los tiempos individuales por jugada no se registraron en el test contra Stockfish. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,2 GB y la red tiene ~30 millones de parametros, por lo que el peso en memoria es reducido (del orden de decenas de MB en precision completa de 32 bits, sin cuantizacion documentada).
- GPU recomendadas: no se especifican; el autor indica que el tablero incluido funciona en CPU. Se menciona un duelo en GPU contra Arkon 0.5 Max, pero sin detallar el hardware.
- Cabe en GPU consumer: si, dado el tamano del modelo (~0,2 GB de repo), aunque no se documentan requisitos concretos ni modelos de GPU probados.
- Opciones de despliegue: paquete Python propio (`play_aom.py`) con tablero web local; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un motor de ajedrez).
- Latencia y throughput: el motor usa un presupuesto de 0,5 s por jugada en los tests; en el duelo en GPU todas las jugadas medidas quedaron dentro de ese limite. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon-AoM 1.0 Maximum | 30.169.585 (base + especialistas) | no aplica | 1.941 Elo estimado; 19,5–4,5 vs Arkon 0.5 Max | no disponible | Hugging Face (repo 0,2 GB) |
| Arkon 0.5 Max | no disponible | no aplica | Derrotado 4,5–19,5 por AoM Maximum | no disponible | Referenciado en la model card |
| Stockfish (configuraciones 1.320–2.000) | no aplica (motor clasico) | no aplica | Usado como referencia de fuerza en el test de rating | no disponible en la informacion | Motor externo de referencia |

No se dispone de datos de otros motores neurales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la red puede proponer jugadas suboptimas; la busqueda alfa-beta mitiga parcialmente este riesgo dentro del presupuesto de tiempo.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: la licencia del modelo no esta indicada en la informacion disponible, por lo que el uso comercial queda sin determinar. Los graficos de piezas son de Alexis Luengas y se distribuyen bajo la licencia incluida en `pieces/`.
- Caveats para produccion: el rating de 1.941 Elo es una estimacion con intervalo 1.871–2.020 basado en 48 partidas, con incertidumbre apreciable; los tiempos individuales por jugada no se registraron en ese test. El modelo es un motor de ajedrez, no un modelo de proposito general, y no debe evaluarse con benchmarks de lenguaje.
- El paquete de juego requiere Python 3.10 o superior y mantener el terminal abierto durante la partida.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkon-AoM-1.0-Maximum
- Paquete de juego completo: https://huggingface.co/Convergent-ch/Arkon-AoM-1.0-Maximum/resolve/main/Arkon-AoM-1.0-Maximum-play.zip
- Informe de rating: `./rating.json` (referenciado en la model card)
- Informe del duelo contra Arkon 0.5 Max: `./duel-vs-max05.json` (referenciado en la model card)

# burrowdweller/spinfield-weightless

## Resumen

SpinFieldWeightless (`burrowdweller/spinfield-weightless`) es un motor de ajedrez experimental desarrollado por el usuario burrowdweller que se publica bajo licencia MIT. Su propuesta principal es un motor de ajedrez con cero pesos aprendidos y cero datos de entrenamiento: no usa redes neuronales, no incluye ficheros de checkpoint y no recurre a tablas tradicionales de valor de piezas ni de bonificaciones por casilla. Tampoco utiliza una arquitectura de lenguaje propiamente dicha; es un programa de búsqueda alfa-beta cuya función de evaluación deriva de un modelo físico inspirado en campos de espín.

En lugar de puntuar posiciones con una evaluación aprendida o con tablas hechas a mano, el motor coloca un pequeño imán tridimensional en cada casilla, hace que las piezas se influyan entre sí a lo largo de sus líneas legales de movimiento (filas, columnas, diagonales, saltos en L e influencias de rayos X) y usa el resultante como juicio posicional. El valor relativo de las piezas emerge de la geometría: partiendo de la accesibilidad calculada en un tablero vacío y normalizando por el peón, obtiene aproximadamente 3.00 para el caballo, 3.68 para el alfil, 5.33 para la torre y 9.01 para la dama, muy cerca de los valores clásicos.

La versión 2 es la relevante en el repositorio actual. Introduce una búsqueda alfa-beta con resolución de capturas, abandona la evolución dinámica de los imanes descrita en la versión 1 (que era más débil a igual tiempo) y ofrece tres implementaciones de la misma lógica: Python puro, un motor compilado y un bundle WebAssembly para navegador. El autor reporta, jugando contra Stockfish 16 a 5 segundos más 25 milisegundos por jugada, una fuerza aproximada de 1716 Elo en Python puro y de 2407 Elo en la versión compilada, medidas sobre la escala `UCI_Elo` de Stockfish y no sobre una escala humana de Elo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de ajedrez sin red neuronal: búsqueda alfa-beta con evaluación física de campo de espín; soporte de min-max best-first en la versión 1 |
| Parametros totales | 0 parametros aprendidos (arquitectura sin pesos; el binario compilado almacena valores de pieza redondeados como enteros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio no contiene pesos ni checkpoints. Implementaciones en Python puro, binario compilado y WebAssembly |
| Tamaño del repositorio | 0.0 GB |
| Pipeline | other |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El motor no se entrena. La model card lo describe explícitamente como un sistema con cero parámetros aprendidos, cero bytes de datos de entrenamiento, sin pesos de red neuronal y sin ficheros de checkpoint. No hay RLHF, DPO ni ningún proceso de ajuste por datos: las únicas decisiones de diseño se tomaron comparando variantes mediante partidas, y los valores de pieza del binario compilado son enteros redondeados extraídos del cálculo geométrico.

La evaluación se construye en tres capas. Primero, cada casilla recibe un vector tridimensional que apunta hacia arriba para las piezas blancas, hacia abajo para las negras y es neutro en casillas vacías; las piezas ejercen fuerzas entre sí siguiendo las líneas legales de movimiento, con influencia que decae como $1/\sqrt{r}$, e incluye influencias de rayos X a través de una única pieza bloqueante para capturar clavadas y ataques en descubierto. Segundo, el valor de cada pieza se calcula dinámicamente al arranque sumando el alcance sobre un tablero vacío y normalizando por el del peón, lo que reproduce los valores clásicos. Tercero, dos reglas de frontera completan la evaluación: una frontera de jaque mate que aplica par de torsión desestabilizador extra alrededor del rey enemigo mientras haya material hostil, relajándose hacia actividad de rey en el final, y una frontera de promoción que incrementa la atracción de los peones hacia la última fila salvo que peones rivales bloqueen el paso.

La versión 1 añadía una evolución dinámica de los imanes mediante seis rondas de las ecuaciones de Landau-Lifshitz-Gilbert (precesión más amortiguamiento) y una búsqueda Best-First Minimax resistente a pruebas (`BFM-Turbo + LCB`). La versión 2 elimina esa evolución porque, a igual tiempo, leer los imanes en su posición inicial resultó más fuerte, con un 56.9% en 240 partidas, y sustituye la búsqueda por alfa-beta clásico con resolución previa de capturas.

## Capacidades

- Juego de ajedrez con búsqueda alfa-beta y evaluación posicional derivada de geometría de movimiento; no hay ningún aprendizaje supervisado ni por refuerzo.
- Resolución de capturas antes de evaluar, evitando el principal defecto de la versión 1, que juzgaba posiciones a mitad de un intercambio.
- Evaluación de espacio y control de centro a partir de la polarización de casillas vacías.
- Detección implícita de clavadas y ataques en descubierto mediante influencias de rayos X a través de un único bloqueante.
- Los valores exactos de pieza y casilla no están codificados a mano; el motor los deriva de la geometría en el arranque.
- Despliegue triple: Python puro, motor compilado y WebAssembly ejecutable en el navegador.
- No dispone de capacidades de lenguaje natural, generación de texto, razonamiento simbólico general, tool calling, agentes, visión ni audio.
- No dispone de soporte multilingüe ni de procesamiento de texto libre.
- Compatibilidad de jugadas: la model card menciona el protocolo UCI al describir la fuerza frente a Stockfish 16, aunque no se detalla la interfaz completa en la información disponible.

## Casos de uso

- Aplicación web de ajedrez sin backend: el bundle WebAssembly permite ejecutar el motor íntegramente en el navegador del usuario, sin servidor y sin descargas de pesos, ya que el repositorio ocupa 0.0 GB.
- Motor de práctica offline para principiantes: con una fuerza aproximada de 1716 Elo en la implemented Python pura y 2407 en la compilada, cubre desde jugadores principiantes hasta intermedios; admite ajuste por tiempo de búsqueda para regular la dificultad.
- Entorno educativo de evaluación posicional: la model card muestra explícitamente cómo la geometría de movimiento predice los valores clásicos de pieza, lo que permite ilustrar en un aula cómo los valores de peón, caballo, torre y dama no son arbitrarios, sino extraíbles de la geometría del movimiento.
- Investigación sobre motores sin aprendizaje: sirve como línea base reproducible para estudiar cuánta fuerza se obtiene sin datos ni parámetros, útil en trabajos sobre evaluación heurística y búsqueda clásica.
- Aplicación de escritorio ligera: el binario compilado alcanza millones de posiciones por segundo con una huella mínima y sin dependencia de GPU, lo que facilita su empaquetado en herramientas de análisis de bajo coste.
- Benchmark de búsqueda alfa-beta: el tunelado de tiempo de búsqueda y la ausencia de pesos permiten aislar el efecto de la función de evaluación frente al efecto de la profundidad en experimentos controlados sobre fuerza de juego.
- Comparación de implementaciones: la paridad funcional entre Python puro, compilado y WebAssembly (misma jugada con el mismo número de posiciones examinadas, diferencias solo de velocidad) permite validar portabilidad y reproducibilidad en pipelines de pruebas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, obtenidos jugando contra Stockfish 16 a iguales condiciones (5 segundos por jugada más 25 milisegundos por movimiento):

| Motor | Elo aproximado en la escala `UCI_Elo` de Stockfish 16 | Intervalo al 95% | Posiciones por segundo |
|---|---|---|---|
| Version 1, Python (motor físico original) | ~1225 | 1095–1318 | no comparable |
| Version 2, Python puro | ~1716 | 1620–1793 | ~48.000 |
| Version 2, compilado | ~2407 | 2330–2477 | ~3.700.000 |

Además, la validación del propio motor frente a sí mismo a igual tiempo: leer los imanes en su posición inicial (versión 2) obtuvo un 56.9% sobre 240 partidas frente a la evolución dinámica de seis rondas (versión 1).

| Pieza | Valor calculado por geometría | Media de equilibrio en 50 tableros reales (P = 1.00) | Valor de manual |
|---|---|---|---|
| Peon (`P`) | 1.00 | 1.00 | 1.0 |
| Caballo (`N`) | 3.00 | 2.97 | 3.0 |
| Alfil (`B`) | 3.68 | 3.61 | 3.0–3.5 |
| Torre (`R`) | 5.33 | 5.18 | 5.0 |
| Dama (`Q`) | 9.01 | 8.67 | 9.0 |
| Rey (`K`) | 3.75 | 3.65 | ~3.5–4.0 (final) |

No hay resultados de benchmarks estándar de IA (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje; los únicos datos de rendimiento son los de fuerza de juego y velocidad de búsqueda anteriores.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni tensores que cargar en tarjeta gráfica.
- CPU: cualquier CPU ordinaria; la model card indica que la versión Python pura alcanza unas 48.000 posiciones por segundo y la compilada unas 3.700.000.
- GPU: no requerida. No se reportan aceleraciones por GPU en la información disponible.
- Ejecución en dispositivos de consumo: el bundle WebAssembly está pensado para navegador y la versión Python pura para entornos locales, de modo que el motor funciona en portátiles modestos y en dispositivos sin GPU.
- Opciones de despliegue: Python puro, binario compilado y el artefacto WebAssembly incluido en la distribución para el navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de ajedrez sin pesos.
- Latencia y throughput: el throughput está tabulado en posiciones por segundo (48.000 en Python puro y 3.700.000 en compilado). No se publican cifras de latencia por jugada ni tiempos de arranque.

## Comparativa con modelos similares

| Motor | Naturaleza | Parametros / datos | Fuerza reportada | Licencia / disponibilidad |
|---|---|---|---|---|
| SpinFieldWeightless v2 | Motor alfabeta con evaluación física de campo de espín | 0 parametros aprendidos, 0 bytes de entrenamiento | ~1716 Elo (Python) y ~2407 Elo (compilado) en escala `UCI_Elo` de Stockfish 16 | MIT, en Hugging Face y con implementación Python, compilada y WebAssembly |
| Stockfish 16 | Motor alfanumérico clásico con evaluación de red neuronal entrenada | Evaluación neuronal entrenada sobre millones de posiciones | Es la referencia usada como rival en las pruebas descritas en la model card; cifras no disponibles en la información suministrada | No disponible en la información suministrada |
| Motores artesanales clásicos con tablas de piezas y casillas | Evaluación con heurísticas escritas a mano | Sin redes neuronales, valores fijados manualmente | No disponible | No disponible en la información suministrada |
| Motores de ajedrez neurales (AlphaZero y familia) | Búsqueda guiada por red neuronal | Millones de parámetros entrenados | No disponible | No disponible en la información suministrada |

No se dispone de otras cifras de comparación en la información proporcionada; la única referencia cuantitativa publicada es la comparación con Stockfish 16 descrita en los benchmarks.

## Limitaciones y advertencias

- Las cifras de Elo (~1716 y ~2407) están en la escala `UCI_Elo` de Stockfish 16 y el autor advierte explícitamente de que no son valoraciones de jugadores humanos; no deben citarse como fuerza humana equivalente sin leer esas aclaraciones.
- La fuerza de la versión Python pura (~1716) es notablemente inferior a la de la versión compilada (~2407), por lo que la elección de implementación condiciona mucho el nivel de juego.
- El repositorio ocupa 0.0 GB y no contiene los pesos, pero la documentación no enumera los ficheros concretos de distribución ni detalla la interfaz de integración; conviene inspeccionar el repositorio antes de empaquetarlo.
- Al no usar datos de entrenamiento, el motor no tiene sesgos aprendidos de los habituales en IA; no se han reportado sesgos específicos en la documentación.
- No hay riesgo de alucinación en el sentido de modelos generativos, pero sí de errores de evaluación posicional derivados de la heurística física, en particular en posiciones donde la geometría de movimiento no capture el valor real.
- No procesa ni admite lenguaje natural; no ofrece multilingüismo ni interfaz conversacional. No se proponen contextos ni ventanas, porque no aplica.
- La versión 1 con evolución dinámica de imanes es más débil que la versión 2 a igual tiempo y se conserva solo por interés documental e histórico.
- La licencia MIT permite uso comercial sin restricciones conocidas; no se han documentado patentes ni cláusulas adicionales en la información disponible.
- Para producción conviene fijar versión, comprobar la reproducibilidad de la búsqueda entre las tres implementaciones y no asumir la misma jugada con diferente número de nodos evaluados, ya que la equivalencia verificada por el autor es por posiciones examinadas, no por tiempo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/burrowdweller/spinfield-weightless
- Model card del autor en el repositorio: https://huggingface.co/burrowdweller/spinfield-weightless#readme
- No se han encontrado otros enlaces (papers, blogs, demos o repos) en la información disponible.

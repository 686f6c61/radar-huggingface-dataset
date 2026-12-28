# milliwattlabs/tic-tac-toe

## Resumen

`milliwattlabs/tic-tac-toe` es un repositorio de ocho redes neuronales de muy pequeño tamaño (entre 47 y 457 parámetros) desarrolladas por Milliwatt Labs para jugar al tres en raya. Cada red tiene una única capa oculta, sesgos enteros pequeños y aritmética entera en toda la inferencia: elige su jugada con una sola pasada hacia delante, sin búsqueda en tiempo de ejecución. Los pesos son ternarios, es decir, cada peso toma únicamente los valores −1, 0 o +1.

La relevancia del repositorio no reside en su capacidad práctica como motor de juego, sino en la verificación exhaustiva: cada red se comprobó contra todas las líneas de juego posibles del árbol del tres en raya, lo que convierte al modelo de 85 parámetros (4 unidades ocultas, 39 pesos no nulos, con un paso de simetría) en la red neuronal más pequeña conocida verificada de forma exhaustiva que nunca pierde como X ni como O sin búsqueda. Los autores la acompañan de una preprint con cotas inferiores SAT sobre el ancho de la capa oculta y de un conjunto de datos con las fórmulas SAT y sus pruebas.

El repositorio está pensado para investigación en redes mínimas, verificación formal de redes neuronales y experimentos educativos sobre qué mínima capacidad de parámetros basta para aprender una política de juego correcta. Los archivos son JSON con los parámetros, no pesos en safetensors ni GGUF, y la licencia es CC-BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa de una capa oculta: h = relu(W1 x + b1), z = W2 h + b2 |
| Parametros totales | 8 redes: 47, 85, 104, 123, 275, 332, 457 y 560 parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: la entrada es el estado del tablero de tres en raya |
| Tipos de cuantizacion | Pesos ternarios en {−1, 0, +1} de forma nativa; sesgos enteros pequeños; aritmética entera en toda la inferencia |
| Idiomas soportados | Inglés (etiqueta de la model card); el modelo no procesa lenguaje, solo estados del tablero |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (un archivo por red: `x-only-47.json`, `never-loses-85.json`, `never-loses-104.json`, `never-loses-nosym-123.json`, `never-loses-nosym-560.json`, `finisher-275.json`, `converter-332.json`, `optimal-457.json`) |

## Arquitectura y entrenamiento

Cada red calcula `h = relu(W1 x + b1)` y `z = W2 h + b2`, con todos los pesos restringidos a {−1, 0, +1} y sesgos enteros pequeños. La entrada `x` codifica la posición del tablero; la salida `z` puntúa las jugadas y se combina con una máscara de jugadas legales y una regla de desempate por índice más bajo. El número de unidades ocultas oscila entre 2 (red de 47 parámetros, solo para X) y 29 (red de 560 parámetros). En la model card, "parámetros" cuenta todos los huecos de las matrices densas más los sesgos, y "pesos no nulos" cuenta los pesos distintos de 0; el nombre de cada archivo termina con el total de parámetros.

La model card no describe el procedimiento de entrenamiento (no indica si fue búsqueda dirigida, evolución o programación, ni épocas, ni datos de entrenamiento en el sentido habitual). Lo que sí detalla es la metodología de verificación: para la propiedad de no perder, la red se juega desde el tablero vacío contra todas las secuencias posibles de respuestas del rival, una vez como X y otra como O, contando las partidas perdidas. Además se evalúan las 4.520 posiciones con jugada pendiente: 2.358 posiciones con victoria inmediata disponible, 2.836 posiciones ganadas para el bando que mueve y 4.520 posiciones en las que la jugada de la red puede compararse con una óptima. Los autores aclaran que son las redes más pequeñas encontradas, no mínimos demostrados, y que el paso de simetría (canonicalización del tablero) es opcional: sin él, la menor red que nunca pierde es la de 123 parámetros.

## Capacidades

- Juego del tres en raya en una sola pasada hacia delante, sin búsqueda en tiempo de ejecución.
- No perder de forma garantizada como X y como O en las redes `never-loses-85`, `never-loses-104`, `never-loses-nosym-123`, `never-loses-nosym-560`, `finisher-275`, `converter-332` y `optimal-457`; la red `x-only-47` solo garantiza no perder como X.
- Conversión de victorias inmediatas: `finisher-275` y `converter-332` ejecutan las 2.358 victorias inmediatas disponibles.
- Mantenimiento de posiciones ganadas: `converter-332` conserva ganada toda posición ganada (2.836 de 2.836).
- Juego óptimo: `optimal-457` mantiene el valor minimax en las 4.520 posiciones, aunque no siempre juega la victoria más rápida; acierta la jugada óptima en el 96,11 % de las posiciones según la tabla de verificación.
- No soporta tool calling, ni uso de agentes, ni capacidades multilingües, ni visión, ni audio: es un clasificador de jugadas sobre estados de tablero.

## Casos de uso

- Investigación sobre redes mínimas: sirve como referencia experimental para estudiar cuántos parámetros y cuántas unidades ocultas se necesitan para representar una política de juego correcta, con cotas superiores verificadas exhaustivamente y cotas inferiores SAT publicadas aparte.
- Verificación formal de redes neuronales: las redes y los scripts del repositorio `tiny-games` permiten reproducir la comprobación exhaustiva del árbol de juego y usar el caso como banco de pruebas de herramientas de verificación.
- Docencia y divulgación: un modelo de 85 parámetros con aritmética entera es un ejemplo manejable en aula para explicar perceptrones, ReLU, pesos ternarios y verificación exhaustiva sin depender de infraestructura de GPU.
- Demostración interactiva en navegador: el playground de Milliwatt Labs permite jugar contra las redes y comparar el comportamiento de las ocho variantes (la que solo juega como X, la que nunca pierde, la que remata, la óptima).
- Uso en entornos con restricciones extremas de cómputo: al requerir aritmética entera y decenas de operaciones por jugada, las redes pueden ejecutarse en microcontroladores o en bucles de juego embebidos sin acelerador.
- Generación de tablas de referencia para motores de juego: la red `optimal-457` y las métricas por posición publicadas permiten construir pruebas de regresión para validar motores de tres en raya propios frente a una política verificada.
- Estudio de sesgo de simetría: comparar `never-loses-85` (con paso de simetría) frente a `never-loses-nosym-123` (sin él) ilustra cómo una transformación de entrada reduce el número de parámetros necesarios.

## Benchmarks y rendimiento

Resultados de verificación exhaustiva publicados en la model card. En las columnas "como X" y "como O" se indica victorias / empates / derrotas de la red desde el tablero vacío contra todas las respuestas posibles del rival; el resto de columnas cubren las 4.520 posiciones con jugada pendiente.

| Archivo | Como X (V/E/D) | Como O (V/E/D) | Victorias inmediatas ejecutadas | Posiciones ganadas mantenidas | Jugadas óptimas |
|---|---:|---:|---:|---:|---:|
| `x-only-47.json` | 109 / 38 / 0 | 240 / 232 / 197 | 1.197 | 1.684 | 2.923 (64,67 %) |
| `never-loses-85.json` | 120 / 32 / 0 | 380 / 215 / 0 | 1.454 | 1.968 | 3.376 (74,69 %) |
| `never-loses-104.json` | 184 / 52 / 0 | 353 / 430 / 0 | 1.274 | 1.892 | 3.348 (74,07 %) |
| `never-loses-nosym-123.json` | 198 / 72 / 0 | 378 / 443 / 0 | 1.197 | 1.755 | 3.144 (69,56 %) |
| `never-loses-nosym-560.json` | 111 / 33 / 0 | 353 / 230 / 0 | 1.523 | 2.042 | 3.452 (76,37 %) |
| `finisher-275.json` | 72 / 4 / 0 | 378 / 79 / 0 | 2.358 | 2.684 | 4.188 (92,65 %) |
| `converter-332.json` | 72 / 4 / 0 | 362 / 95 / 0 | 2.358 | 2.836 | 4.344 (96,11 %) |
| `optimal-457.json` | 108 / 4 / 0 | 404 / 111 / 0 | 2.126 | no disponible en el extracto | no disponible en el extracto |

Referencia de los totales: 2.358 posiciones con victoria inmediata, 2.836 posiciones ganadas para el bando que mueve y 4.520 posiciones comparables con una jugada óptima. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; los archivos JSON ocupan unos pocos kilobytes y la inferencia usa aritmética entera con decenas de multiplicaciones y sumas por jugada.
- GPU: no se necesita GPU; cualquier CPU, incluso de microcontrolador, es suficiente.
- GPU de consumo: no aplica; el modelo cabe en cualquier dispositivo con capacidad para ejecutar un bucle de juego en Python o C.
- Opciones de despliegue: carga directa de los JSON con código propio (el repositorio `tiny-games` incluye el código de búsqueda y verificación); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque no son pesos de un modelo de lenguaje.
- Latencia y throughput: no se publican medidas; con una única capa oculta de 2 a 29 unidades y una sola pasada hacia delante, el coste por jugada es despreciable frente a cualquier motor de búsqueda.
- Demostración: disponible en navegador en el playground de Milliwatt Labs.

## Comparativa con modelos similares

| Modelo | Parámetros | Búsqueda en juego | Verificación exhaustiva | Garantía | Licencia |
|---|---:|---|---|---|---|
| `never-loses-85` | 85 | No | Sí | Nunca pierde (X y O, con simetría) | CC-BY-4.0 |
| `never-loses-nosym-123` | 123 | No | Sí | Nunca pierde (X y O, sin simetría) | CC-BY-4.0 |
| Red de Garrido-Merchán (2026, arXiv 2611.09271) | 15.781 | No | Sí | Nunca pierde (según la model card; la versión posterior afirma que también conserva el valor de juego, no comprobado por los autores por falta de pesos públicos) | no disponible |
| Red de Zakary (2025) | no disponible | No | Sí, solo para X | no disponible | no disponible |
| Jugador de Hanke (2026) | no disponible | No | No | Basado en dos clasificadores pequeños y reglas codificadas a mano | no disponible |
| Tablas mínimas de Lomont (2024) y fórmula evolucionada de Oltean (2004) | No son redes neuronales | no disponible | no disponible | no disponible | no disponible |

La model card indica que, entre las redes con pesos públicos en noviembre de 2026 o con comprobación por posición reportada, no conocen ninguna verificada de forma exhaustiva que ejecute toda victoria inmediata, conserve toda posición ganada o mantenga el valor minimax en todas las posiciones.

## Limitaciones y advertencias

- El dominio es exclusivamente el tres en raya; el modelo no procesa texto, imágenes ni audio y no es reutilizable como modelo de lenguaje.
- Son las redes más pequeñas encontradas, no mínimos demostrados: los autores no prueban que no exista una red menor.
- La garantía de no perder depende de dos supuestos explícitos: la máscara de jugadas legales y la regla de desempate por índice más bajo. Sin ellas, las garantías verificadas no aplican.
- El paso de simetría es una parte del pipeline de entrada; las redes etiquetadas con "symmetry step: yes" presuponen esa transformación y no deben evaluarse sin ella.
- `optimal-457` mantiene el valor minimax en todas las posiciones, pero no siempre juega la victoria más rápida; no es, por tanto, un jugador que minimice la longitud de la partida.
- `x-only-47` solo garantiza no perder como X; como O pierde 197 de 669 líneas de juego, por lo que no debe usarse como jugador completo.
- `finisher-275` y `converter-332` nunca pierden, pero sus porcentajes de jugada óptima (92,65 % y 96,11 %) muestran que no son política óptima en todas las posiciones.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero cualquier reutilización fuera del tablero de tres en raya carece de garantías y de validación.
- Variables de entrada, normalización y formato exacto de la máscara de jugadas legales no se detallan en el extracto de la model card; deben consultarse en el repositorio de código antes de integrar las redes.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución; no hay cláusula de compartición igual, pero es obligatorio citar la autoría y la licencia.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta y los archivos se crearon el 28 de diciembre de 2026; es material de investigación reciente, sin comunidad de usuarios ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/milliwattlabs/tic-tac-toe
- Playground en navegador: https://milliwattlabs.com/playground/tic-tac-toe/
- Preprint "An 85-Parameter Ternary Network That Never Loses at Tic-Tac-Toe: Exhaustive verification and SAT lower bounds on width": https://doi.org/10.5281/zenodo.24522096
- Conjunto de datos con las fórmulas SAT y sus pruebas: https://doi.org/10.5281/zenodo.24522269
- Código de búsqueda, verificación, resultados y fuente LaTeX (tag `tictactoe-paper-v1`): https://github.com/Milliwatt-Labs/tiny-games/tree/tictactoe-paper-v1
- Referencia citada, Garrido-Merchán (2026): arXiv 2611.09271 (enlace no proporcionado en la información disponible)

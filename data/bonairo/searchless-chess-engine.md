# Bonairo/searchless-chess-engine

## Resumen

Searchless chess engine es un modelo de ajedrez de Bonairo que evalúa posiciones y selecciona jugadas sin realizar búsqueda (searchless): elige el movimiento legal con mayor puntuación de política. Con 940.377 parámetros y un fichero de pesos de 8 bits de aproximadamente 1 MB, es un modelo extremadamente compacto orientado a la inferencia rápida y al despliegue en entornos con recursos muy limitados.

El modelo no utiliza árbol de búsqueda ni información del historial de la partida: juzga cada posición como si fuese nueva, lo que puede provocar repeticiones de jugadas. Según la model card, alcanza un 80,3 % en el benchmark de 10.000 puzzles de DeepMind (rating de puzzles aproximado de 2020) y una puntuación de 2144 (intervalo del 95 %: 2108–2180) frente a Stockfish 19 a fuerza limitada en 600 partidas a 50 ms por jugada. Estas cifras corresponden a la escala de handicap de Stockfish y a la escala de puzzles, no a Elo FIDE.

El repositorio se publica bajo licencia MIT y fue creado el 15 de diciembre de 2026. La información disponible no detalla la arquitectura interna, los datos de entrenamiento ni el formato exacto de los pesos más allá de la referencia a un fichero de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 940.377 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits (fichero de aproximadamente 1 MB) |
| Idiomas soportados | no disponible (modelo de ajedrez, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no se especifica si emplea una red convolucional, un transformer u otra topología, ni el número de capas, dimensiones o mecanismo de atención. Tampoco se detalla el corpus de entrenamiento (partidas, puzzles o posiciones), el número de tokens o muestras, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La única innovación técnica explícita es la ausencia de búsqueda: el modelo puntúa las jugadas legales mediante una política y selecciona la de mayor puntuación. Además, no recibe el historial de la partida, por lo que evalúa cada posición de forma independiente; la model card menciona una opción para evitar repeticiones cuando el modelo considera que va ganando.

## Capacidades

- Evaluación de posiciones de ajedrez y selección de jugada legal con mayor puntuación de política.
- Resolución de puzzles de ajedrez: 80,3 % en el benchmark de 10.000 puzzles de DeepMind, con rating aproximado de 2020.
- Juego completo sin búsqueda: 2144 (95 %: 2108–2180) frente a Stockfish 19 a fuerza limitada, 600 partidas a 50 ms por jugada.
- Inferencia sin historial de partida: cada posición se evalúa de forma independiente.
- Opción para evitar repeticiones de jugadas cuando el modelo cree que está ganando.
- No disponible: soporte de tool calling, agentes, capacidades multilingües, visión, audio o modo de razonamiento explícito.

## Casos de uso

- Análisis de posiciones en tiempo real: el modelo puede evaluar una posición y devolver la jugada de mayor puntuación con un coste computacional mínimo, adecuado para interfaces de análisis instantáneo.
- Entrenamiento de jugadores y estudio de puzzles: con un 80,3 % en el benchmark de puzzles de DeepMind, puede usarse como generador de soluciones y referencia en ejercicios tácticos.
- Motor de ajedrez embebido en dispositivos de recursos limitados: con 940.377 parámetros y un fichero de aproximadamente 1 MB, cabe en microcontroladores, móviles o navegadores sin infraestructura GPU.
- Componente de política en sistemas híbridos: puede actuar como política previa que filtre jugadas candidatas antes de un motor de búsqueda clásico, reduciendo el árbol explorado.
- Evaluación comparativa de motores: su escala de handicap frente a Stockfish 19 permite usarlo como referencia reproducible en experimentos de fuerza limitada a 50 ms por jugada.
- Prototipado de investigación en ajedrez sin búsqueda: sirve como línea base para estudiar el impacto de eliminar el árbol de búsqueda y el historial de partida en la calidad de juego.
- Aplicaciones educativas interactivas: al evaluar cada posición de forma independiente, puede integrarse en tutores que expliquen jugadas candidatas sin requerir estado de partida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Puzzles de DeepMind (10.000) | 80,3 % | Rating de puzzles aproximado de 2020 |
| Partidas frente a Stockfish 19 | 2144 (95 %: 2108–2180) | Fuerza limitada, 600 partidas, 50 ms por jugada |

Las puntuaciones corresponden a la escala de handicap de Stockfish y a la escala de puzzles, no a Elo FIDE. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en 8 bits; el consumo real depende del runtime y de las estructuras auxiliares.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU es sobredimensionada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se indican runtimes concretos (vLLM, llama.cpp, Ollama, TGI u otros); el formato de pesos no está detallado.
- Latencia y throughput estimados: no disponibles; la model card solo indica 50 ms por jugada en las partidas de evaluación.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los datos de arquitectura, contexto y formato de pesos de este modelo tampoco están disponibles, lo que impide una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Searchless chess engine (Bonairo) | 940.377 | no disponible | 80,3 % puzzles DeepMind; 2144 vs Stockfish 19 a fuerza limitada | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin historial de partida: el modelo juzga cada posición como nueva, por lo que puede repetir jugadas; solo la opción mencionada en la model card mitiga las repeticiones cuando cree que va ganando.
- Sin búsqueda: al seleccionar únicamente la jugada legal con mayor puntuación de política, puede pasar por alto tácticamente jugadas que una búsqueda encontraría.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de errores de evaluación en posiciones atípicas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías.
- Caveats para producción: la ausencia de documentación sobre arquitectura, formato de pesos y runtime de inferencia dificulta la integración; las puntuaciones publicadas usan escalas de handicap y de puzzles, no Elo FIDE, y no deben compararse directamente con ratings de motores clásicos.

## Enlaces

- Hugging Face: https://huggingface.co/Bonairo/searchless-chess-engine

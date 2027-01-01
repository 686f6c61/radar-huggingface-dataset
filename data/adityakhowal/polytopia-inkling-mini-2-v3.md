# AdityaKhowal/PolyTopia-inkling-mini-2-v3

## Resumen

PolyTopia-inkling-mini-2-v3 es un modelo derivado (model delta) de Inkling 2 Mini Base de Thinking Machines Lab, adaptado por AdityaKhowal para jugar a The Battle of Polytopia en modo Perfection. No es un modelo de lenguaje general: es una política de juego que recibe la observación local de un asiento (tablero, estado global y tecnologías) y selecciona un comando legal del menú disponible.

La arquitectura mantiene el backbone transformer de Inkling 2 Mini, pero sustituye parámetros seleccionados y añade una proyección de entrada específica del juego, atención espacial programada en las capas 21-23 y una cabeza de acciones entrenada de 264.610 parámetros. Cada decisión no forzada ejecuta 48 visitas del transformer antes de elegir acción, sin búsqueda, profesor ni heurísticas por terreno.

La relevancia es acotada: es un experimento de reinforcement learning aplicado a un juego de estrategia por turnos, empaquetado como delta sobre el modelo base (0,7 GB en el repositorio) y pensado para ejecutarse en Apple Silicon con MLX. No se ha publicado tasa de victoria en mapas nuevos para el checkpoint final de la ola 008.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Inkling 2 Mini Base, con proyección de entrada de juego, atención espacial/diplomacia programada en capas 21-23 y cabeza de acciones |
| Parametros totales | No disponible (delta sobre el modelo base; la cabeza de acciones tiene 264.610 parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el modelo mantiene un historial corto de observaciones y acciones aceptadas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje general) |
| Licencia | No disponible en el repositorio; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (backbone-*.safetensors, input_rows.safetensors, recurrent_gates.safetensors, public_inputs.safetensors, wave_008.safetensors) más código Python (player/wsp.py) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini Base de Thinking Machines Lab (Apache 2.0) y aplica un delta que reemplaza filas de embeddings, filas de proyecciones de compuertas recurrentes y ganancias de expertos, además de añadir una proyección de entrada numérica para reglas del juego y tipos de entidad. En las capas 21-23 se introduce una modificación programada de la atención para manejar relaciones espaciales y diplomáticas. La cabeza de acciones, con cuatro cabezas de atención sobre las acciones legales, lee los estados ocultos finales del menú, la respuesta, el origen y el destino.

El entrenamiento combinó primero una fase offline con etiquetas de profesor (incluidas posiciones visitadas por el estudiante) y después optimización de la cabeza de acciones con partidas muestreadas, retornos agrupados y actualizaciones PPO sobre un backbone fijo con 48 visitas. En la fase Stage F, ola 008, se registraron 48 continuaciones muestreadas de entrenamiento contra oponentes Crazy, con un primer puesto y nueve posiciones entre los tres primeros; las muestras de una misma ola compartían apertura hasta el turno 10. No hay tasa de victoria en holdout para el checkpoint final. Sí se verificó fidelidad de exportación: coincidencia exacta de estados de menú, respuesta, origen, destino y logits finales frente al runtime de entrenamiento en cuatro posiciones.

## Capacidades

- Juego de Polytopia en modo Perfection sobre tableros cuadrados de lado 11 a 24 y presets públicos de terreno 1 a 6.
- Selección de comandos legales del menú actual, devolviendo un índice basado en cero sobre el menú original.
- Observación relativa al asiento con niebla de guerra (tiles H×W×32 en int16), estado global de 20 enteros y 64 banderas de tecnología.
- Manejo de comandos forzados: `pick` se llama exactamente una vez por comando ejecutado, incluidos los forzados.
- Diplomacia derivada de los comandos legales (estado de paz) y enmascarado de celdas ocultas.
- Elección voraz (greedy) de acciones en el jugador público.
- Ejecución local en Apple Silicon mediante MLX, con proceso de inferencia separado.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling, no es multilingüe y no tiene visión ni audio.

## Casos de uso

- Investigación en reinforcement learning sobre juegos de estrategia: sirve como referencia reproducible de un pipeline que combina etiquetas de profesor, PPO y una cabeza de acciones sobre un backbone congelado, con instrucciones de descarga y verificación de hashes incluidas.
- Benchmarking de agentes de Polytopia: el repositorio permite enfrentar la política a oponentes Crazy y medir puestos y tasas de finalización en tableros de 11×11 a 24×24, aunque la fuerza real en mapas nuevos aún está por medir.
- Estudio de deltas de modelos: muestra cómo empaquetar modificaciones selectivas (filas de embeddings, compuertas recurrentes, ganancias de expertos) sin redistribuir el modelo base completo, útil para trabajar con restricciones de licencia o de tamaño.
- Desarrollo de agentes de juego en macOS: el runtime MLX y el proceso de inferencia separado sirven como base para integrar políticas de turnos en simuladores locales.
- Evaluación de atención espacial programada: las modificaciones de las capas 21-23 son un caso concreto para comparar atención aprendida frente a atención con estructura espacial y diplomática inyectada.
- Docencia y prototipado en RL aplicado: el código de carga, el formato de observación y el ciclo `start`/`pick` son un ejemplo compacto de interfaz entre simulador y política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de entrenamiento (48 continuaciones muestreadas en la ola 008 contra oponentes Crazy: un primer puesto y nueve entre los tres primeros) y la verificación de fidelidad de exportación en cuatro posiciones, sin tasa de victoria en holdout.

## Requisitos de hardware

- Entorno de ejecución: macOS en Apple Silicon, Python 3.12, biblioteca MLX y proceso de inferencia separado.
- Memoria: el desarrollo se hizo en un M1 con 32 GB de memoria unificada; el repositorio delta ocupa 0,7 GB y requiere además el snapshot de Inkling 2 Mini Base.
- GPU recomendadas: no disponible; el autor solo documenta Apple Silicon con MLX.
- Cabe en GPU consumer: no hay datos para GPUs NVIDIA o AMD; en Apple Silicon el requisito documentado es un equipo con 32 GB de memoria unificada.
- Opciones de despliegue: cargador Python propio del repositorio (`player.Player`, `player.Obs`) sobre MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cada decisión no forzada implica 48 visitas del transformer.
- Restricción de concurrencia: el runtime modifica temporalmente la máscara de atención de MLX y la función forward de expertos; no deben ejecutarse otros modelos MLX Inkling en el mismo proceso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PolyTopia-inkling-mini-2-v3 | Política de juego (delta sobre Inkling 2 Mini Base) | No disponible (delta; cabeza de 264.610 parámetros) | No disponible | Sin tasa de victoria en holdout | No disponible; base Apache 2.0 | Hugging Face, repositorio de 0,7 GB |
| Inkling 2 Mini Base (Thinking Machines Lab) | Modelo base | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Revisión anterior de v3 (PolyTopia-inkling-mini-2-v3, commit d7aefd0) | Política de juego | No disponible | No disponible | Incluye benchmark y otros modos de juego | No disponible | Hugging Face (rama anterior) |
| Otros jugadores de Polytopia basados en RL | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay tasa de victoria en holdout para el checkpoint final de la ola 008; la fuerza en mapas nuevos está explícitamente sin medir.
- Los resultados de entrenamiento provienen de una política cambiante y de muestras que comparten apertura hasta el turno 10, por lo que no deben leerse como rendimiento estable.
- El jugador público usa selección voraz, sin búsqueda ni puntuación externa de jugadas.
- Entrenado en el asiento 1; el comportamiento en otros asientos no está documentado.
- Requiere el formato de observación nativo del juego 124, lógica 28, y depende del orden y los índices row-major del simulador; usar −1 para coordenadas ausentes.
- Si el anfitrión rechaza un comando, hay que reiniciar y reproducir el historial aceptado antes de continuar.
- Licencia del repositorio no disponible; las condiciones de uso comercial del delta no se pueden confirmar más allá de la Apache 2.0 del modelo base.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí la selección de acciones legales incorrectas o subóptimas bajo distribución distinta a la de entrenamiento.
- Restricción técnica de MLX: no ejecutar otros modelos Inkling simultáneamente en el mismo proceso.
- Se recomienda descarga limpia para evitar importar módulos obsoletos de la revisión anterior.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v3)
- [Revisión anterior de v3](https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v3/tree/d7aefd00eece36b5eee4bd0760d65a7ee85d14a7)
- [Inkling 2 Mini Base](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base)
- [Snapshot fijado de Inkling 2 Mini Base](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a)

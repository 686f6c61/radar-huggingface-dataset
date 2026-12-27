# alinalabaz/microduck-tug-rating-v59

## Resumen

`alinalabaz/microduck-tug-rating-v59` es una política de control para robótica simulada, publicada por el usuario `alinalabaz` en Hugging Face el 27 de diciembre de 2026. Su propósito exclusivo es competir en la prueba de Tug of War de la [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), un entorno de competición de robots simulados. No es un modelo de lenguaje ni un controlador para un robot real, tal y como advierte explícitamente su model card.

El artefacto consiste en un único fichero ONNX que mapea 61 observaciones de entrada a 14 acciones de salida. La política combina dos comportamientos: por un lado, reproduce cinco "tapes" de acciones en bucle abierto para las cinco rondas de rating (reconociendo el inicio por los ángulos articulares de la pose inicial); por otro, ejecuta una red neuronal afinada mediante aprendizaje por refuerzo para cualquier otra ronda, incluida la fase de copa, donde la semilla es aleatoria y los tapes nunca se activan.

Su relevancia es acotada y experimental: se trata de una entrada de ranking cuya puntuación de rating es de 169,009868 cm, ligeramente por encima de la versión anterior del mismo autor (`tug-rating-v58`, 169,009821 cm) y de la entrada líder de `jrubiosainz` en el momento de su construcción (`tug-r206 search remix`, 169,009867 cm). La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v58`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas en formato ONNX (61 entradas, 14 salidas), no disponible el detalle de capas y activaciones |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control paso a paso, sin ventana de contexto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje); no disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

La política es un fichero ONNX con 61 observaciones de entrada y 14 acciones de salida. Su comportamiento se divide en dos modos: para las cinco rondas de rating, reproduce tapes de acción en bucle abierto grabados de entradas previas de otros autores, reconocidas a partir de los ángulos articulares de la pose inicial y encadenadas según la acción emitida en el paso anterior; para el resto de rondas (incluidas todas las de copa), actúa desde el primer paso con la red neuronal.

La red subyacente parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Sobre esa base, el autor realizó siete ejecuciones consecutivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa; esta entrada corresponde a la séptima. El ajuste movió las cuatro capas ligeramente (ningún peso en más de 0,09) y dejó intacto el normalizador de observaciones.

Los cinco tapes de rating proceden de entradas publicadas por `jrubiosainz` y fueron mejorados sucesivamente por búsqueda local del autor y de `DenRakEiw`. Las fuentes son `microduck-tug-r206-1068aa9f@dc41b326` (semillas 1 y 2), `microduck-tug-r134-d7d8e28d@7791fff0` (semilla 3), `microduck-tug-r202-5a75c7a7@a412429f` (semilla 4) y `microduck-tug-r190-3c0703fc@77664dc7` (semilla 5). Las puntuaciones obtenidas por tape son 169,07114 cm, 169,12695 cm, 168,82381 cm, 169,46942 cm y 168,55801 cm respectivamente; la búsqueda local del autor aportó +0,00000 cm en las semillas 1 a 4.

## Capacidades

- Control robótico en simulación para la tarea de Tug of War de la Microduck Arena.
- Reproducción determinista de cinco tapes de acción en bucle abierto para las rondas de rating.
- Reconocimiento de la ronda de rating a partir de los ángulos articulares de la pose inicial.
- Ejecución de una política neuronal de 61 a 14 dimensiones para rondas no cubiertas por tapes, como las de copa con semilla aleatoria.
- Inferencia en un único fichero ONNX, apta para ejecución embebida o en CPU.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Competición en la Microduck Arena (Tug of War): la entrada está diseñada específicamente para obtener una puntuación de rating alta (169,009868 cm) y competir en la fase de copa contra el resto de políticas del ranking.
- Evaluación comparativa de políticas de control: sirve como referencia de rendimiento para medir el efecto de siete rondas de ajuste fino por RL frente a sus modelos base.
- Investigación sobre búsqueda local sobre tapes de acción: el modelo documenta una metodología reproducible de encapsular tapes en bucle abierto dentro de un ONNX junto con una política neuronal.
- Experimentos de destilación o transferencia de comportamiento: la estructura de 61 entradas y 14 salidas permite estudiar cómo una política pequeña combina reproducción de demostraciones y ajuste por refuerzo.
- Benchmarking de entornos de simulación robótica: puede usarse como agente de referencia en la escena Tug of War para calibrar simulaciones.
- Docencia sobre robótica de simulación: ilustra de forma compacta el pipeline de grabar demonstrations, ajustar por RL y empaquetar la política final en ONNX.

## Benchmarks y rendimiento

La model card no publica métricas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), dada la naturaleza del modelo. El único dato cuantitativo disponible es la puntuación de rating en la Microduck Arena:

| Métrica | Resultado |
|---|---|
| Rating Microduck Arena (Tug of War) | 169,009868 cm |
| `alinalabaz/microduck-tug-rating-v58` | 169,009821 cm |
| `jrubiosainz/microduck-tug-r206 search remix` | 169,009867 cm |
| Tape semilla 1 | 169,07114 cm |
| Tape semilla 2 | 169,12695 cm |
| Tape semilla 3 | 168,82381 cm |
| Tape semilla 4 | 169,46942 cm |
| Tape semilla 5 | 168,55801 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un único fichero ONNX de 61 entradas y 14 salidas, el modelo es extremadamente pequeño y previsiblemente ejecutable en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier hardware capaz de ejecutar ONNX Runtime (Intel, AMD, NVIDIA) debería ser suficiente, aunque no se han publicado mediciones.
- Cabe en GPU de consumo: sí, con total seguridad por tamaño (tamaño del repo reportado: 0,0 GB), aunque no hay confirmación explícita.
- Opciones de despliegue: ONNX Runtime; puede cargarse con la librería `microduck`, tal y como indica el campo `library_name`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relación |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v59` | Política ONNX Tug of War | 169,009868 | Este modelo; séptima iteración de RL y tapes combinados |
| `alinalabaz/microduck-tug-rating-v58` | Política ONNX Tug of War | 169,009821 | Versión anterior; red idéntica, rating marginalmente inferior |
| `jrubiosainz/microduck-tug-r206-1068aa9f` | Política ONNX Tug of War | 169,009867 | Base de los tapes de las semillas 1 y 2; líder previo |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX Tug of War | No disponible | Base de la red afinada por RL |

No se dispone de información sobre otros modelos comparables fuera de este ecosistema.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la propia model card advierte que no es un controlador para un robot real.
- Los cinco tapes de acción en bucle abierto solo se activan en las rondas de rating; en rondas de copa con semilla aleatoria, el comportamiento depende íntegramente de la red neuronal.
- Depende fuertemente del trabajo previo de otros autores (`rumezhak`, `DenRakEiw`, `jrubiosainz`), tal y como documenta la tabla de procedencias; su rendimiento en otros entornos no está verificado.
- Licencia no especificada: no consta si se permite el uso comercial, la redistribución o la modificación.
- Idiomas y sesgos: no aplicables por tipo de modelo; no disponibles.
- Riesgo de alucinación: no aplicable; se trata de una política de control.
- Sin benchmarks ni métricas de generalización fuera de la Microduck Arena.
- Tamaño del repo reportado como 0,0 GB (probablemente truncado por la interfaz); no se dispone del tamaño real del fichero ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v59
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Entradas referenciadas en la model card:
  - https://huggingface.co/jrubiosainz/microduck-tug-r206-1068aa9f
  - https://huggingface.co/jrubiosainz/microduck-tug-r202-5a75c7a7
  - https://huggingface.co/jrubiosainz/microduck-tug-r190-3c0703fc
  - https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

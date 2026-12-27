# alinalabaz/microduck-tug-rating-v50

## Resumen

`microduck-tug-rating-v50` es una política neuronal en formato ONNX publicada por el usuario `alinalabaz` para la competición Tug of War de la Microduck Arena, un entorno de simulación de robótica alojado en Hugging Face Spaces. El modelo consume 61 observaciones y produce 14 acciones, y funciona como controlador de un robot simulado en la modalidad de "tirar de la cuerda".

La ficha corresponde a una actualización diaria (rating refresh del 27 de diciembre de 2026) que combina dos mecanismos: por un lado, reproduce cintas de acciones en bucle abierto (open-loop) para los cinco combates de rating, reconocidas a partir de los ángulos articulares de la pose inicial; por otro, utiliza una red neuronal afinada mediante aprendizaje por refuerzo para el resto de combates, incluidos los de copa, donde la semilla es aleatoria y no se activa ninguna cinta.

Su relevancia es acotada: se trata de un artefacto de competición, no de un modelo de propósito general. El propio autor indica explícitamente que es solo para simulación y que no sirve como controlador de un robot real. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas exportada a ONNX; 61 entradas de observacion y 14 salidas de accion |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (politica de control por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un unico archivo) |

## Arquitectura y entrenamiento

El componente de red es una política de cuatro capas cuyo punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), el cual a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa y la media del normalizador reajustadas. Sobre esa base, el autor ejecutó siete rondas encadenadas de ajuste fino mediante aprendizaje por refuerzo contra el campo de la copa; esta variante corresponde a la séptima. Según la model card, el ajuste modificó las cuatro capas ligeramente, sin que ningún peso variase más de 0,09, y dejó intacto el normalizador de observaciones.

El otro componente son las cinco cintas de acciones de los combates de rating, grabadas a partir de ejecuciones publicadas por otros participantes: `DenRakEiw/microduck-git-pull-force-v17zh-169009`, `jrubiosainz/microduck-tug-r169-7bcb0965`, `jrubiosainz/microduck-tug-r134-d7d8e28d` y `jrubiosainz/microduck-tug-r79-c0ff0158`. Cada cinta se selecciona mediante la clave de la acción emitida un paso antes, tras reconocer la pose inicial. La búsqueda local del autor añadió entre 0,00000 y 0,00030 cm sobre esas grabaciones.

## Capacidades

- Control de política para el entorno simulado Tug of War de la Microduck Arena (pipeline `robotics`).
- Política de bucle cerrado con la red afinada: 61 observaciones de entrada y 14 salidas de acción por paso.
- Reproducción determinista de cintas open-loop en los cinco combates de rating, con reconocimiento de la pose inicial por ángulos articulares.
- Ejecución en combates de copa con semilla aleatoria, donde la red actúa desde el primer paso y ninguna cinta se dispara.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el archivo se carga directamente como entrada de la competición Tug of War para obtener una puntuación de rating de 169,009550 cm, lo que permite comparar el resultado con otras entradas publicadas.
- Participación en combates de copa: al no depender de cintas cuando la semilla es aleatoria, la red afinada ejecuta la política en partidas con condiciones de inicio no vistas.
- Análisis comparativo de fusiones: el modelo agrega el trabajo de varios autores (`DenRakEiw`, `jrubiosainz`, `rumezhak`), por lo que sirve de referencia para estudiar cómo evoluciona una puntuación a lo largo de sucesivas mezclas.
- Reproducción de experimentos de búsqueda local: las ganancias documentadas (hasta 0,00030 cm sobre la cinta del seed 1) permiten verificar el efecto marginal del ajuste fino sobre la política base.
- Integración en pipelines de simulación: al ser un único archivo ONNX con librería `microduck`, puede cargarse en entornos de evaluación que soporten ONNX Runtime para robótica simulada.
- Docencia e investigación sobre RL aplicado a control: el historial de siete rondas de ajuste fino sobre una política de cuatro capas constituye un caso de estudio compacto de optimización iterativa.

## Benchmarks y rendimiento

El autor publica la puntuación de rating obtenida y la comparación con dos entradas de referencia:

| Entrada | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v50` | 169,009550 |
| `alinalabaz/microduck-tug-rating-v49` | 169,008737 |
| `jrubiosainz/microduck-tug-r169 search remix` (lider en el momento de la construccion) | 169,009490 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el modelo es un único archivo ONNX de pocas capas, por lo que su huella es muy reducida, aunque el dato exacto no se publica.
- GPU recomendadas: no disponibles. Al tratarse de una política de 61 entradas y 14 salidas, es de esperar que funcione en CPU, pero no hay datos de rendimiento publicados.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño descrito, no debería requerir aceleración dedicada.
- Opciones de despliegue: el modelo usa la librería `microduck` (pipeline `robotics`) y se ejecuta dentro de la Microduck Arena de Hugging Face Spaces. No se documentan vLLM, llama.cpp ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v50` | No disponible | No aplica | 169,009550 | No disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | No disponible | No aplica | 169,008737 | No disponible | Publico en Hugging Face |
| `jrubiosainz/microduck-tug-r169 search remix` | No disponible | No aplica | 169,009490 | No disponible | Publico en Hugging Face |

## Limitaciones y advertencias

- Simulación únicamente: el autor advierte de forma explícita de que el archivo no es un controlador para un robot real.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de lenguaje.
- Dependencia de la pose inicial: las cintas de rating se activan reconociendo la pose inicial por ángulos articulares, de modo que cualquier variación en las condiciones de inicio impide su reproducción y la política pasa a depender solo de la red.
- Alcance reducido: el modelo solo cubre la modalidad Tug of War de la Microduck Arena; carece de capacidades de lenguaje, visión o tool calling.
- Licencia: no disponible, por lo que no puede darse por hecho el uso comercial.
- Trazabilidad: al ser una fusión de numerosas entradas base (`base_model_relation: merge`), las condiciones de licencia de los modelos de origen no están detalladas en la información disponible.
- Repositorio vacío en apariencia: 0,0 GB de tamaño y 0 descargas registradas, lo que dificulta verificar de forma independiente el contenido publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v50
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Entrada base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Cinta de rating (seed 1 y 4): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Cinta de rating (seed 2): https://huggingface.co/jrubiosainz/microduck-tug-r169-7bcb0965
- Cinta de rating (seed 3): https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Cinta de rating (seed 5): https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158

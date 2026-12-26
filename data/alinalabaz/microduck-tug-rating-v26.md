# alinalabaz/microduck-tug-rating-v26

## Resumen

`microduck-tug-rating-v26` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face. Se trata de un único archivo ONNX que mapea 61 observaciones de entrada a 14 acciones de salida, pensado exclusivamente como entrada para la competición Tug of War de Microduck Arena, un entorno de simulación de robots. No es un modelo de lenguaje ni un controlador para un robot físico: su única función es ganar pulsos de "tirar de la cuerda" frente a otras políticas en el simulador.

El modelo es un remix de fusiones sucesivas de políticas de la comunidad (DenRakEiw, jrubiosainz y rumezhak). Combina dos comportamientos: para los cinco combates de rating reutiliza cintas de acciones en bucle abierto grabadas de otras políticas y mejoradas con búsqueda local; para cualquier otro combate (incluidos los de copa, que parten de una semilla aleatoria secreta) ejecuta una red neuronal afinada mediante aprendizaje por refuerzo en siete rondas sucesivas, con cambios máximos de 0,088 en los pesos y el normalizador de observaciones sin tocar.

Su relevancia es acotada pero clara: documenta un flujo de trabajo de mejora iterativa de políticas de control en simulación, con trazabilidad completa de qué parte procede de qué modelo base y qué ganancia aporta cada paso de búsqueda. El repo ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (perceptrón multicapa) exportada a ONNX; no disponible el número exacto de neuronas por capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; la política opera paso a paso sobre 61 observaciones y 14 acciones |
| Tipos de cuantizacion | no disponible (se distribuye como archivo ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas cuya forma hereda de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14` (capas ocultas y escala de observaciones) con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, `alinalabaz` ejecutó siete rondas consecutivas de ajuste fino con aprendizaje por refuerzo contra el campo de la copa; el cambio máximo en cualquier peso fue de 0,088 y el típico de 0,01, y el normalizador de observaciones quedó intacto.

El modelo tiene dos modos de funcionamiento. En los cinco combates de rating reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Esas cintas proceden de `DenRakEiw/microduck-git-pull-force-v17b-169006`, `DenRakEiw/microduck-git-pull-force-v17c-169006` y `jrubiosainz/microduck-tug-r27-8ad6477d`, y fueron refinadas con una búsqueda local estocástica cuyo avance es de 0,00000 a 0,0006 cm por semilla. En cualquier otro combate actúa la red afinada desde el primer paso.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena (pipeline `robotics`).
- Reconocimiento de la pose inicial de un combate de rating y reproducción de cintas de acciones pregrabadas.
- Ejecución de la red neuronal en el resto de combates, incluidos los de copa con semilla aleatoria secreta.
- Entrada de 61 observaciones y salida de 14 acciones por paso.
- Ejecución en formato ONNX, portable a diferentes runtimes de inferencia.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Participación en Tug of War de Microduck Arena: la política está diseñada para presentarse a los combates de rating y de copa del espacio `pollen-robotics/microduck-arena`, donde compite contra el resto de entradas de la comunidad.
- Investigación en optimización de políticas de control: sirve como caso de estudio reproducible de búsqueda local estocástica sobre cintas de acciones, con ganancias medidas de hasta 0,0006 cm por semilla.
- Estudio de fusiones de modelos: el modelo documenta con precisión qué capas y cintas provienen de cada política base y cómo se combinan, lo que permite analizar el efecto de cada fusión.
- Benchmarking de entornos de simulación robótica: al estar en ONNX y con un formato de entrada fijo (61 observaciones, 14 acciones), puede cargarse en pipelines de evaluación automatizados del simulador.
- Evaluación de aprendizaje por refuerzo aplicado a políticas pequeñas: las siete rondas de afinamiento con cambios acotados en los pesos permiten estudiar la sensibilidad de una red de cuatro capas a variaciones pequeñas.
- Referencia educativa sobre trazabilidad de modelos: la tabla de atribución del model card es un ejemplo práctico de documentación de procedencia en un modelo derivado.

## Benchmarks y rendimiento

El autor publica una métrica propia del rating: 169,006428 cm. Para comparar, su `tug-rating-v25` puntúa 169,005872 y `DenRakEiw/git-pull-force-v17c-169006`, que era el líder en el momento de construir esta versión, 169,006314. Desglose por semilla:

| Semilla | Puntuación | Fuente de la cinta | Ganancia de búsqueda local |
|---|---|---|---|
| 1 | 169,05663 cm | `DenRakEiw/microduck-git-pull-force-v17b-169006` | +0,00057 cm |
| 2 | 169,12675 cm | `DenRakEiw/microduck-git-pull-force-v17b-169006` | +0,00000 cm |
| 3 | 168,82380 cm | `jrubiosainz/microduck-tug-r27-8ad6477d` | +0,00000 cm |
| 4 | 169,46791 cm | `DenRakEiw/microduck-git-pull-force-v17c-169006` | +0,00000 cm |
| 5 | 168,55704 cm | `DenRakEiw/microduck-git-pull-force-v17c-169006` | +0,00000 cm |
| **Media** | **169,006428 cm** | — | — |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje. Los datos anteriores son las únicas métricas disponibles.

## Requisitos de hardware

- VRAM estimada: mínima; el repo ocupa 0,0 GB y la política es una red de cuatro capas en ONNX con 61 entradas y 14 salidas, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y el modelo funciona razonablemente en CPU.
- Cabe en cualquier GPU consumer (RTX, GTX, iGPU) e incluso en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime con la librería `microduck`, que es la librería declarada en el modelo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo menciona explícitamente un entorno ROCm en algunas de las políticas base (`jrubiosainz/microduck-tug-cup7-rocm-*`), lo que sugiere ejecución en GPU AMD, pero no se dan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v26` (este) | Política ONNX, remix | 169,006428 cm | no aplica | no disponible | En HF, repo vacío (0,0 GB) |
| `DenRakEiw/microduck-git-pull-force-v17c-169006` | Política base | 169,006314 cm | no aplica | no disponible | En HF |
| `alinalabaz/microduck-tug-rating-v25` | Versión previa del mismo autor | 169,005872 cm | no aplica | no disponible | En HF |
| `jrubiosainz/microduck-tug-r27-8ad6477d` | Política base | no disponible (aportó la cinta de la semilla 3) | no aplica | no disponible | En HF |

Las tres alternativas son políticas de simulación del mismo entorno, con arquitecturas equivalentes y puntuaciones muy próximas dentro de una horquilla de milésimas de centímetro. La diferencia entre este modelo y `git-pull-force-v17c-169006` es de 0,000114 cm, por lo que la ventaja es marginal y procede principalmente de la combinación de cintas ya existentes más la búsqueda local.

## Limitaciones y advertencias

- El propio autor indica explícitamente que es solo simulación y que no es un controlador para un robot real.
- El comportamiento en los cinco combates de rating es en bucle abierto: reproduce cintas pregrabadas y puede fallar en escenarios con variaciones de la pose inicial, ya que el reconocimiento se basa en los ángulos articulares de partida.
- En los combates de copa, donde la semilla es aleatoria secreta, no se usan cintas; el rendimiento depende enteramente de la red afinada y no hay puntuación publicada para esos casos.
- La búsqueda local mejora una sola semilla en +0,00057 cm y las demás en 0,00000 cm, lo que sugiere una capacidad de mejora muy limitada sobre las cintas heredadas.
- Licencia no disponible en el model card; no se puede confirmar el uso comercial.
- Los datos de parámetros, contexto, cuantización e idiomas no están publicados.
- Las puntuaciones de rating se mueven en pasos de 0,000006 cm (por ser un número de 32 bits el marcador en la posición del pato de referencia), por lo que diferencias de una décima de milímetro no deben interpretarse como mejoras sustanciales.
- El modelo hereda sesgos de su cadena de políticas base; es un remix de terceros y la atribución depende de las model cards de cada eslabón, no de una verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v26
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de las capas ocultas: `DenRakEiw/microduck-songkran-duck-tug14` (sin URL directa en la información proporcionada)
- Fuente de cintas: `DenRakEiw/microduck-git-pull-force-v17b-169006` y `DenRakEiw/microduck-git-pull-force-v17c-169006` (sin URL directa en la información proporcionada)
- Fuente de cinta semilla 3: `jrubiosainz/microduck-tug-r27-8ad6477d` (sin URL directa en la información proporcionada)

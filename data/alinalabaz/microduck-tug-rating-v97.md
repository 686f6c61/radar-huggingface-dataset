# alinalabaz/microduck-tug-rating-v97

## Resumen

`alinalabaz/microduck-tug-rating-v97` es un modelo de política de control para robótica, publicado por el usuario alinalabaz en Hugging Face, destinado a la competición de Tug of War de la Microduck Arena (un simulador basado en el robot Microduck de Pollen Robotics). El modelo recibe 61 observaciones y devuelve 14 acciones de control articular, todo empaquetado en un único fichero ONNX. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto y no se ha entrenado con corpus lingüísticos.

El modelo es un remix que combina dos componentes: por un lado, cinco cintas de acciones en bucle abierto (open-loop) que la política reproduce cuando reconoce una pose inicial de combate de rating; por otro, una red neuronal afinada mediante aprendizaje por refuerzo (siete rondas sucesivas) para todos los demás combates, incluidos los de copa. El punto de partida de esa red es `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

Su relevancia es acotada y muy específica: documenta un «rating» de 169,176209 cm en la competición simulada, apenas unas milésimas de centímetro por encima de su versión anterior (`tug-rating-v96`, 169,091696 cm) y de la que era líder en el momento de su construcción (169,176202 cm). El repo pesa 0,0 GB según Hugging Face, no tiene descargas ni likes, y la model card advierte explícitamente de que es solo para simulación y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa, inferencia vía ONNX); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea robótica, sin componente lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

Datos adicionales de la model card: entrada de 61 observaciones, salida de 14 acciones; relación `merge` respecto a los modelos base listados (más de 80 referencias a modelos de `jrubiosainz`, `DenRakEiw` y `rumezhak`).

## Arquitectura y entrenamiento

La model card describe un único fichero ONNX con 61 entradas de observación y 14 salidas de acción. La política tiene dos modos de funcionamiento: reconoce las cinco posiciones iniciales de los combates de rating a partir de los ángulos articulares de la pose de inicio y reproduce la cinta de acciones correspondiente, indexada por la acción emitida en el paso anterior; para el resto de combates (incluidos todos los de copa) ejecuta la red neuronal desde el primer paso.

La red se afinó mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Según la model card, el ajuste movió las cuatro capas ligeramente (ningún peso en más de 0,09) y el normalizador de observaciones quedó intacto. La habilidad de tracción de la que parte es atribuida a DenRakEiw y rumezhak. Las cinco cintas de rating provienen de combates publicados por jrubiosainz, mejorados sucesivamente por búsquedas locales del propio autor y de DenRakEiw, con una ganancia declarada de entre 0,00000 y 0,0001 cm. No se detallan hiperparámetros, número de pasos de entrenamiento, tamaño del dataset ni algoritmo de RL concretos.

## Capacidades

- Control de un robot simulado Microduck en la tarea Tug of War de la Microduck Arena.
- Reconocimiento de cinco poses iniciales de rating y reproducción de cintas de acciones en bucle abierto asociadas a cada una.
- Política reactiva cerrada en bucle (red neuronal) para combates fuera del conjunto de rating, incluidos los de copa.
- Entrada numérica de 61 observaciones; salida de 14 acciones.
- Inferencia en formato ONNX, pensada para ejecutarse en el simulador de la arena.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación en la Microduck Arena: el modelo puede registrarse como participante en los combates de Tug of War del simulador de Pollen Robotics, donde la política maneja al robot virtual durante el episodio.
- Reproducción de combates de rating: gracias a las cinco cintas en bucle abierto, sirve para replicar exactamente actuaciones previas de rating y medir el rendimiento de la red en condiciones idénticas.
- Estudio de métodos de remix y search: al documentar explícitamente la procedencia de cada bout y la ganancia de cada búsqueda local, es útil como caso de estudio de cómo compiten búsquedas locales sucesivas sobre políticas de control.
- Punto de partida para nuevos afinados por RL: la red puede tomarse como semilla para iterar contra el campo de la copa, tal y como hizo el autor con siete rondas.
- Benchmarking interno de políticas robóticas simuladas: permite comparar el rendimiento de distintas variantes (por ejemplo, frente a `tug-rating-v96` o a `tug-r587 search remix`) en el mismo simulador.
- Integración en pipelines de inferencia ONNX: al ser un único fichero ONNX, puede cargarse con ONNX Runtime en un bucle de control del simulador sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Rating (medida de distancia en la arena) | 169,176209 cm | Medición del autor en la fecha de publicación |
| `tug-rating-v96` (versión anterior del autor) | 169,091696 cm | Referencia de comparación |
| `jrubiosainz/microduck-tug-r587-search-remix` | 169,176202 cm | Era el líder en el momento de construir este modelo |
| Ganancia de la búsqueda local por bout | entre 0,00000 y 0,0001 cm | Según la tabla de la model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, y no serían aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Al tratarse de un único fichero ONNX con 61 entradas y 14 salidas y un repo de 0,0 GB reportado, el modelo es muy pequeño; la VRAM dependerá del runtime de inferencia y del simulador de la arena, no de un tamaño de parámetros publicado.
- GPU recomendadas: no disponible. La inferencia ONNX puede ejecutarse en CPU; la model card referencia modelo base con sufijo `rocm`, lo que indica ejecuciones previas en GPUs AMD, aunque no se especifica modelo concreto.
- Cabe en GPU consumer: no disponible como dato explícito; por el tamaño del repo y el formato ONNX es esperable que sí, pero no está confirmado en la documentación.
- Opciones de despliegue: ejecución de ONNX (ONNX Runtime) dentro del simulador de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating medido (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v97` (este) | Política ONNX + cintas de rating | 169,176209 | no disponible | Hugging Face, repo 0,0 GB, 0 descargas |
| `alinalabaz/microduck-tug-rating-v96` | Política ONNX, versión anterior | 169,091696 | no disponible | Hugging Face (referenciado en la model card) |
| `jrubiosainz/microduck-tug-r587-search-remix` | Política ONNX | 169,176202 | no disponible | Hugging Face (referenciado en la model card) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base para copa | no disponible | no disponible | Hugging Face (base de este modelo) |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base upstream | no disponible | no disponible | Hugging Face (base upstream) |

Diferencias clave: `tug-rating-v97` mejora en 0,084513 cm a `tug-rating-v96` (que no incluye el remix de los bouts de rating) y supera en 0,000007 cm a `tug-r587-search-remix`; sus pesos de red son idénticos, respuesta por respuesta, a los de `tug-rating-v96`, por lo que los cambios efectivos respecto a esa versión están en las cintas de rating.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se especifica la licencia, por lo que no hay garantía de uso comercial ni de redistribución; habría que contactar con el autor antes de cualquier uso más allá de experimentación.
- Rendimiento marginal: la mejora sobre la versión anterior es de 0,084513 cm y sobre el líder previo de 0,000007 cm; no debe interpretarse como un salto cualitativo.
- Cintas de rating sobreajustadas a posiciones iniciales concretas: el mecanismo de reconocimiento de pose solo cubre las cinco poses de rating; en cualquier otra condición el comportamiento depende de la red neuronal, no de las cintas.
- Proceso de entrenamiento no documentado en profundidad: no hay datos sobre hiperparámetros, duración del RL, función de recompensa ni tamaño del dataset, lo que dificulta la reproducción.
- Ausencia de benchmarks estándar: no hay métricas más allá del rating de la arena, y no hay evaluación de robustez frente a perturbaciones.
- Repo vacío en apariencia: 0,0 GB reportados, 0 descargas y 0 likes al día de creación; conviene verificar los ficheros reales disponibles antes de intentar ejecutarlo.
- Sin soporte multilingüe ni de texto: cualquier expectativa de tareas de NLP o de razonamiento simbólico queda fuera del alcance del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v97
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base upstream: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Referencia de líder previo: `jrubiosainz/microduck-tug-r587-search-remix` (enlace exacto no disponible en la model card)

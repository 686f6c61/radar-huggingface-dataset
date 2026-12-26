# alinalabaz/microduck-tug-rating-v39

## Resumen

`microduck-tug-rating-v39` es una política de control para robots simulados publicada por el usuario alinalabaz en Hugging Face bajo la librería `microduck` y la etiqueta de pipeline `robotics`. Se trata de un único archivo ONNX que recibe 61 observaciones y produce 14 acciones, diseñado específicamente como entrada para la competición Tug of War de la Microduck Arena, un espacio de evaluación de políticas de robótica en simulación. No es un modelo de lenguaje ni un controlador para robots reales, sino un agente de control especializado en una tarea concreta de arrastre físico dentro de un simulador.

La política combina dos mecanismos: por un lado, cinco «cintas» de acciones en bucle abierto que se reproducen cuando el modelo detecta el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial; por otro, una red neuronal afinada mediante aprendizaje por refuerzo que actúa desde el primer paso en cualquier otro combate, incluidos los de copa. La red se obtuvo tras siete ejecuciones de ajuste fino sobre la política de rumezhak `microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `songkran-duck-tug14` de DenRakEiw.

El modelo es relevante en el contexto de la comunidad Microduck Arena por su puntuación de rating de 169,006957 cm, marginalmente superior a la de sus competidores inmediatos (`tug-rating-v38` con 169,006953 cm y `tug-r42 search remix` con 169,006956 cm). El repositorio tiene un tamaño de 0,0 GB según los metadatos, lo que sugiere un artefacto ONNX de muy pocos parámetros, coherente con una política ligera de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas en formato ONNX; 61 entradas (observaciones) y 14 salidas (acciones), con capa de normalización de observaciones; política de control para simulación |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control paso a paso) |
| Tipos de cuantización | no disponible (archivo ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (único archivo) |

## Arquitectura y entrenamiento

La política es una red neuronal de cuatro capas en un archivo ONNX. Recibe 61 observaciones como vector de entrada y emite 14 acciones. Incluye un normalizador de observaciones que, según la model card, procede intacto de la política base `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), la cual hereda las capas ocultas y la escala de observaciones de `DenRakEiw/microduck-songkran-duck-tug14`. Encima de esa red, la política implementa una lógica de detección de combate de rating: si reconoce la pose inicial de uno de los cinco combates de rating a partir de los ángulos articulares, reproduce la cinta de acciones correspondiente de forma indexada por la acción emitida en el paso anterior.

El entrenamiento de la red de copa consistió en siete ejecuciones sucesivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa, partiendo de la política de rumezhak. El autor indica que el ajuste movió las cuatro capas de forma moderada (ningún peso cambió más de 0,088 y el cambio típico fue de 0,01) y que el normalizador de observaciones no se modificó. Las cinco cintas de rating provienen de grabaciones de políticas publicadas por otros autores (`DenRakEiw` y `jrubiosainz`), refinadas después mediante búsqueda local propia con ganancias de entre 0,00000 y 0,00121 cm.

## Capacidades

- Control de un robot simulado en la tarea de Tug of War (arrastre) de la Microduck Arena.
- Reproducción de cinco cintas de acciones en bucle abierto para los combates de rating, activadas por reconocimiento de la pose inicial.
- Control reactivo mediante red neuronal en el resto de combates (todos los de copa), desde el primer paso.
- Entrada de 61 observaciones y salida de 14 acciones, compatible con el entorno de simulación Microduck.
- Despliegue en formato ONNX, apto para ejecución dentro del espacio de la Microduck Arena.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Competición en la Microduck Arena Tug of War: el modelo se sube como entrada al espacio de evaluación y compite en combates de rating y de copa contra otras políticas, aprovechando sus cintas optimizadas y su red afinada.
- Evaluación comparativa de políticas de control: sirve como referencia de puntuación (169,006957 cm) para medir el rendimiento de nuevas variantes en la misma tarea.
- Investigación en ajuste fino por RL de políticas ligeras: la model card documenta siete rondas de ajuste fino con cambios de peso acotados, útil como caso de estudio metodológico.
- Reproducción de experimentos de búsqueda local: las cintas de rating con sus ganancias registradas permiten auditar cómo se mejoró cada combate y desde qué política base.
- Integración en pipelines de simulación robótica con ONNX Runtime: el formato ONNX y la entrada/salida fijas facilitan la carga en entornos de inferencia estándar.
- Análisis de remezclas y trazabilidad de políticas: la tabla «What is whose» documenta la procedencia de cada cinta y capa, útil para estudios de linaje de modelos en la arena.

## Benchmarks y rendimiento

La model card no presenta benchmarks de modelos de lenguaje, pero sí resultados de rating en la tarea de la arena:

| Métrica | Valor |
|---|---|
| Rating global | 169,006957 cm |
| Rating de `tug-rating-v38` (autor) | 169,006953 cm |
| Rating de `tug-r42 search remix` (jrubiosainz, líder al construir) | 169,006956 cm |
| Cinta seed 1 | 169,05816 cm (búsqueda local: +0,00121 cm) |
| Cinta seed 2 | 169,12675 cm (+0,00000 cm) |
| Cinta seed 3 | 168,82380 cm (+0,00000 cm) |
| Cinta seed 4 | 169,46830 cm (+0,00000 cm) |
| Cinta seed 5 | 168,55778 cm (+0,00001 cm) |

En combates de copa, el autor indica que el archivo se comporta exactamente igual que `tug-rating-v38`, ya que la red subyacente es idéntica respuesta por respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,0 GB y la red tiene cuatro capas, por lo que es presumiblemente ejecutable en CPU.
- GPU recomendadas: no disponible; al ser un artefacto ONNX mínimo no requiere GPU dedicada.
- Cabida en GPU de consumo: sí, previsiblemente en cualquier GPU consumer o incluso en CPU, dado que el archivo ONNX es de tamaño despreciable.
- Opciones de despliegue: ONNX Runtime; ejecución dentro del espacio de la Microduck Arena; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v39` | Política ONNX, 61→14 | 169,006957 cm | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v38` | Política ONNX | 169,006953 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r42-97dfa1d6` | Política Microduck | 169,006956 cm (como `tug-r42 search remix`) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17k-169006` | Política Microduck | fuente de la cinta seed 4 (169,46830 cm en el combate) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck (base) | punto de partida del ajuste fino | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real y de que su uso queda restringido a la Microduck Arena.
- Licencia no disponible: no consta licencia declarada, por lo que las condiciones de uso comercial son indeterminadas.
- Riesgo de sobreajuste a la arena: las cintas de rating son secuencias en bucle abierto grabadas de otros modelos y optimizadas por búsqueda local, por lo que no generalizan a fuera de los combates de rating.
- Dependencia de la pose inicial: la detección de los combates de rating se basa en reconocer ángulos articulares de la pose inicial; pequeñas variaciones pueden impedir la activación de las cintas.
- En combates de copa el comportamiento es idéntico al de `tug-rating-v38`; las mejoras de rating no se trasladan necesariamente a esos combates.
- Trazabilidad compleja: la política es una remezcla de más de veinte modelos base de varios autores, lo que complica la atribución y la reproducción exacta del linaje.
- Sin datos de idiomas, sesgos o alucinación: no aplican al no ser un modelo de lenguaje, pero tampoco hay información sobre robustez ante perturbaciones de simulación.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia externa de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v39
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base `DenRakEiw/microduck-git-pull-force-v17k-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17k-169006
- Base `jrubiosainz/microduck-tug-r42-97dfa1d6`: https://huggingface.co/jrubiosainz/microduck-tug-r42-97dfa1d6
- Base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2

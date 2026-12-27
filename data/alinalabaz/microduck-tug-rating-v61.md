# alinalabaz/microduck-tug-rating-v61

## Resumen

`alinalabaz/microduck-tug-rating-v61` es una política entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. Se distribuye como un único archivo ONNX que recibe 61 observaciones y emite 14 acciones, pensado exclusivamente para su uso en simulación y no como controlador de un robot real.

El modelo es un remix con componentes propios: combina cinco cintas de acciones en bucle abierto (una por cada episodio de rating) con una red neuronal afinada mediante aprendizaje por refuerzo contra el campo de la Copa. La red subyacente procede de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y ha sido ajustada en siete ejecuciones sucesivas de RL que modificaron las cuatro capas de la red sin alterar el normalizador de observaciones.

Su relevancia radica en que obtiene una puntuación de rating de 169,009932 cm en la edición del 27 de diciembre de 2026, superando ligeramente a sus predecesores (`tug-rating-v60` con 169,009914 cm y `tug-r226 search remix` con 169,009931 cm), y reproduce exactamente el comportamiento de `tug-rating-v60` en los episodios de copa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas (detalle de tipo no disponible), más cinco cintas de acciones en bucle abierto para los episodios de rating |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control; entrada de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantización | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se implementa como un archivo ONNX único con 61 entradas de observación y 14 salidas de acción. Para los cinco episodios de rating, el modelo detecta el inicio a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Para cualquier otro episodio, incluidos todos los de copa, actúa la red neuronal desde el primer paso.

El entrenamiento de la red se realizó mediante ajuste fino con aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`). El ajuste modificó las cuatro capas con incrementos de peso inferiores a 0,09 y dejó intacto el normalizador de observaciones. Las cintas de rating provienen de grabaciones de otros modelos publicados el mismo día, sin ganancia adicional por búsqueda local (0,00000 cm en los cinco casos).

## Capacidades

- Control de política para el entorno de simulación Tug of War de Microduck Arena.
- Detección de inicio de episodio de rating a partir de los ángulos articulares de la pose inicial.
- Reproducción determinista de cinco cintas de acciones en bucle abierto para los episodios de rating.
- Ejecución de la red neuronal afinada en episodios de copa desde el primer paso.
- Entrada de 61 observaciones y salida de 14 acciones por paso.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Competición en Microduck Arena (Tug of War): el modelo está diseñado específicamente para participar en los episodios de rating y de copa de esta arena, donde compite por distancia arrastrada en centímetros.
- Evaluación comparativa de políticas: sirve como referencia de rating (169,009932 cm) para medir el progreso de nuevas políticas en el mismo entorno.
- Reproducción de episodios de rating: las cintas en bucle abierto permiten reproducir de forma determinista los cinco episodios de rating registrados.
- Punto de partida para nuevos remixes: dado que el modelo es un remix con historial de fuentes documentado, puede usarse como base para ajustes finos posteriores mediante RL.
- Investigación en aprendizaje por refuerzo aplicado a control robótico simulado: el modelo documenta un proceso de siete ejecuciones de RL sobre una política base con cambios acotados en los pesos.
- Análisis de cadenas de ascendencia de modelos: la model card detalla las fuentes de cada cinta y de cada capa, lo que permite estudiar la evolución de políticas en la arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la puntuación de rating de la propia arena:

| Episodio de rating | Semilla | Puntuación | Fuente de la cinta | Ganancia por búsqueda local |
|---|---|---|---|---|
| Rating tape 1 | 1 | 169,07144 cm | `DenRakEiw/microduck-git-pull-force-v17zs-169009@7b879bd3` | +0,00000 cm |
| Rating tape 2 | 2 | 169,12695 cm | `jrubiosainz/microduck-tug-r206-1068aa9f@dc41b326` | +0,00000 cm |
| Rating tape 3 | 3 | 168,82381 cm | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` | +0,00000 cm |
| Rating tape 4 | 4 | 169,46945 cm | `jrubiosainz/microduck-tug-r226-bb4b11a9@627f70e7` | +0,00000 cm |
| Rating tape 5 | 5 | 168,55801 cm | No disponible | +0,00000 cm |
| **Rating total** | — | **169,009932 cm** | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y el modelo es un único archivo ONNX de política de control, por lo que el requisito de memoria es mínimo).
- GPU recomendadas: no disponible; al ser un modelo ONNX de política de control con 61 entradas y 14 salidas, es ejecutable en CPU.
- Compatibilidad con GPU de consumo: no disponible explícitamente, pero por el tamaño del artefacto (0,0 GB en repositorio) no debería requerir GPU dedicada.
- Opciones de despliegue: ejecución mediante ONNX Runtime; la librería declarada es `microduck`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de control).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuación de rating | Relación con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v61` | 169,009932 cm | Modelo actual | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v60` | 169,009914 cm | Predecesor directo; misma red subyacente | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r226-bb4b11a9` (search remix) | 169,009931 cm | Líder en el momento de construcción; fuente de la cinta de semilla 4 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | Punto de partida de la red afinada | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | No disponible | Origen de la política base | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Dependencia de la pose inicial: la detección de los episodios de rating se basa en los ángulos articulares de la pose de inicio; cualquier variación en esa pose puede alterar el comportamiento.
- Comportamiento idéntico a `tug-rating-v60` en episodios de copa: la red subyacente es la misma, por lo que no hay mejora en ese escenario respecto al predecesor.
- Cintas de rating sin ganancia local: las cinco cintas proceden de grabaciones de otros modelos con 0,00000 cm de mejora por búsqueda local.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no aplica al tratarse de una política de control.
- Sin información de sesgos, alucinación o limitaciones de contexto: no aplican a este tipo de modelo, pero tampoco se documentan evaluaciones de robustez ante variaciones del entorno.
- La puntuación de rating depende de la arena y de la fecha de evaluación (27 de diciembre de 2026); puede no ser comparable con evaluaciones de otras fechas.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v61
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de la cinta de semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente de la cinta de semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r206-1068aa9f
- Fuente de la cinta de semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Fuente de la cinta de semilla 4: https://huggingface.co/jrubiosainz/microduck-tug-r226-bb4b11a9
- Origen de la política base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

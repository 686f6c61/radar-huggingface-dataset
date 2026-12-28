# alinalabaz/microduck-tug-rating-v88

## Resumen
`alinalabaz/microduck-tug-rating-v88` es una política de control entrenada exclusivamente para simulación, publicada como entrada para la competición Tug of War de la Microduck Arena de Hugging Face Spaces. La desarrolla el usuario alinalabaz y se distribuye como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, orientado a robótica simulada. No es un modelo de lenguaje ni un controlador válido para un robot físico: la propia model card advierte que es "simulation only".

Su relevancia radica en el mecanismo de publicación diaria que emplea el ecosistema Microduck: la política combina cinco "rating bouts" en bucle abierto (tapes de acciones que se reproducen al reconocer la pose inicial) con una red neuronal ajustada por refuerzo para el resto de combates, incluidos los de copa. El rating conseguido es de 169,075067 cm, ligeramente superior al de sus predecesores inmediatos (`tug-rating-v87` con 169,050977 cm y `tug-r478 search remix` de jrubiosainz con 169,051044 cm).

La red subyacente es idéntica a la de `tug-rating-v87`, por lo que el comportamiento en combates de copa no cambia; la mejora de rating procede del remix de los tapes. El modelo se construye mediante una fusión (merge) sobre decenas de modelos base de DenRakEiw, jrubiosainz y rumezhak.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy network) exportada a ONNX; no se especifica el tipo de capas más allá de que el ajuste fino modificó "las cuatro capas" de la red base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por pasos: 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento
La política tiene una entrada de 61 observaciones y una salida de 14 acciones. Funciona en dos modos según el tipo de combate: en los cinco rating bouts reproduce un tape de acciones en bucle abierto, reconocido mediante los ángulos articulares de la pose inicial y sincronizado con la acción emitida en el paso anterior; en cualquier otro combate (todos los de copa) actúa la red neuronal ajustada desde el primer paso.

La red se obtuvo mediante ajuste fino con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. El ajuste movió las cuatro capas ligeramente (ningún peso se desplazó más de 0,09) y dejó intacto el normalizador de observaciones. Los cinco rating bouts provienen de tapes publicados por jrubiosainz, mejorados alternativamente por búsqueda local del autor y de DenRakEiw, con ganancias declaradas de búsqueda entre 0,00000 y 0,1175 cm.

## Capacidades
- Control de política en simulación para la tarea Tug of War de Microduck Arena (extracción por tracción).
- Reconocimiento de poses iniciales de rating para la reproducción de tapes de acciones en bucle abierto.
- Ejecución de política neuronal en el resto de combates, incluidos los de copa, que arrancan desde una semilla aleatoria secreta.
- Inferencia a partir de un único archivo ONNX con 61 entradas y 14 salidas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso
- Participación en la Microduck Arena Tug of War: el modelo se sube como entrada al Space de la competición y compite en rating bouts y copas contra otras políticas publicadas.
- Evaluación comparativa de políticas de control en simulación: sirve como referencia reproducible para medir la ganancia de técnicas de búsqueda local sobre tapes existentes (las ganancias declaradas son de 0,00000 a 0,1175 cm).
- Investigación en aprendizaje por refuerzo para robótica simulada: el historial de siete ejecuciones de ajuste fino sobre una política base documenta un caso de RL iterativo con cambios acotados de pesos.
- Reproducción de experimentos de fusión de modelos (merge): el amplio listado de modelos base documenta cómo se agregan tapes y redes de distintos autores del ecosistema Microduck.
- Benchmarking de inferencia ONNX en tareas de control de baja dimensión: la política es un caso pequeño (61 entradas, 14 salidas) útil para validar pipelines de ejecución ONNX.
- Estudio de estrategias de búsqueda local sobre políticas en bucle abierto: los cinco rating bouts y su tabla de ganancias permiten comparar métodos de búsqueda de jrubiosainz, DenRakEiw y alinalabaz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la métrica de rating de la competición:

| Metrica | Valor |
|---|---|
| Rating (cm) | 169,075067 |
| `tug-rating-v87` (predecesor del autor) | 169,050977 cm |
| `tug-r478 search remix` (jrubiosainz) | 169,051044 cm |

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política es un único archivo ONNX de 61 entradas y 14 salidas, por lo que la huella de memoria debería ser mínima.
- GPU recomendadas: no disponible; por el tamaño de la política, una GPU de consumo debería ser suficiente, aunque no se especifica ningún modelo concreto.
- Ejecución en CPU: plausible por la baja dimensionalidad, pero no confirmada en la información disponible.
- Opciones de despliegue: ejecución mediante ONNX Runtime o dentro del entorno `microduck` de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Autor | Rating (cm) | Red subyacente | Licencia |
|---|---|---|---|---|
| microduck-tug-rating-v88 | alinalabaz | 169,075067 | Igual a la de `tug-rating-v87` | no disponible |
| microduck-tug-rating-v87 | alinalabaz | 169,050977 | Red ajustada por RL | no disponible |
| microduck-tug-r478 search remix | jrubiosainz | 169,051044 | No disponible | no disponible |
| microduck-tug-cup7-tug14-search-own | rumezhak | No disponible en el rating citado | Base del ajuste fino de este modelo | no disponible |

## Limitaciones y advertencias
- Solo para simulación: la model card declara explícitamente que no es un controlador para un robot real.
- La red neuronal es idéntica a la de `tug-rating-v87`; la mejora de rating proviene únicamente del remix de los tapes y no se traduce en mejor comportamiento en combates de copa.
- Los cinco tapes de rating están indexados a poses y semillas fijas; en los combates de copa, que parten de semillas aleatorias secretas, ningún tape llega a activarse.
- No hay información sobre licencia, sesgos, riesgos de alucinación (no aplica a un modelo de control) ni restricciones de uso comercial; la ausencia de licencia explícita es un riesgo para producción.
- El modelo depende de un linaje muy largo de fusiones y ajustes de terceros (DenRakEiw, jrubiosainz, rumezhak), lo que dificulta la trazabilidad completa de licencia y autoría de cada peso.
- El repositorio tiene 0 descargas y 0 likes, y carece de datos de parámetros, cuantización y despliegue; cualquier uso en producción requeriría validación adicional.
- La tabla de procedencia de tapes y ganancias está truncada en la información disponible (solo se muestra parcialmente la entrada de la semilla 1).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Microduck Arena (Space de la competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own

# alinalabaz/microduck-tug-rating-v123

## Resumen

`microduck-tug-rating-v123` es una política neuronal (policy) en formato ONNX publicada por el usuario `alinalabaz` para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica distribuido como Hugging Face Space por Pollen Robotics. No es un modelo de lenguaje: es un controlador entrenado por refuerzo que decide las acciones de un agente en combates uno contra uno dentro de la simulación, y el autor advierte explícitamente de que no sirve como controlador para un robot real.

La ficha se corresponde con una actualización diaria de "rating" (2026-12-28) de la entrada anterior `tug-rating-v122`. Según la model card, la única diferencia respecto a esa versión son las cintas de rating: la red subyacente es idéntica, por lo que en un combate de copa se comporta exactamente igual. El autor reporta una puntuación de 169,196360 cm, frente a 169,196352 cm de su `tug-rating-v122` y 169,196355 cm de `tug-r768 search remix` de `jrubiosainz`, que era el líder en el momento de construir esta entrada.

Su relevancia es acotada pero característica del ecosistema: ilustra un patrón de trabajo colaborativo por "remixes" encadenados sobre el Hub, donde distintos autores parten de las cintas publicadas por otros y aplican búsqueda local para mejorar márgenes de milésimas de centímetro. La model card no documenta arquitectura, número de parámetros, contexto ni idiomas, y el tamaño del repositorio es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para la Microduck Arena; se distribuye como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Relacion con modelos base | merge sobre 100 repositorios base declarados |
| Puntuacion de rating declarada | 169,196360 cm |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no indica tipo de capas, número de parámetros, función de activación ni tamaño de las observaciones de entrada. Lo que sí documenta es el procedimiento de construcción. El autor declara que la red subyacente es la de su entrada anterior `tug-rating-v122`, "respuesta por respuesta", y que esta versión solo cambia las cintas de rating, fruto de más búsqueda local sobre los mismos combates.

Para los combates de copa, el autor indica que la política se obtuvo mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Los cinco combates de rating proceden de combates publicados por `jrubiosainz` y han sido refinados sucesivamente por la búsqueda local del autor y la de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La ganancia declarada de la búsqueda propia sobre la fuente previa está en el rango de 0,00000 a 0,0001 cm.

El repositorio declara 100 entradas `base_model` con relación `merge`, encadenando entradas de `jrubiosainz`, `DenRakEiw` y `rumezhak` (series `microduck-tug-r*`, `microduck-git-pull-force-v17*` y `microduck-tug-cup7-*`). El autor explica que el límite de 100 entradas del Hub obliga a conservar solo el linaje de la red, los repositorios nombrados en la tarjeta y los pasos más recientes de la cadena de combates.

## Capacidades

- Control de agente en el juego Tug of War de la Microduck Arena (entorno simulado de robótica).
- Toma de decisiones por política neuronal a partir de las observaciones del simulador; la model card no detalla el espacio de observación ni de acción.
- Distribución como grafo ONNX listo para inferencia en el simulador.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No se declara modo de razonamiento ni etiquetas think.
- El autor restringe explícitamente el alcance: es una entrada de arena en simulación y no un controlador para un robot físico.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): la política se registra como entrada en el Space de la arena y compite en combates de copa contra otras políticas publicadas, con el comportamiento idéntico al de `tug-rating-v122`.
- Investigación en optimización de políticas por búsqueda local: sirve como ejemplo reproducible de cómo refinar cintas de combate ajenas y medir ganancias del orden de 0,0001 cm sobre la puntuación de rating.
- Estudio de dinámicas de competición en el Hub: la cadena de 100 modelos base documenta un caso real de colaboración encadenada entre autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`, `alinalabaz`) donde cada uno parte del trabajo publicado por el anterior.
- Benchmarking de robustez frente a políticas de la misma familia: al ser una variante de una red ya evaluada en la arena, permite comparar el efecto de cambios en las cintas de rating sin modificar los pesos.
- Integración en pipelines de simulación con ONNX Runtime: al entregarse en ONNX y con librería `microduck`, puede cargarse en un bucle de evaluación local del simulador para reproducir los combates de rating declarados.
- Docencia sobre aprendizaje por refuerzo aplicado a robótica simulada: el historial de siete ejecuciones de RL partiendo de `tug-cup7-tug14-search-own` ofrece un caso concreto de inicialización desde un modelo previo y ajuste de la última capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada es la puntuación de rating de la arena, que no es un benchmark estándar:

| Metrica | Valor |
|---|---|
| Rating de esta entrada (`tug-rating-v123`) | 169,196360 cm |
| Rating de `tug-rating-v122` (versión anterior del mismo autor) | 169,196352 cm |
| Rating de `tug-r768 search remix` de `jrubiosainz` (lider al construir la entrada) | 169,196355 cm |
| Ganancia declarada de la busqueda local sobre la fuente | 0,00000 a 0,0001 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de pesos no se declara y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponibles; la model card no especifica requisitos y el modelo se ejecuta en el contexto del simulador de la Microduck Arena.
- Encaje en GPU de consumo: no disponible, aunque el formato ONNX y el tamaño declarado del repositorio apuntan a un modelo de huella reducida (dato no confirmado en la informacion proporcionada).
- Opciones de despliegue: grafo ONNX ejecutable con ONNX Runtime; el flujo previsto es el Space `pollen-robotics/microduck-arena`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de arquitectura, parámetros ni licencia de las alternativas, por lo que la comparación se limita a lo declarado en la model card.

| Modelo | Autor | Rating declarado | Relacion con esta entrada |
|---|---|---|---|
| `microduck-tug-rating-v123` | alinalabaz | 169,196360 cm | Esta entrada; red identica a `tug-rating-v122`, solo cambian las cintas de rating |
| `microduck-tug-rating-v122` | alinalabaz | 169,196352 cm | Version anterior del mismo autor y misma red subyacente |
| `tug-r768 search remix` | jrubiosainz | 169,196355 cm | Lider en el momento de construir esta entrada |
| `microduck-tug-cup7-tug14-search-own` | rumezhak | no disponible | Punto de partida del RL de siete ejecuciones del autor |
| `microduck-songkran-duck-tug14` | DenRakEiw | no disponible | Origen de la cadena anterior, con la ultima capa reajustada por rumezhak |

## Limitaciones y advertencias

- Uso restringido a simulación: el autor indica de forma explícita "Simulation only" y "Not a controller for a real robot". No debe emplearse en robots físicos.
- Licencia no disponible: no consta la licencia del repositorio, por lo que el uso comercial queda sin marco declarado y debe consultarse con el autor antes de cualquier explotación.
- Sin documentación técnica: no se publican arquitectura, parámetros, espacio de observaciones, presupuesto de entrenamiento ni datos de entrenamiento más allá de la cadena de reajustes descrita.
- Diferencia mínima respecto a versiones previas: la red es idéntica a `tug-rating-v122` y la mejora de rating sobre esa entrada es de 0,000008 cm; sobre el líder de `jrubiosainz` la diferencia es de 0,000005 cm, dentro del margen de la búsqueda local declarada (0,00000 a 0,0001 cm).
- Sesgos: no se reportan sesgos, pero tampoco se documenta evaluación alguna fuera de los combates de rating de la arena.
- Riesgo de alucinación: no aplica como modelo generativo de texto; el riesgo relevante es la generalización limitada de la política fuera de los oponentes y condiciones del campo de la copa.
- Linaje incompleto por límite del Hub: la lista de 100 entradas `base_model` no refleja toda la cadena de derivación; los pasos antiguos solo aparecen en las tarjetas de entradas anteriores del autor.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con tamaño de 0,0 GB, lo que sugiere que los artefactos pueden no estar materializados en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado, `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado, `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base citado, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Entrada anterior del autor, `alinalabaz/microduck-tug-rating-v122`: https://huggingface.co/alinalabaz/microduck-tug-rating-v122 (enlace no verificado en la model card)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.

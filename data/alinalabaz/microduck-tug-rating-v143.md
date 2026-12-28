# alinalabaz/microduck-tug-rating-v143

## Resumen

`alinalabaz/microduck-tug-rating-v143` es una política de control entrenada por refuerzo para la competición Tug of War del Microduck Arena, un entorno de simulación robótica gestionado en el Hub de Hugging Face (Space `pollen-robotics/microduck-arena`). Lo publica el usuario `alinalabaz` como entrada de rating: no es un modelo de lenguaje, sino una política de robótica en formato ONNX etiquetada con el pipeline `robotics` y la librería `microduck`.

El modelo es un remix. La red subyacente es exactamente la de `tug-rating-v142` ("answer for answer"), pero los cinco combates de rating del valor semilla 4 parten ahora de la política publicada por `jrubiosainz` como `tug-r906 search remix`, que era la líder en el momento de construir esta entrada. El rating declarado es 169,641491 cm frente a los 169,641455 cm de `v142` y los 169,641484 cm de la política base, es decir, una mejora marginal del orden de 10⁻⁵ cm.

Su relevancia es acotada pero clara para quien siga el ecosistema Microduck: documenta la cadena de linaje (el campo `base_model` del Hub está saturado en 100 entradas y declara `base_model_relation: merge`) y permite reproducir exactamente el comportamiento de `v142` en combates de copa, con una ganancia adicional de entre 0,00000 y 0,0004 cm aportada por la búsqueda local del autor en cada combate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (topología no disponible; formato de exportación ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag `onnx`; el tamaño del repositorio es 0.0 GB según el Hub) |
| Pipeline | robotics |
| Libreria | microduck |
| Relacion con modelos base | merge (100 entradas `base_model` declaradas) |
| Uso previsto | solo simulación, Arena Microduck Tug of War |

## Arquitectura y entrenamiento

No hay información pública sobre la arquitectura interna de la red (capas, anchura, función de activación). La model card solo especifica que la red del modelo es la misma de `tug-rating-v142` y que, en combates de copa, se comporta exactamente igual que esta. El linaje declarado indica que la política deriva de una cadena de mezclas y ajustes sucesivos: la rama principal procede de `rumezhak/microduck-tug-cup7-tug14-search-own` —a su vez `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`— y el autor la ajustó por refuerzo frente al campo de la copa en siete ejecuciones encadenadas. El campo `base_model` recoge además decenas de versiones `tug-r*` de `jrubiosainz` y variantes `git-pull-force` de `DenRakEiw`.

El método de entrenamiento destacable no es de arquitectura sino de flujo de trabajo: los cinco combates de rating del valor semilla 4 arrancan de los combates publicados por `jrubiosainz` y se refinan en turnos alternos mediante búsqueda local del autor y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La ganancia declarada de esa búsqueda local sobre la fuente está en el rango 0,00000–0,0004 cm. No se documentan volúmenes de datos, recompensas, hiperparámetros ni si hubo fases de ajuste supervisado previas.

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de Microduck Arena (salida de política, no de texto).
- Participación en combates de rating con valor semilla 4 y en combates de copa; en estos últimos replica exactamente el comportamiento de `tug-rating-v142`.
- Comportamiento de élite frente al campo de la copa: rating declarado de 169,641491 cm.
- Mejora incremental sobre la política base `tug-r906 search remix` (169,641484 cm) y sobre `tug-rating-v142` (169,641455 cm).
- Exportación en ONNX para inferencia en el runtime `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Combates de copa en la Arena: cargar el archivo ONNX en el Space `pollen-robotics/microduck-arena` como participante; al compartir red con `tug-rating-v142`, el resultado es idéntico al de esa entrada, lo que permite sustituirla sin recalibrar expectativas.
- Reproducción de resultados de rating: el modelo fija las fuentes de cada uno de los cinco combates del valor semilla 4, de modo que un investigador puede repetir la evaluación y contrastar el rating de 169,641491 cm.
- Línea base para búsqueda local: al estar construido como remix de una política líder, sirve de punto de partida para refinar combates con búsqueda local y medir ganancias del orden de 0,0001–0,0004 cm.
- Estudio de linaje y merges: con 100 entradas `base_model` y relación `merge`, es un caso de uso documental para analizar cómo se propagan los pesos en cadenas largas de mezclas dentro del ecosistema Microduck.
- Evaluación de robustez frente a entrantes del campo de la copa: la política se entrenó por RL en siete ejecuciones encadenadas contra ese campo, por lo que sirve para medir cuánto generaliza un ajuste de refuerzo de este tipo.
- Integración en pipelines ONNX: al distribuirse en ONNX y con la librería `microduck`, puede cargarse en un bucle de evaluación automatizado para comparar puntuaciones entre versiones sin intervención manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating (Tug of War, Arena Microduck) | 169,641491 cm |
| Rating de `alinalabaz/tug-rating-v142` | 169,641455 cm |
| Rating de `jrubiosainz/tug-r906 search remix` (líder al construir esta entrada) | 169,641484 cm |
| Ganancia de busqueda local sobre la fuente | 0,00000 – 0,0004 cm |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una política de control robótica.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB según el Hub (red de tamaño muy reducido, coherente con el nombre `microduck`), pero no se publica el número de parámetros ni la huella real.
- GPU recomendadas: no disponibles; una política ONNX de este tamaño es ejecutable en CPU.
- Encaje en GPU de consumo: previsiblemente sí en cualquier GPU de consumo e incluso en CPU, si bien el dato no está confirmado en la información disponible.
- Opciones de despliegue: runtime `microduck` con pesos ONNX; el Space oficial `pollen-robotics/microduck-arena` para combates. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v143` | no disponible | no aplica | 169,641491 cm | no disponible | Hub (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v142` | no disponible | no aplica | 169,641455 cm | no disponible | Hub |
| `jrubiosainz/microduck-tug-r906` (search remix) | no disponible | no aplica | 169,641484 cm | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hub |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Comportamiento idéntico a `tug-rating-v142` en combates de copa; la única diferencia es el punto de partida de los combates de rating del valor semilla 4 y una mejora de rating del orden de 3,6·10⁻⁵ cm.
- Ganancia de búsqueda local declarada en el rango 0,00000–0,0004 cm, insignificante frente a la escala del rating (169 cm); no debe interpretarse como una mejora sustancial de política.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Idiomas no disponibles (no aplica).
- Riesgo de sobreajuste al campo de la copa: la política se ajustó por refuerzo durante siete ejecuciones encadenadas contra ese campo concreto, sin datos de generalización a otras tareas de control.
- Trazabilidad limitada: el campo `base_model` del Hub está truncado a 100 entradas y los pasos más antiguos del linaje solo se documentan en las model cards de entradas anteriores del autor.
- Repositorio de 0.0 GB, 0 descargas y 0 likes: entrada experimental de un participante individual en la Arena, sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v143
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base citada: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Política base citada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base citada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

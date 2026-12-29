# alinalabaz/microduck-tug-rating-v184

## Resumen

`alinalabaz/microduck-tug-rating-v184` es una política de control para robótica publicada en el Hub por el usuario alinalabaz, etiquetada como `microduck-policy` y `microduck-arena` y destinada exclusivamente a la simulación. Se trata de una entrada para la competición Tug of War de la Microduck Arena, un espacio de evaluación de políticas de robots cuadrúpedos impulsado por Pollen Robotics, y el propio autor advierte de forma explícita de que no es un controlador para un robot real.

El modelo no es un modelo de lenguaje: es una red neuronal entrenada mediante aprendizaje por refuerzo cuya tarea es mantener el equilibrio y ganar el pulso de fuerza en un escenario simulado. La ficha describe un *remix* de un linaje de políticas muy ramificado: sus cinco *rating bouts* parten de combates publicados por jrubiosainz y se refinan con búsqueda local propia y de DenRakEiw, mientras que la red subyacente es la misma de `tug-rating-v183`, afinada con RL contra el campo de la copa en siete ejecuciones consecutivas a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia actual es metodológica: muestra el ecosistema de evaluación competitiva de políticas robóticas en el Hub, con métricas de rendimiento expresadas en centímetros de desplazamiento, remezclas encadenadas mediante el campo `base_model` y un pipeline `robotics` con pesos en formato ONNX y librería propia (`microduck`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica simulada; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en ONNX) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (librería `microduck`) |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| Metrica de rendimiento declarada | 169.724864 cm (rating en Tug of War) |

## Arquitectura y entrenamiento

El entrenamiento combina dos fases documentadas. La red base es el resultado de siete ejecuciones sucesivas de ajuste fino por refuerzo (RL) contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. Sobre esa red, los cinco *rating bouts* se generan a partir de combates publicados por jrubiosainz y se mejoran de forma iterativa con búsqueda local del autor y de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro.

La ficha declara una ganancia de la búsqueda local de entre 0.00000 y 0.0005 cm por combate, lo que da una idea de la granularidad de la optimización. Un detalle técnico importante: la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v183`, de modo que en un combate de copa este archivo se comporta exactamente igual que aquel; la diferencia entre ambos ratings es de 0.000192 cm (169.724864 frente a 169.724672). No se dispone de datos sobre número de tokens, composición de dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control de política para el escenario Tug of War de la Microduck Arena en simulación.
- Mantenimiento del equilibrio y aplicación de fuerza en el pulso contra políticas rivales.
- Participación en combates de copa (*cup bouts*) con el mismo comportamiento que la red de `tug-rating-v183`.
- Evaluación comparativa mediante *rating bouts* con métrica en centímetros de desplazamiento.
- Integración con el ecosistema `microduck` y ejecución de pesos ONNX.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo sirve como contrincante de referencia para medir el rating de otras políticas de Tug of War, gracias a que su rendimiento está cuantificado en 169.724864 cm y a que su red es reproducible frente a `tug-rating-v183`.
- Investigación en aprendizaje por refuerzo aplicado a robótica: permite estudiar cómo la búsqueda local iterativa sobre cintas publicadas mejora una política en incrementos de hasta 0.0005 cm por combate, un caso de optimización de grano fino.
- Experimentos de remezcla de políticas (*model merging*): el repositorio documenta un linaje de más de cien modelos base combinados mediante el campo `base_model`, útil para analizar cómo se propaga el rendimiento a lo largo de cadenas de remezcla.
- Reproducción de experimentos de la comunidad: al publicarse los combates fuente y las ganancias por búsqueda, un investigador puede reconstruir la cadena de mejora desde `songkran-duck-tug14` hasta esta versión.
- Benchmarking de infraestructura de inferencia ONNX: al ser un modelo pequeño con pesos ONNX y librería propia, sirve para validar pipelines de carga y ejecución de políticas en entornos de simulación.
- Docencia y divulgación sobre RL competitivo: el caso ilustra de forma concreta cómo se encadenan ajustes finos por refuerzo (siete ejecuciones sucesivas contra el campo de la copa) y cómo se mide el resultado con una métrica física única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada es el rating de Tug of War, que se recoge en la tabla siguiente junto a las referencias que el propio autor cita en la ficha:

| Modelo | Rating declarado (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v184` | 169.724864 |
| `alinalabaz/microduck-tug-rating-v183` | 169.724672 |
| `jrubiosainz/microduck-tug-r1201` (search remix) | 169.724817 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark, que no resultan aplicables a una política de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y los pesos se distribuyen en ONNX, pero no se publica el tamaño del archivo ni el número de parámetros.
- GPU recomendadas: no disponible; al tratarse de una política de simulación de tamaño reducido, es previsible que se ejecute en CPU, aunque el autor no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `microduck` con pesos ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Linaje | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v184` | Política Tug of War (remix) | 169.724864 | Red de `tug-rating-v183`; bouts de jrubiosainz refinados | no disponible |
| `alinalabaz/microduck-tug-rating-v183` | Política Tug of War | 169.724672 | Versión anterior del mismo autor | no disponible |
| `jrubiosainz/microduck-tug-r1201` | Política Tug of War (search remix) | 169.724817 | Líder en el momento de construir v184 | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la red | no disponible | `songkran-duck-tug14` con última capa reajustada | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base del linaje | no disponible | Origen de la cadena de ajustes | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es solo para simulación y no es un controlador para un robot real; usarlo en hardware físico puede provocar daños.
- La licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial.
- La red subyacente es idéntica a la de `tug-rating-v183`: en combates de copa el comportamiento es exactamente el mismo, y la diferencia de rendimiento es de 0.000192 cm, dentro del margen de las ganancias de búsqueda declaradas (0.00000 a 0.0005 cm).
- El Hub limita a 100 entradas el campo `base_model`, de modo que la lista de la ficha no recoge el linaje completo; los pasos más antiguos solo aparecen en las fichas de versiones anteriores del autor.
- No hay información sobre sesgos, alucinación, idiomas ni restricciones de contexto, que no aplican a una política de control; tampoco hay datos sobre estabilidad fuera del escenario Tug of War.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó y actualizó el mismo día (28 de diciembre de 2026), por lo que no existe validación independiente de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v184
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (red): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base del linaje: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v183
- Remix de referencia de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r1201-2ed3916d

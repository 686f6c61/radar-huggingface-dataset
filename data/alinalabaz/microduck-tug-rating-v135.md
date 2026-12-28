# alinalabaz/microduck-tug-rating-v135

## Resumen

`alinalabaz/microduck-tug-rating-v135` es una política de control para el entorno de simulación Tug of War de la Microduck Arena, un banco de pruebas robótico mantenido por la comunidad (con espacio oficial de Pollen Robotics). El modelo no es un modelo de lenguaje: es una red neuronal pequeña entrenada con aprendizaje por refuerzo para tirar de una cuerda en simulación, y se publica como fichero ONNX para su uso en la librería `microduck`. Su autor es `alinalabaz`, y la ficha se actualiza diariamente con nuevas puntuaciones obtenidas en combates de rating.

Este `v135` es un remix de la iteración anterior (`tug-rating-v134`): conserva exactamente la misma red subyacente, pero sustituye los combates semilla de los bouts de rating 1 por los de `jrubiosainz/microduck-tug-r870 search remix`, lo que le permite arrancar desde la política líder del momento. La puntuación de rating declarada es de 169,639041 cm, ligeramente superior a la de `v134` (169,639010 cm) y a la del propio `r870 search remix` (169,639022 cm). Es relevante porque muestra el mecanismo de competición incremental de la arena: cada nuevo envío parte de los mejores pesos disponibles y solo aporta mejoras marginales de entre 0,00000 y 0,0004 cm.

Por tanto, la ficha describe una política de robótica en simulación con objetivos muy acotados, no un modelo generativo. No hay información sobre arquitectura interna, número de parámetros ni datos de entrenamiento más allá de las referencias a los modelos base encadenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de política entrenada con reinforcement learning; arquitectura concreta no especificada) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el formato publicado es ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se describe la arquitectura interna de la red. La información disponible indica únicamente que se trata de una política de control entrenada mediante aprendizaje por refuerzo en el entorno de simulación Tug of War de la Microduck Arena. El entrenamiento se realizó en siete rondas encadenadas contra el conjunto de rivales de la "cup", partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

El modelo publicado es un *merge* (relación `merge` con los modelos base) que hereda la red de `tug-rating-v134` "respuesta por respuesta", de modo que en un combate de copa se comporta exactamente igual. La única variación son los combates semilla de los bouts de rating 1, que arrancan desde los de `jrubiosainz/microduck-tug-r870 search remix`. La tabla citada en la model card indica la fuente de cada bout y la ganancia obtenida por la búsqueda local del autor (entre 0,00000 y 0,0004 cm), pero esos datos no están disponibles en el extracto consultado.

## Capacidades

- Control de una política de tracción en el entorno simulado Tug of War de Microduck Arena.
- Inferencia mediante el formato ONNX, utilizable en la librería `microduck`.
- Competición en combates de "copa" contra otras políticas del mismo entorno.
- Participación en combates de rating con semillas y bouts reproducibles.
- Compatibilidad con el ecosistema de la arena Microduck (etiquetas `microduck-policy`, `microduck-arena`, `robotics`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en robótica de simulación: usar la política como oponente de referencia para evaluar nuevas estrategias de control en el entorno Tug of War.
- Baseline para aprendizaje por refuerzo: arrancar experimentos propios desde pesos ya competitivos (rating 169,639041 cm) para medir la ganancia de algoritmos de RL o de búsqueda local.
- Participación en licitaciones de la arena Microduck: enviar el modelo a combates de copa o de rating para obtener una puntuación comparable con las de otros usuarios.
- Reproducibilidad de experimentos: los bouts semilla y las fuentes de cada combate permiten reconstruir el proceso de evaluación.
- Benchmarking de frameworks de inferencia ONNX en tareas de simulación robótica ligera.
- Educación y demostración: ejemplo didáctico de cadena de merges y de evolución de políticas mediante competición iterativa.
- Evaluación comparativa de pipelines de despliegue (por ejemplo, carga ONNX en Python) sin necesidad de modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating en la tarea Tug of War:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v135` | 169,639041 |
| `alinalabaz/microduck-tug-rating-v134` | 169,639010 |
| `jrubiosainz/microduck-tug-r870 search remix` | 169,639022 |

## Requisitos de hardware

- VRAM y memoria: no disponible (el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño compatible con CPU).
- GPU recomendadas: no disponible; por el tamaño indicado, probablemente no requiere GPU y puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: presumiblemente sí, dado el tamaño nulo del repositorio, aunque no está documentado.
- Opciones de despliegue: inferencia mediante ONNX a través de la librería `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Rating (cm) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v135` | Modelo evaluado (remix de `v134`) | 169,639041 | ONNX | No disponible | Público en HF |
| `alinalabaz/microduck-tug-rating-v134` | Iteración anterior | 169,639010 | ONNX | No disponible | Público en HF |
| `jrubiosainz/microduck-tug-r870` (search remix) | Política líder al construir `v135` | 169,639022 | ONNX | No disponible | Público en HF |
| `jrubiosainz/microduck-tug-cup7-rocm` | Modelo base de la cadena | No disponible | ONNX | No disponible | Público en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Modelo base del fine-tuning RL | No disponible | ONNX | No disponible | Público en HF |

Las diferencias de rating entre `v135`, `v134` y `r870` son de milésimas de centímetro, lo que ilustra que el margen de mejora se ha vuelto marginal.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot". No debe transferirse a un robot físico.
- Al ser un remix de `tug-rating-v134` con la misma red, no aporta mejoras de política: en combates de copa se comporta igual que `v134`.
- No dispone de licencia declarada: el uso comercial queda sin aclarar y debe consultarse con el autor.
- No hay información sobre sesgos (no es un modelo de lenguaje), pero la política solo está entrenada para la tarea concreta del Tug of War y puede ser frágil frente a variaciones del entorno no vistas durante el entrenamiento.
- La puntuación de rating depende de las semillas y de la metodología de la arena; no es comparable con métricas de benchmarks estándar.
- La cadena de modelos base es muy larga (más de 100 entradas), lo que dificulta la trazabilidad completa.
- No se especifican requisitos de hardware, latencia ni integración al margen de ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v135
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base destacada: https://huggingface.co/jrubiosainz/microduck-tug-r870
- Modelo base de la task cup: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base del fine-tuning RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de `songkran-duck`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

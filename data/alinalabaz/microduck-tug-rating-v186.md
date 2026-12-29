# alinalabaz/microduck-tug-rating-v186

## Resumen
`alinalabaz/microduck-tug-rating-v186` es una entrada de política para la competición **Microduck Arena (Tug of War)**, un entorno de simulación de robótica publicado en el Hub de Hugging Face. Lo desarrolla el usuario `alinalabaz` y se distribuye bajo la librería `microduck` con el pipeline `robotics`, en formato ONNX.

No es un modelo de lenguaje: es una política de control entrenada por aprendizaje por refuerzo que compite en combates de "tirar de la cuerda" dentro del simulador Microduck Arena. La ficha es relevante como ejemplo de cómo el Hub se está usando para alojar políticas robóticas vinculadas a un benchmark competitivo, con linajes de mezcla (*merge*) y refrescos diarios de *rating*.

El modelo es un remix: combina la red de `tug-rating-v185` (sin cambios, "answer for answer") con cinco combates de *rating* derivados de políticas de `jrubiosainz`, que a su vez parten de una política de competición (`tug-cup7-tug14-search-own` de `rumezhak`) afinada mediante RL en siete rondas. Su *rating* publicado es **169.725204 cm**, ligeramente por encima de sus fuentes inmediatas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política de control (no se especifica en la model card); entrenada por RL por refuerzo de bouts y búsqueda local |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no hay indicación de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el formato de pesos es ONNX) |
| Idiomas soportados | no aplica (política de control, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Biblioteca | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |
| Relación con modelos base | `merge` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red: solo indica que la red subyacente es idéntica, respuesta por respuesta, a la de `alinalabaz/tug-rating-v185`. Lo que sí documenta es la metodología de entrenamiento: la política se obtiene (a) por fusión (*merge*) de pesos de una familia de políticas de `jrubiosainz`, `rumezhak` y `DenRakEiw`, y (b) por búsqueda local iterativa de `alinalabaz` sobre los combates publicados por los otros participantes ("each of us starting from the other's published tapes"). Los cinco combates de *rating* del modelo parten de bouts de `jrubiosainz`, y la búsqueda local aporta una ganancia declarada de entre 0,00000 y 0,0005 cm por combate.

Para los combates de copa (*cup bout*), la card indica que la red se afinó mediante aprendizaje por refuerzo contra el campo de copa en siete ejecuciones secuenciales, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es el `songkran-duck-tug14` de `DenRakEiw` con su última capa reajustada por `rumezhak`. El modelo declara explícitamente que **es solo para simulación** y que no es un controlador para un robot real.

## Capacidades
- Política de control para el entorno Tug of War de Microduck Arena, en simulación.
- Participación en combates de copa y de *rating*, evaluada en centímetros de desplazamiento (rating de 169.725204 cm).
- Distribución en formato ONNX, apta para inferencia en el *runtime* del entorno Microduck.
- Fusión de un linaje de 100 repositorios base (`base_model_relation: merge`), lo que documenta trazabilidad del entrenamiento.
- No se declaran capacidades de generación de texto, razón, código, visión, tool calling, agentes ni multilingüismo.
- No se menciona ningún modo "thinking" ni etiquetas think.

## Casos de uso
- **Investigación en optimización de políticas**: reproducir el linaje completo de fusiones (`tug-r413` a `tug-r1218`) para estudiar cómo evoluciona el *rating* de una política a lo largo de cientos de iteraciones y qué aporta cada mezcla de pesos.
- **Benchmark competitivo controlado**: usar el modelo como referencia fija (la red es idéntica a `tug-rating-v185`) para medir si mejorar la selección de bouts de *rating* mejora el resultado en competición sin tocar la red.
- **Entrenamiento por búsqueda local (*local search*)**: partir de los "tapes" publicados de `jrubiosainz` y `DenRakEiw` para implementar búsqueda iterativa sobre bouts de *rating* y comparar la ganancia obtenida (entre 0,00000 y 0,0005 cm).
- **Aprendizaje por refuerzo en entornos físicos simulados**: replicar el protocolo de siete ejecuciones secuenciales de RL sobre `microduck-tug-cup7-tug14-search-own` para validar la transferencia de la última capa reajustada.
- **Educación y divulgación en robótica**: usar el repositorio como ejemplo de un flujo de trabajo de "modelos en competición" con *refresh* diario y *rating* cuantificado en centímetros.
- **Integración en el entorno Microduck**: cargar los pesos ONNX en el *runtime* de la librería `microduck` para ejecutar el modelo en los entornos Tug of War y Tug of War Arena.
- **Auditoría de linaje**: verificar los 100 `base_model` declarados para reproducir exactamente la composición del remix final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el dominio no corresponde a modelos de lenguaje. La única métrica publicada es el *rating* en la métrica específica de la correa:

| Métrica | Valor |
|---|---|
| Rating de Microduck Arena Tug of War | 169.725204 cm |
| `alinalabaz/microduck-tug-rating-v185` (referencia) | 169.725049 cm |
| `jrubiosainz/microduck-tug-r1218 search remix` (líder al construir) | 169.725195 cm |
| Ganancia de búsqueda local por combate | 0,00000 a 0,0005 cm |

La diferencia con el líder anterior es de 0,000009 cm, lo que indica una mejora marginal muy pequeña y fuertemente dependiente de la semilla y de los bouts seleccionados.

## Requisitos de hardware
- **VRAM estimada**: no disponible. El repositorio ocupa 0,0 GB según el Hub, por lo que el modelo cabe en cualquier GPU, en CPU o incluso en un dispositivo embebido.
- **GPUs recomendadas**: no aplica; no se requiere GPU dedicada.
- **Consumer GPU**: sí, cualquier GPU de consumo (e incluso CPU), dado el tamaño reportado.
- **Opciones de despliegue**: *runtime* de la librería `microduck` (formato ONNX). No se indican vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control ONNX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
No disponible. La model card no compara el modelo con alternativas de la misma categoría, aunque se pueden situar sus fuentes inmediatas como referencia:

| Modelo | Rating (cm) | Observaciones |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v186` | 169.725204 | Remix con la red de `v185` y bouts de `jrubiosainz` |
| `alinalabaz/microduck-tug-rating-v185` | 169.725049 | Red base de esta entrega |
| `jrubiosainz/microduck-tug-r1218 search remix` | 169.725195 | Líder en el momento de construir el modelo |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Origen del protocolo de RL de los combates de copa |

## Limitaciones y advertencias
- La model card advierte explícitamente: **"Simulation only"** y **"Not a controller for a real robot"**. No debe usarse para control robótico físico.
- La licencia **no está disponible**, por lo que no se puede verificar si el uso comercial está permitido.
- El modelo depende del entorno Microduck y del *runtime* de la librería `microduck`; fuera de ese ecosistema no es directamente utilizable.
- Las mejoras de *rating* son extraordinariamente pequeñas (diferencias del orden de 10⁻⁵ cm), lo que limita su utilidad práctica frente a sus fuentes y hace que las ganancias puedan deberse a ruido de simulación o a la selección de bouts.
- La card declara que la red es idéntica a la de `v185`; cualquier mejora proviene únicamente de la selección de bouts y no del entrenamiento del modelo.
- El Hub limita a 100 entradas `base_model`; la card avisa de que los pasos más antiguos del linaje no aparecen y hay que consultarlos en las cards de entradas anteriores, lo que dificulta la auditoría completa.
- No se documentan datos de sesgos, alucinación, multilingüismo ni contexto, ya que no es un modelo de lenguaje.
- El tamaño del repositorio (0,0 GB) y las 0 descargas no permiten verificar el contenido real de los pesos sin descargarlos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v186
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de los combates de *rating*: https://huggingface.co/jrubiosainz/microduck-tug-r1218-4723fbe7
- Origen del protocolo de RL de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de cup7: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

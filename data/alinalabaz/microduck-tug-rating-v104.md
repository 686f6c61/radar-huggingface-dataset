# alinalabaz/microduck-tug-rating-v104

## Resumen

`microduck-tug-rating-v104` es una política de control para robótica de simulación publicada por el usuario `alinalabaz` en Hugging Face. Se trata de un archivo ONNX que mapea 61 observaciones a 14 acciones y está pensado exclusivamente como entrada para la competición Tug of War de la Microduck Arena (un espacio de Hugging Face gestionado por Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real.

La política es un remix construido sobre una cadena larga de modelos base de otros autores (`jrubiosainz`, `rumezhak`, `DenRakEiw`), con `base_model_relation: merge`. Según la model card, la red subyacente es idéntica a la de `tug-rating-v103` y el ajuste propio del autor se centra en cinco "rating bouts" (secuencias de acciones en lazo abierto) obtenidas mediante búsqueda local sobre los tapes publicados por otros participantes.

Su relevancia es acotada: sirve como referencia de cómo se encadenan merges y búsquedas locales en un entorno de competición abierta de robótica simulada, con métricas de rendimiento expresadas en centímetros de distancia en el juego de tirar de la cuerda (169,179796 cm en la versión evaluada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal exportada a ONNX; 61 entradas de observación, 14 salidas de acción (capas internas no detalladas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; política de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Relacion con modelos base | `merge` sobre multiples modelos de `jrubiosainz`, `rumezhak` y `DenRakEiw` |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La model card describe una red de cuatro capas cuya arquitectura interna no se detalla, con una interfaz fija de 61 observaciones de entrada y 14 acciones de salida. La política reconoce el inicio de un "rating bout" a partir de los ángulos articulares de la pose inicial y reproduce el tape correspondiente en lazo abierto, indexado por la acción emitida en el paso anterior. El normalizador de observaciones no se ha modificado respecto a los modelos base.

El entrenamiento combina dos fuentes. Por un lado, los cinco rating bouts provienen de bouts publicados por `jrubiosainz` que han sido mejorados sucesivamente mediante búsqueda local por el propio autor y por `DenRakEiw`, partiendo cada uno de los tapes publicados por el otro. Por otro, la red subyacente se afinó con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada). El ajuste movió las cuatro capas ligeramente, sin que ningún peso variase más de 0,09.

## Capacidades

- Control de política en simulación para la prueba Tug of War de la Microduck Arena.
- Reconocimiento de la pose inicial de un rating bout a partir de los ángulos articulares.
- Reproducción en lazo abierto de cinco tapes de acciones precalculados.
- Indexado de la acción siguiente en función de la acción emitida en el paso anterior.
- Interfaz ONNX con 61 entradas y 14 salidas, apta para inferencia en el runtime de la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el archivo se carga como participante en la prueba Tug of War y se compara su distancia final (169,179796 cm) frente a otras entradas del espacio de competición.
- Reproducción de resultados de búsqueda local: los cinco tapes permiten reproducir exactamente los bouts de rating y verificar las ganancias de 0,00000 a 0,0001 cm obtenidas por la búsqueda del autor sobre los tapes de `jrubiosainz`.
- Estudio de merges encadenados: sirve como caso práctico de cómo se combinan decenas de modelos base con `base_model_relation: merge` y qué efecto tiene sobre el rendimiento final.
- Benchmarking de políticas de robótica simulada: al ser la red idéntica a la de `tug-rating-v103`, permite aislar el efecto de los tapes de rating frente al de la red subyacente en los bouts de copa.
- Referencia para experimentos de RL en entornos de competición: documenta una cadena de siete ejecuciones de fine-tuning por refuerzo sobre un modelo de terceros con perturbaciones acotadas en los pesos.
- Integración en pipelines de inferencia ONNX: el archivo puede cargarse con el runtime de `microduck` para ejecutar la política en un bucle de simulación sin dependencias de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating (distancia, cm) | 169,179796 |
| Rating de `tug-rating-v103` (referencia del autor) | 169,179748 |
| Rating de `jrubiosainz/microduck-tug-r613 search remix` | 169,179794 |
| Ganancia de la busqueda local sobre los tapes base | 0,00000 a 0,0001 cm |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB según los metadatos de Hugging Face y el modelo es un único archivo ONNX de política, por lo que la huella es mínima.
- GPU recomendadas: no disponible; al tratarse de una política de 61 entradas y 14 salidas, la inferencia es viable en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no se publican requisitos oficiales.
- Opciones de despliegue: runtime de la librería `microduck` con el archivo ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (rating, cm) | Licencia |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v104` | Politica ONNX (61->14) | no disponible | no aplica | 169,179796 | no disponible |
| `alinalabaz/microduck-tug-rating-v103` | Politica ONNX | no disponible | no aplica | 169,179748 | no disponible |
| `jrubiosainz/microduck-tug-r613 search remix` | Politica ONNX | no disponible | no aplica | 169,179794 | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica ONNX (modelo base) | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Rendimiento muy ajustado: las diferencias entre las tres entradas comparadas son del orden de 10^-4 cm, por lo que la ventaja sobre `tug-rating-v103` y sobre `tug-r613 search remix` es marginal y puede no ser significativa.
- Dependencia de la pose inicial: la política reconoce el inicio de un rating bout a partir de los ángulos articulares de la pose, de modo que cambios en esa pose pueden impedir la reproducción correcta del tape.
- Comportamiento en lazo abierto: los cinco rating bouts son tapes fijos indexados por la acción anterior, sin capacidad de reacción ante perturbaciones no previstas.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal explícito.
- Idiomas no disponibles: no aplica, pero los metadatos no declaran ningún idioma.
- Cadena de dependencias larga: el modelo depende de decenas de modelos base de otros autores, lo que complica la trazabilidad y la atribución.
- Sin documentación de sesgos ni de riesgos de alucinación: no aplican en el sentido habitual, pero tampoco se documenta el comportamiento fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v104
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd

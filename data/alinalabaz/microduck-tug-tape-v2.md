# alinalabaz/microduck-tug-tape-v2

## Resumen

`microduck-tug-tape-v2` es una política de control para robótica publicada por alinalabaz en Hugging Face, concebida exclusivamente para la competición Tug of War de la Microduck Arena, un entorno de simulación mantenido por Pollen Robotics. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un artefacto de control en formato ONNX que recibe 61 observaciones y emite 14 acciones, empaquetado con la librería `microduck` y etiquetado con el pipeline `robotics`.

El modelo es explícitamente un *remix*: no entrena una política desde cero, sino que reproduce cinco cintas de acción en bucle abierto, una por cada semilla de evaluación de la Arena, grabadas a partir de políticas publicadas por otros autores (jrubiosainz y GinDuck). La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, encadenando cada acción con la anterior. Cuando ninguna cinta coincide o esta se agota, delega en el pato de referencia de la propia Arena (`tug-reference-t20-500.onnx`).

Su relevancia es acotada y de naturaleza meta-competitiva: ilustra cómo se pueden sobreajustar los *ratings* de un banco de evaluación de robótica mediante memorización de trayectorias y búsqueda estocástica sobre réplicas exactas del entorno de puntuación. El autor lo declara abiertamente y advierte de que el resultado no dice nada sobre la capacidad real de tracción del pato fuera de esas cinco contiendas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en bucle abierto con enrutado por pose inicial (no es un transformer ni una red neuronal generativa) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 61 observaciones de entrada, 14 acciones de salida |
| Tipos de cuantización | no disponible (artefacto ONNX ya exportado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de aprendizaje profundo en el sentido habitual. Su lógica es un selector determinista: a partir de los ángulos articulares de la pose inicial infiere a qué semilla de evaluación corresponde la contienda y, en función de la acción emitida en el paso anterior, recupera la siguiente acción de la cinta asociada. Cada cinta es una secuencia de acciones grabada de una política ajena. No hay, por tanto, un proceso de entrenamiento con descenso de gradiente ni ajuste fino supervisado en el sentido convencional.

Las cintas 3, 4 y 5 fueron refinadas mediante una búsqueda estocástica sobre una réplica exacta en x86-64 del *bout* de evaluación de la Arena (versión 5 del *runner*), con mejoras declaradas de +0,00005 cm, +0,00003 cm y +0,00040 cm respectivamente. El resultado medido con el evaluador oficial (`arena.evaluate`) sobre Linux x86-64 y MuJoCo 3.10.0 es un *rating* de 168,98362 cm con cinco `pit_won`.

## Capacidades

- Reproducción de cinco cintas de acción en bucle abierto, una por semilla de evaluación de la Microduck Arena.
- Enrutado de semilla mediante reconocimiento de la pose inicial a partir de los ángulos articulares.
- Encadenamiento de acciones dependiente de la acción previa (máquina de estados implícita).
- *Fallback* automático al pato de referencia de la Arena cuando ninguna cinta coincide o se agota.
- Ejecución en inferencia ONNX, sin dependencias de entrenamiento.
- No soporta *tool calling*, agentes, razonamiento multi-paso, capacidades multilingües ni multimodalidad; no es un modelo de lenguaje.

## Casos de uso

- **Investigación sobre integridad de bancos de evaluación**: sirve como caso de estudio reproducible de cómo una política puede inflar su *rating* memorizando trayectorias de otros participantes en lugar de generalizar, útil para diseñar evaluaciones más robustas.
- **Análisis de sobreajuste en competiciones de robótica simulada**: permite estudiar la diferencia entre rendimiento medido y capacidad real de control al comparar el comportamiento del modelo fuera de las cinco semillas de evaluación.
- **Docencia en evaluación de políticas de control**: ilustra de forma concreta los conceptos de bucle abierto, enrutado por estado inicial y *fallback* en un entorno simulado de bajo coste.
- **Pruebas de infraestructura de la Microduck Arena**: al ser un artefacto ONNX pequeño y determinista, resulta adecuado para validar pipelines de carga, versionado de *runners* y reproducción de *bouts*.
- **Reproducción de resultados experimentales**: permite verificar el *rating* declarado (168,98362 cm) en una réplica del entorno con MuJoCo 3.10.0 sobre x86-64 Linux.
- **Estudio de técnicas de búsqueda estocástica sobre cintas de acción**: documenta mejoras marginales obtenidas por búsqueda local sobre una réplica exacta del entorno de puntuación, con magnitudes del orden de diezmilésimas de centímetro.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Rating oficial (`arena.evaluate`) | 168,98362 cm |
| `pit_won` | 5 |
| Entorno de medición | x86-64 Linux, MuJoCo 3.10.0, runner versión 5 |

| Semilla | Resultado (cm) | Origen de la cinta |
|---|---:|---|
| 1 | 169,04529 | `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` |
| 2 | 169,10385 | `jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7` |
| 3 | 168,75631 | `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` + búsqueda local (+0,00005 cm) |
| 4 | 169,46211 | `GinDuck/microduck-tug-norris-t07` + búsqueda local (+0,00003 cm) |
| 5 | 168,55054 | `GinDuck/microduck-tug-norris-t07` + búsqueda local (+0,00040 cm) |

No se han publicado resultados comparativos adicionales frente a otras políticas en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM; el artefacto es un único archivo ONNX de un repositorio de 0,0 GB, por lo que el consumo de memoria es despreciable.
- No requiere GPU: la inferencia puede ejecutarse en CPU x86-64, que es además el entorno en el que se midió el *rating*.
- Cualquier GPU consumer (por ejemplo, RTX 4090) es sobradamente suficiente, aunque innecesaria.
- Despliegue mediante el *runtime* ONNX estándar o la librería `microduck`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-tape-v2` | Cintas en bucle abierto + *fallback* | 61 / 14 | 168,98362 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` | Política de control | no disponible | no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7` | Política de control | no disponible | no disponible | no disponible | Hugging Face |
| `GinDuck/microduck-tug-norris-t07` | Política de control | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparables son las fuentes de las cintas grabadas y no se dispone de sus especificaciones completas ni de sus *ratings* en la información proporcionada.

## Limitaciones y advertencias

- **Solo simulación**: el autor indica explícitamente que no es un controlador para un robot real.
- **Sobreajuste a cinco semillas**: fuera de las cinco contiendas de evaluación, el modelo se comporta como el pato de referencia de la Arena, no como una política propia.
- **Rendimiento no representativo**: el *rating* mide la reproducción de cintas ajenas, no la capacidad de tracción del pato en un escenario de copa.
- **Dependencia de terceros**: las cintas proceden de políticas publicadas por jrubiosainz y GinDuck; el autor se compromete a atender objeciones en la discusión del repositorio, pero no se especifica un marco legal.
- **Licencia no disponible**: no se puede confirmar el uso comercial ni la redistribución.
- **Riesgo de invalidación**: cambios en la versión del *runner* o en el entorno de la Arena pueden romper la correspondencia entre semillas y cintas.
- **Sin capacidades de lenguaje**: no debe emplearse para generación de texto, código, razonamiento ni tareas multilingües.
- **Sin datos de sesgo o alucinación**: no aplican en el sentido habitual, pero el modelo puede fallar silenciosamente si la pose inicial no coincide con ninguna semilla conocida, delegando en el *fallback* sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base 1: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Política base 2: https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7
- Política base 3: https://huggingface.co/GinDuck/microduck-tug-norris-t07

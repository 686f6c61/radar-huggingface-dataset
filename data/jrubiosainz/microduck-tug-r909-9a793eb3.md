# jrubiosainz/microduck-tug-r909-9a793eb3

## Resumen

microduck-tug-r909-9a793eb3 es una política de control entrenada para la prueba de "tug of war" de Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. El modelo lo publica el usuario jrubiosainz y se distribuye con el pipeline `robotics` y la librería `microduck`, en formato ONNX.

Se trata de un "remix" construido mediante fusión (`base_model_relation: merge`) de veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una búsqueda propia que ajusta un pequeño número de acciones al final de cada combate. La model card declara explícitamente que es solo para simulación y que no sirve como controlador de un robot real.

Su relevancia es acotada: es una entrada de competición con una puntuación media declarada de 169,641449 cm en cinco combates de rating, verificada mediante dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. No es un modelo de lenguaje ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación MuJoCo; red neuronal exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran no tener licencia; el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (SHA-256 de la política: `9a793eb3970973008fe3506bafab1fa69b41db9b1451839515a018401f3fec09`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se indica número de capas, dimensión de las activaciones ni tipo de red. Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión de veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v139`, `jrubiosainz/microduck-tug-r900-6dfd0998`, `alinalabaz/microduck-tug-rating-v136` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El entrenamiento no sigue un esquema de preentrenamiento con tokens ni de RLHF/DPO. Cada combate de rating parte del mejor combate publicado para esa semilla y aplica una búsqueda propia que modifica unas pocas acciones cerca del final del episodio; el cambio se conserva si, al reproducirlo con el código de la Arena, la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas. Los combates de copa, por su parte, los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste del autor.

## Capacidades

- Generación de acciones de control para el entorno de simulación Tug of War de Microduck Arena (MuJoCo).
- Ejecución determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Reproducibilidad verificable mediante el recibo `x86-replay-receipt.json` incluido en el repositorio.
- Búsqueda de acciones orientada a maximizar la distancia de arrastre en centímetros por combate.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa en Microduck Arena: se usa como entrada de la competición Tug of War para medir su puntuación frente a otras políticas publicadas en el mismo entorno simulado.
- Reproducción de experimentos de fusión de políticas: permite a investigadores replicar el pipeline de merge de veinte políticas y comprobar la mejora marginal de la búsqueda local sobre cada combate base.
- Estudio de búsqueda local sobre políticas de control: el ajuste de unas pocas acciones finales con validación en el simulador es un caso concreto de optimización de trayectoria acotada.
- Benchmarking de infraestructura de inferencia ONNX: al ser un modelo pequeño en ONNX Runtime, sirve para validar versiones de numpy, MuJoCo y ONNX Runtime en pipelines de CI.
- Docencia sobre entornos de simulación robótica: el modelo y su recibo de reproducción ilustran el ciclo completo de entrenamiento, evaluación y verificación en MuJoCo.
- Auditoría de trazabilidad de modelos derivados: el archivo `NOTICE` con las revisiones exactas de cada fuente permite estudiar cómo se documenta la procedencia en fusiones de múltiples autores.
- No es adecuado para control de robots reales, según advierte la propia model card.

## Benchmarks y rendimiento

Resultados declarados en la model card para los cinco combates de rating (distancia en centímetros):

| Combate | Resultado (cm) | Punto de partida | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `tug-rating-v123` de alinalabaz (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | `tug-rating-v66` de alinalabaz (169,13251 cm) | 0,101489 cm |
| Seed 3 | 169,62748 | `tug-rating-v139` de alinalabaz (169,62747 cm) | 0,000012 cm |
| Seed 4 | 170,30473 | `tug-r900-6dfd0998` de jrubiosainz (170,30473 cm) | sin cambios |
| Seed 5 | 169,32173 | `tug-rating-v136` de alinalabaz (169,32173 cm) | misma puntuación, 78 valores de acción ajustados |
| Media | 169,641449 | — | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara un tamaño de 0,0 GB, lo que sugiere un artefacto ONNX de muy pocos kilobytes, pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponible. El modelo se ejecuta en CPU con ONNX Runtime 1.24.4; la evidencia publicada proviene de procesos Linux x86_64.
- Cabe en cualquier GPU de consumo (y en CPU) por el tamaño declarado del repositorio, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 usada en la verificación) junto con MuJoCo 3.10.0 y numpy 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r909-9a793eb3` | Política ONNX para Tug of War | 169,641449 cm (media de 5 combates) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v123` | Política para Tug of War | 169,71912 cm (Seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política para Tug of War | 169,13251 cm (Seed 2) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r900-6dfd0998` | Política para Tug of War | 170,30473 cm (Seed 4) | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política para Tug of War | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a políticas de la misma competición, ya que no existen modelos comparables fuera de Microduck Arena. En el mejor combate individual de esta entrada (Seed 4, 170,30473 cm) no hay mejora respecto a su fuente; en el resto las ganancias son de entre 0,000012 y 0,101489 cm.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de forma explícita que el modelo no es un controlador para un robot real.
- Licencia no disponible: las fuentes distintas de alexhegit no declaran licencia, por lo que el uso comercial queda sin marco claro y el autor no relicencia ese trabajo.
- El autor no pidió permiso a los autores de las políticas base antes de publicar; si alguno se opone, la model card indica que se abra una discusión en el repositorio.
- Mejora marginal: en cuatro de los cinco combates la aportación de la búsqueda es inferior a 0,11 cm, y en uno de ellos no hay cambio de puntuación; no debe interpretarse como una mejora sustancial de rendimiento.
- Repositorio con 0 descargas y 0 likes: no hay validación externa de la comunidad.
- Sesgo y alucinación: no aplican en el sentido habitual, ya que no es un modelo generativo de lenguaje; no hay datos sobre sesgos del comportamiento de control.
- Contexto e idioma: no aplicables.
- Dependencia de versiones concretas del entorno: la verificación se hizo con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, y no se documenta el comportamiento bajo otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r909-9a793eb3
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la red de combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Fuente de Seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r900-6dfd0998
- Fuente de Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- Política intermedia de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política intermedia de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

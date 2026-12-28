# jrubiosainz/microduck-tug-r1040-a4ab51b9

## Resumen

`microduck-tug-r1040-a4ab51b9` es una política de control para robótica publicada por el usuario `jrubiosainz` dentro del ecosistema Microduck, orientada específicamente a la competición Tug of War de la Microduck Arena. Se trata de un modelo de tipo policy exportado en formato ONNX, no de un modelo de lenguaje: su función es generar secuencias de acciones para un robot simulado que debe ganar un pulso o "tug of war" frente a otra política.

El modelo es un remix construido por fusión (`base_model_relation: merge`) de veinte políticas previas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit), entre ellas `tug-rating-v123`, `tug-rating-v139`, `tug-rating-v158`, `tug-rating-v150`, `tug-r806-21fea38e` y `microduck-tug-cup8-a66-g66-centre`. Su relevancia radica en que documenta de forma explícita la procedencia de cada resultado y aplica una búsqueda local sobre los últimos pasos de cada combate, lo que permite mejorar métricas de competición de forma reproducible.

La model card advierte de forma explícita que el modelo es solo para simulación y que no es un controlador para un robot real. El repositorio tiene un tamaño de 0,0 GB en el momento de la consulta, sin descargas ni likes registrados, y fue creado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control exportada en ONNX; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (los pesos derivados de fuentes sin licencia declarada no se relicencian; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (SHA-256 de la política: `a4ab51b9a2f6841526631fe4b339b46e2f573b5b641042aff7751af551c10bcb`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna de la red (número de capas, tipo de capa, dimensión de las observaciones o de las acciones). Lo que sí se documenta es el proceso de construcción: el modelo es una fusión de veinte políticas base, con `base_model_relation: merge`, y cada combate de rating parte de la mejor política publicada para esa semilla. La tabla de la model card detalla el origen y la mejora aportada por la búsqueda propia en cada semilla:

| Rating bout | cm | Origen y aportación |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `tug-rating-v123` de alinalabaz (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `tug-r806-21fea38e` de jrubiosainz (169,23400 cm); sin cambios |
| Seed 3 | 170,01962 | Parte de `tug-rating-v139` de alinalabaz (169,62747 cm); la búsqueda añade 0,392151 cm |
| Seed 4 | 170,31190 | Parte de `tug-rating-v158` de alinalabaz (170,31190 cm); sin cambios |
| Seed 5 | 169,32176 | Parte de `tug-rating-v150` de alinalabaz (169,32176 cm); sin cambios |

La media de los cinco combates es 169,721320 cm. El procedimiento de búsqueda modifica unas pocas acciones cerca del final de cada combate, lo reproduce con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. El resto de combates (todos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio.

La evidencia de reproducibilidad se documenta mediante dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza; el fichero `x86-replay-receipt.json` recoge esta comprobación.

## Capacidades

- Generación de secuencias de acciones para el entorno simulado Tug of War de Microduck Arena.
- Ejecución de políticas exportadas en ONNX con ONNX Runtime, compatible con el runner de la Arena.
- Reproducibilidad verificada: dos procesos independientes obtienen resultados y trazas idénticos.
- Mejora local de políticas mediante búsqueda sobre las acciones finales de cada combate, con validación en el código de la Arena.
- Composición por fusión de múltiples políticas base con trazabilidad de autoría por semilla.
- No dispone de capacidades de lenguaje, visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Participación en la Microduck Arena Tug of War: el modelo se sube como entrada a la competición y se evalúa frente a otras políticas en el entorno simulado, aprovechando su media documentada de 169,721320 cm en los cinco combates de rating.
- Investigación en optimización de políticas: sirve como caso de estudio de búsqueda local sobre acciones finales, ya que la model card detalla exactamente cuántas acciones se modifican y cuánto mejora cada semilla.
- Reproducción de experimentos: el hash SHA-256 de la política y el fichero `x86-replay-receipt.json` permiten verificar que una ejecución en el runner reproduce los resultados publicados.
- Benchmarking de políticas de robótica simulada: al partir de políticas de cinco autores distintos, permite comparar el efecto de la fusión y de la búsqueda sobre cada semilla de forma aislada.
- Auditoría de procedencia de modelos: la tabla de origen por semilla y el fichero `NOTICE` con revisiones exactas facilitan el seguimiento de la cadena de derivación de cada peso.
- Docencia y divulgación sobre políticas en simulación: el modelo ilustra el flujo completo de fusión, búsqueda y validación en un entorno MuJoCo con ONNX Runtime, sin necesidad de hardware de robot real.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de los cinco combates de rating de la Arena:

| Combate | Puntuación (cm) | Política de partida | Mejora de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | `tug-rating-v123` (169,71912) | +0,000197 |
| Seed 2 | 169,23400 | `tug-r806-21fea38e` (169,23400) | 0 |
| Seed 3 | 170,01962 | `tug-rating-v139` (169,62747) | +0,392151 |
| Seed 4 | 170,31190 | `tug-rating-v158` (170,31190) | 0 |
| Seed 5 | 169,32176 | `tug-rating-v150` (169,32176) | 0 |
| Media | 169,721320 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta en ONNX Runtime sobre CPU en el runner de la Arena.
- GPU recomendadas: no disponibles; la evidencia de ejecución se obtuvo en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (versión documentada 1.24.4) dentro del runner de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación documentada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1040-a4ab51b9` | Política ONNX (fusión) | Media 169,721320 cm en 5 combates | No disponible (componentes sin licencia declarada; Apache-2.0 en alexhegit) | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | 169,71912 cm en Seed 1 | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política base | 169,23400 cm en Seed 2 | No disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v139` | Política base | 169,62747 cm en Seed 3 | No disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v158` | Política base | 170,31190 cm en Seed 4 | No disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v150` | Política base | 169,32176 cm en Seed 5 | No disponible | Pública en Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento general para estas políticas, por lo que la comparación se limita a la puntuación de competición y a la licencia.

## Limitaciones y advertencias

- El modelo es solo para simulación; la model card indica explícitamente que no es un controlador para un robot real.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de lenguaje.
- Limitaciones de contexto o idioma: no aplica; no hay información sobre idiomas.
- Restricciones de licencia: la mayoría de las fuentes base no declaran licencia y no se relicencian; solo el componente de alexhegit es Apache-2.0 con su texto incluido. Los autores de las fuentes no fueron consultados antes de publicar esta entrada, y se ofrece abrir una discusión en el repositorio si algún autor objeta.
- Caveat para producción: el modelo está vinculado al runner 5 de la Arena y a versiones concretas de numpy, MuJoCo y ONNX Runtime; cambios en esas dependencias pueden alterar la reproducibilidad.
- El repositorio figura con 0,0 GB de tamaño y 0 descargas en el momento de la consulta, lo que puede indicar que los pesos no están materializados o que el artefacto es de muy pequeño tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1040-a4ab51b9
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base `alinalabaz/microduck-tug-rating-v139`: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Política base `alinalabaz/microduck-tug-rating-v158`: https://huggingface.co/alinalabaz/microduck-tug-rating-v158
- Política base `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm

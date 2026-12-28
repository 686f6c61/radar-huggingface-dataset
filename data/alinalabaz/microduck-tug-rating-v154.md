# alinalabaz/microduck-tug-rating-v154

## Resumen

`microduck-tug-rating-v154` es un modelo de política para robótica publicado por alinalabaz en Hugging Face, orientado a la competición de simulación Microduck Arena (Tug of War). No se trata de un modelo de lenguaje: es una política entrenada para controlar un robot simulado en la arena de Microduck, con pipeline declarado `robotics` y librería `microduck`. El propio autor advierte en la model card que el archivo es solo para simulación y no constituye un controlador para un robot real.

La relevancia de esta versión concreta (etiquetada como *rating refresh* del 28 de diciembre de 2026) radica en que es un *remix*: los combates de rating del seed 4 parten del modelo `tug-r1003 search remix` de jrubiosainz, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v153`. El autor reporta una puntuación de rating de 169,720085 cm, ligeramente superior a la de su versión anterior (169,720033 cm) y a la del líder previo de jrubiosainz (169,720078 cm).

El interés práctico es acotado pero concreto: se trata de un artefacto de fusión (*merge*) de decenas de políticas previas, con formato ONNX y etiquetas de tipo *policy*, pensado para evaluarse y desplegarse dentro de los entornos de simulación de Microduck Arena, no como un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de política; la model card no detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de política robótica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procede) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Sí detalla el proceso de construcción: el modelo es un *merge* declarado (`base_model_relation: merge`) que tiene como antecesores decenas de políticas publicadas por `jrubiosainz`, `DenRakEiw`, `rumezhak` y el propio `alinalabaz`. En particular, las bout de rating del seed 4 arrancan desde `jrubiosainz/microduck-tug-r1003` en su variante *search remix*, y la red subyacente es la de `tug-rating-v153`.

Según la model card, la parte propia del autor se ha obtenido mediante búsqueda local sobre las cintas publicadas por otros autores, con ganancias reportadas de entre 0,00000 y 0,0006 cm sobre cada bout de rating. Además, el autor indica que, para las bout de copa, la red fue afinada mediante *reinforcement learning* contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez deriva de `DenRakEiw/songkran-duck-tug14`). No se publican detalles sobre tokens de entrenamiento, composición del conjunto de datos, número de episodios ni algoritmos de optimización concretos.

## Capacidades

- Política de control para el entorno simulado de Microduck Arena (Tug of War).
- Participación en bouts de rating y de copa dentro de dichos entornos.
- No soporta generación de texto, código, matemáticas ni visión: no es un modelo de lenguaje ni multimodal.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso ni multilingüismo.
- Capacidad diferencial de esta versión: reutiliza la red de `tug-rating-v153` con cadenas de *base_model* actualizadas y un bout de rating remezclado desde `tug-r1003 search remix`.
- Formato de inferencia previsto: ONNX, pensado para integrarse en el *pipeline* de simulación de Microduck.

## Casos de uso

- Evaluación comparativa en Microduck Arena: usar el modelo como participante fijo en bouts de rating para medir políticas candidatas contra una referencia estable y bien documentada.
- Pruebas de regresión en el *pipeline* de entrenamiento: comparar nuevas versiones de políticas contra `tug-rating-v154` para verificar que las ganancias de búsqueda o de RL se mantienen.
- *Benchmarking* reproducible de fusiones: puesto que el modelo documenta explícitamente la cadena de *base_model* y los resultados de cada bout, sirve para auditar el efecto acumulado de los *merges* en el marco Microduck.
- Investigación en *local search* de políticas: su construcción con ganancias acotadas (0,00000–0,0006 cm por bout) permite estudiar el rendimiento marginal de este tipo de búsqueda sobre cintas ya optimizadas.
- Simulación de competiciones de copa: al haber sido afinado contra el campo de copa en siete ejecuciones RL, se puede emplear como oponente en evaluaciones internas de otros agentes destinados a la fase de copa.
- Docencia y experimentación con robots simulados: sirve como punto de partida para quien quiera explorar el flujo de trabajo de Microduck sin entrenar una política desde cero.
- Reproducción de resultados publicados: la model card enlaza la fuente de cada bout de rating, lo que facilita reproducir o verificar las cifras declaradas por el autor.

## Benchmarks y rendimiento

La model card no reporta benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo público es la puntuación de rating de los bouts, expresada en centímetros:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v154` | 169,720085 |
| `alinalabaz/microduck-tug-rating-v153` | 169,720033 |
| `jrubiosainz/microduck-tug-r1003` (search remix) | 169,720078 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No se especifica el tamaño del modelo ni el número de parámetros, por lo que no es posible estimar VRAM con precisión a partir de los datos disponibles.
- El tamaño del repositorio en Hugging Face figura como 0,0 GB, lo que sugiere un artefacto muy pequeño, pero se trata de una cifra redondeada y no permite inferencias fiables sobre memoria.
- El formato ONNX indica que la inferencia puede ejecutarse en CPU, GPU o aceleradores que soporten ONNX Runtime; no se detalla la compatibilidad con ROCm, CUDA ni otros *backends* concretos.
- El nombre de uno de los modelos base (`microduck-tug-cup7-rocm-...`) sugiere que la cadena de entrenamiento ha pasado por GPUs AMD con ROCm, pero no se documentan requisitos mínimos.
- No se publican cifras de latencia ni de *throughput*.
- No se documentan recetas de despliegue con vLLM, llama.cpp, Ollama ni TGI; estas herramientas no son aplicables a un modelo de política robótica.

## Comparativa con modelos similares

| Modelo | Tipo | Cadena base | Ratings (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v154` | Política Microduck | Merge de 100 modelos base | 169,720085 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v153` | Política Microduck | Versión anterior | 169,720033 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1003` (search remix) | Política Microduck | Políticas de `jrubiosainz` y `rumezhak` | 169,720078 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck (copa) | Deriva de `DenRakEiw/songkran-duck-tug14` | no disponible | no disponible | Hugging Face |

Las diferencias de rating entre los tres modelos tabulados se sitúan en el orden de las diezmilésimas de centímetro, por lo que la ventaja de `v154` es marginal y debe interpretarse con cautela. No se dispone de comparativas públicas de arquitectura, número de parámetros ni otro tipo de métricas para estos artefactos.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es **solo para simulación** y de que **no es un controlador válido para un robot real**.
- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificación o redistribución; cualquier uso en producción exige contactar previamente con el autor.
- No se documentan sesgos, pero al ser un artefacto resultante de la fusión de muchas políticas, su comportamiento puede heredar y amplificar peculiaridades de los modelos base.
- Las ganancias reportadas respecto a modelos comparables son del orden de 0,00006 cm, lo que prácticamente elimina la significación práctica de la diferencia entre `v153` y `v154`.
- La cadena de *base_model* es extensa y no está completamente documentada en la ficha: las etapas más antiguas quedan referenciadas a las model cards de entradas anteriores del mismo autor.
- El modelo no es un modelo de lenguaje y no debe evaluarse con los *benchmarks* habituales de IA generativa.
- Los resultados reportados por el autor no parecen haber sido validados de forma independiente.
- No se documentan procesos de evaluación externos, *splits* de validación ni repetibilidad de los bouts.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v154
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r1003
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r1003-22555fca
- Modelo base destacado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base destacado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

# jrubiosainz/microduck-tug-r39-9995d2b8

## Resumen

`microduck-tug-r39-9995d2b8` es una política neuronal para la competición de Tug of War de Microduck, publicada por el usuario de Hugging Face `jrubiosainz`. Se trata de un modelo de tipo *merge* construido a partir de veinte políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una búsqueda propia que ajusta un pequeño número de acciones al final de cada combate. El repositorio declara explícitamente que es solo para simulación y que no es un controlador para un robot real.

El modelo resuelve un problema muy concreto: maximizar la distancia de arrastre (en centímetros) en cada uno de los cinco *rating bouts* de la arena de Microduck. La media declarada es de 169,006937 cm, con resultados por semilla entre 168,55773 cm y 169,46826 cm. Es relevante ahora porque ilustra un patrón de trabajo colaborativo en el que varias políticas publicadas se fusionan y se refinan mediante búsqueda reproducible sobre el código oficial de la arena, con recibos de ejecución verificables.

El repositorio no incluye información sobre arquitectura, número de parámetros, longitud de contexto ni idiomas: la model card se centra exclusivamente en los resultados de los combates, la evidencia de reproducibilidad y los créditos. La librería declarada es `microduck`, el pipeline es `robotics` y se distribuye en formato ONNX según las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para robótica; se distribuye en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia, salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (según etiquetas del repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tipo de transformer o política, dimensión de las observaciones o de las acciones). Lo que sí detalla es el proceso de construcción: el modelo es un *merge* de veinte políticas base, entre ellas `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw) y diversas variantes de `tug-rating` y `git-pull-force`.

El entrenamiento o refinamiento propio consiste en una búsqueda local sobre las acciones finales de cada combate: se modifican unas pocas acciones cerca del final del *bout*, se reproduce el combate con el código oficial de la arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Los incrementos declarados son muy pequeños (por ejemplo, 0,000006 cm en la semilla 1 o 0,000489 cm en la semilla 3), lo que indica un ajuste fino de precisión sobre políticas ya optimizadas. No se mencionan datos de entrenamiento, número de tokens, RLHF ni DPO, lo cual es coherente con el dominio robótico.

## Capacidades

- Generación de acciones de control para el entorno simulado de Tug of War de Microduck.
- Evaluación reproducible en el runner de la arena (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Ejecución determinista verificada: dos procesos separados obtuvieron los mismos cinco resultados y la misma traza.
- Integración como política en el espacio `pollen-robotics/microduck-arena`.
- No se declaran capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como entrada en el espacio oficial y se compara su distancia media (169,006937 cm) frente a otras políticas publicadas.
- Reproducción de resultados de investigación: el recibo `x86-replay-receipt.json` y el hash SHA-256 de la política permiten verificar de forma independiente que los cinco combates se reproducen con el mismo resultado.
- Punto de partida para nuevas búsquedas locales: al estar construido sobre políticas ya optimizadas, sirve como base para aplicar búsquedas adicionales sobre las acciones finales de cada combate.
- Estudio de técnicas de *model merging* en robótica: el repositorio documenta la cadena de merge de veinte políticas, lo que permite analizar cómo se combinan políticas heterogéneas y qué ganancias marginales se obtienen.
- Benchmarking de infraestructura de inferencia ONNX: al ser un modelo pequeño en formato ONNX, es útil para medir latencia y determinismo de ONNX Runtime en entornos x86_64 con MuJoCo.
- Educación y demostración de buenas prácticas de atribución: la model card y el fichero `NOTICE` documentan cada fuente con su revisión exacta, lo que sirve como ejemplo de trazabilidad en modelos derivados.

## Benchmarks y rendimiento

Resultados declarados en la model card para los cinco *rating bouts*:

| Rating bout | Distancia (cm) | Origen del punto de partida | Cambio aportado por esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,05813 | `alinalabaz/tug-rating-v34` (169,05813 cm) | +0,000006 cm |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm) | mismo score; 107 valores de acción ajustados |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46826 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm) | sin cambios |
| Seed 5 | 168,55773 | `alinalabaz/tug-rating-v31` (168,55773 cm) | +0,000006 cm |
| Media | 169,006937 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card.
- GPU recomendadas: no disponibles; el modelo se ejecuta con ONNX Runtime 1.24.4 sobre Linux x86_64 en el runner de la arena, sin GPU especificada.
- Cabe en GPU de consumo: no disponible, aunque por el contexto de una política pequeña de arena y el formato ONNX es esperable que sí, sin que el autor lo confirme.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64; integración mediante el espacio `pollen-robotics/microduck-arena`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Contexto / dominio | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r39-9995d2b8` | Tug of War, Microduck Arena | 169,006937 cm de media en 5 bouts | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v34` | Tug of War, Microduck Arena | 169,05813 cm en seed 1 (fuente de este modelo) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17i-169006` | Tug of War, Microduck Arena | 169,46826 cm en seed 4 (fuente de este modelo) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Tug of War, Microduck Arena | no disponible en la información proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencias no claras: las fuentes declaradas no especifican licencia (salvo `alexhegit`, Apache-2.0); el autor indica que no se relicencia el trabajo ajeno y que no pidió permiso previo a los autores. Uso comercial sujeto a una revisión legal.
- Sesgos conocidos: no disponibles, aunque el modelo está altamente especializado en una única tarea y cinco semillas concretas.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede tener un comportamiento frágil fuera de las condiciones de la arena.
- Limitaciones de contexto: no disponible; no es un modelo de lenguaje.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha (2026-12-26), lo que sugiere que aún no ha sido validado por la comunidad.
- Las mejoras respecto a las políticas base son marginales (del orden de 10⁻⁶ a 10⁻⁴ cm), por lo que la ventaja práctica sobre las fuentes originales es mínima.
- La licencia y los idiomas aparecen como «no disponibles» en los metadatos de Hugging Face.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r39-9995d2b8
- Microduck Arena (espacio oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base destacada: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente `alinalabaz/microduck-tug-rating-v34`: https://huggingface.co/alinalabaz/microduck-tug-rating-v34
- Fuente `DenRakEiw/microduck-git-pull-force-v17i-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm

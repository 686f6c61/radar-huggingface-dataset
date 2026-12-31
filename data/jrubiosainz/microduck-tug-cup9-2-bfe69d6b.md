# jrubiosainz/microduck-tug-cup9-2-bfe69d6b

## Resumen

microduck-tug-cup9-2-bfe69d6b es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación de robótica impulsado por MuJoCo y publicado en Hugging Face Spaces por Pollen Robotics. Lo desarrolla el usuario jrubiosainz y se distribuye como un repositorio de 0,0 GB con pesos en formato ONNX, etiquetado con los tags `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, y con `pipeline: robotics` y `library_name: microduck`.

El modelo no es un modelo de lenguaje ni un controlador para un robot físico: la propia model card indica explícitamente que es de simulación y que no sirve como controlador de un robot real. Su función es generar secuencias de acciones que maximizan la distancia de arrastre (medida en centímetros) en el reto Tug of War de la arena, donde la métrica de rendimiento es directamente la puntuación del episodio.

La relevancia de esta entrada es metodológica: es un *merge* de trece políticas base de tres autores (alinalabaz, DenRakEiw y jrubiosainz) con una búsqueda local propia sobre cinco "rating bouts" (episodios de evaluación). El procedimiento parte del mejor episodio publicado para cada semilla, modifica unas pocas acciones cerca del final del episodio, lo reproduce con el código de la arena y conserva el cambio solo si mejora la puntuación. La media reportada es de 169,841514 cm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; no se declara tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (los modelos fuente declaran no tener licencia; no se relicencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna de la red: la información disponible solo indica que es una política (etiqueta `microduck-policy`) exportada a ONNX y ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, en un entorno Linux x86_64 (Arena runner 5). No consta número de capas, dimensionalidad de entrada/salida, número de parámetros ni detalles de la función de observación o de la acción.

El entrenamiento no se describe en términos de dataset ni de tokens. Lo que sí se documenta es el proceso de construcción: un *merge* de trece `base_model` (relación `merge`), que combinan políticas de alinalabaz (`tug-rating-v20`, `v21`, `v22`, `v205`, `v206`, `v213`, `tug-cup8`), de DenRakEiw (`git-pull-force-rating-v2-169002`, `git-pull-force-v16-169004`, `git-pull-force-v17-169005`) y de jrubiosainz (`tug-cup7-rocm-2c9884b2`, `tug-r1523-b5d148de`, `tug-r806-21fea38e`). Sobre ese resultado se aplica una búsqueda local que altera "unas pocas acciones cerca del final de un episodio", mantiene intactas las primeras 26 acciones de cada episodio y solo acepta el cambio si la reproducción con el código de la arena mejora la puntuación. Todos los demás episodios (incluidos los de la copa) se juegan con la red de `alinalabaz/tug-rating-v213` sin modificar.

## Capacidades

- Generación de políticas de control para el entorno de simulación Tug of War de Microduck Arena.
- Ejecución en formato ONNX mediante ONNX Runtime (versión verificada: 1.24.4).
- Reproducibilidad determinista: dos procesos independientes en Linux x86_64 produjeron los mismos cinco resultados y la misma traza.
- Evaluación episódica con métrica de distancia en centímetros por semilla.
- Integración con el código oficial de la arena y el archivo de recepción `x86-replay-receipt.json`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multietapa: no aplica.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: la entrada sirve como referencia reproducible para medir el efecto marginal de búsquedas locales sobre un *merge* de políticas existentes, gracias a la métrica de distancia por semilla.
- Investigación sobre *merging* de políticas: permite estudiar cómo combinaciones de trece políticas dan lugar a un comportamiento competitivo coherente en un entorno MuJoCo, con trazas verificables.
- Análisis de sensibilidad de acciones tardías: los experimentos muestran que la búsqueda solo afecta a acciones próximas al final del episodio (las 26 primeras quedan intactas), lo que sirve para estudiar estabilidad de decisiones en horizontes largos.
- Reproducción de experimentos de simulación robótica 2D/3D: al ejecutarse con MuJoCo 3.10.0 y ONNX Runtime 1.24.4, se puede rejecutar el pipeline en entornos Linux x86_64 de forma determinista.
- Benchmarking de infraestructura de inferencia ligera: permite comparar latencias de ejecución de políticas ONNX pequeñas en distintos runners sin necesidad de GPU.
- Estudio de ascendencia y atribución de modelos en competiciones abiertas: la model card documenta el origen de cada episodio (alinalabaz, DenRakEiw, jrubiosainz) y las revisiones exactas en el archivo `NOTICE`.

## Benchmarks y rendimiento

Resultados publicados por el autor para los cinco "rating bouts":

| Semilla | Puntuación (cm) | Origen | Mejora propia |
|---|---|---|---|
| 1 | 169,77598 | alinalabaz/`tug-rating-v213` (169,77598 cm) | sin cambios |
| 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| 3 | 170,02033 | alinalabaz/`tug-rating-v205` (170,02033 cm) | sin cambios |
| 4 | 170,76606 | jrubiosainz/`tug-r1523-b5d148de` (170,76606 cm) | sin cambios |
| 5 | 169,41121 | alinalabaz/`tug-rating-v206` (169,41016 cm) | +0,001049 cm |
| Media | 169,841514 | — | — |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que este modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y los pesos son ONNX, por lo que el consumo es mínimo.
- GPU recomendadas: no se especifican; la evaluación documentada se hizo en CPU (Linux x86_64, procesos separados).
- Compatibilidad con GPU de consumo: no se documenta, aunque por el tamaño del artefacto no debería ser un problema.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con el código de la Microduck Arena; biblioteca declarada `microduck`. No se documentan otras variantes (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo base / referencia | Función | Resultado publicado | Cambio propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/`tug-rating-v213` | Política de arrastre | 169,77598 cm (semilla 1) | — | no disponible | Hugging Face |
| jrubiosainz/`tug-r806-21fea38e` | Política de arrastre | 169,23400 cm (semilla 2) | — | no disponible | Hugging Face |
| alinalabaz/`tug-rating-v205` | Política de arrastre | 170,02033 cm (semilla 3) | — | no disponible | Hugging Face |
| jrubiosainz/`tug-r1523-b5d148de` | Política de arrastre | 170,76606 cm (semilla 4) | — | no disponible | Hugging Face |
| alinalabaz/`tug-rating-v206` | Política de arrastre | 169,41016 cm (semilla 5) | +0,001049 cm | no disponible | Hugging Face |
| **microduck-tug-cup9-2-bfe69d6b** | *Merge* + búsqueda local | **169,841514 cm (media)** | aporta mejora solo en semilla 5 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card advierte de que no es un controlador para un robot real.
- Ganancia marginal: la única mejora propia documentada es de 0,001049 cm en una de las cinco semillas; el resto de resultados provienen sin cambios de las políticas base.
- Dependencia del código de la arena: la política está calibrada para la versión concreta del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1); cambios en la simulación pueden alterar los resultados.
- Alcance limitado: la búsqueda propia solo afecta a cinco "rating bouts"; los episodios de copa los juega la red de `alinalabaz/tug-rating-v213` sin modificar.
- Licencias: los modelos fuente no declaran licencia y el autor indica que no se relicencia nada; si algún autor original objeta, hay que abrir una discusión en el repositorio.
- Falta de información técnica: no se documentan arquitectura, número de parámetros, ni detalles del proceso de entrenamiento de las políticas fuente.
- Reproducibilidad verificada solo en Linux x86_64; no hay evidencia sobre otros sistemas operativos o arquitecturas.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; el equivalente es la posible sobre-ajuste a los cinco episodios de evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup9-2-bfe69d6b
- Microduck Arena (Hugging Face Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `alinalabaz/microduck-tug-rating-v213`: https://huggingface.co/alinalabaz/microduck-tug-rating-v213
- Política base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base `jrubiosainz/microduck-tug-r1523-b5d148de`: https://huggingface.co/jrubiosainz/microduck-tug-r1523-b5d148de
- Archivo de evidencia citado en la model card: `x86-replay-receipt.json` (en el repositorio)
- Archivo de créditos citado en la model card: `NOTICE` (en el repositorio)

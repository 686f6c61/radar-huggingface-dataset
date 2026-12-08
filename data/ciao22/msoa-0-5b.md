# Ciao22/MSoA-0.5B

## Resumen

MSoA-0.5B es un modelo de planificacion de compresion publicado por el autor independiente Ciao22 bajo licencia Apache 2.0. A pesar del sufijo "0.5B" en su nombre, el artefacto que se distribuye no es una red neuronal de 500 millones de parametros: es un perceptron multicapa de tres capas (30 → 16 → 16 → 1, activacion tanh) con 785 parametros en coma flotante almacenados en un unico fichero `student.tsv`. El "0.5B" hace referencia al modelo profesor del que se destilo, cuya arquitectura se describe en `msoa-0.5b.json` pero que no se incluye en el repositorio.

El problema que resuelve es concreto: decidir como comprimir un payload. Dado un conjunto de caracteristicas del contenido (tamano, numero de entradas, proporcion de texto, compresibilidad previa) y un objetivo (menor tamano, mayor velocidad o equilibrado), el modelo elige uno de cinco planes de compresion: `store`, `deflate 1`, `deflate 6`, `deflate 9` o `bzip2 9`. La motivacion es que `zip -9` puede ser un 40% mas lento que `zip -6` a cambio de solo un 1% menos de bytes, y sobre payloads ya comprimidos cualquier nivel de deflate anade tiempo y puede aumentar el tamano final.

La relevancia practica del modelo no esta en su capacidad de razonamiento, sino en su portabilidad extrema: se evalua mediante POSIX `awk` (macOS, Linux) o PowerShell 2.0 (Windows XP en adelante), sin necesidad de Python ni de dependencias de terceros. Esto lo hace desplegable en entornos restringidos donde no es viable instalar un runtime de machine learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) 30 → 16 → 16 → 1 con activacion tanh; destilado de un profesor de 0,5B no distribuido |
| Parametros totales | 785 floats (fichero `student.tsv`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 30 caracteristicas, no secuencial) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan como floats en TSV) |
| Idiomas soportados | Ingles (etiquetado como `en`; la tarea es numerica, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | TSV de texto plano (`student.tsv`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una red feedforward de tres capas con activacion tanh y una unica salida que selecciona entre cinco planes de compresion. La entrada son 30 caracteristicas numericas derivadas del payload (tamano, numero de entradas, fraccion de texto, ratio de compresion previo, entre otras) combinadas con el objetivo solicitado. El modelo se obtuvo por destilacion de un profesor de 0,5B de parametros cuya arquitectura se especifica en `msoa-0.5b.json`; el profesor requiriria aproximadamente 1 GB de almacenamiento y unas 60 horas de GPU en 8×H100 para su ajuste fino, por lo que no se distribuye.

El conjunto de entrenamiento consta de 54 payloads que generan 162 grupos payload × objetivo. La validacion se realizo mediante validacion cruzada de 5 pliegues agrupada por payload, de modo que cada grupo evaluado fue predicho por un modelo que nunca vio ese payload. El autor indica que los pesos distribuidos son identicos bit a bit a los descritos y que el runtime en `awk` y el entrenador coinciden con un error inferior a 5e-7 en los 162 grupos. Las etiquetas de tiempo se escalaron a partir de payloads de 4 MB, lo que introduce un sesgo sistematico en el objetivo de velocidad a tamanos menores.

## Capacidades

- Seleccion de plan de compresion entre cinco opciones (`store`, `deflate 1`, `deflate 6`, `deflate 9`, `bzip2 9`) a partir de caracteristicas tabulares del payload y del objetivo del usuario.
- Optimizacion multiobjetivo: soporta los objetivos `size` (menor tamano), `speed` (mayor velocidad) y `balanced` (equilibrado).
- Ejecucion sin dependencias: runtime en POSIX `awk` y PowerShell 2.0, sin Python ni librerias de terceros.
- Portabilidad a sistemas antiguos: funciona en Windows XP en adelante y en macOS/Linux con `awk` estandar.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni razonamiento multi-paso; es un clasificador tabular especializado.
- No dispone de capacidades multilingues mas alla del etiquetado en ingles de su documentacion.

## Casos de uso

- Planificacion de compresion en pipelines de build: el modelo decide por payload si conviene `store`, `deflate` o `bzip2`, evitando el uso ciego de `zip -9` que penaliza el tiempo sin ganancia de tamano en contenido ya comprimido.
- Despliegue en entornos sin Python: al ejecutarse en `awk` o PowerShell 2.0, puede integrarse en scripts de sistemas embebidos, appliances o servidores legacy donde no se puede instalar un runtime de ML.
- Empaquetado de artefactos en CI/CD: dado un directorio de salida con mezcla de texto, binarios y contenido incompresible, el modelo elige el plan adecuado por objetivo (minimizar tamano del artefacto o minimizar tiempo de empaquetado).
- Gestion de backups con objetivo de velocidad: en escenarios donde el tiempo de ventana de backup es critico, el modelo puede seleccionar `store` o `deflate 1` para payloads que no se benefician de compresion, aunque el autor advierte que el objetivo `speed` presenta regret medio de 0,2006.
- Archivado de logs y datos tabulares: para payloads con alta proporcion de texto, el modelo tiende a elegir `deflate 9` o `bzip2 9`, reduciendo el tamano del archivo final.
- Educacion y referencia: como ejemplo minimalista de destilacion de un modelo grande a un clasificador de 785 parametros desplegable sin infraestructura, util para ensenar tecnicas de compresion de modelos.
- Preprocesado en herramientas de transferencia de ficheros: decidir por payload si merece la pena comprimir antes de enviar, evitando coste de CPU en contenido incompresible.

## Benchmarks y rendimiento

Resultados de validacion cruzada de 5 pliegues por payload sobre 162 grupos payload × objetivo:

| Metrica | Valor |
|---|---|
| Plan exacto elegido | 90,7% |
| Dentro del 2% de la mejor utilidad | 93,8% |
| Regret medio (gap de utilidad) | 0,0082 |
| Exacto con ajuste sobre los 54 payloads (pesos distribuidos) | 97,5% |
| Azar para eleccion exacta | 20% |

Resultados en MSoA-bench (12 payloads no vistos, 128–512 KB, texto, codigo, binario, sesgado, mixto y ceros, como fichero unico y como arbol de 20 ficheros):

| Objetivo | Exactos | Regret medio | Tamano medio vs mejor | Peor caso |
|---|---|---|---|---|
| `size` | 6/12 | 0,0024 | +0,2% | +2,8% |
| `speed` | 6/12 | 0,2006 | +136,8% | +728,7% |
| `balanced` | 5/12 | 0,0954 | +24,5% | +98,0% |

El caso peor documentado en `speed` es `source-file`: el modelo elige `store` (524.408 bytes) frente a `1 deflate` (63.282 bytes), un archivo 728% mayor para ahorrar milisegundos. El autor atribuye el error a que las etiquetas de tiempo se escalaron desde payloads de 4 MB, donde el overhead por archivo es menos dominante.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo son 785 floats evaluados en CPU.
- GPU recomendadas: ninguna; no aplica inferencia en GPU.
- Cabe en cualquier CPU: el runtime es `awk` (POSIX) o PowerShell 2.0, con huella de memoria despreciable.
- Opciones de despliegue: POSIX `awk` en macOS y Linux; PowerShell 2.0 en Windows XP o superior; el repositorio de GitHub incluye el runtime y el entrenador en el mismo arbol.
- Latencia y throughput: no se publican cifras de latencia del modelo; el coste dominante en produccion sera la propia compresion del payload, no la evaluacion de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSoA-0.5B (estudiante) | 785 | Seleccion de plan de compresion | No aplica (tabular) | Apache 2.0 | Pesos en TSV, runtime awk/PowerShell |
| MSoA-0.5B (profesor) | ~0,5B | Seleccion de plan de compresion | No disponible | Apache 2.0 | No distribuido; solo especificacion en JSON |
| Herramientas heuristicas de compresion (p. ej. `zip -9` fijo) | 0 | Regla fija | No aplica | Variable | Estandar en sistemas |

No se dispone de modelos comparables publicados de la misma categoria (planificadores de compresion destilados a menos de 1.000 parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre "0.5B" es enganoso: el artefacto distribuido tiene 785 parametros, no 500 millones; el profesor de 0,5B no se incluye.
- El objetivo `speed` presenta un error sistematico: sobreestima el coste temporal de la compresion y elige `store` en payloads que se reducirian a la mitad, con regret medio de 0,2006 y peor caso de +728,7% en tamano.
- El objetivo `balanced` tambien muestra degradacion: +24,5% de tamano medio frente al mejor plan y peor caso de +98,0%.
- Las etiquetas de tiempo se escalaron desde payloads de 4 MB; a 128–512 KB el overhead por archivo domina y las etiquetas sobrestiman el coste de comprimir.
- Los fallos residuales en validacion cruzada se concentran en casos degenerados: payloads de ceros donde todos los niveles de deflate escriben los mismos bytes, y diferencias bzip2 vs deflate 9 por debajo de la resolucion de medida.
- El modelo no es un LLM: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera de la seleccion tabular de plan de compresion no esta soportado.
- Idioma: etiquetado como `en`; la tarea es numerica y no depende del idioma del payload, pero la documentacion y el etiquetado estan en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion fuera de la distribucion de entrenamiento.
- El modelo solo elige entre cinco planes predefinidos; no descubre nuevos algoritmos ni parametros de compresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ciao22/MSoA-0.5B
- Benchmark MSoA-bench: https://huggingface.co/datasets/Ciao22/MSoA-bench
- Codigo fuente en GitHub: https://github.com/ciao22king/MSoA
- Especificacion del profesor: `msoa-0.5b.json` (incluido en el repositorio del modelo)

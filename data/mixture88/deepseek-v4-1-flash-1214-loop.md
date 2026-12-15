# mixture88/DeepSeek-V4.1-Flash-1214-Loop

## Resumen

DeepSeek-V4.1-Flash-1214-Loop es un adaptador experimental publicado por el usuario mixture88 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Implementa una técnica de profundidad recurrente (recurrent-depth) mediante la cual las capas 24 a 35 se ejecutan dos veces, transfiriendo estado oculto entre pasadas, con el objetivo de mejorar la calidad de predicción sin aumentar el número de parámetros del modelo base. El adaptador se distribuye en formato Basalt y está pensado para ejecutarse con el runtime Basalt-Ada, no con MLX en inferencia.

El repositorio ocupa 0,4 GB e incluye seis ficheros: pesos del adaptador, manifiesto, dos configuraciones de adaptador y un parche de Basalt. El adaptador contiene 31.481.856 valores en 428 tensores FP32, con rango de entrada 128 y LoRA de rango 16 con escala 2. El checkpoint publicado corresponde al paso 128 de un entrenamiento reiniciado tras detectar un desbordamiento de offset en MLX CUDA que afectaba a los expertos 365-383 en el camino de gather agrupado de 4 bits.

La relevancia de este lanzamiento es doble: por un lado, explora profundidad recurrente como alternativa a escalar parámetros; por otro, documenta de forma transparente un fallo numérico en kernels CUDA de MLX y su corrección mediante un parche que ensancha el índice de lote antes del cálculo del offset de pesos. Es un experimento comunitario independiente, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente sobre transformer DeepSeek V4.1 Flash (capas 24-35 repetidas a profundidad 2) |
| Parametros totales | 31.481.856 valores en 428 tensores FP32 (solo adaptador; el modelo base es separado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base en MXFP4; adaptador en FP32 |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | Basalt (export propio); parche Basalt-Ada incluido |

## Arquitectura y entrenamiento

El adaptador introduce profundidad recurrente sobre el modelo base: las capas 24 a 35 se reproducen a profundidad dos con la primera entrada aprendida, se aplica hidden CD con coeficiente 0,3 antes de la capa 36 y se añade LoRA de coda en las capas 36 y 37. El cargador suministra 60 matrices cero para las capas congeladas 38 y 39. El rango de entrada es 128 y el LoRA tiene rango 16 con escala 2. El adaptador contiene 31.481.856 valores en 428 tensores FP32.

El entrenamiento utilizó 908 tareas supervisadas y 116 extracciones de retención de un pool de 12, durante 128 pasos de optimizador, con un corpus bilingüe (inglés y ruso) que cubre programación, herramientas y tareas gráficas vía texto. El entrenador es mlx-stq-trainer en un commit concreto. El checkpoint publicado es el paso 128 de una ejecución reiniciada tras corregir un desbordamiento de offset en MLX CUDA 0.32.4.dev20261214+36969c0: en el camino de gather agrupado de 4 bits, la multiplicación de 32 bits podía hacer que los expertos 365-383 leyeran pesos distintos, afectando tanto al entrenamiento como a la evaluación. El parche mlx-wide/qmm64.patch ensancha el índice de lote antes del cálculo del offset en tres sitios CUDA; con el parche, la comprobación sintética pasa de 140 filas erróneas de 1.536 a cero. Las validaciones originales del piloto y de la ejecución completa quedan retiradas.

## Capacidades

- Generación de texto bilingüe inglés-ruso sobre el modelo base DeepSeek V4.1 Flash.
- Profundidad recurrente configurable (T=1, T=2, T=3) con transferencia de estado entre pasadas.
- LoRA de coda en capas 36 y 37 y hidden CD antes de la capa 36.
- El modelo base subyacente es un transformer DeepSeek con arquitectura MoE (los expertos se mencionan en el contexto del fallo de gather de 4 bits), aunque las capacidades específicas del base no se detallan en la información disponible.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigación en profundidad recurrente: el adaptador sirve como referencia reproducible para estudiar si repetir capas intermedias con transferencia de estado mejora la pérdida de validación frente a un control de un solo paso con el mismo LoRA. Los datos publicados muestran una mejora de 0,021416 en NLL frente al control T=1 con LoRA en 98 tareas de desarrollo.
- Reproducción de fallos numéricos en kernels CUDA: el parche mlx-wide/qmm64.patch y el script synthetic_stride.py permiten reproducir y verificar el desbordamiento de offset en el gather agrupado de 4 bits en entornos CUDA con MLX, útil para equipos que depuren kernels de cuantización.
- Evaluación de adaptadores Basalt: el repositorio incluye manifiesto, dos configuraciones de adaptador y un parche para Basalt-Ada en una revisión fijada, lo que facilita integrar el adaptador en pipelines de evaluación con el runtime Basalt.
- Experimentos de ablación de estado recurrente: el diseño incluye una ablación de ancla (anchor only) que elimina la transferencia de estado entre pasadas, permitiendo separar el efecto de la profundidad recurrente del de adaptar los pesos.
- Formación e investigación académica: al ser un experimento comunitario con licencia MIT y métricas de bootstrap pareadas publicadas, es adecuado como material didáctico sobre evaluación estadística de adaptadores (intervalos de confianza al 95 % con 10.000 remuestreos).
- Prototipado bilingüe inglés-ruso: el corpus de entrenamiento cubre programación, herramientas y tareas gráficas vía texto en ambos idiomas, por lo que puede emplearse en experimentos de adaptación bilingüe sobre el modelo base.

## Benchmarks y rendimiento

Los datos publicados son pérdidas de log-verosimilitud negativa media (NLL) en 98 tareas de desarrollo con 19.481 posiciones supervisadas, sobre el modelo MXFP4 nativo con CD desactivado. Menor es mejor.

| Checkpoint | T=1 con LoRA | T=2 solo ancla | T=2 Loop | T=3 Loop |
|---|---:|---:|---:|---:|
| Piloto retirado, re-puntuado | 0.324357 | 0.322487 | 0.321409 | 0.323468 |
| Ejecución completa retirada, re-puntuada | 0.218495 | 0.204968 | 0.196150 | 0.214387 |
| Piloto corregido | 0.322691 | 0.321401 | 0.320065 | 0.322614 |
| **Paso 128 corregido (publicado)** | 0.213861 | 0.199725 | 0.192445 | 0.203991 |

Diferencias frente al paso 128 corregido en T=2 (valores positivos favorecen al lanzamiento; intervalos de confianza bootstrap pareados al 95 % con 10.000 remuestreos):

| Comparación | Diferencia | IC 95 % | Victorias / empates / derrotas |
|---|---:|---|---|
| Base sin adaptar frente al lanzamiento | +0.144505 | [+0.122878, +0.167718] | 95 / 0 / 3 |
| Mismo LoRA a un paso frente al lanzamiento | +0.021416 | [+0.017397, +0.025624] | 92 / 0 / 6 |
| Paso 128 anterior re-puntuado a dos pasos frente al lanzamiento | +0.003706 | [+0.002441, +0.004993] | 78 / 0 / 20 |

Estas métricas son pérdidas de conjunto de desarrollo y no miden generación libre, ejecución de código, bucles de agentes, calidad visual, throughput ni precisión extremo a extremo sobre un paquete Basalt cuantizado. El bootstrap omite la varianza de entrenamiento y los ajustes por comparaciones múltiples.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB en disco y contiene 428 tensores FP32; requiere el modelo base DeepSeek-V4.1-Flash-1214 completo, cuyo tamaño no se detalla en la información disponible.
- El procedimiento de compilación documentado apunta a Linux con RTX 4090, toolchain CUDA 13, CMake y Ninja, con CMAKE_CUDA_ARCHITECTURES=89.
- Se necesita un paquete Flash de 40 capas compatible con el runtime Basalt y GPU disponible para ejecutar ds41_loop_math.
- El parche de MLX CUDA se aplica en un checkout de MLX coincidente y requiere recompilar MLX antes de usar sus kernels corregidos; Basalt ejecuta kernels separados y no requiere MLX en inferencia.
- Opciones de despliegue: Basalt-Ada en la revisión fijada b9ea827aa27ef32e034833e67e9360d228631195 con el parche basalt-1214-loop.patch; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Loop (este) | 31,48 M en adaptador (base separado) | no disponible | NLL T=2 de 0.192445 en 98 tareas de desarrollo | MIT | Hugging Face, runtime Basalt |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | NLL T=1 sin adaptar de 0.336949 | no disponible | Hugging Face |
| Paso 128 anterior re-puntuado | 31,48 M en adaptador | no disponible | NLL T=2 de 0.196150 | MIT | Retirado |
| Piloto corregido | 31,48 M en adaptador | no disponible | NLL T=2 de 0.320065 | MIT | Disponible en el mismo repositorio |

No se dispone de comparativas con otros adaptadores de profundidad recurrente en la información proporcionada.

## Limitaciones y advertencias

- Es un experimento comunitario independiente, no un modelo validado para producción; el autor lo etiqueta como experimental.
- Las validaciones originales del piloto y de la ejecución completa están retiradas por un fallo numérico en MLX CUDA que afectaba a los expertos 365-383.
- Las métricas publicadas son pérdidas de conjunto de desarrollo, no precisión en generación libre, código, agentes, visión ni throughput.
- El bootstrap omite varianza de entrenamiento y ajustes por comparaciones múltiples, por lo que los intervalos pueden ser optimistas.
- El adaptador solo cubre inglés y ruso; no hay evidencia de rendimiento en castellano.
- Requiere aplicar un parche a Basalt-Ada en una revisión concreta y compilar con CUDA 13; no funciona con runtimes estándar como vLLM, llama.cpp u Ollama según la documentación disponible.
- El modelo base es un componente separado con su propia licencia y componentes; el adaptador es MIT, pero el uso comercial del conjunto depende de la licencia del base.
- No hay datos de sesgos, alucinación o robustez en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Loop
- Aviso de retirada: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Loop/blob/b600b0d359fb1f9bb9f158511a0c41d82e690a87/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Entrenador mlx-stq-trainer: https://github.com/jasontitus/mlx-stq-trainer/tree/96dfadf0a7ef28f210e78208d16bdef84bf63462
- Basalt-Ada (revisión fijada): https://github.com/KurrynDev13/Basalt-Ada/tree/b9ea827aa27ef32e034833e67e9360d228631195
- Parche MLX: mlx-wide/qmm64.patch (en el repositorio)
- Reproductor sintético: mlx-wide/synthetic_stride.py (en el repositorio)
- Parche Basalt: basalt-1214-loop.patch (en el repositorio)
- Métricas agregadas: metrics.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Licencias de componentes: licenses (en el repositorio)

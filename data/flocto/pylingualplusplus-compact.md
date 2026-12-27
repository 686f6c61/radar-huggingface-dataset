# flocto/pylingualplusplus-compact

## Resumen

PyLingual++ compact es un par de modelos ligeros (segmentador y traductor) para la descompilación de bytecode de Python, publicados por el autor flocto como complemento del proyecto open source PyLingual++. No son modelos de lenguaje de propósito general: son redes LSTM entrenadas específicamente para reconstruir código fuente a partir de bytecode CPython, resolviendo el problema de recuperar Python legible cuando solo se dispone del `.pyc`.

Su relevancia radica en el tamaño: ambos modelos ocupan 7,17 MiB en total (2,99 MiB el segmentador y 4,18 MiB el traductor) y sirven simultáneamente para CPython 3.12, 3.13, 3.14 y 3.15, frente a los aproximadamente 1.265 MiB de cada par original específico de versión. Esto representa una reducción del 99,43 % en datos de pesos y permite ejecución en CPU con menor latencia (1,26 s de mediana por fichero frente a 7,85 s del traductor original).

El compromiso es la precisión: en una comparación controlada sobre 37 ficheros de Python 3.14.2 sin información de depuración, el traductor compacto verificó 15/37 ficheros (40,5 %) frente a 26/37 (70,3 %) del traductor upstream. Por defecto, PyLingual++ usa estos modelos compactos para reducir descargas y latencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes LSTM: clasificador de fronteras bidireccional (segmentador) y encoder LSTM con decoder de atención y punteros de máscara local (traductor) |
| Parametros totales | no disponible (solo se publican tamaños de fichero: 3.140.312 bytes y 4.381.727 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportaciones `.pt` y `.safetensors` en precisión original) |
| Idiomas soportados | no disponible (el dominio es bytecode de CPython, no texto libre) |
| Licencia | no disponible |
| Formato de pesos | `.pt` y `.safetensors` |

## Arquitectura y entrenamiento

El segmentador (`boundary-v2-lstm.pt`, 12 épocas) es un clasificador de fronteras basado en LSTM bidireccional que determina dónde empiezan y terminan las unidades de bytecode. El traductor (`statement-v1-pointer.pt`, 18 épocas) es un encoder LSTM con decoder de atención dotado de punteros de máscara local, que genera las sentencias reconstruidas. Ninguno de los dos acepta código arbitrario como texto libre: trabajan sobre características estructurales y bytecode enmascarado.

El entrenamiento se realizó en CPU y se orientó a cubrir los huecos que deja la reconstrucción determinista. El inventario de entrenamiento incluyó 1.576 ficheros normalizados procedentes de 32 distribuciones de Python, con 19 ficheros de tres paquetes disjuntos como validación. Cada fuente se compiló con CPython 3.12.3, 3.13.11, 3.14.2 y 3.15.3, lo que explica que un único par de modelos cubra las cuatro versiones. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares bytecode-código fuente.

## Capacidades

- Segmentación de bytecode CPython en unidades reconstruibles mediante LSTM bidireccional.
- Traducción de sentencias de bytecode a código Python mediante encoder LSTM con decoder de atención y punteros locales.
- Cobertura conjunta de CPython 3.12, 3.13, 3.14 y 3.15 con un único par de modelos.
- Inferencia local en CPU; el bytecode no se sube al Hub.
- Integración con la CLI y la aplicación web de PyLingual++ (modo `--compact`).
- Verificación automática por comparación de bytecode: la CLI guarda solo ficheros completos que superan la comparación; el editor puede mostrar resultados incompletos.
- No dispone de tool calling, razonamiento multi-paso, capacidades multimodales ni multilingües en el sentido habitual de un LLM.

## Casos de uso

- Recuperación de código fuente de módulos Python sin `.py` original: a partir de un `.pyc` de CPython 3.12–3.15, el par compacto reconstruye el fuente en CPU con una mediana de 1,26 s por fichero, útil cuando el tamaño y la latencia importan más que la tasa de verificación.
- Análisis de malware o artefactos sospechosos en entornos aislados: al ejecutarse localmente y no subir bytecode a la nube, permite inspeccionar `.pyc` de origen desconocido sin exponer muestras; debe abrirse solo bytecode CPython propio o de confianza.
- Auditoría de artefactos en pipelines de CI/CD: el modo `--compact` guarda únicamente los ficheros que superan la comparación de bytecode, de modo que el pipeline puede integrar la descompilación como paso de verificación con salida filtrada.
- Docencia e ingeniería inversa sobre bytecode: el editor web de PyLingual++ muestra resultados parciales, lo que facilita estudiar cómo se traduce cada construcción del bytecode aunque el fichero completo no verifique.
- Forense de versiones antiguas o nuevas de Python: un solo par de modelos cubre 3.12, 3.13, 3.14 y 3.15, evitando descargar cuatro pares de ~1,2 GiB cada uno en máquinas con poco espacio o ancho de banda.
- Despliegue en entornos con CPU únicamente: con 7,17 MiB de pesos y sin necesidad de GPU, es viable en contenedores pequeños o estaciones de trabajo sin acelerador.
- Recuperación de código en distribución de software: al reducir la descarga de ~1,2 GiB por versión a 7,17 MiB totales, simplifica empaquetar la herramienta en instaladores o imágenes.

## Benchmarks y rendimiento

Comparación controlada sobre 37 ficheros de CPython 3.14.2 sin información de depuración; solo cambia el traductor, manteniendo la misma reconstrucción SSA, el segmentador LSTM V2 compacto y el presupuesto de reintentos.

| Metrica (37 ficheros CPython 3.14.2) | Traductor compacto | Traductor upstream |
|---|---:|---:|
| Ficheros verificados completamente | 15/37 (40,5 %) | 26/37 (70,3 %) |
| Objetos de código coincidentes | 371/489 (75,9 %) | 410/489 (83,8 %) |
| Tiempo mediano en CPU en caliente por fichero | 1,26 s | 7,85 s |

En una muestra separada de seis paquetes, sobre nueve ficheros elegibles, el compacto verificó 2/9 frente a 6/9 del upstream. Cuando se le proporcionaron fronteras de referencia, el traductor compacto acertó 8.260/8.597 sentencias puntuables de esos paquetes, pero eso no equivale a precisión por fichero: un solo error de sentencia o de frontera puede impedir la verificación de todo el módulo. El autor advierte que son muestras pequeñas y no tasas esperadas para programas arbitrarios ni para otras versiones de Python.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU. Los pesos suman 7,17 MiB (3.140.312 + 4.381.727 bytes).
- GPU: no se requiere ni se documenta uso de GPU.
- GPU de consumo: irrelevante; el modelo cabe en cualquier CPU moderna.
- Despliegue: mediante un checkout actual de PyLingual++ (`uv run --locked pylingual -o recovered input.pyc` y `uv run --locked --python 3.14.2 python -m pylingual.web`). No son pipelines standalone de Transformers; requieren los codecs del proyecto. La aplicación descarga solo lo necesario y cachea.
- Latencia: mediana en CPU en caliente de 1,26 s por fichero en el conjunto de prueba de 37 ficheros de CPython 3.14.2; no se publica throughput agregado.
- Espacio en disco: 7,17 MiB de pesos; quedan excluidos ficheros de tokenizer, librerías e intérpretes de Python.

## Comparativa con modelos similares

| Modelo | Segmentador | Traductor | Par | Versiones cubiertas | Ficheros verificados (37 ficheros, 3.14.2) | Licencia |
|---|---:|---:|---:|---|---:|---|
| PyLingual++ compact | 2,99 MiB | 4,18 MiB | 7,17 MiB | 3.12–3.15 (compartido) | 15/37 (40,5 %) | no disponible |
| PyLingual 3.12 v1 | 413,89 MiB | 850,26 MiB | 1.264,15 MiB | 3.12 | no disponible | no disponible |
| PyLingual 3.13 v3 | 415,39 MiB | 850,26 MiB | 1.265,65 MiB | 3.13 | no disponible | no disponible |
| PyLingual 3.14 v11 | 415,39 MiB | 850,26 MiB | 1.265,65 MiB | 3.14 | 26/37 (70,3 %) | no disponible |
| PyLingual 3.15 v7 | 415,39 MiB | 850,26 MiB | 1.265,65 MiB | 3.15 | no disponible | no disponible |

Cada par original pesa unas 176 veces más que el par compacto; los cuatro pares originales suman 4,94 GiB. No se ha encontrado en la información disponible ningún otro descompilador basado en modelos comparable.

## Limitaciones y advertencias

- Menor precisión que el traductor upstream: 40,5 % de ficheros verificados frente a 70,3 % en la comparación. Usar el upstream cuando prime la cobertura de verificación.
- Riesgo de error en cascada: sintaxis mal formada, orden de operandos incorrecto o fronteras perdidas pueden invalidar módulos completos.
- Las solicitudes largas pueden rechazarse.
- Los modelos aceptan características estructurales y bytecode enmascarado, no código como texto libre; no son pipelines standalone de Transformers y necesitan los codecs de PyLingual++.
- La verificación por coincidencia de bytecode no prueba equivalencia de comportamiento ni que el código recuperado sea seguro.
- Solo debe abrirse bytecode CPython propio o de confianza.
- Licencia no disponible en la información proporcionada: verificar los términos del repositorio antes de uso comercial.
- No se documentan sesgos, idiomas ni contexto porque el dominio no es texto libre.
- Las muestras de evaluación (37 ficheros y 9 ficheros) son pequeñas; no extrapolar tasas de éxito a programas arbitrarios ni a otras versiones de Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flocto/pylingualplusplus-compact
- Repositorio PyLingual++: https://github.com/flocto/pylingualplusplus
- Detalles de evaluación (traducción v1): https://github.com/flocto/pylingualplusplus/blob/main/dev_scripts/residual/README.md#translation-v1-results
- PyLingual 3.12 v1 (segmentador): https://huggingface.co/syssec-utd/py312-pylingual-v1-segmenter
- PyLingual 3.12 v1 (traductor): https://huggingface.co/syssec-utd/py312-pylingual-v1-statement
- PyLingual 3.13 v3 (segmentador): https://huggingface.co/syssec-utd/py313-pylingual-v3-segmenter
- PyLingual 3.13 v3 (traductor): https://huggingface.co/syssec-utd/py313-pylingual-v3-statement
- PyLingual 3.14 v11 (segmentador): https://huggingface.co/syssec-utd/py314-pylingual-v11-segmenter
- PyLingual 3.14 v11 (traductor): https://huggingface.co/syssec-utd/py314-pylingual-v11-statement
- PyLingual 3.15 v7 (segmentador): https://huggingface.co/syssec-utd/py315-pylingual-v7-segmenter
- PyLingual 3.15 v7 (traductor): https://huggingface.co/syssec-utd/py315-pylingual-v7-statement

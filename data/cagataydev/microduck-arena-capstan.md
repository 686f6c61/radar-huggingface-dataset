# cagataydev/microduck-arena-capstan

## Resumen

Capstan es una política de control para robótica (pipeline `robotics`) publicada por el usuario cagataydev en Hugging Face, diseñada específicamente para la competición de simulación MicroDuck Arena, en la modalidad Tug of War (tira y afloja). El modelo se distribuye como un grafo ONNX (`policy.onnx`) que, dada la observación del entorno de simulación, produce las acciones de control de un robot MicroDuck para arrastrar al oponente hacia una fosa. No es un modelo de lenguaje ni un modelo generativo de propósito general: es una política entrenada para una tarea de control concreta en un simulador.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Su interés técnico reside en la metodología de evaluación que documenta el autor (comparativas pareadas sobre 1.024 y 256 arranques, intervalos bootstrap, reproducción de puntuaciones oficiales) y en que sirve como ejemplo de política de control entrenada sobre los propios arranques puntuados, lo que plantea una advertencia metodológica importante sobre la generalización.

El resultado oficial declarado es de 163,065 cm con 5/5 victorias por fosa sobre los cinco arranques estándar, frente al oponente congelado T20-500 de Pollen Robotics. El autor indica explícitamente que se usaron los cinco arranques puntuados para el entrenamiento, por lo que la puntuación estándar mide ajuste a esos arranques y no transferencia; las pruebas independientes de dos lados son las que miden transferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en formato ONNX (grafo de inferencia); arquitectura interna de la red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por paso, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json`, `SHA256SUMS` y ficheros de evaluación JSON |

## Arquitectura y entrenamiento

El repositorio contiene una política en ONNX etiquetada como `microduck-policy`, pensada para ejecutarse dentro del entorno de simulación MicroDuck Arena en la tarea de tira y afloja. La model card no describe la topología de la red (capas, número de parámetros, función de activación ni tamaño de la observación), por lo que esos datos figuran como no disponibles. El comportamiento descrito es una tracción rápida con un cambio de postura cronometrado cuando el oponente se aproxima a la fosa, con cada arranque ejecutado contra el oponente congelado T20-500.

En cuanto al entrenamiento, el autor declara que partió de la política de referencia T20-500 de Pollen Robotics y de dos políticas propias anteriores, Hammer y Snapback. Un dato crítico es que se utilizaron los cinco arranques puntuados para el entrenamiento, de modo que la puntuación estándar de 163,065 cm mide el rendimiento sobre los arranques vistos y no la capacidad de generalización. El autor reconoce esta limitación y remite a las pruebas independientes de dos lados para medir transferencia. No se especifican hiperparámetros, algoritmo de optimización, número de iteraciones ni presupuesto de cómputo.

## Capacidades

- Control de política para la tarea de tira y afloja en el simulador MicroDuck Arena, con salida de acciones de control del robot.
- Ejecución de una estrategia de tracción rápida con cambio de postura temporizado ante la aproximación del oponente a la fosa.
- Inferencia en formato ONNX, portable a distintos runtimes compatibles con ONNX.
- Reproducibilidad verificable mediante `manifest.json`, `SHA256SUMS` y ficheros JSON de resultados por arranque.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Evaluación de políticas de control en simulación: el modelo puede cargarse en el runner de la Arena (runner 5 en Linux x86-64) para reproducir la puntuación oficial de 163,065 cm sobre los cinco arranques estándar y verificar la coherencia del pipeline de evaluación.
- Referencia base para experimentos de tira y afloja: al estar construido sobre la política T20-500 y sobre Hammer y Snapback, sirve como punto de partida documentado para comparar variantes de estrategia de tracción y cambio de postura.
- Estudio metodológico de sobreajuste en competiciones de simulación: el caso ilustra el efecto de entrenar sobre los arranques puntuados; puede usarse en docencia o análisis para discutir la diferencia entre puntuación estándar y transferencia medida en arranques nuevos.
- Pruebas de integración de ONNX en pipelines de robótica simulada: el grafo `policy.onnx` permite validar cargadores ONNX, gestión de manifiestos y verificación de checksums en un entorno controlado y de bajo coste computacional.
- Comparación pareada de políticas: los ficheros `leader-check.json` y `field-check.json` documentan comparativas sobre 1.024 arranques con intervalos bootstrap, y pueden reutilizarse como plantilla de protocolo de evaluación estadística para otras políticas.
- Validación de reproducibilidad en CI: los checksums SHA-256 y los JSON de resultados por arranque permiten montar una comprobación automática de que una revisión concreta del repositorio produce los resultados declarados.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks de modelos de lenguaje, sino resultados de la competición de simulación. Se presentan tal como los publica el autor.

Resultado oficial (cinco arranques estándar, runner 5 en Linux x86-64):

| Metrica | Valor |
|---|---|
| Puntuación oficial | 163,065 cm |
| Victorias por fosa | 5/5 |
| Validación separada | 64/64 victorias por fosa, media 149,090 cm |

Comparativa no oficial sobre 1.024 arranques nuevos (semillas 53811671 a 53812694):

| Politica | Oficial | Victorias por fosa | Mediana en exitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| cagataydev (Capstan) | 163,065 cm | 1011/1024 | 152,035 cm | 147,471 cm |
| alinalabaz | 169,001 cm | 1022/1024 | 120,949 cm | 121,373 cm |

Diferencia estimada de terreno ganado a favor de Capstan: +26,098 cm de media, con intervalo bootstrap pareado al 95 % de +24,051 a +28,024 cm (10.000 remuestreos pareados).

Comparativa de seis políticas sobre los mismos 1.024 arranques:

| Jugador y ejecucion | Oficial | Victorias por fosa | Mediana en exitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| cagataydev (Capstan) | 163,065 cm | 1011/1024 | 152,035 cm | 147,471 cm |
| GinDuck | 169,000 cm | 1012/1024 | 143,102 cm | 138,587 cm |
| alinalabaz | 169,001 cm | 1022/1024 | 120,949 cm | 121,373 cm |
| rumezhak | 169,000 cm | 942/1024 | 113,184 cm | 109,515 cm |
| suraj-phanindra | 168,978 cm | 942/1024 | 113,184 cm | 109,515 cm |
| jrubiosainz | 169,000 cm | 777/1024 | 109,705 cm | 72,981 cm |

Comparativa tras el envío, sobre 256 arranques nuevos (semillas 59164022 a 59164277):

| Politica | Puntuacion estandar | Victorias por fosa | Mediana | Todos los arranques |
|---|---:|---:|---:|---:|
| Snapback | 155,896 cm | 254/256 | 152,687 cm | 148,433 cm |
| Capstan | 163,065 cm | 256/256 | 152,627 cm | 150,871 cm |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al tratarse de una política de control en ONNX para un simulador, el consumo de memoria del grafo es previsiblemente muy reducido, pero no se publica cifra alguna.
- GPU recomendadas: no disponible. La evaluación documentada se ejecutó con el runner 5 en Linux x86-64, sin especificar acelerador.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy pequeño.
- Opciones de despliegue: ejecución mediante el runner de MicroDuck Arena y mediante cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Politica | Puntuacion oficial | Victorias por fosa (1.024 arranques) | Media con penalizaciones | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Capstan (cagataydev) | 163,065 cm | 1011/1024 | 147,471 cm | No disponible | Hugging Face |
| Snapback (cagataydev) | 155,896 cm | 254/256 (256 arranques) | 148,433 cm (256 arranques) | No disponible | Hugging Face |
| T20-500 (Pollen Robotics) | No disponible | No disponible | No disponible | No disponible | Repositorio microduck-challenges |
| alinalabaz | 169,001 cm | 1022/1024 | 121,373 cm | No disponible | Hugging Face Spaces |

Nota: las puntuaciones oficiales de Capstan y Snapback corresponden a sus respectivos conjuntos de cinco arranques estándar y no son directamente comparables entre sí; la comparación válida es la de la columna de media con penalizaciones sobre el mismo conjunto de arranques.

## Limitaciones y advertencias

- Sesgo de sobreajuste a los arranques puntuados: el autor declara haber entrenado con los cinco arranques que definen la puntuación estándar, por lo que esa cifra no debe interpretarse como capacidad de generalización.
- La puntuación oficial de 163,065 cm es inferior a la de varias políticas competidoras (169,000-169,001 cm); la ventaja de Capstan aparece en la mediana en éxitos y en la media con penalizaciones, no en la puntuación oficial.
- Las comparativas de 1.024 y 256 arranques son experimentos de simulación no oficiales y, según el propio autor, no afectan a la clasificación de la Arena.
- El autor advierte de que pequeñas diferencias entre medias pueden deberse a variación de muestreo.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni atribución, lo que impide determinar la viabilidad de uso en producción.
- El modelo está acoplado a un simulador y a un oponente concretos (T20-500 congelado); no hay evidencia publicada de transferencia a hardware físico ni a otros entornos.
- No se documenta la arquitectura interna de la red, el tamaño de la observación ni los hiperparámetros de entrenamiento, lo que dificulta la auditoría técnica y la reproducción independiente.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni emplearse para tareas de generación, razonamiento o tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-capstan
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/manifest.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/SHA256SUMS
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/official.json
- Comparativa con el líder: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/leader-check.json
- Comparativa de seis políticas: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/field-check.json
- Comparativa tras el envío: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/main/comparison.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-capstan/tree/5261298b4a02efb3b96890514640f62dffa20384
- Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABGPZBT7EA01GPN56F0
- Runner de la Arena: https://pollen-robotics-microduck-arena.hf.space/#/r/01MABGPZBT7EA01GPN56F0
- Política de referencia T20-500: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Política Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer/blob/e001c3f2055c7cfaea35af248b058c048f8afb79/policy.onnx
- Política Snapback: https://huggingface.co/cagataydev/microduck-arena-snapback/tree/639b20fc7134bad651c135df75756faa191f59d4
- Reproducción de vídeo: https://huggingface.co/cagataydev/microduck-arena-capstan/resolve/main/media/preview.mp4
- Replay: https://huggingface.co/cagataydev/microduck-arena-capstan/resolve/main/replay.mp4

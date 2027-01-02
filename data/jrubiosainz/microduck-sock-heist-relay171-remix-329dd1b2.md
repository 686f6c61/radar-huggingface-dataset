# jrubiosainz/microduck-sock-heist-relay171-remix-329dd1b2

## Resumen

`microduck-sock-heist-relay171-remix-329dd1b2` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: es una red neuronal pequeña que se ejecuta en el simulador Microduck Arena para la prueba de 6 metros llamada Sock Heist, exportada en formato ONNX y empaquetada junto a un reproductor que replica acciones grabadas sobre los cinco arranques oficiales del evento.

El modelo es un remix que combina políticas de terceros (GinDuck, dafrost22) con trabajo propio del autor: concretamente, el arranque 3 proviene de una política entrenada por él mismo con refuerzo (PPO) en una copia exacta del simulador, con una red de dos capas ocultas de 256 unidades que observa altura, velocidad y distancia. El resultado declarado es un tiempo medio de 4,266 s sobre los cinco arranques, medido en Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una entrada de la Microduck Arena 6 m Sock Heist y como ejemplo de entrenamiento por refuerzo en simulación con fusión de políticas (model merge). El autor advierte explícitamente de que es solo para simulación y que no es un controlador para un robot real ni un caminante general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política con dos capas ocultas de 256 unidades; entrada ampliada con altura, velocidad y distancia; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; política de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX; SHA-256 de la política: `329dd1b2a9d1d97b3d14a80d25261918588919efb401f8cb3a787d3c4c87fd02` |

## Arquitectura y entrenamiento

La parte propia del remix es una red de política pequeña de dos capas ocultas de 256 unidades, que además de las observaciones base del simulador recibe altura, velocidad y distancia. Se entrenó con aprendizaje por refuerzo (PPO) en una copia exacta del simulador de la Arena, sobre los cinco arranques oficiales. El proceso fue por etapas: primero imitando el comportamiento de la red que dafrost22 incluye en `rosscomp-sprint-get-your-own-policy` (cuya tarjeta invita a continuar entrenando desde ella), después optimizando velocidad en el Sprint llano de 2 m y finalmente en el evento Sock Heist, primero la carrera hasta la luz roja y la parada, luego la espera en el círculo y la carrera hasta la meta.

El resto de la entrada no se ha reentrenado: los arranques 1 y 2 proceden de `GinDuck/microduck-gin-sock-b02` y `GinDuck/microduck-gin-sock-a01` sin cambios; los arranques 4 y 5 proceden de entradas anteriores del propio autor (`sock-heist-relay127-remix-1d15eb21` y `sock-heist-relay129-remix-eab3d1ff`), también sin cambios. El razonamiento de selección se basa en una búsqueda de mirada al vecino más cercano (nearest-row lookup), idea atribuida a `a1rb4Ck/microduck-heist`. El archivo `NOTICE` fija cada fuente a su revisión exacta.

## Capacidades

- Reproducción de acciones grabadas mediante un reproductor con búsqueda al vecino más cercano (nearest-row lookup).
- Ejecución de la política propia en el arranque 3 del evento Sock Heist.
- Evaluación en los cinco arranques oficiales del evento Sock Heist de 6 m.
- Caminata y carrera sobre terreno llano durante 2 m (Sprint) en el simulador.
- Parada ante la luz roja, espera en el círculo y salida final hasta la meta (secuencia del evento).
- Inferencia con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 sobre Linux x86_64.
- No soporta: control de robot real, entornos distintos del simulador, idioma natural, tool calling ni visión.

## Casos de uso

- Reproducción de resultados de la Microduck Arena 6 m Sock Heist: el paquete incluye los cinco arranques oficiales con tiempos medidos (4,130 / 4,600 / 4,145 / 4,205 / 4,250 s) y el recibo `x86-replay-receipt.json`, lo que permite verificar el tiempo medio de 4,266 s en Linux x86_64 sin reentrenar.
- Estudio de fusión de políticas (model merge): el modelo documenta arranque a arranque de dónde viene cada tramo, sirviendo como caso práctico de combinar políticas ajenas con una propia sin reescribirlas.
- Entrenamiento por refuerzo en simulación: la red propia (PPO sobre copia de MuJoCo, dos capas ocultas de 256) es un ejemplo reutilizable de diseño de política pequeña para tareas de locomoción en simulación.
- Punto de partida para nuevas iteraciones de otros autores: la cadena base incluye `rosscomp-sprint-get-your-own-policy`, cuya tarjeta invita a seguir entrenando, y este remix ilustra el flujo entre `relay127` y `relay129` hasta `relay171`.
- Comparación de entradas en el mismo evento: con los tiempos por arranque y la media, un desarrollador puede evaluar el efecto de sustituir un arranque propio frente a los de `sock-heist-b02` y `sock-heist-a01`.
- Revisión de integridad y trazabilidad: el SHA-256 de la política y el archivo `NOTICE` con revisiones fijadas permiten comprobar qué se ejecutó y qué fuentes entraron, útil para auditoría de reproducción.

## Benchmarks y rendimiento

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,130 | `GinDuck/microduck-gin-sock-b02`, sin cambios |
| 2 | 4,600 | `GinDuck/microduck-gin-sock-a01`, sin cambios |
| 3 | 4,145 | Política propia, grabada y acelerada por búsqueda, con arranque incluido |
| 4 | 4,205 | `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21`, sin cambios |
| 5 | 4,250 | `jrubiosainz/microduck-sock-heist-relay129-remix-eab3d1ff`, sin cambios |
| Media | 4,266 | Medida dos veces en Linux x86_64 con runner 5 de la Arena |

Entorno de medición declarado: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4; mismos tiempos y tr trazados en las dos ejecuciones, según `x86-replay-receipt.json`. No se han publicado otros resultados de benchmarks de la Arena en la información disponible.

## Requisitos de hardware

- Inferencia en CPU, sin requisitos de GPU: la ejecución de referencia se hizo en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- VRAM estimada: no disponible (no se declara memoria de GPU; es una red de dos capas ocultas de 256 unidades).
- GPU recomendadas: no disponible; el caso de uso declarado es simulación en CPU.
- Cabe en GPU consumer: no disponible, pero por tamaño de red y formato ONNX es ejecutable en máquina estándar sin acelerador dedicado.
- Opciones de despliegue: runner 5 de Microduck Arena sobre ONNX Runtime y MuJoCo; el paquete no declara soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este modelo).
- Latencia y throughput: no disponible; solo se reportan los tiempos de completar la prueba por arranque (de 4,130 a 4,600 s).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio o por arranque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-sock-heist-relay171-remix-329dd1b2` | Política ONNX para Sock Heist 6 m (remix) | 4,266 s de media; arranque 3 propio en 4,145 s | no disponible | Hugging Face, 0 descargas, 0 likes |
| `GinDuck/microduck-gin-sock-b02` | Política base para el mismo evento | 4,130 s (arranque 1, sin cambios aquí) | no disponible | Hugging Face |
| `GinDuck/microduck-gin-sock-a01` | Política base para el mismo evento | 4,600 s (arranque 2, sin cambios aquí) | no disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21` | Entrada anterior del mismo autor | 4,205 s (arranque 4, sin cambios aquí) | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base para Sprint de 2 m, invita a reentrenar | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas sobre los cinco arranques oficiales y no generaliza fuera de ellos.
- Los arranques 1, 2, 4 y 5 no son trabajo propio y no se han modificado; el rendimiento de esos tramos depende íntegramente de sus autores originales.
- Sin datos de licencia de las fuentes: el autor declara que las fuentes no declaran licencia, que ninguna obra se relicencia aquí (términos de servicio de Hugging Face) y que no pidió permiso previo a los autores; si algún autor se opone, pide abrir una discusión.
- Restricción de uso de una fuente: la tarjeta de dafrost22 pide no copiar, editar ni empalmar sus carreras grabadas; este modelo declara no usar ninguna de ellas, solo su red.
- Riesgo en producción: no disponible; el modelo no está pensado para producción y no declara ningún tipo de garantía.
- Idiomas y sesgos: no disponible, no aplica al ser una política de control sin entrada de texto.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay171-remix-329dd1b2
- Modelo base: https://huggingface.co/GinDuck/microduck-gin-sock-b02
- Modelo base: https://huggingface.co/GinDuck/microduck-gin-sock-a01
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay129-remix-eab3d1ff
- Idea de búsqueda al vecino más cercano atribuida a: https://huggingface.co/a1rb4Ck/microduck-heist
- Archivos citados en la tarjeta (referencias internas del repo): `x86-replay-receipt.json`, `NOTICE`, `CREDITS`

# jrubiosainz/microduck-hill-d41-own-policy-5f6e1f3d

## Resumen

`jrubiosainz/microduck-hill-d41-own-policy-5f6e1f3d` es una política de control para robótica simulada, publicada en el hub de Hugging Face por el usuario `jrubiosainz` y etiquetada como entrada para la competición Microduck Arena 1.5 m Hill Climb. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un artefacto de política entrenado con aprendizaje por refuerzo (PPO) para desplazarse por una rampa, empaquetado en formato ONNX y consumido mediante la librería `microduck`.

El autor indica que la política se entrenó sobre las cinco salidas oficiales del simulador de la Arena, partiendo de la red que `dafrost22` distribuye en `rosscomp-sprint-get-your-own-policy`, primero para velocidad en el Sprint llano de 2 m y después en pendientes de 4, 6, 7 y 8 grados. La red es pequeña (dos capas ocultas de 256 unidades) y recibe como entradas altura, velocidad y distancia, variables que la Arena no expone a las entradas de la competición.

Es relevante por su valor metodológico más que por su rendimiento: documenta un flujo reproducible de entrenamiento con RL, grabación de episodios y búsqueda posterior para acelerar las trayectorias, con verificaciones de integridad (SHA-256) y recibos de repetición en x86_64. El propio autor advierte de que se trata de un artefacto solo para simulación que reproduce acciones grabadas y no de un controlador para un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con dos capas ocultas de 256 unidades (política de control, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia y que ninguna obra se relicencia) |
| Formato de pesos | ONNX (se menciona ONNX Runtime 1.24.4 en la verificación) |

## Arquitectura y entrenamiento

La política es una red neuronal compacta de dos capas ocultas de 256 unidades cada una. A diferencia de la red base de `dafrost22`, esta versión añade como observaciones la altura, la velocidad y la distancia recorrida. Según la model card, el entrenamiento se realizó con aprendizaje por refuerzo mediante PPO en una copia exacta del simulador de la Arena, restringido a las cinco salidas oficiales.

El proceso de entrenamiento se describe en tres fases: primero se aprendió a caminar partiendo de la red incluida en `rosscomp-sprint-get-your-own-policy`; después se optimizó la velocidad en el Sprint llano de 2 m; y finalmente se entrenó en pendientes de 4, 6 y 7 grados, además de los 8 grados del evento. Tras grabar las ejecuciones en las cinco salidas oficiales, una búsqueda desarrollada por el autor aceleró las trayectorias resultantes, incluido el arranque. La política no se incluye dentro del archivo publicado, ya que requiere velocidad y altura que la Arena no proporciona a las entradas; el archivo reproduce las acciones registradas. La idea de búsqueda por fila más cercana procede de `a1rb4Ck/microduck-heist`.

## Capacidades

- Control locomotor en simulación sobre las cinco salidas oficiales de la prueba Hill Climb.
- Reproducción determinista de las trayectorias grabadas mediante ONNX.
- Observación de altura, velocidad y distancia durante el entrenamiento.
- Resultados verificados con dos mediciones idénticas en Linux x86_64.
- No es un modelo de lenguaje: no genera texto, no razona y no ejecuta tool calling.
- No soporta visión, audio ni capacidades multilingües.
- No actúa como agente de múltiples pasos ni como controlador de hardware real.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el artefacto se carga con el runner 5 de la Arena y se ejecutan las cinco salidas oficiales para medir tiempos medios de 0,703 s frente a otras entradas de la competición.
- Reproducibilidad de resultados de RL: el recibo `x86-replay-receipt.json` y el hash SHA-256 de la política permiten verificar de forma exacta que una ejecución posterior reproduce los tiempos publicados en numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Investigación de robótica simulada en locomoción con pendiente: sirve como referencia de entrenamiento por fases (sprint llano, pendientes crecientes) para redes pequeñas de dos capas de 256 unidades con observaciones de altura y velocidad.
- Formación de nuevos entrantes en la Arena: el card documenta el procedimiento completo (entrenar con PPO en el simulador oficial, grabar, acelerar con búsqueda) y puede replicarse como plantilla para preparar nuevas políticas en otros recorridos.
- Estudio de técnicas de postprocesado de trayectorias: la búsqueda posterior que reduce el tiempo de las grabaciones y del arranque es un caso concreto de optimización aplicada a episodios ya registrados.
- Integración en pipelines de ONNX Runtime para validar artefactos de RL: el formato ONNX y las dependencias fijadas permiten comprobar la portabilidad de la política entre máquinas Linux x86_64.

## Benchmarks y rendimiento

| Salida (seed) | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,700 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 2 | 0,705 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 3 | 0,705 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 4 | 0,705 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| 5 | 0,700 | Política propia, grabada y acelerada por búsqueda (incluye arranque) |
| Media | 0,703 | Medido dos veces en Linux x86_64 con el runner 5 |

No se han publicado resultados de benchmarks frente a modelos similares en la información disponible; los únicos datos numéricos son los tiempos de las cinco salidas oficiales.

## Requisitos de hardware

- VRAM estimada: no disponible. La red es muy pequeña (dos capas ocultas de 256 unidades), por lo que no se esperan requisitos de GPU significativos, aunque no se han publicado cifras concretas de memoria.
- GPU recomendadas: no disponibles; la verificación documentada se hizo en Linux x86_64 con ONNX Runtime 1.24.4.
- Ejecución en GPU de consumo: no hay datos específicos; por el tamaño descrito de la red y el peso de 0,0 GB del repositorio, el artefacto no debería presentar restricciones serias, pero no está confirmado.
- Opciones de despliegue: el runner 5 de la Microduck Arena y ONNX Runtime 1.24.4; el entorno de verificación fijado es numpy 2.4.1 y MuJoCo 3.10.0.
- Latencia y throughput: no disponibles fuera de los tiempos de 0,700 a 0,705 s por salida que se reportan para la prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d41-own-policy-5f6e1f3d` | Política de robótica simulada | Red de dos capas ocultas de 256 unidades | No aplica | Media de 0,703 s en 5 salidas (Hill Climb) | No disponible | Hugging Face (0 descargas, 0 likes) |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base de robótica simulada | Red de dafrost22; este modelo parte de ella | No aplica | No disponible en esta ficha | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | Política de robótica simulada | Idea de búsqueda por fila más cercana | No aplica | No disponible en esta ficha | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto es solo para simulación y que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas en las cinco salidas oficiales y no generaliza fuera de ellas.
- La política entrenada no está incluida en el archivo; sin velocidad y altura de la Arena, el archivo solo reproduce lo que la política hizo.
- No utiliza ninguna grabación de `dafrost22` en todo o en parte: el card del modelo base pide no copiar, editar ni empalmar sus carreras.
- Las fuentes de las que deriva el trabajo no declaran licencia y no se relicencia ninguna obra; ante objeciones, el autor indica que se abra una discusión en el repositorio.
- La licencia del propio artefacto figura como no disponible, con lo que el uso comercial queda sin determinar.
- El repositorio tiene 0 descargas y 0 likes, y 0,0 GB de tamaño declarado; los resultados solo han sido medidos en un entorno concreto (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo de lenguaje; sí existe riesgo de que la reproducción dependa de la versión exacta del runner y de las dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d41-own-policy-5f6e1f3d
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de búsqueda por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Repositorio de la Microduck Arena: no disponible en la información proporcionada.

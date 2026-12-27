# jrubiosainz/microduck-hill-d42-own-policy-e5c1c1dc

## Resumen

`jrubiosainz/microduck-hill-d42-own-policy-e5c1c1dc` es una política de control entrenada para el evento Hill Climb de 1,5 m de Microduck Arena, una competición de simulación de robótica. El modelo lo ha desarrollado el usuario `jrubiosainz` y se publica en Hugging Face con la librería `microduck`, formato ONNX y el tag `microduck-policy`. Se trata de un fine-tuning de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`.

El autor lo define explícitamente como un artefacto solo de simulación: no es un controlador para un robot real y no es un caminante general. El fichero publicado no contiene la política en sí, sino una reproducción de las acciones grabadas sobre los cinco puntos de salida oficiales del evento, optimizadas posteriormente con una búsqueda propia. La red que generó esas grabaciones es más pequeña que la base (dos capas ocultas de 256 neuronas) y observa altura, velocidad y distancia además de las observaciones estándar de la Arena.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política entrenada con PPO en una copia exacta del simulador, con tiempos de 0,700 s de media en Hill Climb y una política de uso muy restrictiva documentada en `NOTICE` y `CREDITS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa con dos capas ocultas de 256 neuronas (política de control para RL); el artefacto publicado es una reproducción de acciones, no la política |
| Parametros totales | No disponible (el autor no publica recuento; la red tiene dos capas ocultas de 256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX sin cuantización declarada |
| Idiomas soportados | No aplica |
| Licencia | No disponible (las fuentes declaran no tener licencia y no se relicencia nada) |
| Formato de pesos | ONNX (etiqueta `onnx` y librería `microduck`) |

## Arquitectura y entrenamiento

La política original es una red fully-connected con dos capas ocultas de 256 unidades que recibe, además de las observaciones del simulador, variables de altura, velocidad y distancia. Se entrenó con refuerzo por política proximal (PPO) en una copia exacta del simulador de Microduck Arena, usando los cinco puntos de salida oficiales. El proceso constó de tres fases: primero imitar el estilo de marcha de la red incluida en `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (cuya model card invita a continuar el entrenamiento), después optimizar velocidad en el Sprint plano de 2 m y, por último, entrenar en pendientes de 4, 6, 7 y 8 grados.

El fichero publicado no es la red entrenada, sino una reproducción de las acciones ejecutadas por esa red sobre los cinco inicios oficiales, a las que una búsqueda posterior del autor mejoró el tiempo, incluida la fase de arranque. La idea de búsqueda por fila más cercana se inspira en `a1rb4Ck/microduck-heist`. El autor indica que no se usa ninguna de las carreras grabadas por `dafrost22`, ni completa ni parcialmente, respetando la petición de su model card de no copiar, editar ni empalmar sus grabaciones. La política no se incluye en el fichero porque necesita velocidad y altura que la Arena no entrega a las entradas.

## Capacidades

- Reproduce el recorrido de subida de 1,5 m del evento Hill Climb en los cinco puntos de salida oficiales de Microduck Arena.
- Solo funciona en simulación; no controla un robot físico.
- No es un caminante general: no generaliza fuera de los cinco inicios oficiales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- Verificación reproducible: el autor proporciona `x86-replay-receipt.json` con el mismo tiempo y traza medidos dos veces en Linux x86_64.

## Casos de uso

- Reproducción de resultados en Hill Climb: usar el artefacto junto al runner 5 de la Arena para verificar el tiempo medio de 0,701 s declarado por el autor.
- Comparación de políticas en competición: servir como baseline de referencia frente a políticas propias en el evento de subida de 1,5 m.
- Estudio de recetas de fine-tuning en RL: documenta una cadena concreta (imitar la base, optimizar Sprint plano, añadir pendientes de 4-8 grados) que otros equipos pueden replicar en sus propias políticas.
- Búsqueda posterior sobre trayectorias: el artefacto demuestra el uso de una búsqueda por fila más cercana sobre acciones grabadas para reducir tiempos, técnica reutilizable en otros eventos.
- Validación de infraestructura de simulación: útil para comprobar que la versión del simulador (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) produce trazas idénticas en un entorno Linux x86_64.
- Docencia y divulgación sobre RL aplicado a robótica: ejemplo compacto y con trazabilidad de un caso de PPO en simulación con requisitos de hardware mínimos.

## Benchmarks y rendimiento

El autor publica los tiempos de las cinco semillas oficiales en el evento Hill Climb de 1,5 m. No se aportan métricas estándar de benchmarks de modelos (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de artefacto.

| Semilla | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 0,700 | Política propia, grabada y acelerada por la búsqueda del autor (incluye el arranque) |
| 2 | 0,705 | Política propia, grabada y acelerada por la búsqueda del autor (incluye el arranque) |
| 3 | 0,695 | Política propia, grabada y acelerada por la búsqueda del autor (incluye el arranque) |
| 4 | 0,705 | Política propia, grabada y acelerada por la búsqueda del autor (incluye el arranque) |
| 5 | 0,700 | Política propia, grabada y acelerada por la búsqueda del autor (incluye el arranque) |
| Media | 0,701 | Medido dos veces en Linux x86_64 con el runner 5 de la Arena |

Condiciones de medida declaradas: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, con el mismo tiempo y la misma traza en ambas ejecuciones. SHA-256 de la política: `e5c1c1dcd0883f31d8eb12cc79d36a32db1f076f5a5d17a47f4cdb71a0d9ef4d`.

## Requisitos de hardware

- Inferencia: no requiere GPU. El fichero ONNX se ejecuta con ONNX Runtime sobre CPU.
- Memoria: no disponible, pero el tamaño del repositorio en Hugging Face es de 0,0 GB y la red descrita tiene solo dos capas ocultas de 256 neuronas, por lo que la huella es mínima.
- GPU recomendadas: innecesarias; cualquier CPU x86_64 es suficiente.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) sobre MuJoCo 3.10.0 y numpy 2.4.1, usando el runner 5 de Microduck Arena. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el único dato disponible es el tiempo total de episodio (0,695 a 0,705 s por semilla).
- Cabe en cualquier GPU de consumo, aunque no aporta ventaja frente a CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d42-own-policy-e5c1c1dc` | Política RL (reproducción de acciones en ONNX) | No disponible (red con dos capas ocultas de 256) | No aplica | Media de 0,701 s en Hill Climb 1,5 m (5 semillas) | No disponible | Hugging Face, 0 descargas, 0 likes |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base de la que deriva el fine-tuning | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | Idea de búsqueda por fila más cercana citada como inspiración | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte expresamente de que no es un controlador para un robot real.
- No es un caminante general: solo es válido en los cinco puntos de salida oficiales y reproduce acciones grabadas.
- El fichero no contiene la política entrenada; quien necesite la red debe reentrenar, porque la Arena no entrega velocidad ni altura a las entradas y la política depende de esas magnitudes.
- Licencia no declarada: las fuentes citadas tampoco declaran licencia y el autor indica que no se relicencia nada. Antes de uso comercial es necesario contactar con el autor y revisar `NOTICE` y `CREDITS`.
- Atribución y restricciones de terceros: el modelo base pertenece a `dafrost22` y su model card pide no copiar, editar ni empalmar sus grabaciones; el autor afirma cumplirlo, pero conviene verificarlo si se reutiliza el artefacto.
- Dependencia estricta de versiones: los resultados se verificaron con MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1 y el runner 5 de la Arena; otras versiones pueden alterar la traza.
- Sin datos de sesgos, alucinación ni multilingüismo porque no es un modelo de lenguaje.
- Repositorio sin tracción pública (0 descargas, 0 likes) y sin documentación de mantenimiento; la fecha de creación y actualización es la misma (27 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d42-own-policy-e5c1c1dc
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Inspiración de la búsqueda: https://huggingface.co/a1rb4Ck/microduck-heist

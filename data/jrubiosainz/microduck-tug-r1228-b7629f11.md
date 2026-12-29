# jrubiosainz/microduck-tug-r1228-b7629f11

## Resumen

`jrubiosainz/microduck-tug-r1228-b7629f11` es una política neuronal de simulación presentada al concurso Tug of War de la Microduck Arena, un entorno robótico de MuJoCo. No es un modelo de lenguaje ni un controlador para un robot real: es un fichero ONNX que genera acciones de 12 milisegundos para un agente simulado en una tarea de tracción de cuerda. El autor es jrubiosainz, y el modelo es un cruce ("search remix") sobre veinte políticas previas de fusión y ajuste fino publicadas por alinalabaz, DenRakEiw, rumezhak y alexhegit.

La relevancia de esta ficha no está en la arquitectura, sino en la trazabilidad del resultado: la model card documenta cinco enfrentamientos de rating con distancias entre 169,23400 cm y 170,33312 cm, una media de 169,725653 cm, la huella SHA-256 de la política y una reproducción idéntica en dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El modelo ilustra una práctica incipiente de competiciones robóticas abiertas donde la reproducibilidad y la atribución son más relevantes que el tamaño del modelo.

El tamaño del repositorio figura como 0.0 GB, lo que es coherente con una red tiny de política embebida en ONNX; no se publican parámetros, contexto ni cuantizaciones porque no aplican a este tipo de artefacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | red de política con inferencia ONNX Runtime; no se detalla tipo de red (probablemente MLP) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible; las acciones se emiten por paso de simulación en MuJoCo |
| Tipos de cuantización | no disponible; fichero ONNX (tamaño de repo 0.0 GB) |
| Idiomas soportados | no aplica (robótica, no texto) |
| Licencia | no disponible para este modelo; el trabajo de alexhegit que hereda es Apache-2.0, el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX; SHA-256 de la política `b7629f11b91cd2b5eed22119d3523c22d50656e7bff2fbebe7ad1d21324a56c6` |

## Arquitectura y entrenamiento

El modelo es el resultado de una búsqueda que reutiliza cinco políticas de "rating" publicadas previamente (de alinalabaz y jrubiosainz) y aprovecha la política `microduck-tug-cup8-a66-g66-centre` para el resto de combates, incluidos todos los de la copa. Esta última desciende a su vez de `rumezhak/microduck-tug-cup7-tug14-search-own`, que parte de `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste del autor.

El entrenamiento no se describe en términos de tokens, RLHF ni DPO (no aplica), sino de una búsqueda local de acciones: cada combate de rating parte de la mejor versión publicada, se modifican unas pocas acciones al final, se reproduce el combate con el código de la Arena y la modificación se mantiene si mejora la distancia. Las primeras 26 acciones de cada combate no se tocan.

Las métricas de los cinco seeds son 169,71931 cm (seed 1, +0,000197 cm sobre alinalabaz/tug-rating-v123), 169,23400 cm (seed 2, sin cambios), 170,02007 cm (seed 3, sin cambios), 170,33312 cm (seed 4, +0,021231 cm sobre alinalabaz/tug-rating-v157) y 169,32176 cm (seed 5, sin cambios). La media es 169,725653 cm. La evidencia se verificó en dos procesos Linux x86_64 independientes sobre el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, dando los mismos cinco resultados y el mismo rastro, según `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para un agente simulado en MuJoCo dentro del entorno Microduck Arena, tarea Tug of War.
- Fusión y mezcla de políticas heterogéneas (20 modelos base de distintos autores) mediante merge y búsqueda local.
- Replay determinista de combates: mismo conjunto de seeds, mismo rastro de acciones y mismas distancias en dos procesos independientes.
- Publicación de evidencia reproducible: SHA-256 de la política, fichero `NOTICE` con revisiones exactas de cada fuente y recibo de reproducción.
- Compatibilidad con el formato ONNX y con el pipeline `robotics` de Hugging Face.
- No soporta tool calling, razonamiento multi-paso, generación de texto, código, matemáticas ni visión.

## Casos de uso

- Investigación en fusión de políticas robóticas: usar este repositorio como referencia de cómo combinar veinte políticas base en un único agente ONNX y evaluar el resultado con búsqueda local sobre acciones.
- Benchmark de entornos de simulación: integrar el modelo en Microduck Arena como baseline para futuras entradas al concurso Tug of War y comparar distancias con la media de referencia de 169,725653 cm.
- Validación de infraestructura de reproducción: replicar los cinco seeds en numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 y comprobar que se obtiene el mismo `x86-replay-receipt.json` con la misma huella SHA-256.
- Auditoría de atribución y licencias en modelos fusionados: emplear el `NOTICE` y la cadena de base models para estudiar trazabilidad y cumplimiento en cadenas de merge con licencias mixtas.
- Educación en control basado en aprendizaje: usar la política como ejemplo mínimo de un pipeline de acciones discretas en MuJoCo para explicar el flujo observación-acción-evaluación en entornos simulados.
- Pruebas de compatibilidad ONNX: verificar que un runtime ONNX dado (por ejemplo, 1.24.x) produce acciones bit-exactas respecto a la referencia publicada, validando la versión del runtime antes de desplegarlo en otras tareas.

## Benchmarks y rendimiento

| Seed | Distancia (cm) | Origen | Contribución de esta búsqueda |
|---|---|---|---|
| 1 | 169,71931 | alinalabaz/tug-rating-v123 (169,71912) | +0,000197 cm |
| 2 | 169,23400 | jrubiosainz/tug-r806-21fea38e (169,23400) | sin cambios |
| 3 | 170,02007 | alinalabaz/tug-rating-v176 (170,02007) | sin cambios |
| 4 | 170,33312 | alinalabaz/tug-rating-v157 (170,31189) | +0,021231 cm |
| 5 | 169,32176 | alinalabaz/tug-rating-v150 (169,32176) | sin cambios |
| **Media** | **169,725653** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y los pesos son ONNX, por lo que cabe en CPU y GPU consumer sin requisitos significativos de memoria.
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime, funciona en cualquier CPU x86_64, GPU NVIDIA o entornos ROCm (la cadena de base models incluye `microduck-tug-rocm`).
- GPU consumer: sí cabe en cualquier GPU consumer; irrelevante en la práctica, dado que la inferencia es por paso de MuJoCo.
- Despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0 (entorno documentado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1228-b7629f11` | Política ONNX (merge + search) | Tug of War, 5 seeds de rating | Media 169,725653 cm | No disponible (fuente Apache-2.0 en alexhegit) | Repo público HF |
| `alinalabaz/microduck-tug-rating-v176` | Política ONNX base | Rating seed 3 | 170,02007 cm | No disponible | Repo público HF |
| `alinalabaz/microduck-tug-rating-v123` | Política ONNX base | Rating seed 1 | 169,71912 cm | No disponible | Repo público HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX base | Copa Tug 14 | No disponible | No disponible | Repo público HF |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX base | Tug of War | No disponible | No disponible | Repo público HF |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only. Not a controller for a real robot."; no debe emplearse en robótica física sin una adaptación y validación completas.
- Licencias mixtas y parciales: solo el trabajo de alexhegit declara Apache-2.0; el resto de fuentes dicen "no licence" y el autor no las ha relicenciado ni ha pedido permiso previo, según reconoce la model card.
- Mejoras marginales: las contribuciones de la búsqueda son de +0,000197 cm y +0,021231 cm sobre los modelos de partida, por lo que la ganancia frente a cada base puede quedar dentro del ruido de la simulación.
- Dependencia de versión: la reproducibilidad documentada se limita a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones pueden alterar los resultados.
- No es un modelo de lenguaje: no tiene parámetros de texto, idiomas, contexto conversacional ni cuantizaciones publicadas; no aplica para tareas de NLP.
- Tamaño de repositorio 0.0 GB: los pesos pueden no estar incluidos en el repositorio o ser extremadamente pequeños; no se aclara en la model card.
- Sin garantía de licencia para uso comercial: al no declarar licencia explícita y heredar fuentes sin licencia, no es posible aseverar uso comercial.
- Registro de participación: 0 descargas y 0 "likes" en el momento de la captura; es un artefacto de competición más que una herramienta madura.

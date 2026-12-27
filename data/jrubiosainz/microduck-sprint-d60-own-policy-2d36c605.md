# jrubiosainz/microduck-sprint-d60-own-policy-2d36c605

## Resumen

`microduck-sprint-d60-own-policy-2d36c605` es una entrada para la prueba de sprint de 2 metros de Microduck Arena, publicada por el usuario jrubiosainz. No es un modelo de lenguaje ni un controlador para un robot real: es una política de locomoción simulada que reproduce acciones grabadas sobre los cinco arranques oficiales del entorno, empaquetada como fichero ONNX bajo la librería `microduck` y con etiqueta de pipeline `robotics`.

El autor indica que las cinco trayectorias provienen de una política entrenada por él mismo mediante aprendizaje por refuerzo (PPO) en una réplica exacta del simulador de la Arena, partiendo de la red incluida en `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`. La red es más pequeña que la base (dos capas ocultas de 256 unidades) y observa altura, velocidad y distancia, magnitudes que la Arena no proporciona a las entradas; por ese motivo el fichero no contiene la política, sino una repetición de sus acciones.

Su relevancia es acotada: sirve como referencia reproducible de una política de sprint en simulación, con tiempos declarados de 0,770 s en cuatro semillas y 0,775 s en la quinta (media de 0,771 s). No hay datos de arquitectura de red, licencia, idiomas ni benchmarks fuera de esos tiempos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con dos capas ocultas de 256 unidades (política entrenada con PPO); el artefacto publicado es un fichero ONNX de repetición de acciones, no la política |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (las fuentes declaran no tener licencia) |
| Formato de pesos | ONNX |

Otros datos tecnicos declarados: pipeline `robotics`, librería `microduck`, modelo base `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (relación `finetune`), tamaño del repositorio 0,0 GB, SHA-256 de la política `2d36c605a9f828c69f9bd5bcbd3fc69c150a7f043bba63ef4b07bb4afacb5fdf`, y fichero de recibo `x86-replay-receipt.json`.

## Arquitectura y entrenamiento

La política subyacente es una red de dos capas ocultas de 256 unidades entrenada con PPO en una copia exacta del simulador de Microduck Arena, sobre los cinco arranques oficiales. El entrenamiento se hizo en dos fases: primero aprendió a caminar tomando como punto de partida la red de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, y después se optimizó para velocidad. La observación incluye altura, velocidad y distancia, además de las entradas propias del entorno.

El artefacto distribuido no es la política: como la Arena no entrega a las entradas la velocidad ni la altura que la red necesita, el fichero ONNX reproduce las acciones grabadas de la política sobre los cinco arranques. Posteriormente, una búsqueda propia del autor aceleró esas grabaciones, incluido el arranque. No se emplea ninguna carrera grabada por dafrost22. Los tiempos se midieron dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos tiempos y trazas.

## Capacidades

- Repetición de acciones grabadas de una política de sprint en los cinco arranques oficiales de Microduck Arena.
- Ejecución en simulación mediante ONNX Runtime y MuJoCo (runner 5 de la Arena).
- Comportamiento específico de sprint de 2 metros; no es un caminante general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación reproducible de una entrada de sprint: ejecutar el ONNX con el runner 5 de la Arena para verificar los tiempos declarados (0,770 s en semillas 1 a 4 y 0,775 s en la semilla 5) y compararlos con el recibo `x86-replay-receipt.json`.
- Referencia base para otros participantes de la Arena: usar esta entrada como punto de comparación de tiempos medios (0,771 s) frente a políticas propias.
- Análisis de trayectorias en simulación: inspeccionar las acciones reproducidas para estudiar la secuencia de arranque y sprint en MuJoCo.
- Validación de pipelines de inferencia ONNX: comprobar versiones de ONNX Runtime y MuJoCo frente a un artefacto con tiempos de referencia conocidos.
- Estudio de métodos de búsqueda sobre grabaciones: comparar cómo una búsqueda posterior sobre acciones grabadas reduce el tiempo de una política ya entrenada.
- Reproducción de resultados en entornos Linux x86_64: servir como caso de prueba de determinismo (mismos tiempos y trazas en dos ejecuciones).

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,770 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0,770 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0,770 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0,770 | Política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0,775 | Política propia, grabada y acelerada por búsqueda, arranque incluido |

Media: 0,771 s. Medición en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), dos ejecuciones con los mismos tiempos y trazas. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de repetición de acciones de una red de dos capas de 256 unidades, por lo que la huella esperada es mínima.
- GPU recomendadas: no se especifican; el autor reporta ejecución en Linux x86_64 con numpy, MuJoCo y ONNX Runtime, sin mencionar GPU.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, usando el runner 5 de Microduck Arena.
- Latencia y throughput: no disponibles; solo se reportan los tiempos de carrera por semilla (0,770 a 0,775 s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` | ONNX de repetición de acciones para sprint de 2 m | no disponible (red de 2x256 en la política) | no aplica | Media 0,771 s en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base de sprint en Microduck Arena | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Hugging Face (modelo base declarado) |
| `a1rb4Ck/microduck-heist` | Referencia citada por la idea de búsqueda por fila más cercana | no disponible | no aplica | no disponible | no disponible | Hugging Face (citado en créditos) |

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para un robot real.
- No es un caminante general: únicamente reproduce acciones en los cinco arranques oficiales.
- El fichero no contiene la política, sino las acciones grabadas; no puede generalizarse a otros escenarios ni reentrenarse a partir del artefacto.
- Licencia no disponible: las fuentes citadas declaran no tener licencia y el autor indica que no se relicencia trabajo ajeno; el uso comercial queda sin definir.
- Créditos y condiciones: se pide no copiar, editar ni empalmar las carreras grabadas por dafrost22; el `NOTICE` fija cada fuente a su revisión exacta.
- Riesgo de sobreajuste al entorno: el entrenamiento se hizo en una copia exacta del simulador y sobre los cinco arranques oficiales, por lo que la transferencia a variaciones del entorno no está demostrada.
- Dependencia de versiones concretas: los tiempos se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones o plataformas no están verificadas.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican a este tipo de artefacto, pero tampoco se documentan métricas de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia citada en créditos: https://huggingface.co/a1rb4Ck/microduck-heist
- Repositorio de la Arena y ficheros `CREDITS`, `NOTICE` y `x86-replay-receipt.json`: disponibles en el propio repositorio del modelo (enlaces directos no disponibles)

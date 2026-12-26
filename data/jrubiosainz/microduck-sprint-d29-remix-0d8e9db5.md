# jrubiosainz/microduck-sprint-d29-remix-0d8e9db5

## Resumen

microduck-sprint-d29-remix-0d8e9db5 es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, enmarcada dentro de Microduck Arena, una competición de locomotion en MuJoCo con la prueba de 2 m sprint. No es un controlador para un robot físico: reproduce acciones grabadas sobre los cinco puntos de salida oficiales de la prueba y no funciona como un caminante general. Su autor lo describe explícitamente como un "remix" de la política `rosscomp-shuffle-v2` de dafrost22, cuyo estilo de carrera, salida y zancada se conservan, añadiendo una búsqueda propia que mejora los tiempos en algunos seeds.

El modelo se distribuye con la librería `microduck` y formato ONNX, y su pipeline declarado es `robotics`. El repositorio tiene un tamaño de 0,0 GB en la ficha de Hugging Face, 0 descargas y 0 likes en el momento de la consulta, y se actualizó el 26 de diciembre de 2026. El resultado declarado es un tiempo medio de 0,778 s sobre los cinco starts oficiales, medido con el runner 5 de la Arena sobre Linux x86_64.

Es relevante como ejemplo de política de locomotion entrenada por refuerzo y fusionada en cadena (remix de remix), así como de la dificultad de trazabilidad de licencias en modelos comunitarios: el propio autor reconoce que las fuentes no declaran licencia y que no se pidió permiso a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para locomotion en simulación; arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (las fuentes no declaran licencia; el autor no relicencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política: no se indica número de capas, tamaño de la red, función de activación ni método de entrenamiento (PPO, SAC u otro). Lo que sí documenta es el proceso de composición: la política parte de `dafrost22/microduck-rosscomp-shuffle-v2`, una política autentrenada por su autor, y de `jrubiosainz/microduck-sprint-d28-5b9a2122`, la entrada anterior del propio jrubiosainz, y aplica sobre ellas una búsqueda propia ("our search") para reducir los tiempos de replay. La idea de búsqueda por vecino más cercano (nearest-row lookup) sigue la aproximación de a1rb4Ck/microduck-heist.

El resultado se evalúa con el runner 5 de la Microduck Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) sobre Linux x86_64, con dos mediciones que arrojan los mismos tiempos y la misma traza. No se documenta número de tokens de entrenamiento (no aplica), composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Ejecución de una política de locomotion en simulación MuJoCo para la prueba de 2 m sprint de Microduck Arena.
- Reproducción determinista de acciones grabadas en los cinco starts oficiales (replay de acciones, no control reactivo).
- Resultado declarado: tiempo medio de 0,778 s en los cinco starts, con 0,775 s en los seeds 1, 3 y 5, 0,780 s en el seed 4 y 0,785 s en el seed 2.
- Mejora declarada de 5 ms respecto a `rosscomp-shuffle-v2` en el seed 1 (0,775 s frente a 0,780 s) mediante búsqueda propia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No es un caminante general: la card indica explícitamente que no sirve como controlador para un robot real.

## Casos de uso

- Evaluación comparativa de políticas en competiciones simuladas: el modelo se carga con el runner de Microduck Arena sobre los cinco starts oficiales y se compara su tiempo medio frente a otras entradas del leaderboard, aprovechando que el replay es reproducible bit a bit con la misma traza.
- Reproducción de experimentos de fusión de políticas: al ser un remix documentado con créditos por seed, sirve como caso de estudio para analizar cómo una búsqueda sobre una política existente cambia (o no) el comportamiento en cada condición inicial.
- Verificación de pipelines de inferencia ONNX en robótica simulada: permite validar versiones de ONNX Runtime, MuJoCo y numpy en un entorno concreto (se cita numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y comprobar si se reproducen los tiempos del recibo `x86-replay-receipt.json`.
- Línea base para research de locomotion: investigadores que desarrollen nuevas políticas de sprint pueden usar el tiempo medio de 0,778 s como referencia de comparación en el problema de 2 m sprint en MuJoCo.
- Auditoría de trazabilidad de créditos y licencias: el repositorio incluye un fichero `NOTICE` con las revisiones exactas de cada fuente y un `CREDITS` con los autores, lo que lo convierte en un ejemplo práctico de cómo documentar un merge cuando las fuentes no declaran licencia.
- Integración en un harness de pruebas automatizadas de la Arena: el hash SHA-256 de la política (`0d8e9db5a48cb7538da94134c88ff69f29812694c34ef172138d5517cee578f8`) permite fijar la versión del artefacto en CI y detectar cambios accidentales en el binario ONNX.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los tiempos de la prueba de 2 m sprint en Microduck Arena, medidos con el runner 5 sobre Linux x86_64.

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,775 | base `rosscomp-shuffle-v2` de dafrost22 (0,780 s), mejorado 5 ms por búsqueda propia |
| 2 | 0,785 | `sprint-d28-5b9a2122` de jrubiosainz, sin cambios |
| 3 | 0,775 | base `rosscomp-shuffle-v2`, mismo tiempo, modificado por búsqueda propia |
| 4 | 0,780 | base `rosscomp-shuffle-v2`, mismo tiempo, modificado por búsqueda propia |
| 5 | 0,775 | base `rosscomp-shuffle-v2`, mismo tiempo, modificado por búsqueda propia |

| Métrica | Valor |
|---|---|
| Tiempo medio (5 starts) | 0,778 s |
| Número de mediciones | 2, con los mismos tiempos y la misma traza |
| Entorno | Linux x86_64, runner 5, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |
| SHA-256 de la política | `0d8e9db5a48cb7538da94134c88ff69f29812694c34ef172138d5517cee578f8` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo aparece como 0,0 GB, lo que sugiere un artefacto ONNX de tamaño muy reducido, pero no se indica el número de parámetros.
- GPU recomendadas: no disponible; no aparece mención a GPU en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante ONNX Runtime (versión citada: 1.24.4) dentro del runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: los tiempos publicados corresponden a la prueba de 2 m sprint (0,778 s de media), no a métricas de latencia de inferencia. No se proporciona throughput.
- Entorno de ejecución validado: Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en prueba | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| microduck-sprint-d29-remix-0d8e9db5 (este) | Política ONNX, locomotion simulada | Media 0,778 s en 5 starts (2 m sprint) | no disponible (fuentes sin licencia declarada) | Hugging Face, 0 descargas | Remix de dos políticas, con búsqueda propia |
| dafrost22/microduck-rosscomp-shuffle-v2 | Política, locomotion simulada | 0,780 s en seed 1 (según la card de este modelo) | no disponible | Hugging Face | Autor del estilo de carrera y la zancada base |
| jrubiosainz/microduck-sprint-d28-5b9a2122 | Política, locomotion simulada | 0,785 s en seed 2 (según la card de este modelo) | no disponible | Hugging Face | Entrada anterior del mismo autor |
| a1rb4Ck/microduck-heist | Política (referencia metodológica) | no disponible | no disponible | Hugging Face | Inspiración para la búsqueda por vecino más cercano |

Los datos de los tres modelos comparables provienen exclusivamente de la model card de este repositorio; no se dispone de comparativas independientes ni del leaderboard completo de la Arena.

## Limitaciones y advertencias

- Solo simulación: la card advierte que no es un controlador para un robot real y que no es un caminante general.
- Replay, no generalización: reproduce acciones grabadas en los cinco starts oficiales; no se ha validado su comportamiento en otras condiciones iniciales o perturbaciones.
- Licencias sin definir: los modelos fuente no declaran licencia, el autor no relicencia su trabajo y reconoce explícitamente que no pidió permiso a los autores antes de publicar la entrada. Cualquier uso comercial debería resolverse primero con los autores originales.
- Créditos y atribución: el autor pide que los remixes referencien el original y lleven "-remix" en el nombre; conviene respetar esa convención y revisar los ficheros `CREDITS` y `NOTICE` antes de reutilizar el modelo.
- Trazabilidad metodológica limitada: la card no describe la arquitectura de la red, el proceso de entrenamiento ni los detalles del algoritmo de búsqueda; las mejoras de 5 ms solo se reportan en el seed 1.
- Evaluación reducida: solo hay dos mediciones en un único entorno (Linux x86_64) y no se reportan resultados en otros sistemas operativos, arquitecturas o versiones de las dependencias.
- Ausencia de datos de sesgo y alucinación: no aplica en el sentido habitual de los modelos de lenguaje, pero tampoco se documentan análisis de robustez de la política.
- Popularidad nula en la fecha de consulta (0 descargas, 0 likes), por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d29-remix-0d8e9db5
- Modelo base 1: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v2
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sprint-d28-5b9a2122
- Referencia metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la card: `x86-replay-receipt.json`, `CREDITS`, `NOTICE` (en el repositorio del modelo; no se proporcionan URL directas en la información disponible)

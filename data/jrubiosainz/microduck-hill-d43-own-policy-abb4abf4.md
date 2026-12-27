# jrubiosainz/microduck-hill-d43-own-policy-abb4abf4

## Resumen

`microduck-hill-d43-own-policy-abb4abf4` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` (con el aviso de que el autor real no aparece identificado en los metadatos) como entrada para la competición Microduck Arena 1.5 m Hill Climb. El modelo es un fine-tune de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` y se entrenó con refuerzo (PPO) en una réplica exacta del simulador de la Arena, partiendo de las cinco salidas oficiales.

La red es pequeña: dos capas ocultas de 256 unidades, con observaciones ampliadas que incluyen altura, velocidad y distancia. El fichero publicado no contiene la política, sino una reproducción de las acciones grabadas sobre las cinco salidas oficiales, aceleradas mediante una búsqueda propia. Resultado: 0,700 s de media.

Es relevante porque el repositorio no aporta un modelo de propósito general, sino un artefacto de competición presentado como ONNX y con licencia no declarada. No sirve como controlador de un robot físico, y el propio autor lo advierte en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política, dos capas ocultas de 256 unidades (perceptrón multicapa); inferencia exportada a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (no aplica: entrada de observaciones de estado, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, sin texto) |
| Licencia | No disponible (las fuentes citadas no declaran licencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es un MLP pequeño con dos capas ocultas de 256 neuronas que consume observaciones del simulador, ampliadas con altura, velocidad y distancia. El entrenamiento se realizó con refuerzo, concretamente PPO, en una copia exacta del entorno de la Arena. El proceso tuvo tres fases descritas por el autor: primero aprender a caminar a partir de la red de `dafrost22` (cuya model card invita a continuar el entrenamiento), después optimizar velocidad en el Sprint llano de 2 m, y finalmente afrontar pendientes de 4, 6, 7 y 8 grados, correspondiendo estos últimos al evento.

El artefacto publicado no es la política: el fichero reenvía acciones grabadas sobre las cinco salidas oficiales porque la política original necesita velocidad y altura que la Arena no facilita a las entradas. Posteriormente, una búsqueda propia del autor aceleró esas trayectorias, incluido el arranque. El autor indica que no se usa ninguna grabación de carreras de `dafrost22`, cuyo README prohíbe copiar, editar o empalmar sus trayectorias. La idea del vecino más cercano procede de `a1rb4Ck/microduck-heist`.

## Capacidades

- Ejecución de una trayectoria de control reproducida en las cinco salidas oficiales del Microduck Arena 1.5 m Hill Climb.
- Caminata y sprint en llano modelados en la política original (2 m Sprint).
- Ascenso de pendientes de 4, 6, 7 y 8 grados en simulación.
- Entrada ampliada con altura, velocidad y distancia en la red original.
- Exportación a ONNX para reproducción con ONNX Runtime.
- Sin tool calling, sin función de agente, sin capacidades multilingües mixtas ni modo de razonamiento textual.

## Casos de uso

- Evaluación de políticas en competición simulada: ejecutar el ONNX con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para reproducir los tiempos de 0,690–0,705 s sobre las cinco salidas.
- Investigación sobre PPO aplicado a locomoción de robots simples: el autor documenta una receta de tres fases (caminar, sprint, pendientes) reutilizable como línea base.
- Estudio de reproducción determinista en simulación: el repositorio incluye `x86-replay-receipt.json` y el SHA-256 de la política (`abb4abf4ed01e51c5696c06566fbea72ac6afc4fe18f2f4387df62b5abc37285`), útil como prueba de reproducibilidad.
- Comparación de estrategias de búsqueda sobre trayectorias grabadas: la técnica de aceleración post-entrenamiento que aplica el autor puede contrastarse con otras.
- Didáctica sobre MLP pequeños en robótica: dos capas de 256 unidades sirven como ejemplo mínimo de arquitectura de política.
- Benchmarks de frameworks de inferencia ONNX en CPU: los tiempos declarados en Linux x86_64 permiten medir la latencia del runtime con cargas ligeras.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) |
|---|---:|
| 1 | 0,700 |
| 2 | 0,705 |
| 3 | 0,690 |
| 4 | 0,705 |
| 5 | 0,700 |
| Media | 0,700 |

Medición realizada dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con los mismos tiempos y trazas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio indica 0,0 GB de tamaño, coherente con un fichero ONNX muy pequeño de una red de dos capas de 256 unidades.
- GPU recomendada: no disponible; la medición del autor se hizo en CPU (x86_64).
- Cabe en cualquier GPU de consumo y también en CPU, dado el tamaño de la red.
- Despliegue: ONNX Runtime; el runner de la Arena 5 usa numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible más allá de la duración total de la carrera (0,700 s de media).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d43-own-policy-abb4abf4` | No disponible (2×256 ocultas) | No aplica | 0,700 s de media en 5 salidas | No disponible | Hugging Face (0 descargas, 0 likes) |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso solo en simulación: el autor declara explícitamente que no es un controlador para un robot físico.
- El fichero no contiene la política, sino acciones grabadas reproducidas sobre las cinco salidas oficiales; no es un caminante general.
- La política original necesita velocidad y altura que la Arena no proporciona a las entradas, por lo que no se incluye en el artefacto.
- Licencia no declarada; los autores de las fuentes no han licenciado su trabajo y nada se relicencia aquí. Riesgo legal para uso comercial.
- El README pide que se abra una discusión si algún autor se opone a la reutilización.
- No hay datos de sesgos, alucinación ni evaluación multilingüe porque no son aplicables a un modelo de control.
- Entrada creada y actualizada el 27 de diciembre de 2026, con 0 descargas y 0 likes: sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d43-own-policy-abb4abf4
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Repositorio referenciado por la idea de búsqueda: https://huggingface.co/a1rb4Ck/microduck-heist
- Paper, blog o demo adicional: no disponible.

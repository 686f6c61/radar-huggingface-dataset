# jrubiosainz/microduck-tug-r993-8138dca5

## Resumen

`jrubiosainz/microduck-tug-r993-8138dca5`, publicado como "tug-r993 search remix", es una política de control para la prueba de Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje generativo: es una política neuronal orientada a robótica (`pipeline_tag: robotics`) empaquetada en formato ONNX y ejecutable con la librería `microduck`, entrenada para maximizar la distancia recorrida en centímetros dentro del simulador de dicha arena.

La ficha corresponde a un remix por búsqueda local sobre políticas ya publicadas: cada ronda de rating parte de la mejor ronda publicada para esa semilla y añade una búsqueda propia que modifica unas pocas acciones cerca del final de la ronda, reejecutándola con el código de la Arena y manteniendo el cambio solo si mejora la puntuación. Las cinco semillas de rating alcanzan 169.71931, 169.23400, 170.01632, 170.30874 y 169.32176 cm, con una media de 169.720027 cm.

El modelo es relevante únicamente como referencia de estado del arte en la competición simulada, no como controlador desplegable en hardware real. El propio autor indica explícitamente que es "simulation only" y que no debe usarse como controlador de un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal empaquetada en ONNX; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (política de control por episodio, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico); no disponibles |
| Licencia | No disponible para este repositorio; los orígenes presentan licencias variadas (algunos sin licencia declarada, `alexhegit` Apache-2.0) |
| Formato de pesos | ONNX (según tags y librería `microduck`) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna de la política: se conoce que el artefacto exportado es ONNX y que se ejecuta con la librería `microduck` sobre el simulador MuJoCo 3.10.0 con ONNX Runtime 1.24.4 y numpy 2.4.1. No se especifican número de capas, dimensiones de entrada/salida, función de activación ni datos de entrenamiento (número de episodios, composición del dataset o uso de refuerzo).

Sí se documenta el procedimiento de construcción: es un merge (`base_model_relation: merge`) sobre 20 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit y el propio autor). Para las rondas de rating, cada episodio arranca de la mejor ronda publicada para esa semilla y se aplica una búsqueda que altera unas pocas acciones en la parte final; el cambio se valida reejecutando en el código de la Arena y se conserva solo si la métrica mejora. Las 26 primeras acciones de cada ronda no se modifican. Para el resto de rondas (incluidas las de copa) se usa la red de `microduck-tug-cup8-a66-g66-centre`, que deriva de un ajuste fino encadenado.

## Capacidades

- Control de política para la tarea de Tug of War en la Microduck Arena (entorno simulado MuJoCo).
- Toma de decisiones por episodio orientada a maximizar la distancia en centímetros recorrida, con métricas por semilla documentadas.
- Búsqueda local sobre planes de acción heredados de políticas anteriores (refinamiento de las acciones finales).
- Integración con la librería `microduck` y exportación ONNX.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- No constan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Elaboración de tablas de clasificación de la Microduck Arena: sirve como entrada reproducible para el ranking Tug of War, ya que cada resultado va acompañado de semilla, centímetros y procedencia.
- Investigación en optimización de políticas pequeñas: el procedimiento de búsqueda local sobre acciones finales es directamente aplicable para medir cuánto margen hay en refinar políticas ya publicadas.
- Validación de pipelines de evaluación en simulación: la evidencia con dos replays independientes permite usar este repositorio como caso de prueba de determinismo en MuJoCo + ONNX Runtime.
- Comparación de fusiones de modelos (merges): con 20 modelos base documentados y trazabilidad de revisiones, es útil para estudiar cómo se compone una política mediante merge de checkpoints ajenos.
- Reproducción de experimentos con trazabilidad de licencias: el `NOTICE` con revisiones exactas y el texto Apache-2.0 incluido permiten auditar el linaje de las políticas.
- Aprendizaje didáctico sobre evaluación en entornos simulados: muestra cómo separar explícitamente simulación y hardware real y los límites de una política entrenada solo en arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son las puntuaciones de las rondas de rating en la Arena, que se resumen a continuación:

| Ronda de rating | Resultado (cm) | Origen y mejora declarada |
|---|---|---|
| Seed 1 | 169.71931 | Parte de `alinalabaz/tug-rating-v123` (169.71912 cm); añade 0.000197 cm |
| Seed 2 | 169.23400 | Parte de `alinalabaz/tug-rating-v66` (169.13251 cm); añade 0.101489 cm |
| Seed 3 | 170.01632 | Parte de `alinalabaz/tug-rating-v152` (170.01632 cm); sin cambios |
| Seed 4 | 170.30874 | Parte de `alinalabaz/tug-rating-v116` (169.47455 cm); añade 0.834191 cm |
| Seed 5 | 169.32176 | Parte de `alinalabaz/tug-rating-v150` (169.32176 cm); sin cambios |
| Media | 169.720027 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB en el momento de la consulta, por lo que la política parece de escala reducida y compatible con CPU.
- GPU recomendadas: no disponibles; la evidencia publicada se obtuvo ejecutando ONNX Runtime en Linux x86_64 (runner de la Arena), sin necesidad de GPU documentada.
- Capacidad en GPU de consumo: no disponible; el formato ONNX y la ausencia de dependencias de CUDA en el procedimiento de replay sugieren que se ejecuta sin acelerador dedicado, aunque no se declara oficialmente.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, tal y como se usó en el replay del autor. No constan soportes de vLLM, llama.cpp, Ollama ni TGI, por no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r993-8138dca5` | Política ONNX (remix por búsqueda) | Media 169.720027 cm en las cinco semillas de rating | No disponible para este repo; fuentes con licencias variadas | Hugging Face (0 descargas, 0 likes en la fecha de creación) |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (ajuste fino de una política de rumezhak) | No disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v152` | Política ONNX | 170.01632 cm en su ronda (Seed 3) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política ONNX | 169.71912 cm en su ronda (Seed 1) | No disponible | Hugging Face |

Nota: el repositorio declara 20 modelos base de los que deriva por merge; no se dispone de datos de benchmarks estandarizados para comparar rendimiento general, tan solo los resultados de la Arena.

## Limitaciones y advertencias

- Solo simulación: el autor indica de forma explícita que no es un controlador para un robot real.
- Sesgo de evaluación: todas las métricas son puntuaciones en la Arena; no constan validaciones en entornos distintos ni en hardware físico.
- Margen de mejora reducido: en tres de las cinco semillas (Seed 1, 3 y 5) las mejoras son de 0.000197 cm o nulas, lo que sugiere que la política parte de un punto muy cercano al techo de los episodios conocidos.
- Riesgo de sobreajuste a las semillas evaluadas: la búsqueda está ajustada a cinco rondas de rating concretas; no hay evidencia de generalización a semillas nuevas.
- Restricciones de licencia: la ficha no declara licencia para este repositorio; el `NOTICE` señala que la mayoría de las fuentes no declaran licencia, que `alexhegit` es Apache-2.0 y que no se ha pedido permiso a los autores. El autor invita a abrir una discusión si algún autor objeta. Uso comercial no claro.
- Trazabilidad incompleta de artefactos: aunque la evidencia y las revisiones de origen están documentadas, no se detallan la arquitectura, los parámetros ni los datos de entrenamiento.
- Formato fuertemente acoplado al entorno: la política depende del código de la Arena, de MuJoCo 3.10.0 y de ONNX Runtime 1.24.4 para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r993-8138dca5
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base: https://huggingface.co/alinalabaz/microduck-tug-rating-v152
- Política base: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm

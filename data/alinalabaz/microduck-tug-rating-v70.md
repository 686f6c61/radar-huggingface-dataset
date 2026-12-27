# alinalabaz/microduck-tug-rating-v70

## Resumen

`alinalabaz/microduck-tug-rating-v70` es una política de control para robótica simulada, publicada en formato ONNX y orientada exclusivamente al entorno de simulación Microduck Arena (prueba de Tug of War). El modelo procede de un autor individual (`alinalabaz`) y representa una actualización diaria de una larga cadena de refinamientos: la red subyacente es la misma que la de `tug-rating-v69` y deriva, mediante siete ejecuciones encadenadas de ajuste fino con aprendizaje por refuerzo, de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez reajustó la última capa de un modelo de `DenRakEiw`.

El artefacto combina dos mecanismos en un único fichero ONNX: una red neuronal de 61 observaciones de entrada y 14 acciones de salida, y cinco "cintas" de acciones en lazo abierto correspondientes a los cinco combates de rating (semillas 1 a 5). La política detecta el inicio de un combate de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. En cualquier otro combate (incluidos todos los de copa) actúa la red ajustada por refuerzo desde el primer paso.

Su relevancia es acotada y muy específica: sirve para competiciones y diagnóstico del banco de pruebas Microduck Arena, no para control de robots reales. La model card lo declara explícitamente ("Simulation only", "Not a controller for a real robot"). El repo tiene un tamaño declarado de 0,0 GB, sin datos públicos de descargas y con una licencia no especificada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato ONNX (61 observaciones de entrada, 14 acciones de salida); arquitectura interna confinada a cuatro capas según la model card; número de capas y dimensionalidad no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control paso a paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX sin cuantización declarada) |
| Idiomas soportados | No disponibles (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política de control para un agente simulado en el entorno Microduck Tug of War. La red tiene la misma forma que su punto de partida `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`): 61 observaciones como entrada y 14 acciones como salida. Alrededor de la red se implementa un mecanismo de reconocimiento y reproducción de cintas: si la observación inicial corresponde a la pose de salida de uno de los cinco combates de rating, el modelo emite la acción siguiente de la cinta registrada, indexada por la acción previa. Este modo de lazo abierto no actúa en combates de copa, que parten de una semilla aleatoria secreta.

El entrenamiento de la parte reactiva se basa en siete ejecuciones sucesivas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa (cup field), partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. El ajuste modificó las cuatro capas de la red con cambios de peso inferiores a 0,09 en todos los casos, y dejó intacto el normalizador de observaciones. Las cintas de rating provienen de bouts publicados por `jrubiosainz` (concretamente `tug-r327-9bb9c7ab@b82f3094` y `tug-r134-d7d8e28d@7791fff0`), mejorados posteriormente mediante búsqueda local del autor, con ganancias declaradas entre 0,00000 y 0,00003 cm por cinta.

## Capacidades

- Control basado en observaciones continuas de 61 dimensiones y salida de 14 acciones, propio de tareas de manipulación/agarre simulado (Tug of War).
- Detección del tipo de combate a partir de la pose inicial: identifica los cinco combates de rating y reproduce las cintas registradas; en el resto de combates recurre a la red neuronal.
- Reproducción en lazo abierto de cintas de acción grabadas, indexadas por la acción previa.
- Política reactiva ajustada por refuerzo sobre el campo de competición "copa".
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; no es un modelo de lenguaje.
- Rendimiento en rating declarado: 169,011468 cm (frente a 169,011383 cm de su `tug-rating-v69` y 169,011463 cm del líder de referencia en el momento de construcción).

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como participante en los combates de la arena para medir clasificación y distancia de arrastre frente a otras políticas del repositorio.
- Reproducción de combates de rating: al reconocer la pose de inicio y reproducir su cinta, permite reproducir de forma determinista los cinco bouts de rating con las distancias declaradas (169,07259 cm, 169,13284 cm, 168,82384 cm y 169,47002 cm en las semillas registradas).
- Integración como participante en ligas y torneos de la arena de Tug of War, cargando el fichero ONNX en el espacio de la arena.
- Diagnóstico y depuración de políticas: comparar las cintas grabadas con la política reactiva permite aislar si un comportamiento proviene de la red ajustada o de una cinta heredada.
- Punto de partida para nuevos remixes: el modelo documenta explícitamente de qué revisiones y ejecuciones procede, por lo que sirve como base trazable para nuevos ajustes por refuerzo.
- Validación de pipelines de inferencia ONNX en entornos robóticos simulados, por ejemplo para comprobar compatibilidad con runtimes ONNX y la librería `microduck` en un flujo de competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica numérica reportada es la puntuación de rating en Tug of War (distancia de arrastre en centímetros):

| Metrica | Valor |
|---|---|
| Rating global | 169,011468 cm |
| `alinalabaz/tug-rating-v69` (referencia propia) | 169,011383 cm |
| `jrubiosainz/tug-r327 search remix` (líder al construir) | 169,011463 cm |
| Cinta de rating, semilla 1 | 169,07259 cm |
| Cinta de rating, semilla 2 | 169,13284 cm |
| Cinta de rating, semilla 3 | 168,82384 cm |
| Cinta de rating, semilla 4 | 169,47002 cm |
| Cinta de rating, semilla 5 | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible; el repo declara 0,0 GB de tamaño, lo que sugiere un fichero ONNX de pocos megas o menos. Una política de 61 entradas por 14 salidas cabe con holgura en cualquier dispositivo.
- GPU recomendadas: no disponibles ni necesarias; la inferencia es de muy baja carga y puede ejecutarse en CPU.
- Cabe en GPU de consumo (y previsiblemente en CPU) por el tamaño declarado del artefacto.
- Opciones de despliegue: el modelo se distribuye en ONNX y se integra mediante la librería `microduck`, a través del espacio `pollen-robotics/microduck-arena`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v70` | Política ONNX (Tug of War) | No disponible | No aplica | 169,011468 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v69` | Política ONNX (Tug of War) | No disponible | No aplica | 169,011383 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r327-9bb9c7ab` | Política ONNX (Tug of War) | No disponible | No aplica | 169,011463 cm (remix) | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (Tug of War) | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que el modelo no es un controlador para un robot real.
- Riesgo de sobreajuste a los cinco combates de rating: el modo cinta reproduce acciones grabadas en lazo abierto y no reacciona a perturbaciones del entorno.
- En combates de copa, donde la semilla es aleatoria y las cintas no se activan, el comportamiento depende íntegramente de la red ajustada, por lo que el rendimiento puede diferir de la puntuación de rating.
- Licencia no especificada: no se puede asumir uso comercial ni redistribución sin contacto con el autor.
- Idiomas y sesgos: no aplica contenido lingüístico; los sesgos no están documentados.
- Trazabilidad y reproducibilidad parciales: muchas revisiones base están referenciadas por identificadores de commit y ejecución; no todos los enlaces de los bouts de las semillas 1 a 5 constan completos en la información disponible.
- Es una actualización diaria con cambios muy pequeños en la métrica (mejoras de 0,0000 a 0,0001 cm), por lo que la comparación con la versión anterior puede estar dentro del ruido del simulador.
- No se documentan tiempos de inferencia ni condiciones de hardware de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v70
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida reactivo: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Fuente de cintas de rating (autor `jrubiosainz`): https://huggingface.co/jrubiosainz/microduck-tug-r327-9bb9c7ab y https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Modelo previo del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Paper, blog o repositorio adicionales: no disponibles.

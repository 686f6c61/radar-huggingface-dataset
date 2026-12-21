# cagataydev/microduck-arena-mooring

## Resumen

Mooring es una política de control para robótica (pipeline `robotics`) desarrollada por el usuario cagataydev dentro del entorno de simulación MicroDuck Arena, en la modalidad de juego "tug of war". No es un modelo de lenguaje: es un controlador entrenado específicamente para una tarea motora de tracción, exportado en formato ONNX y distribuido a través de un repositorio de Hugging Face con librería `microduck`. El modelo ejecuta una estrategia de tirón rápido con un cambio de postura cronometrado cuando el oponente se aproxima al foso, y compite siempre contra el oponente congelado T20-500 de Pollen Robotics.

La relevancia del modelo es acotada pero concreta: se trata de un especialista de simulación con resultados medidos y reproducibles (165,739 cm y 5/5 victorias por foso en los cinco arranques estándar de la Arena), acompañado de un protocolo de validación detallado en Linux y Apple silicon. El repositorio incluye la política ONNX, un manifiesto, datos de evaluación y sumas de comprobación, lo que facilita la auditoría del resultado.

El tamaño del repositorio es de 0,0 GB según los metadatos de Hugging Face, lo que indica que el artefacto es muy pequeño (una política compacta, no una red neuronal de gran escala). No se dispone de información sobre arquitectura interna, número de parámetros, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada en ONNX; la model card solo describe una red añadida con características coseno y regresión ridge por fase) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal convencional, sino una política de control entrenada para la tarea de tug of war en MicroDuck Arena. El entrenamiento parte de controladores previos del mismo autor (Hammer, Snapback, Capstan, Anchor, Winch y Windlass) y del oponente de referencia T20-500 de Pollen Robotics. La búsqueda de la política final se realizó comparando alternativas desde estados físicos comunes, con repetición de cada movimiento seleccionado desde un reinicio ordinario contra el oponente congelado. De las cinco secuencias de movimiento finales, tres se seleccionaron variando el último paso y el colapso del pato de referencia, y dos aprendiendo empujes coordinados de ambas patas con contrarrotación.

El componente aprendido es una red añadida que recibe velocidad angular, orientación, posición y velocidad de las articulaciones, y utiliza el comando previo de giro de cuello como fase. En cada fase se aplica regresión ridge para mapear 288 características coseno a correcciones en incrementos de 1/2048 de un comando articular. La salida acotada se eleva a la quinta potencia para suprimir correcciones débiles en posturas no familiares. El controlador no recibe semilla, lado de la arena, estado del oponente ni información del árbitro. Se recogió una demostración por cada uno de los cinco arranques estándar y 80 ejemplos aleatorizados adicionales de la respuesta habitual de Capstan.

## Capacidades

- Control motor especializado en la modalidad tug of war de MicroDuck Arena.
- Ejecución de una estrategia de tirón rápido con cambio de postura cronometrado ante la aproximación del oponente al foso.
- Ganancia de terreno medida en centímetros (165,739 cm en los cinco arranques estándar; 35,02 cm en los últimos 400 ms, de los cuales 12,76 cm en los últimos 100 ms).
- Comportamiento determinista por fase: la red añadida aplica correcciones articulares según el comando previo de giro de cuello.
- No recibe información del oponente, del árbitro ni del lado de la arena, por lo que la política es ciega al contexto de combate.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas de control en simulación: el modelo sirve como referencia reproducible para comparar controladores en la tarea de tug of war, ya que el repositorio incluye `evaluation.json`, `official.json`, `manifest.json` y `SHA256SUMS` para auditar cada resultado.
- Investigación en transferencia sim-a-real: la model card documenta pruebas en Linux y Apple silicon (256 combates en Linux con 255 victorias y 254 por foso, 0 fallos; 64 combates nuevos en ARM con 63 victorias y 62 por foso), lo que permite estudiar la robustez entre plataformas antes de plantear hardware.
- Benchmarking de controladores rivales: al competir siempre contra el oponente congelado T20-500, Mooring actúa como línea base fija para medir la mejora de nuevas políticas en los cinco arranques estándar.
- Estudio de estrategias de empuje coordinado: la descripción del entrenamiento (empuje con ambas patas y contrarrotación, ajuste del último paso del oponente) permite replicar y analizar técnicas de búsqueda de movimiento en entornos físicos simulados.
- Validación de pipelines de exportación ONNX: el modelo se exporta a ONNX y se recarga en el runner de Linux, con una diferencia medida de +0,066 cm frente a Windlass en los arranques estándar, lo que lo convierte en un caso de prueba para verificar la fidelidad de la exportación.
- Docencia y divulgación en robótica simulada: el repositorio incluye vídeos de la simulación (`preview.mp4`, `replay.mp4`), un póster y un fichero `film.json`, útiles para explicar conceptos de control motor y evaluación en competiciones simuladas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Resultado oficial en la Arena | 165,739 cm, 5/5 victorias por foso |
| Arranques estándar en Linux | 165,739 cm en los cinco arranques, todos por foso |
| Validación separada | 62/64 victorias por foso, media de 144,014 cm |
| Arranques estándar en ARM | +165,372 cm |
| 64 combates nuevos en ARM | 63 victorias, 62 por foso, 0 fallos |
| 256 combates adicionales en Linux | 255 victorias, 254 por foso, 0 fallos |
| Media en los 256 combates Linux | +148,034 cm frente a +147,725 cm de Windlass |
| Intervalo bootstrap al 95 % (diferencia frente a Windlass) | De -1,386 a +2,040 cm |
| Ganancia en los últimos 400 ms | 35,02 cm (12,76 cm en los últimos 100 ms) |
| Diferencia tras recargar el ONNX frente a Windlass | +0,066 cm |
| Separación máxima cuello-anclaje de cuerda | 11,76 mm (el juez rechaza huecos superiores a 50 mm) |
| Combates adicionales ganados | 13 de 13 |
| Panel de 48 combates para elegir la exportación | No se detalla el resultado agregado |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el artefacto es una política ONNX compacta, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles. El modelo se ha ejecutado en Linux y en Apple silicon (ARM), sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no se documenta, pero por el tamaño del artefacto (0,0 GB) es razonable esperar ejecución en CPU y en GPU de consumo; no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: el modelo se distribuye como `policy.onnx` y se ejecuta con la librería `microduck` y el entorno de MicroDuck Arena de Pollen Robotics. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La model card reporta métricas de distancia y de victorias, no de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en arranques estándar | Combates adicionales | Licencia |
|---|---|---|---|---|
| Mooring | Política ONNX para tug of war | 165,739 cm (5/5 por foso) | 255/256 en Linux; 63/64 en ARM | No disponible |
| Windlass | Política ONNX del mismo autor | Referencia de comparación: +147,725 cm de media en los 256 combates Linux | No disponible | No disponible |
| T20-500 (Pollen Robotics) | Oponente congelado de referencia | No disponible | No disponible | No disponible |

Otras políticas del mismo autor citadas en la model card (Hammer, Snapback, Capstan, Anchor, Winch) se usaron como punto de partida del entrenamiento, pero no se ofrecen resultados comparativos detallados de cada una en la información disponible.

## Limitaciones y advertencias

- Especialista de simulación: el modelo está entrenado y evaluado únicamente en el simulador MicroDuck Arena. La model card indica explícitamente que no se ha probado en hardware.
- Sobreajuste a los arranques de entrenamiento: los cinco arranques puntuados se usaron para el entrenamiento, por lo que el resultado estándar mide rendimiento en esos mismos arranques y no transferencia. Las pruebas de transferencia son los paneles separados (62/64 y 63/64 por foso).
- El simulador puede contar una victoria aunque el pato esté tumbado sobre su plataforma; el movimiento incluye inclinaciones extremas y contacto con el suelo, lo que puede no ser válido en un robot físico.
- Dependencia de un oponente concreto: todas las evaluaciones se realizan contra el oponente congelado T20-500. El comportamiento frente a otros oponentes no está documentado.
- El controlador no recibe información del oponente, del árbitro ni del lado de la arena, lo que limita su adaptabilidad a condiciones distintas de las entrenadas.
- La diferencia frente a Windlass es pequeña y el intervalo bootstrap al 95 % incluye el cero (-1,386 a +2,040 cm), por lo que la superioridad estadística no está establecida.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del artefacto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje; estos apartados no aplican.
- Los metadatos indican 0 descargas y 0 likes, y el repositorio fue creado el 2026-12-21, por lo que no hay evidencia de adopción externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-mooring
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/official.json
- Sumas de comprobación: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/SHA256SUMS
- Resultado en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSQ85H56RG4NX185DA
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-mooring/tree/18a10677cb58eb0e139969ad6028290a5727f965
- Retransmisión: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/replay.mp4
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/media/preview.mp4
- Póster: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/poster.png
- Detalles del vídeo: https://huggingface.co/cagataydev/microduck-arena-mooring/blob/main/film.json
- Desafío de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Oponente T20-500: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Política Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer/blob/e001c3f2055c7cfaea35af248b058c048f8afb79/policy.onnx
- Política Snapback: https://huggingface.co/cagataydev/microduck-arena-snapback/blob/639b20fc7134bad651c135df75756faa191f59d4/policy.onnx
- Política Capstan: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/5261298b4a02efb3b96890514640f62dffa20384/policy.onnx
- Política Anchor: https://huggingface.co/cagataydev/microduck-arena-anchor/blob/aea091ab324a46f86d257f7cb0ef2c3465cb29aa/policy.onnx
- Política Winch: https://huggingface.co/cagataydev/microduck-arena-winch/blob/ad1cdcdcf0db5f4345870d682d99b6e83e729586/policy.onnx
- Política Windlass: https://huggingface.co/cagataydev/microduck-arena-windlass

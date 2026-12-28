# alinalabaz/microduck-tug-rating-v175

## Resumen

`alinalabaz/microduck-tug-rating-v175` es una política neuronal para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica mantenido por Pollen Robotics. Lo publica el usuario de Hugging Face alinalabaz como entrada para dicha competición, con fecha de actualización del 28 de diciembre de 2026. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte explícitamente que es solo simulación y que no debe usarse como controlador de un robot real.

El modelo se genera mediante un proceso de remezcla y búsqueda local sobre una cadena de políticas anteriores. La puntuación de rating declarada es de 169,723966 cm, obtenida a partir de cinco bouts de rating cuyos orígenes proceden de políticas publicadas por jrubiosainz. Para los bouts de copa, la red subyacente es idéntica a la de `tug-rating-v174`.

Su relevancia es acotada pero concreta: documenta el estado del arte interno de una competición de robótica simulada y muestra una práctica de ingeniería de políticas mediante merge iterativo y búsqueda local, con ganancias marginales medidas en centésimas de milímetro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX; no se detalla la topología) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna de la red. Los metadatos indican que los pesos se distribuyen en formato ONNX bajo la librería `microduck` y con el pipeline `robotics`. La model card describe el proceso de construcción, no la estructura: la política de bouts de copa es una red afinada mediante aprendizaje por refuerzo contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak.

Los cinco bouts de rating parten de bouts publicados por jrubiosainz y se han mejorado iterativamente tanto por búsqueda local del propio autor como por la de DenRakEiw, cada uno partiendo de las grabaciones publicadas del otro. La ganancia declarada de la búsqueda local sobre la fuente de cada bout está entre 0,00000 y 0,0005 cm, un margen extremadamente pequeño que refleja convergencia del proceso. No se indican volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Control de política en el juego Tug of War del entorno Microduck Arena, exclusivamente en simulación.
- Participación en bouts de rating y en bouts de copa del torneo.
- Reproducción exacta del comportamiento de `tug-rating-v174` en bouts de copa, ya que comparte la misma red subyacente.
- Remezcla de pesos: el modelo declara 100 entradas `base_model` en la cabecera, el máximo permitido por el Hub, con relación `merge`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No dispone de soporte multilingüe ni de modo de razonamiento.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga como participante en bouts de rating para medir su puntuación frente a otras políticas del tablero, gracias a que declara explícitamente su rating de 169,723966 cm y el de sus referencias.
- Participación en el torneo de copa: al compartir red con `tug-rating-v174`, sirve como participante reproducible con comportamiento idéntico al de esa versión en bouts de copa.
- Estudio de la cadena de merging: la lista de modelos base permite reconstruir la genealogía de la política y analizar cómo la acumulación de merges afecta al rendimiento.
- Investigación sobre búsqueda local en políticas de control: la ganancia declarada de 0,00000 a 0,0005 cm por bout sirve como referencia empírica sobre el retorno marginal de la búsqueda local en este dominio.
- Reproducibilidad experimental: el registro de fuentes por bout permite replicar la construcción del modelo en un entorno de investigación con el framework `microduck`.
- Benchmarking de métodos de fusión de pesos en robótica simulada: los diferentes orígenes de los cinco bouts permiten comparar estrategias de merge sobre un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento objetivo es la puntuación declarada en la model card:

| Métrica | Valor |
|---|---|
| Rating Tug of War | 169,723966 cm |
| `tug-rating-v174` (referencia del autor) | 169,723753 cm |
| `jrubiosainz/tug-r1136 search remix` (líder al construir) | 169,723959 cm |
| Ganancia de búsqueda local por bout | 0,00000 a 0,0005 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0.0 GB, lo que impide calcular una estimación a partir del artefacto.
- GPU recomendadas: no disponibles. El modelo se ejecuta con la librería `microduck` y formato ONNX, lo que sugiere ejecución en CPU o GPU indistintamente, pero no se publican requisitos.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: `microduck` con artefacto ONNX; no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v175` | Política ONNX para Microduck Arena | 169,723966 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v174` | Política ONNX para Microduck Arena | 169,723753 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1136 search remix` | Política ONNX para Microduck Arena | 169,723959 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la red de copa | no disponible | no disponible | Hugging Face |

Las diferencias entre los tres primeros modelos son del orden de 0,0002 cm, por lo que la comparativa debe interpretarse como variaciones de precisión muy finas dentro de una misma metodología de remezcla.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo simulación y no un controlador para un robot real. Su uso en hardware físico no está respaldado.
- La puntuación de rating depende del entorno de la Microduck Arena y de la versión de la competición; no es una métrica transferible a otras tareas.
- Las ganancias que aporta el modelo son marginales: difiere de `tug-rating-v174` en su puntuación de rating pero comparte red para bouts de copa.
- La licencia no está disponible, por lo que no se puede confirmar la viabilidad de uso comercial.
- El modelo no tiene idiomas ni sesgos lingüísticos aplicables, pero tampoco dispone de capacidades generales de procesamiento de lenguaje.
- El listado completo de la genealogía de pesos excede el límite de 100 entradas `base_model` del Hub, por lo que la trazabilidad completa depende de las fichas de versiones anteriores.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación externa de la comunidad sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v175
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política líder mencionada: https://huggingface.co/jrubiosainz/microduck-tug-r1136-890255be
- Política base Songkran: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

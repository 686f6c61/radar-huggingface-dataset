# jrubiosainz/microduck-tug-r459-0999a366

## Resumen

`microduck-tug-r459-0999a366` es una política neuronal de control para robótica publicada por el usuario jrubiosainz en Hugging Face, pensada exclusivamente para la competición de simulación Tug of War de la Microduck Arena de Pollen Robotics. El modelo no es un modelo de lenguaje: es una policy de robótica en formato ONNX que genera acciones de control para un robot simulado type "microduck" que tira de una cuerda contra otro agente. No es un controlador válido para un robot físico.

El modelo es un "remix" construido a partir de una búsqueda propia sobre políticas ya publicadas por otras personas (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit), combinando 20 modelos base mediante una relación de merge. La aportación del autor consiste en ajustar unas pocas acciones al final de cada bout de rating y quedarse con el cambio cuando la puntuación en la Arena mejora. La media de los cinco bouts de rating reportados es de 169,050592 cm, con mejoras de entre 0,000739 cm y 0,109345 cm respecto a las políticas de partida.

El interés práctico es acotado pero claro: la ficha es útil para quien participe en la Microduck Arena, revise políticas de control basadas en aprendizaje o quiera comparar metodologías de búsqueda aplicada sobre redes pequeñas para tareas continuas de robótica. La licencia no está declarada y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de policy para control, exportada a ONNX; no se especifica topología interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte es el de un episodio de Tug of War) |
| Tipos de cuantización | no disponible (formato de pesos ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, que es Apache-2.0; el propio repo no declara licencia) |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 0,0 GB |
| Pipeline | robotics |
| Librería | microduck |
| SHA-256 de la policy | `0999a366728a320109de75862e0f8f421e784eb3a3ae271a0a84eff2378e366d` |
| Relación con base_model | merge (20 modelos base listados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, funciones de activación ni tamaño de las entradas y salidas). Lo que sí se documenta es el formato: la policy se exporta a ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre el runner de la Arena, con numpy 2.4.1 y MuJoCo 3.10.0 en Linux x86_64. La tarea es de control continuo: la red recibe el estado del entorno de Tug of War y produce acciones de control para el robot simulado.

El entrenamiento no se describe en términos de tokens ni datos de entrenamiento. Lo que se documenta es el procedimiento de construcción: cada uno de los cinco bouts de rating parte del mejor bout publicado para esa semilla y añade una búsqueda propia que modifica unas pocas acciones cerca del final del episodio. La búsqueda se valida reproduciendo el episodio con el código de la Arena y solo se conserva el cambio cuando la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan. Para el resto de bouts (todos los de copa), se utiliza la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

## Capacidades

- Generación de acciones de control continuas para el robot simulado microduck en la tarea Tug of War.
- Ejecución en formato ONNX con ONNX Runtime, compatible con el runner de la Microduck Arena.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza (recibo `x86-replay-receipt.json`).
- Rendimiento en bouts de rating: media de 169,050592 cm en cinco semillas, con mejoras incrementales sobre las políticas de partida.
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No dispone de tool calling, function calling, modo pensamiento ni capacidades de visión o audio.
- Solo simulación: no es un controlador para un robot físico.
- No se documentan capacidades de generalización fuera de los episodios y semillas evaluados en la Arena.

## Casos de uso

- Participación en la Microduck Arena: el uso directo es inscribir la policy en el espacio de Hugging Face de la Arena y competir en la modalidad Tug of War, ya que el modelo está empaquetado en ONNX y verificado contra el runner oficial.
- Estudio de metodologías de búsqueda local sobre políticas: investigadores que trabajen en optimización de trayectorias de control pueden usar este repositorio como ejemplo de búsqueda que modifica unas pocas acciones al final del episodio y valida con replay en el entorno real de evaluación.
- Comparación de políticas en robótica simulada: sirve como referencia para comparar políticas de control pequeñas sobre MuJoCo, dado que documenta puntuaciones por semilla y fuentes de cada bout.
- Reproducción de experimentos de la Arena: el recibo de replay y el SHA-256 de la policy permiten reproducir los resultados en entornos Linux x86_64 con las versiones exactas de numpy, MuJoCo y ONNX Runtime.
- Análisis de atribución de créditos en modelos derivados: el repositorio lista los 20 modelos base con sus revisiones exactas, lo que resulta útil para estudiar cómo se propagan créditos y licencias en cadenas de merges y fine-tunings en la comunidad.
- Integración en pipelines de simulación con ONNX Runtime: quien tenga un simulador propio compatible con las observaciones de Tug of War puede cargar el ONNX y ejecutar la policy en inferencia local sin GPU, aunque no se documentan requisitos ni latencias concretas.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de bouts de rating en la Microduck Arena:

| Semilla | Puntuación (cm) | Política de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,07326 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144) | 0,001824 |
| Seed 2 | 169,21838 | alinalabaz `tug-rating-v66` (169,13251) | 0,085872 |
| Seed 3 | 168,93319 | alinalabaz `tug-rating-v69` (168,82384) | 0,109345 |
| Seed 4 | 169,47009 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | 0,000739 |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804) | 0,000000 (25 acciones ajustadas sin cambio de puntuación) |
| Media | 169,050592 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política está en ONNX, por lo que previsiblemente es muy pequeña y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles; la evidencia de ejecución se ha generado en CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible; el tamaño y el formato sugieren que sí cabría en cualquier GPU de consumo, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) sobre el runner de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Relación con este repositorio | Puntuación / notas | Licencia |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Policy de control (ONNX) | Modelo base usado para todos los bouts de copa | Ajuste de jrubiosainz sobre el fine-tuning de alinalabaz | no disponible |
| alinalabaz/microduck-tug-rating-v66 | Policy de control | Base del bout Seed 2 (169,13251 cm) | Mejorada en 0,085872 cm por este modelo | no disponible |
| alinalabaz/microduck-tug-rating-v69 | Policy de control | Base del bout Seed 3 (168,82384 cm) | Mejorada en 0,109345 cm por este modelo | no disponible |
| DenRakEiw/microduck-git-pull-force-v17zs-169009 | Policy de control | Base del bout Seed 1 (169,07144 cm) | Mejorada en 0,001824 cm por este modelo | no disponible |
| alexhegit/microduck-tug-rocm | Policy de control | Modelo base listado en el merge | No se detalla su puntuación en esta ficha | Apache-2.0 |

No se dispone de datos de benchmarks comparativos adicionales ni de métricas de otros modelos fuera de los que aparecen como base en este repositorio.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot físico.
- Licencia no declarada en el repositorio; las fuentes (excepto alexhegit, Apache-2.0) tampoco declaran licencia y el autor indica que no las relicencia ni pidió permiso a sus autores. El uso comercial queda por tanto sin marco claro.
- Mejoras muy pequeñas y sensibles a la semilla: las ganancias van de 0,000739 cm a 0,109345 cm, y en la Seed 5 el ajuste de 25 acciones no produce mejora.
- La búsqueda solo modifica acciones cerca del final de cada bout (las primeras 26 acciones quedan intactas), por lo que la política puede ser frágil ante perturbaciones fuera de los episodios evaluados.
- No hay información sobre sesgos, alucinaciones ni comportamiento fuera de la tarea de Tug of War; extrapolar su uso a otras tareas de robótica no está respaldado por datos.
- El repositorio tiene 0 descargas y 0 likes y no describe el procedimiento de entrenamiento ni la arquitectura interna, lo que dificulta la auditoría técnica.
- Reproducibilidad dependiente de versiones concretas: ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1 y Linux x86_64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r459-0999a366
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base (copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (rating, Seed 2): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base (rating, Seed 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Modelo base (Seed 1): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Modelo base (Seed 4): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base (Seed 5): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Fuente intermedia de la cadena de fine-tuning: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

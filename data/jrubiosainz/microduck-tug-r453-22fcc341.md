# jrubiosainz/microduck-tug-r453-22fcc341

## Resumen

`jrubiosainz/microduck-tug-r453-22fcc341` es una política de control para robótica simulada, publicada en Hugging Face dentro del ecosistema Microduck y orientada a la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje ni un sistema de propósito general: es una red neuronal de política que genera secuencias de acciones de control para un robot simulado, empaquetada en formato ONNX y evaluada con el pipeline de robótica de MuJoCo.

El modelo es un *merge* y una mezcla de trabajos previos de varios autores. Cada una de las cinco rondas de calificación (*rating bouts*, semillas 1 a 5) parte de la mejor política publicada para esa semilla y añade una búsqueda local propia del autor que ajusta un pequeño número de acciones al final de cada ronda. El resultado declarado es una media de 169,049983 cm en las cinco rondas, con mejoras que oscilan entre 0,000739 cm y 0,106299 cm sobre las políticas de partida.

Su relevancia es específica del entorno: se trata de una entrada experimental de la Arena, restringida exclusivamente a simulación y no apta como controlador de un robot real. Para desarrolladores e investigadores, sirve como ejemplo de iteración colaborativa sobre políticas robóticas publicadas, de fusión de pesos y de búsqueda local de acciones, además de un caso práctico de evaluación reproducible con MuJoCo y ONNX Runtime en Linux x86_64.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control robótico; red cuyos pesos se empaquetan en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible; componentes de terceros sin licencia declarada y componente Apache-2.0 de alexhegit con su texto incluido en `NOTICE` |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Relacion con modelos base | merge de 20 modelos base de jrubiosainz, DenRakEiw, alinalabaz, rumezhak y alexhegit |
| Tamano del repositorio | 0,0 GB (informado por Hugging Face) |
| Hash SHA-256 de la política | `22fcc3412a0ef79a8fcc97b61461d871f159d882855c61aaa3c2db9539a6a75f` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se informan número de capas, tipo de capas, dimensiones ocultas ni datos de entrenamiento (tokens, episodios, composición del dataset o uso de RL/DPO). Lo que sí se detalla es el procedimiento de construcción: el modelo es un *merge* de veinte políticas base publicadas por otros autores, con relación `merge` declarada en los metadatos. Para las cinco rondas de calificación, se parte de la mejor ronda publicada para cada semilla y se ejecuta una búsqueda local que modifica unas pocas acciones cerca del final de la ronda; la variante se reprodujo con el código de la propia Arena y se conservó únicamente si mejoraba la puntuación.

Las mejoras declaradas por ronda son: semilla 1, 169,07326 cm (+0,001824 cm sobre `git-pull-force-v17zs-169009` de DenRakEiw); semilla 2, 169,21838 cm (+0,085872 cm sobre `tug-rating-v66` de alinalabaz); semilla 3, 168,93014 cm (+0,106299 cm sobre `tug-rating-v69` de alinalabaz); semilla 4, 169,47009 cm (+0,000739 cm sobre `git-pull-force-v17zm-169009` de DenRakEiw); semilla 5, 168,55804 cm (misma puntuación que `git-pull-force-v17zt-169011`, con 25 valores de acción ajustados). Las primeras 26 acciones de cada ronda no se modifican. Todas las demás rondas, incluidas las de la copa, las juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de `alinalabaz/tug-cup7-tug14-search-own`, de `rumezhak/tug-cup7-tug14-search-own`, de `DenRakEiw/songkran-duck-tug14` y, posteriormente, de un pequeño ajuste propio.

Como evidencia de reproducibilidad, la model card indica que dos procesos separados de Linux x86_64 en el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, documentados en `x86-replay-receipt.json`.

## Capacidades

- Generación de políticas de control para el robot simulado Microduck en la tarea Tug of War de la Microduck Arena.
- Ejecución en inferencia mediante ONNX Runtime sobre CPU x86_64 Linux, según el entorno de reproducción declarado.
- Evaluación reproducible por semilla: cinco rondas de calificación con resultados verificados en dos procesos independientes.
- Integración con MuJoCo 3.10.0 para simulación física del entorno.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento; la model card no menciona etiquetas think ni funcionalidades de ese tipo.
- Capacidad de fusión de políticas: los pesos resultan de combinar veinte políticas base, lo que sugiere compatibilidad de formato entre los modelos de la familia microduck.

## Casos de uso

- Investigación sobre fusión de políticas: usar este repositorio para estudiar cómo el *merge* de veinte políticas publicadas afecta al rendimiento en una tarea de control concreta, aprovechando la tabla de rondas y las fuentes declaradas como referencia reproducible.
- Búsqueda local de acciones en políticas robóticas: replicar el procedimiento del autor (modificar las últimas acciones de una ronda, reproducir con el código de la Arena y conservar solo las mejoras) como método de refinamiento de bajo coste computacional.
- Evaluación reproducible en entornos de simulación: servir de caso de estudio para pipelines de verificación con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1, comparando trazas entre procesos y comprobando el hash SHA-256 de la política.
- Competición simulada en la Microduck Arena: inscribir la política como entrada en la categoría Tug of War y medir su distancia media de 169,049983 cm en las cinco semillas de calificación.
- Benchmarking de políticas robóticas de terceros: utilizar los cinco resultados por semilla como línea base para comparar nuevas variantes de búsqueda o mezcla, dado que las puntuaciones de partida de DenRakEiw y alinalabaz están explícitamente citadas.
- Docencia y formación en robótica simulada: ilustrar el ciclo completo de publicar, fusionar y refinar políticas en ONNX sobre un entorno de simulación académico, con evidencia de reproducibilidad incluida.
- Análisis de licencias en modelos derivados: emplear el archivo `NOTICE` y la model card como ejemplo de trazabilidad de veinte fuentes con revisiones exactas y de gestión de componentes Apache-2.0 frente a fuentes sin licencia declarada.

## Benchmarks y rendimiento

Los únicos resultados publicados son las distancias de las cinco rondas de calificación en la Microduck Arena, en centímetros:

| Ronda | Resultado (cm) | Fuente de partida | Mejora de la busqueda (cm) |
|---|---|---|---|
| Semilla 1 | 169,07326 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144) | +0,001824 |
| Semilla 2 | 169,21838 | alinalabaz `tug-rating-v66` (169,13251) | +0,085872 |
| Semilla 3 | 168,93014 | alinalabaz `tug-rating-v69` (168,82384) | +0,106299 |
| Semilla 4 | 169,47009 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,000739 |
| Semilla 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804) | 0 (25 valores de acción ajustados) |
| Media | 169,049983 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no serían aplicables a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0,0 GB y la model card no detalla el número de parámetros ni los pesos; la inferencia documentada se realizó sobre CPU.
- GPU recomendadas: no disponibles. La evidencia de reproducción usa Linux x86_64 con ONNX Runtime 1.24.4 y no menciona GPU; la política hermana `alexhegit/microduck-tug-rocm` sugiere que la familia microduck se ha ejecutado en entornos ROCm, pero no se aportan modelos concretos.
- Encaje en GPU de consumo: no disponible. Dado que la evaluación se hizo en CPU con ONNX Runtime, es razonable esperar que quepa en cualquier equipo de consumo, pero este dato no está documentado.
- Opciones de despliegue: ONNX Runtime 1.24.4 (documentado), con MuJoCo 3.10.0 y numpy 2.4.1 como entorno de simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica ONNX.
- Latencia y throughput: no disponibles. No se publican tiempos de inferencia ni de simulación, solo la coincidencia de resultados y trazas entre dos procesos.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado declarado (cm) | Relacion | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r453-22fcc341` | Política Microduck (ONNX), merge de 20 modelos | Media 169,049983 en 5 semillas | Entrada actual: remix con búsqueda local | No disponible; componente Apache-2.0 incluido |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política Microduck | Semilla 1: 169,07144 | Modelo base del actual | No declarada |
| `alinalabaz/microduck-tug-rating-v66` | Política Microduck | Semilla 2: 169,13251 | Modelo base del actual | No declarada |
| `alinalabaz/microduck-tug-rating-v69` | Política Microduck | Semilla 3: 168,82384 | Modelo base del actual | No declarada |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política Microduck | Semilla 4: 169,46935 | Modelo base del actual | No declarada |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Política Microduck | Semilla 5: 168,55804 | Modelo base del actual | No declarada |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política Microduck | No disponible | Modelo base del actual y red usada para las rondas de copa | No declarada |

La comparación con modelos de otras familias, como políticas de control en robótica general, no está disponible: el espacio de la Microduck Arena define sus propias métricas y entornos. Los modelos-base citados son la comparativa natural, y cada uno supera al anterior en su semilla pero no cubre las cinco, lo que motiva la mezcla.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card afirma explícitamente que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- Licencias fragmentarias: los componentes de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo alexhegit es Apache-2.0. El autor indica que no relicencia código ajeno, invoca los Términos de Servicio de Hugging Face y no pidió permiso previo a los autores; si algún autor formula una objeción, se abrirá una discusión en el repositorio.
- Mejoras marginales: tres de las cinco rondas mejoran en menos de 0,002 cm sobre el modelo-base (0,001824, 0,000739 y 0 para la semilla 5), por lo que el beneficio de la búsqueda local es muy pequeño en la mayoría de semillas y no hay evidencia de generalización fuera de las cinco semillas evaluadas.
- Riesgo de sobreajuste a semillas: la búsqueda ajusta acciones al final de cada ronda y optimiza la puntuación en el código de la Arena; no se documenta el rendimiento en nuevas semillas o escenarios no vistos.
- Trazabilidad limitada: al ser un merge de veinte modelos base sin arquitectura, número de parámetros ni tensores documentados, se dificulta la auditoría técnica de qué aporta cada componente.
- Metadatos incompletos: descargas 0 y likes 0 en el momento de la consulta, repositorio de 0,0 GB, y ausencia de licencia declarada en los metadatos del propio modelo.
- Reproducibilidad dependiente del entorno: los resultados validados se circunscriben a Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otros entornos no están verificados en la información disponible.
- Sin capacidades de lenguaje: no debe evaluarse como modelo de texto, código o razonamiento; las métricas lingüísticas habituales no aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r453-22fcc341
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado usado para las rondas de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Fuente de la semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente de la semilla 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Fuente de la línea de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Componente Apache-2.0 citado: https://huggingface.co/alexhegit/microduck-tug-rocm
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.

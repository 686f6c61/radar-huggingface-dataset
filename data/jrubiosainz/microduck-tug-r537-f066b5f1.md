# jrubiosainz/microduck-tug-r537-f066b5f1

## Resumen

`microduck-tug-r537-f066b5f1` es una política entrenada para la modalidad Tug of War de la Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics. Lo publica el usuario `jrubiosainz` como un remix propio construido sobre fusiones sucesivas de políticas de terceros (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit), con el objetivo de maximizar la distancia recorrida en centímetros durante los combates rating de la competición.

El modelo no es un modelo de lenguaje ni un robot controlable: es una política de control exportada en ONNX para ejecutarse exclusivamente en simulación (MuJoCo + ONNX Runtime). Su relevancia es acotada al ecosistema Microduck Arena, donde sirve como entrada competitiva que alcanza una media de 169,075129 cm en los cinco bouts rating evaluados, mejorando marginalmente los resultados publicados por otras políticas para las mismas semillas.

La información disponible sobre arquitectura, número de parámetros y contexto es mínima: la model card solo documenta los resultados de los bouts, el hash SHA-256 de la política, las dependencias del runner y el árbol de créditos y licencias.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Tag de pipeline | robotics |
| Librería | microduck |
| Tarea | control de política (Tug of War, Microduck Arena) |
| Relación con modelos base | merge de 19 modelos base |
| SHA-256 de la política | `f066b5f15c56f1feca4c32b4b3bf0f488b01abf8c92da6b78986220117d437cb` |
| Tamaño del repositorio | 0.0 GB (según la ficha de Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política (ni capas, ni tipo de red, ni tamaño). Los metadatos indican que se trata de un merge de 19 políticas base procedentes de distintos autores y revisiones, y que el resultado se exporta como política ONNX para su consumo desde la librería `microduck`. Tampoco se documenta el número de parámetros ni el esquema de observaciones/acciones.

El procedimiento de construcción descrito es el siguiente: cada bout rating parte del mejor bout publicado para esa semilla; una búsqueda propia modifica unas pocas acciones cerca del final del bout, lo reejecuta con el código propio de la Arena y conserva el cambio si la puntuación mejora. Las 26 primeras acciones de cada bout no se modifican. Los bouts cup se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez se apoya en `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste propio del autor.

Como evidencia de reproducibilidad se incluye `x86-replay-receipt.json`: dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.

## Capacidades

- Ejecución de una política de control en el entorno de simulación Tug of War de Microduck Arena (MuJoCo + ONNX Runtime).
- Generación de secuencias de acciones para los bouts rating a partir de los estados simulados.
- Reejecución determinista verificada en dos procesos independientes sobre Linux x86_64.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo *thinking* ni etiquetas think.
- No es un controlador para un robot físico: la propia model card indica que es solo simulación.

## Casos de uso

- Competición en Microduck Arena (modalidad Tug of War): presentar el modelo como entrada rating en la Arena, donde las puntuaciones se calculan en centímetros recorridos y se comparan contra el resto de políticas publicadas por la comunidad.
- Reproducción de resultados: reejecutar los cinco bouts rating en un entorno x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para verificar el hash de política y la traza documentada en `x86-replay-receipt.json`.
- Punto de partida para búsquedas posteriores: usar los bouts rating como semilla para nuevas búsquedas locales de acciones cerca del final del episodio (patrón descrito en la model card: modificaciones de pocas acciones, reejecución y conservación si mejora la puntuación).
- Estudio de técnicas de merge de políticas: analizar cómo la combinación de 19 modelos base de autores distintos afecta al rendimiento por semilla, comparando los incrementos marginales reportados (por ejemplo, +0,085908 cm en la semilla 2 o +0,001115 cm en la semilla 4).
- Trabajo de evaluación y benchmarking en el ecosistema Microduck: incorporar la política a comparativas ligeras de la Arena, dado su formato ONNX y sus dependencias ya fijadas por el runner.
- Auditoría de licencias y atribución en remixes comunitarios: localizar el fichero `NOTICE` con la lista de fuentes y revisiones exactas para revisar qué contribuciones son Apache-2.0 y cuáles no declaran licencia.

## Benchmarks y rendimiento

| Bout rating | Semilla | Resultado (cm) | Fuente del bout base | Aportación de esta búsqueda |
|---|---|---|---|---|
| Bout 1 | Seed 1 | 169,19082 | `alinalabaz/microduck-tug-rating-v88` (169,19082 cm) | sin cambios |
| Bout 2 | Seed 2 | 169,21842 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,085908 cm |
| Bout 3 | Seed 3 | 168,93774 | `alinalabaz/microduck-tug-rating-v88` (168,93774 cm) | sin cambios |
| Bout 4 | Seed 4 | 169,47047 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169,46935 cm) | +0,001115 cm |
| Bout 5 | Seed 5 | 168,55820 | `DenRakEiw/microduck-git-pull-force-v17zt-169011` (168,55804 cm) | +0,000155 cm |
| Media | — | 169,075129 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican, dado que se trata de una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio figura con un tamaño de 0,0 GB, lo que sugiere un artefacto muy pequeño, pero la ficha no publica el tamaño exacto del fichero ONNX.
- GPU recomendadas: no disponibles. La evidencia de ejecución se realizó en CPU sobre Linux x86_64 (runner 5), sin mención a GPU.
- Compatibilidad con GPU de consumo: no disponible como dato explícito; el escenario documentado es ejecución en CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 (entorno del runner de la Arena). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta categoría de modelo.
- Latencia y throughput: no disponibles. La model card no publica tiempos por episodio ni *steps* por segundo.

## Comparativa con modelos similares

| Modelo | Relación con esta política | Resultado rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v88` | Fuente directa de los bouts de Seeds 1 y 3 | 169,19082 / 168,93774 | no disponible | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Fuente directa del bout de Seed 2 | 169,13251 | no disponible | pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Fuente directa del bout de Seed 4 | 169,46935 | no disponible | pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Fuente directa del bout de Seed 5 | 168,55804 | no disponible | pública en Hugging Face |
| `jrubiosainz/microduck-tug-r537-f066b5f1` (este) | Remix con búsqueda propia sobre los cuatro anteriores | Media 169,075129 | no disponible | pública en Hugging Face |

No hay datos suficientes para comparar parámetros, contexto ni licencias de forma rigurosa: las políticas de la Arena no publican esos campos de manera consistente, y varias fuentes declaran explícitamente no tener licencia.

## Limitaciones y advertencias

- El propio autor advierte que es una política solo de simulación y no un controlador para un robot real. No debe desplegarse en hardware físico.
- Licencia no disponible. La ficha indica que las políticas de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia, y que el autor no las relicencia ni les pidió permiso antes de publicar el remix. Solo `alexhegit/microduck-tug-rocm` figura como Apache-2.0, con su texto de licencia incluido. Para uso comercial, el estado legal del trabajo derivado es incierto.
- La model card pide explícitamente que, si algún autor original formula una objeción, se abra una discusión en el repositorio.
- Alcance estrecho: el modelo no es una política generalista; sus cinco resultados se limitan a las semillas 1 a 5 del modo rating de Tug of War, y las ganancias frente a las políticas base son marginales (la mayor, +0,085908 cm, en la Seed 2).
- El procedimiento de búsqueda modifica solo acciones cercanas al final del episodio, por lo que el comportamiento en la mayor parte del bout más allá de las 26 primeras acciones proviene de las políticas base.
- Determinismo dependiente del entorno: la reproducibilidad verificada corresponde a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64; cambios de versión en esas dependencias no garantizan los mismos resultados.
- No hay información sobre sesgos, alucinaciones ni limitaciones idiomáticas aplicables a una política de control.
- 0 descargas y 0 likes en el momento de la ficha; no existe evidencia de uso independiente por terceros.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r537-f066b5f1
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- `alinalabaz/microduck-tug-rating-v88`: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- `DenRakEiw/microduck-git-pull-force-v17zt-169011`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros de evidencia referenciados en el repositorio: `x86-replay-receipt.json` y `NOTICE`

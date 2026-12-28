# jrubiosainz/microduck-tug-r538-23fde773

## Resumen
`jrubiosainz/microduck-tug-r538-23fde773` es una política neuronal para la competición Tug of War de Microduck Arena, una arena de simulación de robótica mantenida por Pollen Robotics en Hugging Face Spaces. El autor, jrubiosainz, publica una entrada derivada por fusión de pesos ("merge") de hasta diecinueve políticas previas de otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz), sobre las que aplica una búsqueda local de acciones que solo modifica los últimos pasos de cada combate.

El modelo no es un modelo de lenguaje: se etiqueta con `library_name: microduck`, `pipeline_tag: robotics` y los tags `microduck-policy` y `microduck-arena`, y se distribuye en formato ONNX para su ejecución en el runner de la Arena. El autor declara explícitamente que es solo para simulación y que no sirve como controlador de un robot real. Su relevancia radica en que documenta de forma trazable una mejora marginal sobre las mejores políticas publicadas para cada semilla (media de 169,076104 cm en cinco combates) y deja evidencia verificable (hash SHA-256 y un recibo de repetición en x86_64).

La ficha se limita a los datos disponibles; al tratarse de un artefacto de simulación sin model card técnica convencional, buena parte de las especificaciones de arquitectura, entrenamiento y benchmarks figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal empaquetada en ONNX; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (los orígenes declaran ausencia de licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna de la política (número de capas, tipo de red, entradas y salidas del grafo ONNX). Lo que sí se detalla es el procedimiento de construcción: el repositorio es un "merge" de diecinueve modelos base, cada uno de los cuales procede a su vez de cadenas de ajuste fino de otros participantes. Para los combates de clasificación ("rating bouts"), cada semilla parte de la mejor política publicada para esa semilla y el autor aplica una búsqueda que ajusta unas pocas acciones cerca del final del combate, las reproduce con el código de la propia Arena y conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan.

Los resultados declarados para los cinco combates de clasificación son: semilla 1 con 169,19570 cm (mejora de 0,004876 cm sobre `alinalabaz/tug-rating-v88`), semilla 2 con 169,21842 cm (mejora de 0,085908 cm sobre `alinalabaz/tug-rating-v66`), semilla 3 con 168,93774 cm (misma puntuación, con 2 valores de acción ajustados), semilla 4 con 169,47047 cm (mejora de 0,001115 cm sobre `DenRakEiw/git-pull-force-v17zm-169009`) y semilla 5 con 168,55820 cm (mejora de 0,000155 cm sobre `DenRakEiw/git-pull-force-v17zt-169011`), con una media de 169,076104 cm. Los combates de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/songkran-duck-tug14` con un pequeño ajuste del autor.

## Capacidades
- Control de política para la competición Tug of War en el simulador MuJoCo de Microduck Arena.
- Ejecución de combates de clasificación ("rating bouts") con semillas concretas y de combates de copa.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) devuelven los mismos cinco resultados y la misma traza.
- Inferencia en formato ONNX.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso
- Evaluación de políticas en Microduck Arena: cargar el modelo ONNX en el runner de la Arena para reproducir los cinco combates de clasificación con las mismas semillas y comprobar la puntuación media de 169,076104 cm.
- Reproducción de evidencia para auditoría: reejecutar los combates en Linux x86_64 con las versiones citadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y contrastar la traza con el recibo `x86-replay-receipt.json` y el hash SHA-256 `23fde773…f26c87c5`.
- Punto de partida para fusiones posteriores: usar este modelo como base en nuevos "merges" que partan de las mejores puntuaciones por semilla, dado que la model card documenta exactamente qué mejora aporta sobre cada base.
- Investigación sobre búsqueda de acciones en simulación: el procedimiento descrito (modificar unas pocas acciones al final del combate y conservar el cambio solo si mejora) es replicable como experimento de búsqueda local sobre trayectorias.
- Comparación de políticas por semilla: la tabla de la model card permite contrastar qué autor obtiene la mejor puntuación en cada semilla antes y después de la búsqueda del autor.
- Docencia y divulgación en robótica simulada: sirve como ejemplo reproducible de cómo se encadenan ajustes finos entre participantes y cómo se documentan créditos, revisiones y licencias de cada fuente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido convencional (MMLU, HumanEval, GSM8K). El único rendimiento documentado son las puntuaciones de los combates de clasificación de la Arena:

| Semilla | Puntuacion (cm) | Mejora sobre la base (cm) | Base de partida |
|---|---|---|---|
| Seed 1 | 169,19570 | +0,004876 | `alinalabaz/tug-rating-v88` (169,19082 cm) |
| Seed 2 | 169,21842 | +0,085908 | `alinalabaz/tug-rating-v66` (169,13251 cm) |
| Seed 3 | 168,93774 | 0 (2 valores de accion ajustados) | `alinalabaz/tug-rating-v88` (168,93774 cm) |
| Seed 4 | 169,47047 | +0,001115 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) |
| Seed 5 | 168,55820 | +0,000155 | `DenRakEiw/git-pull-force-v17zt-169011` (168,55804 cm) |
| Media | 169,076104 | — | — |

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repositorio se declara como 0.0 GB y no se detalla el tamaño del grafo ONNX.
- GPU recomendadas: no disponibles. La evidencia se obtuvo en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: ONNX Runtime como runtime de inferencia dentro del runner de Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no resultan aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuacion citada | Relacion con este modelo | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v88` | 169,19082 cm (Seed 1) y 168,93774 cm (Seed 3) | Base directa de Seeds 1 y 3 | no declarada |
| `alinalabaz/microduck-tug-rating-v66` | 169,13251 cm (Seed 2) | Base directa de Seed 2 | no declarada |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | 169,46935 cm (Seed 4) | Base directa de Seed 4 | no declarada |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | 168,55804 cm (Seed 5) | Base directa de Seed 5 | no declarada |
| `jrubiosainz/microduck-tug-r538-23fde773` (este) | Media 169,076104 cm | Mejora marginal sobre las cuatro bases anteriores | no disponible |

El resto de los diecinueve modelos base se cita como fuente de la red empleada en los combates de copa (`microduck-tug-cup8-a66-g66-centre`), pero no se aportan sus puntuaciones individuales en la información disponible.

## Limitaciones y advertencias
- Uso exclusivamente en simulación: el autor indica de forma explícita que no es un controlador para un robot real.
- Sin licencia declarada en este repositorio; los orígenes tampoco declaran licencia salvo `alexhegit/microduck-tug-rocm`, cuya licencia Apache-2.0 se incluye. El autor señala que no relicencia trabajo ajeno y que no pidió permiso a los demás autores antes de publicar; si algún autor se opone, pide que se abra una discusión en el repositorio.
- Riesgo de deriva o rotura de reproducibilidad si cambian las versiones de numpy, MuJoCo u ONNX Runtime; la evidencia está ligada a versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y a Linux x86_64.
- Las mejoras sobre las bases son muy pequeñas (desde 0,000155 cm hasta 0,085908 cm, y nula en Score 3), por lo que la diferencia práctica frente a las políticas originales es marginal.
- La búsqueda solo altera acciones al final del combate; las primeras 26 acciones de cada combate no se han explorado.
- No hay datos sobre sesgos, alucinación, idiomas ni contexto: no son magnitudes aplicables a este tipo de artefacto, pero tampoco se documentan entradas, salidas ni límites del grafo ONNX.
- El repositorio declara 0 descargas y 0 "likes", y un tamaño de 0.0 GB, lo que dificulta validar el contenido sin descargarlo.
- La cadena de dependencias entre diecinueve modelos base hace difícil determinar la autoría exacta de cada segmento de la política resultante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r538-23fde773
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros de evidencia citados en la model card: `x86-replay-receipt.json` y `NOTICE` (dentro del propio repositorio).
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

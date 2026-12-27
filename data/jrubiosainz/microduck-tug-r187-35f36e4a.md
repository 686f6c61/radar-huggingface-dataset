# jrubiosainz/microduck-tug-r187-35f36e4a

## Resumen

`microduck-tug-r187-35f36e4a` es una política neuronal para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, pensada exclusivamente como entrada para la competición Tug of War de la Microduck Arena (un espacio de Hugging Face vinculado a Pollen Robotics). El modelo no controla ningún robot real: es una política entrenada y optimizada para maximizar la distancia (en centímetros) obtenida en combates de "tirar de la cuerda" dentro del simulador MuJoCo.

Se trata de una mezcla (merge) derivada de veinte repositorios previos publicados por la comunidad (alinalabaz, DenRakEiw, rumezhak, alinalabaz, jrubiosainz, alexhegit), sobre los que el autor aplica una búsqueda local que ajusta un pequeño número de acciones al final de cada combate y conserva el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena. El resultado son cinco combates de referencia ("rating bouts") con una media de 169,009782 cm.

El interés del modelo es acotado: sirve como referencia reproducible para la competición Microduck Arena y como evidencia de que una búsqueda de acciones muy localizada (los 26 primeros pasos de cada combate son idénticos a los originales) puede rascar centésimas o milésimas de centímetro. No es un modelo de lenguaje ni un modelo generalista: es una política de control con formato ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (no especificada en detalle); exportada en ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por episodio de simulación; no es un modelo de secuencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible (el autor declara que sus fuentes no tienen licencia salvo la de alexhegit, Apache-2.0; no relicencia el trabajo ajeno) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Etiquetas | microduck, microduck-policy, microduck-arena, robotics, onnx |
| Relación con modelos base | merge de 20 repositorios (ver enlaces) |
| SHA-256 de la política | 35f36e4adc4088982642270d73ab4229b3b10ea093cca10bf4a5f3aa2c649e04 |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| Fecha de creación | 2026-12-27 |

## Arquitectura y entrenamiento

La ficha del modelo no detalla la arquitectura interna de la red más allá de indicar que es una política neuronal para la Microduck Arena y que se distribuye en formato ONNX. No se informan número de capas, dimensión de las activaciones, tipo de red (MLP, recurrente, etc.) ni hiperparámetros de entrenamiento. Lo que sí describe el autor es el procedimiento de refinamiento: cada combate de referencia parte del mejor combate publicado por otro autor para esa semilla, y la búsqueda de `jrubiosainz` modifica un pequeño número de acciones cerca del final del episodio. Las primeras 26 acciones de cada combate se dejan intactas.

El entrenamiento central de la familia proviene de la red de `microduck-tug-cup8-a66-g66-centre` (fine-tuning de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`), con un pequeño ajuste del autor. Los cinco combates de referencia se evaluaron en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza, lo que se documenta en `x86-replay-receipt.json`.

## Capacidades

- Ejecución de una política de control en entornos simulados de MuJoCo para la tarea Tug of War de la Microduck Arena.
- Reproducción determinista de cinco combates de referencia con resultados documentados (169,07082 / 169,12693 / 168,82381 / 169,46934 / 168,55801 cm).
- Mejora incremental de combates existentes mediante búsqueda local de acciones (cambios de hasta 0,000495 cm en una semilla y ajuste de 37 valores de acción en otra).
- Inferencia ONNX portable sobre CPU x86_64 (probada con ONNX Runtime 1.24.4).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo fundacional.

## Casos de uso

- Competición Microduck Arena (Tug of War): la política actúa como entrada válida para la pista de rating de la Arena, buscando maximizar la distancia en centímetros por combate; es su uso previsto y el único documentado.
- Reproducción de resultados en investigación comparada: los cinco combates con sus puntuaciones y el SHA-256 de la política permiten verificar en dos procesos independientes que la traza es idéntica, útil como línea base en estudios de reproducibilidad de políticas de control.
- Estudio de búsqueda local en políticas de control: el modelo ilustra el efecto de modificar solo las últimas acciones de un episodio (las 26 primeras quedan intactas), un caso práctico para evaluar técnicas de refinamiento tipo hill-climbing sobre políticas ya entrenadas.
- Benchmark interno de simuladores: sirve para validar que el pipeline numpy + MuJoCo + ONNX Runtime del runner de la Arena produce resultados consistentes entre procesos, antes de comparar rendimientos de otros modelos.
- Punto de partida para fusiones posteriores: al estar ya construido como merge de veinte repositorios, puede usarse como base para nuevas combinaciones o como referencia de qué combinación de políticas conviene partir.
- Documentación de atribución y licencias en modelos comunitarios: el repositorio incluye un `NOTICE` con la revisión exacta de cada fuente y el texto de la licencia Apache-2.0 de `alexhegit`, útil como ejemplo de gestión de procedencia en modelos abiertos.

## Benchmarks y rendimiento

| Combate de referencia | Semilla | Distancia (cm) | Origen | Mejora aportada por este modelo |
|---|---|---|---|---|
| Rating bout 1 | 1 | 169,07082 | `alinalabaz/microduck-tug-rating-v55` (169,07082 cm) | 0 (sin cambios) |
| Rating bout 2 | 2 | 169,12693 | `DenRakEiw/microduck-git-pull-force-v17zj-169009` (169,12692 cm) | +0,000012 cm |
| Rating bout 3 | 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm), a partir de `DenRakEiw/microduck-git-pull-force-v16-169004` | +0,000495 cm |
| Rating bout 4 | 4 | 169,46934 | `alinalabaz/microduck-tug-rating-v50` (169,46933 cm) | +0,000012 cm |
| Rating bout 5 | 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49` (168,55801 cm) | 0 cm de puntuación; 37 valores de acción ajustados |
| **Media** | - | **169,009782** | - | - |

Verificación: dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) reprodujeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`). No se publican benchmarks de MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el tamaño del repositorio (0,0 GB) y el formato ONNX indican que la política es de muy pequeño tamaño y puede ejecutarse exclusivamente en CPU.
- GPU recomendadas: ninguna es necesaria; la evaluación se realizó en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: irrelevante; el modelo puede correr en CPU sin pretensiones de aceleración.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) cargando el fichero ONNX de la política, junto con el entorno MuJoCo 3.10.0 y numpy 2.4.1 del runner de la Microduck Arena. No hay evidencias de despliegue en vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles; no se documentan métricas de tiempo por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (combate de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r187-35f36e4a` (este) | no disponible | no aplica | Media 169,009782 cm en 5 semillas | no disponible; no relicencia el trabajo ajeno | ONNX en Hugging Face, librería microduck |
| `alinalabaz/microduck-tug-rating-v55` | no disponible | no aplica | 169,07082 cm en semilla 1 (origen del combate 1) | no disponible | fuente citada |
| `DenRakEiw/microduck-git-pull-force-v17zj-169009` | no disponible | no aplica | 169,12692 cm en semilla 2 (origen del combate 2) | no disponible | fuente citada |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no aplica | Base usada para el resto de combates (no detallado aquí) | no disponible | fuente citada |

No se dispone de benchmarks ni especificaciones más allá de los datos aquí recogidos; las cifras comparativas provienen de la propia ficha del modelo.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que el modelo "no es un controlador para un robot real". No debe desplegarse en hardware físico.
- Licencia incierta: la ficha indica que, salvo `alexhegit` (Apache-2.0), el resto de fuentes no declaran licencia y que el trabajo ajeno no se relicencia aquí. No se pidió permiso previo a los autores, lo que introduce riesgo legal para uso comercial.
- Sesgo y alcance de la evaluación limitado: la media se calcula sobre cinco combates de una sola tarea y activa (Tug of War en la Microduck Arena); no hay datos de generalización a otras tareas ni a otras semillas.
- Mejoras marginales: la contribución del modelo se mide en milesimas de centímetro (0,000012 a 0,000495 cm) y en un caso no mejora la puntuación, solo ajusta 37 valores de acción. No debe interpretarse como una mejora sustancial de la política.
- Sin datos de sesgos sociales, alucinación o idioma: no aplican en sentido convencional, pero el modelo tampoco tiene capacidades de razonamiento o lenguaje que evaluar.
- Dependencias frágiles: los resultados dependen de versiones concretas de numpy (2.4.1), MuJoCo (3.10.0) y ONNX Runtime (1.24.4); otros entornos pueden arrojar trazas distintas.
- Trazabilidad parcial: se publica el SHA-256 de la política, pero no se detallan el número de parámetros ni la arquitectura interna de la red, lo que dificulta reproducir el entrenamiento desde cero.
- Advertencia de la licencia de origen: si algún autor se opone a la inclusión de su trabajo, el autor pide que se abra una discusión en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r187-35f36e4a
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v55
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v50
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005

# jrubiosainz/microduck-tug-r153-5b274b23

## Resumen

`jrubiosainz/microduck-tug-r153-5b274b23` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. Se trata de un "remix" de políticas previas creado específicamente para la competición Tug of War de la Microduck Arena, un banco de pruebas en MuJoCo donde el modelo debe arrastrar un objeto el mayor número de centímetros posible en cinco rondas ("bouts") con semillas distintas.

El modelo no es un LLM ni un modelo generativo de texto: es una política de control exportada en ONNX (sha256 `5b274b23...c0d860`) que mapea observaciones de simulación a acciones discretas de control. Es relevante porque documenta un método de mejora iterativa por búsqueda local sobre acciones terminales, con trazabilidad explícita de qué fuentes aportan qué puntuación, y porque publica evidencia reproducible en dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

Los resultados declarados por el autor son 169.05892 cm (semilla 1), 169.12681 cm (semilla 2), 168.82381 cm (semilla 3), 169.46929 cm (semilla 4) y 168.55799 cm (semilla 5), con una media de 169.007365 cm. El autor advierte explícitamente de que es un modelo de simulación y no serve como controlador de un robot real. No hay información sobre arquitectura de red, número de parámetros ni contexto, ya que no aplica al tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para simulación; red neuronal exportada a ONNX; topología interna no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica (política de control cerrada, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (formato ONNX sin cuantización indicada) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible (el repositorio no declara licencia; se incluye el texto Apache-2.0 de alexhegit como fuente, pero el resto de fuentes no declaran licencia) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB |
| Tipo de modelo | Microduck-policy, microduck-arena, merge |
| Relacion con modelos base | merge de 20 modelos base |
| SHA-256 de la politica | 5b274b23780cc294fa5c6262549012a95e876cb9652c5fa12454c093f5c0d860 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indica número de capas, tipo de red (MLP, política recurrente, etc.), tamaño de observación ni espacio de acciones, más allá de que existe un conjunto de acciones discretas sobre el que opera una búsqueda local. El modelo se distribuye como política exportada a ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1.

El entrenamiento declarado no es un entrenamiento clásico: el autor parte de los mejores "bouts" publicados por otros autores para cada semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final de cada bout, reproduciendo el resultado con el código de la propia Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada bout quedan intactas. Los bouts de semillas 1, 2 y 5 parten de trabajos de terceros (alinalabaz y DenRakEiw) sin aportación declarada en 1 y 2, y con 28 valores de acción ajustados en 5 (misma puntuación, 168.55799 cm); los de semillas 3 y 4 añaden, respectivamente, 0,000495 cm y 0,001031 cm respecto a sus fuentes. Todos los demás bouts (incluidos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez se construye sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio. No se documentan datos de entrenamiento, composición del dataset, RLHF, DPO ni decodificación especulativa.

## Capacidades

- Control de política para el escenario Tug of War de la Microduck Arena, con acciones discretas sobre el estado de la simulación en MuJoCo.
- Generación de secuencias de acción de longitud fija por bout, con las 26 primeras acciones heredadas de los bouts base y ajuste en la parte final.
- Reproducibilidad verificada: los mismos cinco resultados y la misma traza en dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Ejecución en formato ONNX con ONNX Runtime, lo que permite inferencia portable sin necesidad de framework específico.
- Participación en competiciones de la Arena: bouts de rating de las cinco semillas publicadas y bouts de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de robótica de simulación.

## Casos de uso

- Evaluación de políticas de control en un entorno de competición estandarizado: cargar la política ONNX en el código de la Microduck Arena y medir distancia arrastrada por semilla, comparando la media de 169.007365 cm con políticas de referencia.
- Reproducción de resultados con trazabilidad: replicar los cinco bouts con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1 en x86_64 y verificar el hash `5b274b23780cc294fa5c6262549012a95e876cb9652c5fa12454c093f5c0d860` y las puntuaciones declaradas.
- Búsqueda local de acciones como método de optimización: usar el procedimiento descrito (modificar unas pocas acciones finales, reproducir y aceptar solo mejoras) como plantilla para refinar políticas heredadas de otros autores sobre un banco de pruebas objetivo.
- Estudio de hibridación de políticas por merge: analizar el efecto de partir de bouts de terceros (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit`) y aportar mejoras marginales cuantificadas en centímetros.
- Punto de partida para futuras entregas de la Arena: reutilizar esta política como base para nuevos bouts o para bots de copa, ya que todos los bouts de copa usan la red de `microduck-tug-cup8-a66-g66-centre`.
- Docencia e investigación sobre benchmarking de control en simulación: discutir las limitaciones de métricas de un solo entorno y la importancia de reproducibilidad (dos procesos, mismo trace) en resultados de concursos abiertos.
- Auditoría de licencias y atribución en pipelines de modelos derivados: el repositorio incluye `NOTICE` con revisión exacta de cada fuente y el texto Apache-2.0 de alexhegit, útil como caso práctico de gestión de fuentes sin licencia declarada.

## Benchmarks y rendimiento

Resultados declarados por el autor para los cinco bouts de rating de la Arena Tug of War:

| Semilla | Distancia (cm) | Origen del bout | Aportación propia |
|---|---|---|---|
| 1 | 169.05892 | `alinalabaz/microduck-tug-rating-v47` (169.05892 cm) | sin cambios |
| 2 | 169.12681 | `DenRakEiw/microduck-git-pull-force-v17v-169007` (169.12681 cm) | sin cambios |
| 3 | 168.82381 | `alinalabaz/microduck-tug-rating-v23` (168.82331 cm), a su vez búsqueda sobre `DenRakEiw/microduck-git-pull-force-v16-169004` | +0.000495 cm |
| 4 | 169.46929 | `DenRakEiw/microduck-git-pull-force-v17i-169006` (169.46826 cm) | +0.001031 cm |
| 5 | 168.55799 | `alinalabaz/microduck-tug-rating-v45` (168.55799 cm) | 28 valores de acción ajustados, misma puntuación |
| Media | 169.007365 | — | — |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) porque el modelo no es de lenguaje sino de robótica. No hay curvas de aprendizaje, ablaciones ni comparaciones numéricas con políticas distintas de las citadas como fuente.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en ONNX y el tamaño del repositorio es 0.0 GB, pero no se detalla número de parámetros ni huella de memoria de la política.
- GPU recomendadas: no disponibles; no se documenta uso de GPU. La evidencia publicada corresponde a dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, lo que sugiere ejecución en CPU.
- Cabe en GPU consumer: no disponible (no se especifica requisito de aceleración por hardware).
- Opciones de despliegue: ONNX Runtime 1.24.4 (verificado), con MuJoCo 3.10.0 y numpy 2.4.1 como dependencias del entorno de la Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Runner de referencia: "Arena's runner 5", entorno Linux x86_64.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado Tug of War (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r153-5b274b23` | Política ONNX, merge de 20 bases | Media 169.007365 cm (5 semillas) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v47` | Política de rating Arena | 169.05892 cm en semilla 1 (fuente del bout 1) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | Política de rating Arena | 169.12681 cm en semilla 2 (fuente del bout 2) | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de copa | Juega todos los bouts de copa de este modelo | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política de rating Arena | No disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de lenguaje ni de referencias numéricas de modelos de robótica fuera de la Microduck Arena. Las puntuaciones de los modelos fuente corresponden a bouts concretos y no a medias completas de cinco semillas, por lo que no son directamente equiparables a la media de 169.007365 cm.

## Limitaciones y advertencias

- El autor indica explícitamente: "Simulation only" y "Not a controller for a real robot"; no debe usarse en robots físicos.
- Sesgos conocidos: no disponibles como tales; el comportamiento está especializado en un entorno muy concreto (Tug of War de la Microduck Arena) y no se documenta generalización a otras tareas.
- Riesgo de sobreajuste a las semillas evaluadas: la mejora procede de modificar acciones finales por búsqueda local y aceptar cambios solo si mejoran la puntuación en la Arena, no de un entrenamiento general.
- Limitaciones de atribución: las puntuaciones de las semillas 1, 2 y 5 proceden de bouts de terceros sin cambios (semillas 1 y 2) o con ajuste de 28 acciones sin mejora de puntuación (semilla 5); solo las semillas 3 y 4 aportan mejoras propias cuantificadas (+0.000495 cm y +0.001031 cm).
- Restricciones de licencia: el repositorio no declara licencia; se incluye el texto Apache-2.0 de alexhegit, pero las demás fuentes no declaran licencia. El autor señala que no se relicencia el trabajo de terceros y que no se pidió permiso antes de publicar; ofrece abrir discusión si algún autor objeta. Para uso comercial no hay una base legal explícita en la información disponible.
- El repo pesa 0.0 GB según Hugging Face y no hay descargas ni likes registrados (0 y 0 en el momento de la consulta), lo que refleja una procedencia muy reciente (creado y actualizado el 2026-12-27).
- No hay datos de arquitectura, número de parámetros, cuantización ni rendimiento fuera del entorno de la Arena, lo que impide hacer estimaciones fiables de coste de despliegue.
- La verificación se limita a dos procesos Linux x86_64 con las versiones indicadas; no se ha verificado en Windows, macOS, ARM ni con otras versiones de ONNX Runtime o MuJoCo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r153-5b274b23
- Microduck Arena (Space de pollen-robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente del bout de semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v47
- Fuente del bout de semilla 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Fuente del bout de semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente del bout de semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente del bout de semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v45
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Evidencia de reproducción: archivo `x86-replay-receipt.json` en el repositorio del modelo; archivo `NOTICE` con las revisiones exactas de cada fuente.

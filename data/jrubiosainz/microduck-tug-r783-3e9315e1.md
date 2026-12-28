# jrubiosainz/microduck-tug-r783-3e9315e1

## Resumen

`microduck-tug-r783-3e9315e1` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje ni un sistema multimodal: es un artefacto de inferencia (exportado en formato ONNX) que genera acciones de control para una tarea concreta de la competición Microduck Arena, en concreto la prueba "Tug of War" (tirar de la cuerda). El modelo está pensado exclusivamente para ejecutarse en simulación dentro del entorno de la Arena, y el propio autor advierte explícitamente de que no debe emplearse como controlador de un robot real.

El repositorio es un *remix* por fusión (`base_model_relation: merge`) de veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit), sobre las que el autor aplica una búsqueda local de acciones. El resultado declarado es una puntuación media de 169,326776 cm en cinco *bouts* de clasificación (semillas 1 a 5), con mejoras marginales sobre los mejores registros previos de cada semilla. El modelo base más relevante es `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que se usa para el resto de *bouts* (incluidos los de copa).

Es relevante ahora por su valor como ejemplo de un ecosistema emergente de políticas robóticas pequeñas, versionadas y evaluadas de forma reproducible en competiciones abiertas, con verificación criptográfica de los pesos (SHA-256) y *receipts* de repetición determinista. Como ficha de modelo para desarrolladores e investigadores, conviene dejar claro desde el principio que no hay información sobre arquitectura de red, número de parámetros ni datos de entrenamiento en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada; el repositorio usa la librería `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de política, no de lenguaje) |
| Tipos de cuantizacion | No disponible (formato de inferencia indicado: ONNX; runtime citado: ONNX Runtime 1.24.4) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible. El autor indica que las fuentes de alexhegit son Apache-2.0 (se incluye su texto), que las demás fuentes no declaran licencia y que ninguna se relicencia en este repositorio |
| Formato de pesos | ONNX (según las etiquetas y el *receipt* de repetición con ONNX Runtime) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red (capas, tipo de red, tamaño de entrada o salida). Lo único documentado a nivel técnico es el proceso de construcción: el modelo es una fusión de veinte políticas base (`base_model_relation: merge`), entre ellas `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v66`, `jrubiosainz/microduck-tug-r613-89c70ab5`, `jrubiosainz/microduck-tug-r772-0c894ded`, `alinalabaz/microduck-tug-rating-v124`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`, entre otras.

Sobre esa base, el autor aplica una búsqueda local a nivel de acciones: cada *bout* de clasificación parte del mejor *bout* publicado para esa semilla, se modifican unas pocas acciones cerca del final de la secuencia, se reproduce el episodio con el código de la propia Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y se conserva el cambio solo si la puntuación mejora. Las 26 primeras acciones de cada *bout* quedan intactas. No se documenta el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF, DPO o aprendizaje por refuerzo clásico. La evidencia de reproducibilidad declarada incluye un SHA-256 de la política (`3e9315e15d351a84338928edd4f456cd718f4991b36a5e23ffea401bfba53dbb`) y dos procesos Linux x86_64 independientes en el *runner* 5 de la Arena que producen los mismos cinco resultados y las mismas trazas (`x86-replay-receipt.json`).

## Capacidades

- Generación de acciones de control para la tarea "Tug of War" de Microduck Arena en simulación (MuJoCo).
- Ejecución determinista: dos procesos independientes reproducen idénticas puntuaciones y trazas, según la evidencia aportada.
- Puntuación declarada: media de 169,326776 cm en cinco *bouts* de clasificación (semillas 1 a 5).
- Mejora local de trayectorias: el autor reporta incrementos de hasta 0,101483 cm en la semilla 2 y de 0,000024 cm en la semilla 1, sin cambios en las semillas 3, 4 y 5.
- No es un modelo de lenguaje: no hay capacidades de generación de texto, razonamiento, código, matemáticas ni visión documentadas.
- No se documenta soporte de *tool calling*, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingües ni de audio.
- La política cubre también los *bouts* de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`, que es una adaptación de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construida sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Casos de uso

- Evaluación comparativa en competiciones de robótica simulada: la política sirve como entrada reproducible en la Microduck Arena, con SHA-256 y *receipt* de repetición que permiten verificar que dos ejecuciones dan la misma puntuación, lo que facilita auditorías de *leadersboards*.
- Reproducción de experimentos de búsqueda local de acciones: el procedimiento descrito (modificar solo acciones finales, reproducir y conservar solo si mejora) se puede reutilizar como método de *fine-tuning* de bajo coste sobre políticas existentes en tareas continuas.
- Estudio de fusiones de modelos pequeños: el repositorio ejemplifica una fusión de veinte políticas heterogéneas de distintos autores, útil como caso de estudio sobre cómo consolidar contribuciones en un único artefacto.
- Docencia en control robótico y MuJoCo: las trazas y el *receipt* permiten montar prácticas reproducibles en las que el alumnado valida una política y repite los *bouts* en local.
- Integración en pipelines de CI para validar políticas antes de publicarlas: el repositorio incluye artefactos de verificación que se pueden incorporar como *checks* de regresión en un flujo de integración.
- Referencia para el diseño de formatos de evidencia en modelos pequeños: la combinación de hash de pesos, *receipt* de ejecución y tabla de créditos por *bout* es un patrón aplicable a la publicación de otros artefactos ligeros.

## Benchmarks y rendimiento

El autor publica los resultados de sus cinco *bouts* de clasificación, con la puntuación del *bout* de origen y la aportación de su búsqueda. No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

| Semilla | Puntuación (cm) | Origen y aportación declarada |
|---|---|---|
| Seed 1 | 169,71914 | Parte de `alinalabaz/tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000024 cm |
| Seed 2 | 169,23399 | Parte de `alinalabaz/tug-rating-v66` (169,13251 cm); la búsqueda añade 0,101483 cm |
| Seed 3 | 168,93792 | Parte de `jrubiosainz/tug-r613-89c70ab5` (168,93792 cm); sin cambios |
| Seed 4 | 169,47536 | Parte de `alinalabaz/tug-rating-v124` (169,47536 cm); sin cambios |
| Seed 5 | 169,26747 | Parte de `jrubiosainz/tug-r772-0c894ded` (169,26747 cm); sin cambios |
| Media | 169,326776 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, lo que sugiere un artefacto muy pequeño, pero no se publica el tamaño real de los pesos).
- GPU recomendadas: no disponibles. El autor cita ejecuciones en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar hardware gráfico; uno de los modelos base de la fusión (`alexhegit/microduck-tug-rocm`) hace referencia a ROCm, lo que apunta a compatibilidad con aceleración AMD en algún eslabón de la cadena.
- Cabe en GPU de consumo: no hay datos que lo confirmen, aunque el formato ONNX y el tamaño de repositorio de 0,0 GB apuntan a un artefacto ligero; debe verificarse antes de asumirlo.
- Opciones de despliegue: ONNX Runtime (versión citada: 1.24.4) sobre MuJoCo 3.10.0 con numpy 2.4.1, que es el *stack* usado en el *runner* de la Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación declarada | Contexto / parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r783-3e9315e1` | Política robótica (merge + búsqueda local) | Media 169,326776 cm en 5 *bouts* | No disponible | No disponible (fuentes con Apache-2.0 y otras sin licencia) | Pública en Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política robótica | 169,71912 cm en Seed 1 | No disponible | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política robótica | No disponible | No disponible | No disponible | Pública en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política robótica | No disponible | No disponible | No disponible | Pública en Hugging Face |

La comparación es limitada porque todas las alternativas pertenecen a la misma cadena de derivaciones y comparten como origen `DenRakEiw/microduck-songkran-duck-tug14`; no se dispone de especificaciones de parámetros, contexto ni licencias de ninguna de ellas.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Riesgo de sobreajuste a las semillas evaluadas: las mejoras se miden únicamente en cinco *bouts* de clasificación del *runner* de la Arena; no hay validación en semillas no vistas ni en otras tareas distintas de "Tug of War".
- La licencia no está declarada. El repositorio indica que las fuentes de alinalabaz, DenRakEiw, rumezhak, GinDuck y jrubiosainz no declaran licencia y que ninguna se relicencia; las fuentes de alexhegit son Apache-2.0. Esta incertidumbre debe tratarse como un riesgo legal antes de cualquier uso productivo.
- El autor señala que no pidió permiso a los autores de las fuentes y ofrece abrir discusión en el repositorio si alguno objetara; el uso del artefacto queda condicionado a que esa objeción no se produzca.
- Sesgos conocidos: no aplica en el sentido habitual de modelos de lenguaje; no hay caracterización de sesgos en política de control.
- Alucinación: no aplica; el riesgo equivalente es la divergencia entre la puntuación reportada en la Arena y el comportamiento real en condiciones distintas (semillas, versión de MuJoCo, versión de ONNX Runtime).
- Reproducibilidad dependiente del entorno: los resultados se citan con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y en un *runner* específico; cambios de versión pueden alterar tanto las puntuaciones como las trazas.
- Advertencia de la ficha: la información de arquitectura, parámetros y entrenamiento no está publicada, por lo que no se puede auditar el modelo más allá del hash de los pesos y de su comportamiento en los cinco *bouts* documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r783-3e9315e1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la fusión: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente citada en Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente citada en Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente citada en Seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Fuente citada en Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v124
- Fuente citada en Seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r772-0c894ded
- Cadena de derivación de los *bouts* de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0 citada por el autor: https://huggingface.co/alexhegit/microduck-tug-rocm

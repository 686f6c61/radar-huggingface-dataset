# hhhhhjz3/kerkoporta-artifacts-flame8

## Resumen

`kerkoporta-artifacts-flame8` no es un modelo entrenado listo para inferencia, sino un repositorio de artefactos de investigación publicado por el usuario `hhhhhjz3`. Contiene una copia completa del directorio `artifacts/` del nodo de cómputo `orchard-flame-8`, realizada el 10 de diciembre de 2026 antes de que finalizase la asignación del nodo, con un tamaño aproximado de 790 GB sin comprimir y 887,8 GB en el repositorio de Hugging Face.

El contenido incluye checkpoints de entrenamiento, adaptadores LoRA, modelos fusionados, datos de tareas, configuraciones, registros de entrenamiento y grabaciones de terminal. Los modelos base utilizados en los experimentos son la familia Qwen3.5 (4B, 2B y 0.8B), bajo licencia Apache-2.0, sobre los que se han ejecutado procesos de SFT con LoRA y otros experimentos de generación de datos y destilación.

Su relevancia es documental y de reproducibilidad: permite inspeccionar el rastro completo de una campaña de experimentos (incluidos estados de entrenamiento de unos 51 GB cada uno), aunque no constituye un artefacto desplegable como modelo conversacional. El repositorio está etiquetado como `research-artifacts` y no declara pipeline, licencia propia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo único; los experimentos se basan en Qwen3.5 (4B, 2B, 0.8B) |
| Parametros totales | No disponible (repositorio de artefactos; modelos base de 0,8B a 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se almacenan pesos en safetensors y estados de entrenamiento en `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el repositorio; los modelos base Qwen3.5 son Apache-2.0; los datos derivados conservan los términos de sus fuentes |
| Formato de pesos | Safetensors, `.pt` (checkpoints y estados de entrenamiento), archivos `.tar.zst` para directorios archivados |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa artefactos de múltiples ejecuciones experimentales. Según la model card, los modelos base son `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-2B` y `Qwen/Qwen3.5-0.8B` (Apache-2.0). Sobre ellos se han realizado ejecuciones de SFT con LoRA (directorio `tmaxsft/`, 20 GB), modelos fusionados completos (`*_merged/`, entre 2 y 9 GB cada uno), adaptadores LoRA con checkpoints y ejecuciones de generación de tareas con profesor (`teacher_gen/`, 44 GB sin comprimir).

El directorio de mayor tamaño es `mg_touch/` (539 GB), que contiene ejecuciones con ficheros `generator_<step>.pt`, `student_<step>.pt`, `state.pt`, `answers_*.jsonl`, `log.jsonl` y `config.json`, lo que sugiere un esquema de entrenamiento con generador y estudiante (posible destilación o autoentrenamiento iterativo), aunque la model card no detalla el algoritmo. Los ficheros `state.pt` son estados completos de entrenamiento de unos 51 GB cada uno. También se incluye `defensive/` (94 GB sin comprimir) con configuraciones, datos, trabajos y grabaciones de terminal (`.cast` y `.pane`), y `extras/` con el entorno de ejecución (`source/harbor`, checkout de github.com/harbor-framework/harbor en el commit 96c86af3, y `source/tmax`, instantánea de tareas TMax-legacy-1K derivada de `allenai/TMax-15K` bajo ODC-BY).

No se documentan hiperparámetros, número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card indica que los directorios con muchos ficheros pequeños se almacenan como archivos `.tar.zst` acompañados de un listado `.files.tsv`, y que los directorios de ejecuciones locales de Weights & Biases no se incluyen (el nombre de entidad se sustituye por `<wandb-entity>`).

## Capacidades

- El repositorio no es un modelo invocable: no se declara pipeline ni tarea de inferencia.
- Contiene checkpoints y modelos fusionados derivados de Qwen3.5, que heredarían las capacidades de dichos modelos base (generación de texto, razonamiento y código), aunque no se documentan evaluaciones propias.
- Incluye adaptadores LoRA y sus checkpoints, útiles para reproducir o continuar ajustes finos.
- Incluye datos de tareas generadas por profesor (`teacher_gen/`) y tareas del conjunto TMax-legacy-1K.
- Incluye estados completos de entrenamiento (`state.pt`) para reanudar ejecuciones.
- Incluye grabaciones de terminal y registros que documentan el proceso experimental.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento del modelo resultante.

## Casos de uso

- Reproducción de experimentos de ajuste fino: los adaptadores LoRA, los modelos fusionados y los ficheros `config.json` permiten reconstruir las ejecuciones sobre Qwen3.5-4B, 2B y 0.8B y comparar resultados entre pasos.
- Auditoría de una campaña de entrenamiento: los `log.jsonl`, las grabaciones `.cast`/`.pane` y los listados `.files.tsv` permiten revisar qué se ejecutó, cuándo y con qué configuración, algo útil para informes de reproducibilidad.
- Reanudación de entrenamientos interrumpidos: los `state.pt` (unos 51 GB cada uno) contienen el estado completo del optimizador y del modelo, por lo que permiten continuar una ejecución sin reiniciar desde cero.
- Estudio de destilación generador-estudiante: la estructura `generator_<step>.pt` / `student_<step>.pt` en `mg_touch/runs/` sirve para analizar la evolución de ambos componentes a lo largo de los pasos.
- Reutilización de datos de tareas: los ficheros `answers_*.jsonl` y los datos de `teacher_gen/` y `tmaxsft/data` pueden emplearse como conjunto de entrenamiento o evaluación para tareas de terminal y agentes.
- Análisis de seguridad de artefactos: la model card advierte de que las cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`, `sk-…`) pertenecen a fixtures de tareas en sandbox, lo que conviene verificar antes de reutilizar los datos en pipelines propios.
- Referencia para entornos de ejecución: `ENVIRONMENT/kerkoporta-venv-packages.txt` y `extras/evaluation_requirements-20261213.txt` documentan las versiones exactas de Python y paquetes, útiles para replicar el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 887,8 GB; se recomienda planificar al menos 1 TB libres para clonar y descomprimir los archivos `.tar.zst`.
- Memoria para estados de entrenamiento: cada `state.pt` ronda los 51 GB, por lo que cargar uno completo requiere del orden de 64 GB de RAM o VRAM, según el uso previsto.
- Modelos fusionados: los directorios `*_merged/` ocupan entre 2 y 9 GB cada uno; los de 4B en precisión completa o media precisión caben en GPU consumer de 16-24 GB (por ejemplo, RTX 4090) con cuantización o en BF16 según el tamaño exacto.
- Adaptadores LoRA: los adaptadores son ligeros y pueden cargarse sobre el modelo base en GPU de 8-16 GB para los modelos de 0,8B y 2B.
- Opciones de despliegue: no se documentan instrucciones de servicio; para los modelos fusionados derivados de Qwen3.5 serían aplicables las herramientas habituales (vLLM, llama.cpp, Ollama, TGI), pero no hay configuración publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | kerkoporta-artifacts-flame8 | Qwen3.5-4B (base) | Repositorio de checkpoints típico |
|---|---|---|---|
| Naturaleza | Repositorio de artefactos de investigación | Modelo listo para inferencia | Colección de checkpoints |
| Parámetros | No aplica (contiene derivados de 0,8B a 4B) | 4B | Variable |
| Contexto | No disponible | No disponible en la información | No disponible |
| Licencia | No disponible (base Apache-2.0) | Apache-2.0 | Variable |
| Tamaño | 887,8 GB | Unos pocos GB | Variable |
| Uso directo en producción | No | Sí | No |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo desplegable: no declara pipeline, licencia ni idiomas, y su propósito es archivar artefactos.
- El tamaño (887,8 GB) y la presencia de estados de entrenamiento de 51 GB hacen inviable su descarga y uso en entornos convencionales.
- La licencia del repositorio no está declarada; los modelos base son Apache-2.0, pero los datos derivados conservan los términos de sus fuentes (por ejemplo, ODC-BY para TMax), lo que exige revisión antes de uso comercial.
- Los ficheros contienen cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`, `sk-…`) que, según la model card, pertenecen a fixtures de sandbox; deben tratarse como datos sensibles hasta verificarlo.
- Los nombres de entidad de Weights & Biases están censurados y las rutas de configuración y registros apuntan al clúster original, por lo que no son directamente ejecutables fuera de él.
- No hay información sobre sesgos, alucinación ni limitaciones de contexto de los modelos derivados.
- La asignación del nodo se renovó el 10 de diciembre de 2026 y se añadieron artefactos posteriores (`mg_touch/runs/cfs8/`, detenido en el paso 147, y `cfs_smoke5/`), por lo que el contenido es parcial y no representa una campaña cerrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/kerkoporta-artifacts-flame8
- Framework Harbor (checkout incluido en `extras/source-harbor-tmax.tar.zst`): https://github.com/harbor-framework/harbor
- Conjunto TMax-15K (origen de TMax-legacy-1K): https://huggingface.co/datasets/allenai/TMax-15K
- Modelos base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B , https://huggingface.co/Qwen/Qwen3.5-2B , https://huggingface.co/Qwen/Qwen3.5-0.8B

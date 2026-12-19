# hhhhhjz3/kerkoporta-artifacts-flame1

## Resumen

`hhhhhjz3/kerkoporta-artifacts-flame1` no es un modelo entrenado en el sentido habitual, sino un repositorio de artefactos de investigación de 410,4 GB que recopila el directorio `artifacts/` del nodo de cómputo `orchard-flame-1` antes de que finalizase su asignación. Incluye checkpoints de entrenamiento (`generator_<step>.pt`, `student_<step>.pt`), estados completos de entrenamiento (`state.pt`, unos 51 GB cada uno), adaptadores LoRA, modelos fusionados, datasets, logs y configuraciones de distintos experimentos.

Los experimentos documentados se apoyan en modelos base de la familia Qwen (`Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B`, ambos con licencia Apache-2.0), sobre los que se aplican ajustes finos con LoRA y procesos de destilación o entrenamiento tipo estudiante-generador. El directorio dominante es `mg_touch/` (321 GB), dedicado a ejecuciones de entrenamiento con sus datos, logs y sondas; le siguen `tmaxsft/` (10 GB) con ejecuciones de SFT LoRA y varios directorios `*_merged/` de unos 9 GB cada uno.

Su relevancia es de tipo reproducible y de auditoría: permite inspeccionar exactamente qué se entrenó, con qué hiperparámetros y sobre qué datos, algo poco frecuente en publicaciones de investigación. No obstante, no constituye un modelo listo para producción ni una ficha de modelo convencional, y su licencia y condiciones de uso no están especificadas de forma explícita más allá de la licencia de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos de entrenamiento sobre Qwen/Qwen3.5-4B y Qwen/Qwen3.5-2B, de arquitectura transformer) |
| Parametros totales | No disponible (los modelos base son de 4B y 2B parámetros; los artefactos incluyen adaptadores LoRA y modelos fusionados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors` y checkpoints `.pt`; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el repositorio; los modelos base son Apache-2.0 y los datos y textos generados conservan los términos de sus fuentes |
| Formato de pesos | `safetensors` (tag del repo), checkpoints PyTorch `.pt` (`generator_<step>.pt`, `student_<step>.pt`, `state.pt`), adaptadores LoRA y modelos fusionados |

## Arquitectura y entrenamiento

El repositorio agrupa artefactos de varios experimentos de entrenamiento sobre modelos Qwen3.5. El directorio `mg_touch/` contiene ejecuciones con checkpoints de generador y estudiante por paso (`generator_<step>.pt`, `student_<step>.pt`), estados completos de entrenamiento de unos 51 GB cada uno, ficheros `answers_*.jsonl` con respuestas generadas, `log.jsonl`, `config.json` y sondas. El patrón generador/estudiante sugiere técnicas de destilación o entrenamiento con recompensa, pero la model card no describe el algoritmo concreto ni el número de tokens de entrenamiento.

El directorio `tmaxsft/` (10 GB) contiene ejecuciones de SFT con LoRA sobre `Qwen/Qwen3.5-2B`: adaptadores, checkpoints, modelos fusionados, jobs y logs. También hay directorios `*_merged/` con modelos completos fusionados de unos 9 GB cada uno, adaptadores LoRA sueltos, datos, configuraciones y logs. Una segunda asignación del nodo en diciembre de 2026 añadió ejecuciones adicionales (`cfs2_replay_e2check`, `cfs2_replay_smoke`, `cfs2_sft_replay`, `cfs8_sft_replay` detenida en el paso 65), adaptadores LoRA (`cfs2replays200`, `cfs2replays400`, `cfs2s165`, `cfs2s195`, `cfs8s115`) con sus modelos fusionados, y deltas de jobs, logs y configuraciones en formato `.tar.zst`.

## Capacidades

- No es un modelo desplegable con capacidades documentadas: es un archivo de artefactos de investigación.
- Contiene checkpoints de modelos derivados de Qwen3.5-4B y Qwen3.5-2B, por lo que las capacidades efectivas de los modelos fusionados heredan las de esos modelos base (generación de texto, razonamiento, código, multilingüismo), aunque no se documentan en la model card.
- Incluye ficheros `answers_*.jsonl` con salidas generadas en tareas sandbox, que pueden servir para analizar el comportamiento de los modelos entrenados.
- Incluye adaptadores LoRA y modelos fusionados listos para cargar con bibliotecas de PyTorch/Hugging Face.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento específico de estos artefactos.
- Incluye `ENVIRONMENT/kerkoporta-venv-packages.txt` con versiones exactas de Python y paquetes usados en las ejecuciones, lo que facilita la reproducción del entorno.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los `config.json`, `log.jsonl` y checkpoints de `mg_touch/runs/` para replicar el entrenamiento o auditar hiperparámetros y curvas de pérdida.
- Auditoría de datos y sesgos: inspeccionar `answers_*.jsonl` y los datasets asociados para estudiar qué tipo de respuestas genera el modelo en tareas sandbox, incluyendo la aparición de cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`) que, según la model card, son salidas del modelo y no credenciales reales.
- Análisis de adaptadores LoRA: comparar los adaptadores `cfs2replays200`, `cfs2replays400`, `cfs2s165`, `cfs2s195` y `cfs8s115` con sus modelos fusionados para evaluar el efecto de distintos pasos de SFT sobre Qwen3.5-2B.
- Estudio de destilación generador-estudiante: analizar la evolución por paso de `generator_<step>.pt` y `student_<step>.pt` y los `state.pt` para entender la dinámica de entrenamiento.
- Benchmarking interno de modelos derivados: cargar los modelos `*_merged/` y evaluarlos frente a los Qwen3.5 base para medir el impacto del ajuste fino.
- Archivado y trazabilidad de cómputo: usar el repositorio como copia de seguridad de un nodo de investigación antes de que se libere la asignación, incluyendo `extras/node-files.tar.zst` con logs del runtime.
- Reconstrucción de entornos: emplear `ENVIRONMENT/kerkoporta-venv-packages.txt` para recrear el entorno Python exacto y evitar problemas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 410,4 GB; se recomienda al menos 500 GB libres para descargarlo y extraer los `.tar.zst`.
- Memoria para cargar `state.pt`: cada estado completo de entrenamiento pesa unos 51 GB, por lo que se necesita RAM o VRAM del orden de 64 GB o más para cargarlo entero.
- Modelos fusionados: los `*_merged/` de unos 9 GB corresponden a modelos Qwen3.5-2B/4B en precisión completa o mixta; caben en GPU consumer de 16-24 GB (RTX 4090, RTX 3090) si se cargan en fp16/bf16.
- Adaptadores LoRA: los adaptadores son ligeros y pueden cargarse sobre el modelo base en GPU de 8-16 GB.
- GPU recomendadas: no hay requisitos específicos documentados; para entrenamiento se usaron nodos de clúster con asignación temporal, no se detalla el hardware.
- Opciones de despliegue: no aplica como modelo de producción; para inferencia de los modelos fusionados se pueden usar bibliotecas estándar de Hugging Face (transformers, vLLM) si se convierten a un formato servible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kerkoporta-artifacts-flame1 | No disponible (artefactos sobre Qwen3.5-2B/4B) | No disponible | No disponible (base Apache-2.0) | Repositorio de artefactos en HF |
| Qwen/Qwen3.5-4B | 4B | No disponible | Apache-2.0 | Modelo base en HF |
| Qwen/Qwen3.5-2B | 2B | No disponible | Apache-2.0 | Modelo base en HF |

No se dispone de modelos comparables de la misma categoría (archivos de artefactos de investigación de un nodo de cómputo); las alternativas más cercanas son los propios modelos base de Qwen, de los que este repositorio contiene derivados.

## Limitaciones y advertencias

- No es un modelo listo para producción: no hay pipeline, licencia explícita, idiomas ni contexto documentados.
- La licencia del repositorio no está especificada; los modelos base son Apache-2.0, pero los datos y textos generados conservan los términos de sus fuentes, lo que puede restringir el uso comercial.
- Contiene cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`) en `answers_*.jsonl`; según la model card son salidas del modelo en tareas sandbox y no credenciales reales, pero conviene tratarlas con precaución en pipelines automáticos.
- Los directorios de W&B locales no están incluidos y el nombre de entidad W&B aparece reemplazado por `<wandb-entity>` en los logs; las rutas de configuraciones y logs apuntan al clúster original y no son directamente utilizables.
- Los `state.pt` de 51 GB y el tamaño total de 410 GB dificultan su descarga y manejo en entornos con recursos limitados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen de los modelos base Qwen3.5 y de los datos de ajuste fino, no documentados.
- La segunda asignación del nodo borró el disco, por lo que los archivos añadidos después son deltas y no una copia completa consistente; hay que revisar `.files.tsv` para reconstruir el estado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/kerkoporta-artifacts-flame1
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B

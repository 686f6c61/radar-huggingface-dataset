# hhhhhjz3/kerkoporta-artifacts-flame1

## Resumen

`kerkoporta-artifacts-flame1` no es un modelo entrenado para inferencia, sino un archivo de artefactos de investigación publicado en Hugging Face por el usuario `hhhhhjz3`. Contiene una copia del directorio `artifacts/` del nodo de cómputo `orchard-flame-1`, realizada el 10 de diciembre de 2026 antes de que finalizara la asignación del nodo. El repositorio ocupa aproximadamente 348,6 GB y su estructura de directorios replica la del disco local del nodo.

El contenido principal son ejecuciones de entrenamiento (runs) con checkpoints de tipo `generator_<step>.pt` y `student_<step>.pt`, estados completos de entrenamiento (`state.pt`, de unos 51 GB cada uno), ficheros de respuestas (`answers_*.jsonl`), logs y configuraciones, además de adaptadores LoRA y modelos fusionados derivados de las bases `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B` (licencia Apache-2.0). El directorio dominante, `mg_touch/`, concentra unos 321 GB del total.

Su relevancia es documental y de reproducibilidad: permite inspeccionar el proceso de ajuste fino (SFT con LoRA) sobre modelos Qwen de la serie 3.5, así como los estados intermedios de entrenamiento, pero no constituye un modelo listo para desplegar ni una release con model card técnica de inferencia. No se declaran pipeline, licencia propia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de entrenamiento; las bases citadas son Qwen/Qwen3.5-4B y Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible como modelo único; las bases citadas son de 4B y 2B parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; las bases Qwen citadas son Apache-2.0 |
| Formato de pesos | safetensors (tag del repo), ademas de checkpoints `.pt` (PyTorch) y adaptadores LoRA |
| Tamano del repositorio | 348,6 GB |
| Fecha de creacion | 2026-12-10 |
| Fecha de actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura propia. Lo que contiene son artefactos de ejecuciones de ajuste supervisado (SFT) con LoRA sobre `Qwen/Qwen3.5-2B` (directorio `tmaxsft/`, unos 10 GB: adaptadores, checkpoints, modelos fusionados, jobs y logs) y modelos fusionados completos (`*_merged/`, unos 9 GB cada uno) que probablemente derivan de `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B`. El directorio `mg_touch/` (321 GB) agrupa runs con checkpoints de generador y estudiante, estados de entrenamiento completos de aproximadamente 51 GB cada uno, datos, sondas y logs en formato JSONL.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas de arquitectura o decodificación. Los ficheros `config.json` y `log.jsonl` incluidos en cada run contendrían presumiblemente los hiperparámetros, pero su contenido no se ha publicado en la model card.

## Capacidades

- No aplica como modelo único: el repositorio es un archivo de artefactos, no una release de inferencia.
- Los modelos fusionados incluidos podrían heredar las capacidades de las bases Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B, pero no se documentan en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Los ficheros `answers_*.jsonl` contienen salidas del modelo sobre tareas en sandbox, incluidas cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`) que, según el autor, son generaciones del modelo y no credenciales reales.

## Casos de uso

- Reproducción de experimentos de SFT: los directorios `tmaxsft/` y `mg_touch/` permiten reanudar o auditar ejecuciones de ajuste fino con LoRA sobre Qwen3.5-2B y Qwen3.5-4B, usando los checkpoints y estados de entrenamiento conservados.
- Análisis de dinámica de entrenamiento: los ficheros `log.jsonl` y `state.pt` (unos 51 GB cada uno) permiten estudiar la evolución de la pérdida, los pasos intermedios y el estado del optimizador.
- Investigación sobre destilación o entrenamiento generador-estudiante: la presencia de pares `generator_<step>.pt` y `student_<step>.pt` sugiere experimentos de este tipo que pueden examinarse y compararse.
- Evaluación de salidas en tareas de sandbox: los `answers_*.jsonl` recogen respuestas del modelo sobre tareas aisladas, útiles para análisis cualitativos de comportamiento y de filtración de cadenas sensibles.
- Auditoría de seguridad de artefactos: la presencia de cadenas con forma de credenciales en las salidas hace de este repositorio un caso de estudio sobre qué publicar y qué sanear antes de subir artefactos de investigación.
- Recuperación de modelos fusionados: los directorios `*_merged/` (unos 9 GB cada uno) permiten obtener pesos fusionados derivados de las bases Qwen para experimentación local, siempre que se verifique su configuración.
- Docencia y formación: sirve como ejemplo real de estructura de un directorio `artifacts/` de un nodo de cómputo, con runs, logs, configuraciones y estados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 348,6 GB para el repositorio completo; los estados de entrenamiento individuales rondan los 51 GB.
- VRAM para inferencia: no disponible, ya que no se publica un modelo único con configuración de despliegue. Los modelos fusionados de 2B y 4B podrían ejecutarse en GPUs de consumo si se confirman sus configuraciones, pero este dato no se documenta.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible para los artefactos; potencialmente sí para los modelos fusionados de 2B/4B, sin confirmación en la información proporcionada.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No procede una comparativa de rendimiento porque el repositorio no es un modelo evaluado. A modo de referencia estructural:

| Repositorio | Tipo | Tamano | Licencia | Uso previsto |
|---|---|---|---|---|
| hhhhhjz3/kerkoporta-artifacts-flame1 | Archivo de artefactos de investigación | 348,6 GB | no disponible | Auditoría y reproducción de entrenamientos |
| Qwen/Qwen3.5-2B | Modelo base | 2B parametros | Apache-2.0 | Inferencia y ajuste fino |
| Qwen/Qwen3.5-4B | Modelo base | 4B parametros | Apache-2.0 | Inferencia y ajuste fino |

No se dispone de datos de benchmarks ni de parámetros de contexto para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un volcado de artefactos sin model card de inferencia, sin pipeline declarado y sin evaluación publicada.
- Licencia del repositorio no especificada: aunque las bases Qwen citadas son Apache-2.0, los datos de tareas y el texto generado conservan los términos de sus fuentes, lo que puede imponer restricciones adicionales.
- Contiene cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`) en `answers_*.jsonl`; el autor afirma que son salidas del modelo en tareas en sandbox, pero conviene tratarlas como material sensible y no reutilizarlas.
- Los ficheros `state.pt` son estados completos de entrenamiento de unos 51 GB cada uno, lo que dificulta su descarga y manipulación en entornos con almacenamiento limitado.
- Las rutas en configuraciones y logs apuntan al clúster original y el nombre de la entidad W&B aparece reemplazado por `<wandb-entity>`, lo que rompe la reproducibilidad directa sin adaptación.
- No se incluyen los directorios locales de Weights & Biases, por lo que faltan curvas y métricas originales.
- Riesgo de alucinación y sesgos: no evaluables sin ejecutar los modelos fusionados; no hay información al respecto.
- Limitaciones de contexto e idioma: no disponibles.
- Uso comercial: incierto, al no declararse licencia propia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/kerkoporta-artifacts-flame1
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-2B

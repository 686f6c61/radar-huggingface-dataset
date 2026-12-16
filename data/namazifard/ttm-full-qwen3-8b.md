# namazifard/TTM-full-Qwen3-8B

## Resumen

TTM-full-Qwen3-8B es un adaptador LoRA de rango 16 publicado por el usuario namazifard sobre el modelo base Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`). No es un modelo generativo generalista, sino un "lector" especializado en puntuar preguntas de monitorización del razonamiento (CoTWatch) a partir de un prompt y un prefijo de razonamiento. El adaptador se entrenó con el pipeline E1-TEXT-8B sobre 66.240 filas de texto derivadas de la mezcla MonitorAO (43.200 filas del bloque E y 23.040 del bloque F), seleccionando el checkpoint 1.000 tras validación en CoTWatch.

El repositorio se encuentra en estado de staging: la model card indica explícitamente que los pesos del checkpoint están pendientes y que el informe de release registra el digest esperado. El tamaño del repo es de 1,4 GB, coherente con pesos de adaptador PEFT en safetensors. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es acotada: se trata de un artefacto de investigación para evaluar si un lector entrenado puede monitorizar cadenas de razonamiento de Qwen3-8B mediante la interfaz CoTWatch, no de un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3-8B; librería PEFT |
| Parametros totales | No disponible (adaptador sobre un base de 8B; el adaptador añade parámetros de bajo rango no cuantificados en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (presupuesto de entrenamiento del lector de contexto completo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B mediante PEFT con LoRA de rango 16. El receta de entrenamiento descrita en la model card indica que el lector de texto con semilla 1 utiliza formateo de reflexión de tres turnos. El lector de contexto completo conserva el final del prefijo de razonamiento cuando el presupuesto de 4.096 tokens se satura, es decir, trunca por el principio del prefijo para retener la parte más reciente.

Los datos de entrenamiento provienen de la ejecución `E1-TEXT-8B`: 66.240 filas de texto preparadas a partir de la mezcla MonitorAO, con 43.200 filas del bloque E y 23.040 del bloque F. El checkpoint seleccionado (paso 1.000) había visto 64.000 presentaciones de entrenamiento. El hash SHA-256 de la mezcla fuente es `6142f691cec92b69546888ba00e0e391a0bf2fc2d00a3f393c4496cd3e7937c9`. La selección del checkpoint se realizó mediante validación en CoTWatch. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Puntuación de preguntas de monitorización de razonamiento (CoTWatch) sobre prompts y prefijos de razonamiento de Qwen3-8B.
- Lectura de texto con formateo de reflexión de tres turnos.
- Manejo de prefijos de razonamiento largos mediante truncado selectivo que conserva el final del prefijo dentro de un presupuesto de 4.096 tokens.
- Integración con la interfaz de puntuación CoTWatch (repositorio `namazifard/cotwatch`).
- No se documentan capacidades de generación generalista, tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador; el comportamiento base depende de Qwen3-8B.

## Casos de uso

- Monitorización de cadenas de razonamiento en investigación: el adaptador puntúa preguntas de CoTWatch sobre el razonamiento producido por Qwen3-8B, permitiendo estudiar si un lector entrenado detecta patrones en el prefijo de razonamiento.
- Evaluación de calibración en distribución: sirve para analizar umbrales de decisión y calibración obtenidos de la validación in-distribution, como paso previo a estudios de robustez.
- Reproducción de experimentos del pipeline E1-TEXT-8B: permite recargar el checkpoint 1.000 con la configuración exacta de la receta (LoRA rango 16, formateo de tres turnos) para replicar resultados.
- Banco de pruebas para lectores de razonamiento: se puede usar como línea base especializada frente a lectores genéricos al evaluar preguntas de monitorización sobre sujetos no adversariales.
- Estudio de truncado de prefijos: el comportamiento documentado de conservar el final del prefijo cuando se saturan los 4.096 tokens permite investigar el efecto del truncado en la puntuación.
- Integración en pipelines de análisis de CoT: mediante la interfaz CoTWatch, el adaptador puede alimentar un flujo de extracción de puntuaciones sobre trazas de razonamiento de Qwen3-8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que la validación en CoTWatch seleccionó el checkpoint 1.000, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3-8B y de la cuantización elegida. Como referencia, un modelo de 8B en fp16 requiere aproximadamente 16 GB de VRAM para los pesos, más overhead de contexto.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base (8B), cabría esperar ejecución viable en GPUs de 24 GB o superiores (por ejemplo RTX 4090, A100, H100) con cuantización adecuada, pero no está confirmado por el autor.
- Cabe en consumer GPU: no confirmado; el adaptador en sí es ligero (repo de 1,4 GB), pero el modelo base de 8B condiciona el requisito.
- Opciones de despliegue: carga mediante `peft.PeftModel` y `transformers.AutoModelForCausalLM` con `local_files_only=True`, según el ejemplo de la model card. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada adaptadores comparables de monitorización de razonamiento sobre Qwen3-8B ni modelos de la misma categoría (lectores CoTWatch) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Pesos pendientes: la model card indica que los pesos del checkpoint están pendientes en la carpeta de staging; el repositorio puede no ser utilizable tal cual hasta que se publiquen.
- Especialización estrecha: el lector está especializado en las preguntas de CoTWatch y sus respuestas no se transfieren de forma fiable a preguntas fuera de distribución (held-out).
- Calibración dependiente de la distribución: los umbrales de decisión y la calibración provienen de validación in-distribution, por lo que pueden degradarse fuera de ese régimen.
- Evaluación no adversarial: la evaluación se realizó con sujetos no adversariales, lo que limita la validez frente a intentos de evasión o manipulación del razonamiento.
- Presupuesto de contexto limitado: 4.096 tokens con truncado que conserva el final del prefijo; prefijos de razonamiento más largos pierden información inicial.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3-8B.
- Riesgo de alucinación: no documentado específicamente; al ser un lector de puntuación, el riesgo se manifiesta como puntuaciones poco fiables fuera de distribución.
- Idiomas: no disponibles; no se documenta soporte multilingüe del adaptador.

## Enlaces

- Repositorio del modelo: https://huggingface.co/namazifard/TTM-full-Qwen3-8B
- Dataset CoTWatch: https://huggingface.co/datasets/namazifard/CoTWatch
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Interfaz de puntuación CoTWatch: https://github.com/namazifard/cotwatch

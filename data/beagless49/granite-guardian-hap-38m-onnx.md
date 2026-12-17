# Beagless49/granite-guardian-hap-38m-onnx

## Resumen

`Beagless49/granite-guardian-hap-38m-onnx` es una exportación al formato ONNX del modelo `ibm-granite/granite-guardian-hap-38m` de IBM, un clasificador de texto de 38 millones de parámetros basado en arquitectura RoBERTa. Su función es puntuar texto como contenido de odio, abuso o profanidad (HAP, por sus siglas en inglés *hate, abuse and profanity*), actuando como filtro de seguridad local en pipelines de moderación.

El repositorio lo publica el usuario Beagless49 como derivado del modelo original de IBM, con una única modificación: la conversión de formato de PyTorch a ONNX, manteniendo pesos y tokenizador sin cambios. Al ser un clasificador pequeño y ligero (0,2 GB de tamaño de repositorio), está pensado para ejecutarse en CPU o en GPUs de gama baja con baja latencia, integrándose como componente de guardarraíl en aplicaciones de generación de texto.

Su relevancia radica en que permite moderación de contenido reproducible y portable (formato ONNX ejecutable con ONNX Runtime) sin depender de servicios externos, bajo licencia Apache 2.0 y con un modelo base de IBM ampliamente utilizado en tareas de *guardian*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) para clasificación de texto |
| Parametros totales | 38 millones (38m, según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-guardian-hap-38m` emplea una arquitectura RoBERTa (encoder transformer) de 38 millones de parámetros, configurada para clasificación de texto con la etiqueta HAP. Se trata de un clasificador de una sola pasada sobre el texto de entrada, no de un modelo generativo.

La información disponible no detalla el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card del derivado indica únicamente que la conversión a ONNX no altera pesos ni tokenizador, por lo que las características de entrenamiento son las del modelo original de IBM.

La innovación técnica de este repositorio es exclusivamente de despliegue: la exportación a ONNX permite ejecutar el clasificador con ONNX Runtime en entornos sin PyTorch, con portabilidad entre CPU, GPU y dispositivos periféricos. El hash SHA-256 del archivo `model.onnx` está documentado para verificación de integridad.

## Capacidades

- Clasificación binaria o de puntuación de contenido de odio, abuso y profanidad (HAP) sobre texto.
- Generación de puntuaciones de seguridad utilizables como guardarraíl en pipelines de moderación.
- Ejecución local mediante ONNX Runtime, sin dependencia de frameworks de deep learning pesados.
- Integración como filtro previo o posterior a la salida de modelos generativos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling, al tratarse de un clasificador.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo puntúa cada mensaje entrante y permite bloquear o marcar automáticamente contenido HAP antes de su publicación, con latencia baja al ser un clasificador de 38M ejecutable en CPU.
- Guardarraíl de entrada en aplicaciones de chat con LLM: se sitúa antes del modelo generativo para descartar prompts abusivos y reducir el riesgo de respuestas dañinas.
- Guardarraíl de salida en sistemas generativos: se ejecuta sobre las respuestas del modelo para detectar y filtrar contenido inapropiado antes de mostrarlo al usuario.
- Filtrado de datasets de entrenamiento: permite limpiar corpus de texto antes de usarlos para ajuste de modelos, eliminando muestras con contenido HAP.
- Clasificación por lotes en pipelines de datos: al ser ONNX, se puede desplegar con ONNX Runtime en servidores de inferencia ligeros y procesar grandes volúmenes de texto sin GPU.
- Sistemas embebidos o de borde: el tamaño reducido (0,2 GB de repositorio) y el formato ONNX facilitan su despliegue en dispositivos con recursos limitados para moderación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (38M de parámetros), la huella en memoria es de decenas de megabytes, apta para CPU.
- GPU recomendadas: no se especifican; el modelo es lo suficientemente pequeño para ejecutarse en cualquier GPU consumer o en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Beagless49/granite-guardian-hap-38m-onnx | 38M | No disponible | Clasificación HAP | Apache 2.0 | ONNX |
| ibm-granite/granite-guardian-hap-38m | 38M | No disponible | Clasificación HAP | Apache 2.0 | PyTorch (safetensors) |
| Alternativas de moderación de texto | No disponible | No disponible | Clasificación de contenido | No disponible | No disponible |

La única comparación directa documentada es con el modelo base de IBM, del que este repositorio es una conversión de formato sin cambios en pesos ni tokenizador. No se dispone de datos de benchmarks comparativos con otros clasificadores de moderación.

## Limitaciones y advertencias

- Al ser un clasificador HAP, no genera texto ni resuelve tareas de razonamiento; su uso está restringido a puntuación de contenido.
- No se documentan sesgos conocidos ni evaluación de falsos positivos/negativos en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y negativos) al no haber métricas publicadas.
- La longitud de contexto soportada no está documentada, lo que limita conocer el tamaño máximo de texto por entrada.
- Los idiomas soportados no están documentados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción; se recomienda validar el modelo antes de desplegarlo.
- La integridad del archivo `model.onnx` puede verificarse mediante el hash SHA-256 documentado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beagless49/granite-guardian-hap-38m-onnx
- Modelo base: https://huggingface.co/ibm-granite/granite-guardian-hap-38m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

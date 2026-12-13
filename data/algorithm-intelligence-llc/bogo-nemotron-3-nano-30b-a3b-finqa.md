# algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA

## Resumen

BOGO-Nemotron-3-Nano-30B-A3B-FinQA es un ajuste fino de parámetros completos del modelo NVIDIA Nemotron-3-Nano-30B-A3B, desarrollado por Algorithm Intelligence LLC. El modelo está especializado en responder preguntas sobre documentos financieros (formularios 10-K, tablas de resultados, ratios) generando programas aritméticos ejecutables en lugar de prosa libre, siguiendo el formato del dataset FinQA. Su relevancia principal no reside tanto en la tarea como en la demostración técnica: es la prueba de concepto del optimizador BOGO, que permite entrenar todos los parámetros de un modelo de 30B en una sola GPU NVIDIA H200, algo que AdamW con estado de optimizador en 8 bits no consigue (necesita al menos dos tarjetas).

El modelo parte de la arquitectura Nemotron-H de NVIDIA, un transformer híbrido con capas Mamba/SSM y atención, con 31.577.937.344 parámetros totales y aproximadamente 3B activos por token (configuración MoE). El ajuste se realizó sobre una única época del split de entrenamiento de FinQA (6.251 preguntas, 7,70 millones de tokens) en 123 pasos, con una tasa sostenida de 12.184 tokens por segundo y un coste estimado de 0,88 dólares en una H200 a 5 dólares/hora.

El resultado es un modelo que pasa del 10,1% al 76,1% de acierto directo en el test de FinQA (1.147 preguntas, exactitud por ejecución) manteniendo gran parte del conocimiento previo: en PubMedQA, no entrenado, sube del 67,2% al 69,4% por verosimilitud. La licencia es la NVIDIA Nemotron Open Model License, que condiciona el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido con capas Mamba/SSM y atención; `nemotron_h`, requiere `trust_remote_code`) |
| Parametros totales | 31.577.937.344 (~31,6B) |
| Parametros activos | ~3B por token (configuración A3B del modelo base) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio recomendada (`--max-model-len 16384`); el máximo del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en BF16, 63 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Nemotron Open Model License (`nvidia-nemotron-open-model-license`) |
| Formato de pesos | safetensors (formato original del modelo base, BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del base: un transformer híbrido que combina capas de espacio de estados (Mamba/SSM) con capas de atención, lo que exige backend de atención Triton y caché SSM en float32 para servirse correctamente en vLLM. El ajuste fino es de parámetros completos (sin adaptadores ni capas congeladas) sobre los 31,6B parámetros, realizado con el optimizador BOGO de Algorithm Intelligence, orientado a reducir el estado de memoria del optimizador. El pico de memoria GPU reportado por `nvidia-smi` fue de 102.667 MiB de 143.771 MiB (71%) en una H200 de 141 GB.

Los datos de entrenamiento son exclusivamente el split de entrenamiento de FinQA (Chen et al., EMNLP 2021, commit `0f16e28`, licencia MIT): 6.251 preguntas, cada una con el texto del documento, la tabla serializada (una fila por línea, celdas separadas por ` | `), la pregunta y el programa gold como respuesta. Los ejemplos se concatenaron en bloques de 4.096 tokens (unas tres preguntas por bloque, 16 bloques por paso) y solo se entrena sobre las respuestas. No se mezcló ningún otro dataset y los splits de validación y test quedaron fuera. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la tarea.

## Capacidades

- Generación de programas aritméticos ejecutables sobre tablas financieras: operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum` y `table_average`, con referencias a resultados previos (`#k`) y constantes (`const_N`).
- Razonamiento numérico sobre documentos financieros: ratios, variaciones porcentuales, comparaciones entre periodos y agregados de filas de tabla.
- Modo con y sin razonamiento: con `enable_thinking: False` responde directamente; con razonamiento activado, el programa aparece tras la etiqueta think.
- Respuesta en formato estricto: el prompt de entrenamiento exige que la respuesta sea solo el programa, lo que facilita el parseo y la ejecución automática.
- Capacidades heredadas del modelo base (Nemotron-3-Nano-30B-A3B): generación de texto general, código y matemáticas, aunque no se han evaluado en este ajuste.
- Multilingüe: limitado al inglés según la model card.
- Tool calling y uso como agente: no documentado en la información disponible para este ajuste.

## Casos de uso

- Extracción de métricas de informes anuales: dado el texto y las tablas de un 10-K, el modelo devuelve un programa que calcula el ratio solicitado (por ejemplo, ROI entre dos ejercicios), ejecutable contra los datos originales para verificación.
- Automatización de análisis financiero repetitivo: pipelines que procesan cientos de tablas de resultados y generan cálculos auditables en lugar de respuestas en prosa, reduciendo el riesgo de errores de aritmética inventada.
- Validación de respuestas numéricas: al producir programas, cada respuesta puede ejecutarse y contrastarse contra los datos de la tabla, lo que permite un control de calidad determinista en producción.
- Generación de datasets sintéticos de razonamiento numérico: el modelo sirve para crear pares pregunta-programa sobre documentos nuevos y ampliar corpus de entrenamiento para otras tareas financieras.
- Asistentes de análisis documental con contexto largo: con 16.384 tokens de ventana puede ingerir el texto previo a la tabla, la tabla completa y el texto posterior en una sola pasada, cubriendo documentos de varias páginas.
- Investigación sobre entrenamiento eficiente: como artefacto reproducible del optimizador BOGO, se usa para estudiar ajuste fino completo de modelos de 30B en una sola GPU y comparar curvas de aprendizaje frente a ajustes con adaptadores.
- Evaluación de modelos híbridos SSM/atención en tareas estructuradas: permite medir cómo se comporta Nemotron-H en tareas de extracción y cálculo tras un ajuste supervisado corto.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo |
|---|---|---|
| FinQA test, respuesta directa (1.147 preguntas, exactitud por ejecución) | 10,1% | 76,1% |
| FinQA test, con razonamiento | 67,3% | 73,2% |
| PubMedQA test, por verosimilitud (500 preguntas, no entrenado) | 67,2% | 69,4% |
| PubMedQA test, respuesta directa | 38,2% | 47,6% |
| PubMedQA test, con razonamiento | 63,2% | 66,6% |

Condiciones de evaluación: decodificación greedy, servido con vLLM 0.18.1, una sola ejecución de entrenamiento y una sola semilla. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan 63 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB, H200) o dos GPU de 48 GB con paralelismo de tensor.
- Entrenamiento completo (referencia del autor): una NVIDIA H200 de 141 GB con pico de 102.667 MiB; AdamW con estado de optimizador en 8 bits requiere al menos dos tarjetas.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090); requeriría cuantización, para la que no se documentan pesos GGUF ni recetas en la información disponible.
- Despliegue recomendado: vLLM 0.18.1 con `--trust-remote-code --max-model-len 16384 --attention-backend TRITON_ATTN --mamba-ssm-cache-dtype float32`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Rendimiento de entrenamiento medido: 12.184 tokens/s sostenidos (0,114 dólares por millón de tokens a 5 dólares/hora); una época de FinQA en 10,5 minutos y 0,88 dólares.
- Throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (directa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Nano-30B-A3B-FinQA | ~31,6B totales / ~3B activos | 16.384 (config. vLLM) | 76,1% | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base) | ~31,6B totales / ~3B activos | no disponible | 10,1% | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas especializadas en FinQA de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el modelo base, del que solo se diferencia por el ajuste fino. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea: sus respuestas a preguntas tipo FinQA son programas, no prosa, y los porcentajes se expresan como fracción (0,2 para 20%).
- Solo se ha evaluado en FinQA y PubMedQA; no hay datos de robustez fuera de ese dominio ni de otros benchmarks.
- El prompt debe respetarse literalmente, incluido el párrafo final con la especificación del formato de respuesta; desviarse de él degrada la calidad.
- Idioma limitado al inglés; no se ha evaluado su comportamiento en castellano.
- Riesgo de alucinación en tablas o preguntas fuera de distribución: el programa generado puede referenciar filas o celdas inexistentes, por lo que conviene ejecutarlo y validar el resultado.
- Licencia NVIDIA Nemotron Open Model License: revisar las condiciones antes de un uso comercial; no es una licencia permisiva tipo Apache 2.0.
- El modelo base conserva sus propios sesgos y notas de seguridad, que se aplican a este ajuste.
- Nada de lo que produce constituye asesoramiento financiero.
- Requiere `trust_remote_code` por la arquitectura `nemotron_h`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Paper de FinQA (Chen et al., EMNLP 2021): no disponible en la información proporcionada
- Blog o documentación del optimizador BOGO: no disponible en la información proporcionada

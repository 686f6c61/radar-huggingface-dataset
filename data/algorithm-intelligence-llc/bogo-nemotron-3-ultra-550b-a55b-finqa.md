# algorithm-intelligence-llc/BOGO-Nemotron-3-Ultra-550B-A55B-FinQA

## Resumen

BOGO-Nemotron-3-Ultra-550B-A55B-FinQA es un ajuste fino completo (full fine-tune) del modelo NVIDIA Nemotron-3 Ultra de 550B parámetros, realizado por Algorithm Intelligence LLC sobre el conjunto de datos FinQA (preguntas sobre informes financieros de empresas que se responden con un programa corto de operaciones aritméticas y de tabla). El modelo se entrenó durante una sola época sobre FinQA, actualizando todos los parámetros sin usar adaptadores (no LoRA) y sin congelar ningún peso, con el objetivo declarado de demostrar que su optimizador BOGO permite entrenar un modelo de 550B en un único nodo de ocho GPU NVIDIA H200.

El modelo conserva la arquitectura Nemotron H (híbrida, con capas de atención y de estado recurrente Mamba) del modelo base, con 560.524.603.904 parámetros totales según los metadatos del Hub y aproximadamente 1.121 GB en BF16. Está orientado a la generación de texto en inglés para tareas de razonamiento financiero y FinQA, y se distribuye en formato safetensors con código personalizado (`nemotron_h`). Su relevancia actual radica en dos aspectos: por un lado, demuestra un flujo de entrenamiento completo de un modelo de 550B en hardware de un solo nodo; por otro, publica una mejora medible en precisión de ejecución en FinQA (del 69,9 % al 79,9 %) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida, tipo `nemotron_h`, con atención y capas de estado recurrente Mamba) |
| Parametros totales | 560.524.603.904 (metadatos del Hub); ~550B según el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la configuración de servicio de referencia usa `--max-model-len 8192` |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiqueta `license: other`) |
| Formato de pesos | safetensors (formato del modelo base, BF16) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` y hereda su arquitectura Nemotron H, una arquitectura híbrida que combina capas de atención con capas de estado recurrente (Mamba/SSM). El ajuste fino es de parámetros completos: una época sobre FinQA, 7,6 millones de tokens en 244 pasos, sin adaptadores y sin congelar pesos. El entrenamiento se realizó en un único nodo de ocho NVIDIA H200 (141 GB cada una), con un pico de memoria GPU de 142.287 MiB sobre 143.771 MiB en la tarjeta más cargada (99 %), y parte del estado de entrenamiento en memoria del host (unos 110 GB por tarjeta). El autor compara este requisito con AdamW con estado de optimizador de 8 bits, que necesitaría unos 3.300 GB (6 bytes por parámetro) y, por tanto, tres nodos de ocho H200 (24 tarjetas).

El entrenamiento alcanzó una tasa sostenida de 4.706 tokens por segundo (2,36 USD por millón de tokens a 40 USD/hora), con un tiempo de entrenamiento de 26,9 minutos (17,94 USD). El trabajo completo en un nodo alquilado, desde la descarga del modelo base de 1.121 GB hasta la subida del resultado, tardó 96 minutos y 8 segundos (64,09 USD), incluyendo descarga (3:38), carga en GPU (3:28), compilación de kernels (1:37), entrenamiento (26:59), evaluaciones (13:34), guardado (2:57), puntuación previa a la subida (2:51) y subida (39:01). El prompt de entrenamiento es un único turno de usuario con el texto del informe antes de la tabla, la tabla (una fila por línea, celdas separadas por ` | `), el texto posterior, la pregunta y la forma de respuesta esperada (un programa con operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`). No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a razonamiento financiero sobre informes de empresas (company filings).
- Respuesta a preguntas FinQA mediante la generación de un programa ejecutable de operaciones aritméticas y de tabla, en lugar de una respuesta en lenguaje natural.
- Operaciones de tabla soportadas en el formato de respuesta: `table_max`, `table_min`, `table_sum`, `table_average`, además de `add`, `subtract`, `multiply`, `divide`, `exp` y `greater`.
- Capacidad de razonamiento del modelo base (Nemotron 3 Ultra); el autor indica que no se ha medido el rendimiento de este ajuste con el razonamiento activado ni la retención de otras tareas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Extracción de métricas financieras de informes: el modelo recibe el texto y la tabla de un informe y devuelve un programa que calcula la métrica solicitada (por ejemplo, el ROI entre dos años), lo que permite automatizar la extracción de indicadores de informes anuales con una precisión de ejecución del 79,9 % en FinQA.
- Automatización de análisis de estados financieros: integrado en un pipeline que parsea el informe, construye el prompt con la tabla en el formato de entrenamiento y ejecuta el programa devuelto para obtener el valor numérico, reduciendo el trabajo manual de analistas.
- Generación de respuestas auditables: al devolver un programa en lugar de un número, cada respuesta es verificable y reproducible, lo que resulta adecuado para entornos de compliance y auditoría financiera.
- Evaluación comparativa de modelos financieros: sirve como referencia para medir cuánto aprende un modelo de 550B en una tarea estructurada con una sola época de ajuste completo, útil en investigación sobre eficiencia de entrenamiento.
- Demostración de entrenamiento a gran escala en un nodo: el modelo y su documentación sirven como caso práctico reproducible para equipos que quieran evaluar el coste y los requisitos de memoria de un full fine-tune de 550B con el optimizador BOGO.
- Servicio de preguntas y respuestas sobre tablas financieras en producción: desplegado con vLLM en ocho H200, puede atender consultas sobre tablas de informes con decodificación greedy y contexto de hasta 8192 tokens según la configuración de referencia.
- Investigación sobre optimizadores de memoria reducida: el modelo documenta el pico de memoria y la tasa de tokens por segundo alcanzados, lo que permite comparar el optimizador BOGO frente a AdamW de 8 bits en modelos de gran tamaño.

## Benchmarks y rendimiento

| FinQA test (1.147 preguntas) | Modelo base | Este modelo |
|---|---|---|
| Respuesta directa (precisión de ejecución) | 69,9 % | 79,9 % |
| Respuestas que no son un programa ejecutable | 101 | 3 |

Evaluación con decodificación greedy, servida con vLLM 0.18.1 en un nodo del mismo tipo. Un solo entrenamiento y una sola semilla. El autor indica que no se ha medido el rendimiento con el razonamiento activado ni la retención de otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 1.121 GB en BF16, por lo que necesita un nodo de ocho NVIDIA H200 (141 GB cada una) para caber en GPU; el autor indica que ocho H200 es el mínimo que da la tarjeta de NVIDIA para servir este modelo.
- GPU recomendadas: ocho NVIDIA H200 (141 GB) en un único nodo; el pico de memoria durante el entrenamiento fue de 142.287 MiB sobre 143.771 MiB en la tarjeta más cargada (99 %).
- ¿Cabe en GPU de consumo? No con los pesos en BF16; no se documentan cuantizaciones que permitan reducir el requisito a una GPU de consumo.
- Opciones de despliegue: vLLM 0.18.1 con `--trust-remote-code --tensor-parallel-size 8 --max-model-len 8192 --gpu-memory-utilization 0.965 --max-num-seqs 8 --max-num-batched-tokens 2048 --attention-backend TRITON_ATTN --mamba-ssm-cache-dtype float32`. El autor advierte que con el 98 % de cada tarjeta el motor arranca y se queda sin memoria en las primeras peticiones.
- Latencia y throughput estimados: no se documentan para inferencia; en entrenamiento se alcanzaron 4.706 tokens por segundo en un nodo de ocho H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (respuesta directa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Ultra-550B-A55B-FinQA | 560.524.603.904 | no disponible (config de servicio: 8192) | 79,9 % | OpenMDW 1.1 | Hugging Face, safetensors |
| NVIDIA Nemotron-3-Ultra-550B-A55B-BF16 (base) | ~550B | no disponible | 69,9 % | no disponible en la información proporcionada | Hugging Face, safetensors |
| NVIDIA Nemotron-3-Super-120B-A12B-BF16 | ~120B (12B activos) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face, safetensors |

Los datos de Nemotron-3-Super-120B-A12B-BF16 provienen únicamente de que el autor copió sus archivos de código (`configuration_nemotron_h.py` y `modeling_nemotron_h.py`) en este repositorio; no se dispone de resultados de FinQA para ese modelo en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés; no hay evidencia de capacidades multilingües.
- El ajuste se hizo sobre una única tarea (FinQA) y una sola época; el autor no ha medido la retención de otras capacidades del modelo base ni el rendimiento con razonamiento activado.
- Riesgo de alucinación y de programas no ejecutables: aunque las respuestas inválidas bajaron de 101 a 3 en el conjunto de test, no son cero.
- El formato de respuesta es estricto: el prompt debe incluir el texto antes de la tabla, la tabla con celdas separadas por ` | `, el texto posterior, la pregunta y el párrafo final de instrucciones de formato; desviarse de ese formato puede degradar la calidad.
- Restricciones de licencia: OpenMDW 1.1 (`license: other`), con enlace a https://openmdw.ai/license/1-1/; conviene revisar los términos antes de uso comercial.
- El repositorio incluye código personalizado (`configuration_nemotron_h.py` y `modeling_nemotron_h.py`) copiado sin cambios del repositorio de Nemotron 3 Super, con avisos de copyright de NVIDIA Corporation y The HuggingFace Inc. team bajo Apache License 2.0; el `config.json` original del modelo base está como `config.json.as-published`.
- El despliegue requiere ocho H200 y una configuración de memoria muy ajustada; con el 98 % de cada tarjeta el motor falla en las primeras peticiones.
- El autor advierte que la comparación con AdamW de 8 bits (3.300 GB, tres nodos) es aritmética y no se ejecutó.
- Un solo entrenamiento y una sola semilla: no hay estimación de varianza en los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Ultra-550B-A55B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Nemotron 3 Super (origen del código copiado): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- FinQA (repositorio): https://github.com/czyssrs/FinQA

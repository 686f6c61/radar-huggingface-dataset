# algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA

## Resumen

BOGO-Nemotron-3-Super-120B-A12B-FinQA es un ajuste fino completo (full fine-tune) del modelo NVIDIA-Nemotron-3-Super-120B-A12B-BF16, desarrollado por algorithm-intelligence-llc. El modelo base es un transformer híbrido de NVIDIA con arquitectura Nemotron-H (combinación de atención y capas SSM/Mamba), 123.611 millones de parámetros totales y aproximadamente 12.000 millones de parámetros activos por token (configuración MoE). Este ajuste especializa el modelo en la tarea FinQA: responder preguntas sobre el texto y las tablas de informes financieros (filings) de empresas, generando un programa de operaciones aritméticas como respuesta en lugar de prosa.

La relevancia del modelo reside en su enfoque de eficiencia: un único epoch de entrenamiento sobre 6.251 preguntas (7,82 millones de tokens) ejecutado en cuatro GPU H200 durante 33,5 minutos por 11,17 dólares. El resultado es un modelo que, con el razonamiento desactivado, alcanza un 79,2% de precisión de ejecución en el test de FinQA (1.147 preguntas), frente al 37,8% del modelo base sin ajustar en las mismas condiciones. Con el razonamiento activado, iguala al modelo base (72,0% frente a 72,1%) pero empleando la mitad de tokens por respuesta.

El modelo está pensado para servir con vLLM (versión 0.18.1 o superior) usando tensor parallelism de 4 y el backend de atención TRITON_ATTN, y se distribuye bajo la licencia NVIDIA Nemotron Open Model License. Es un modelo de un solo idioma (inglés) y de una sola tarea, sin evaluación más allá de FinQA y PubMedQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido con capas de atención y SSM/Mamba), MoE |
| Parametros totales | 123.611.033.088 (123,6 mil millones) |
 | Parametros activos | Aproximadamente 12 mil millones (indicado por el sufijo A12B del nombre base) |
| Longitud de contexto | No disponible en la información proporcionada (la configuración de servicio usa `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible (los pesos del repositorio están en BF16, formato del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Safetensors (BF16), con código personalizado (`--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Super-120B-A12B-BF16 emplea la arquitectura Nemotron-H, un diseño híbrido que combina capas de atención con capas de espacio de estados (SSM, tipo Mamba). Según la configuración de servicio documentada, el modelo requiere un backend de atención específico (`TRITON_ATTN`) y un tipo de caché SSM en float32 (`--mamba-ssm-cache-dtype float32`), lo que confirma la presencia de componentes SSM. La estructura MoE implica que, aunque el modelo tiene 123,6 mil millones de parámetros totales, solo activa aproximadamente 12 mil millones por token, lo que reduce el coste computacional de inferencia.

El ajuste fino es un full fine-tune: todos los pesos del modelo fueron entrenados durante un epoch sobre el split de entrenamiento de FinQA (Chen et al., EMNLP 2021), compuesto por 6.251 preguntas y 7,82 millones de tokens, en el commit `0f16e28` del repositorio del dataset (licencia MIT). No se usaron adaptadores ni se mezclaron otros datos. El entrenamiento se ejecutó en cuatro GPU NVIDIA H200 con un pico de memoria de 106,5 GB por tarjeta, a una tasa sostenida de 8.089 tokens por segundo (0,687 dólares por millón de tokens), con 312 pasos de 20 preguntas cada uno. El prompt de entrenamiento incluye el texto del filing antes de la tabla, la tabla en formato de filas separadas por saltos de línea y celdas unidas por ` | `, el texto posterior, la pregunta y una instrucción final que especifica el formato de programa esperado (operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`, con argumentos numéricos, constantes `const_N` o referencias `#k` a pasos anteriores). La respuesta objetivo es el programa gold. No se documenta el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de programas aritméticos sobre tablas financieras: el modelo produce secuencias de operaciones (por ejemplo, `subtract(101, 114), divide(#0, 114)`) que se ejecutan sobre la tabla del filing para obtener la respuesta numérica.
- Razonamiento con modo thinking: soporta un turno con razonamiento activado, donde el programa aparece tras la etiqueta think de cierre; en este modo iguala la precisión del modelo base con aproximadamente la mitad de tokens.
- Respuesta directa sin razonamiento: con `enable_thinking: False` en el template de chat, genera el programa en unas 20 tokens, alcanzando el 79,2% de precisión de ejecución en FinQA.
- Comprensión de tablas en texto plano: procesa tablas serializadas con filas por línea y celdas separadas por ` | `, incluyendo operaciones agregadas sobre filas nombradas (`table_sum`, `table_average`, etc.).
- Procesamiento de documentos financieros largos: el prompt incluye el texto completo del filing antes y después de la tabla, con una ventana de servicio configurable (16.384 tokens en la configuración documentada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés; el modelo base y el ajuste están etiquetados únicamente con `en`.
- Visión o audio: no disponible.

## Casos de uso

- Extracción automatizada de métricas financieras de informes anuales: el modelo recibe el texto y la tabla de un 10-K o informe similar y devuelve un programa que calcula ratios como el ROI o el crecimiento interanual, adecuado para pipelines de análisis fundamentalista donde se requiere trazabilidad del cálculo.
- Verificación de cálculos en auditoría: dado un filing y una cifra reportada, el modelo genera el programa que reproduce el cálculo, lo que permite a un auditor comprobar la lógica aritmética subyacente sin revisar manualmente la tabla.
- Poblamiento de bases de datos financieras: integrado en un proceso ETL, el modelo transforma preguntas estandarizadas sobre tablas de filings en programas ejecutables que alimentan un motor de cálculo, reduciendo el trabajo manual de extracción.
- Asistente de análisis para equipos de research: con el razonamiento desactivado y respuestas de unas 20 tokens, el modelo ofrece baja latencia para consultas interactivas sobre tablas de comparables (por ejemplo, series de ingresos netos o índices S&P 500).
- Generación de explicaciones auditables: como la salida es un programa y no prosa, cada respuesta es reproducible y verificable paso a paso, lo que encaja en entornos regulados donde se exige justificar cada cifra.
- Evaluación comparativa de modelos financieros: el modelo sirve como referencia de fine-tune eficiente (33,5 minutos y 11,17 dólares en cuatro H200) para equipos que quieran replicar el flujo con sus propios datasets tabulares.
- Procesamiento por lotes de preguntas FinQA en investigación: con vLLM y tensor parallelism 4, el modelo puede servir grandes volúmenes de preguntas del benchmark para experimentos de evaluación reproducibles.

## Benchmarks y rendimiento

Resultados en el test de FinQA (1.147 preguntas, precisión de ejecución: el programa generado se ejecuta sobre la tabla y debe coincidir con el resultado gold a cinco decimales; decodificación greedy con vLLM 0.18.1):

| Metrica | Super sin ajustar | Este modelo |
|---|---|---|
| Respuesta directa (razonamiento off, ~20 tokens) | 37,8% (434) | 79,2% (908) |
| Respuesta con razonamiento on | 72,1% (827) | 72,0% (826) |
| Tokens por respuesta con razonamiento on | 627 | 319 |

Resultados en PubMedQA (500 preguntas de test etiquetadas por expertos, sí/no/tal vez), como comprobación de que el resto del modelo se conserva:

| Metrica | Super sin ajustar | Este modelo |
|---|---|---|
| Por verosimilitud de las tres respuestas | 81,0% | 81,0% |
| Respuesta directa | 66,6% | 68,2% |
| Respuesta con razonamiento on | 73,4% | 72,4% |

Notas del autor: el error estándar del test es de aproximadamente 1,2 puntos; una segunda ejecución de entrenamiento con los mismos ajustes obtuvo 80,0% en respuesta directa y 74,0% con razonamiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 247 GB (tamaño del modelo base descargado según la model card); el repositorio completo pesa 488,6 GB. Con cuatro GPU H200 (151 GB por tarjeta), el pico de memoria durante el entrenamiento fue de 106,5 GB por tarjeta.
- GPU recomendadas: cuatro NVIDIA H200 para la configuración documentada con tensor parallelism 4; el modelo base requiere hardware de clase数据中心 por su tamaño en BF16.
- ¿Cabe en GPU de consumo? No en BF16. No se documentan cuantizaciones GGUF o de otro tipo en la información disponible, por lo que no se puede confirmar su viabilidad en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM 0.18.1 o superior con `--trust-remote-code --max-model-len 16384 --tensor-parallel-size 4 --attention-backend TRITON_ATTN --mamba-ssm-cache-dtype float32`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron 8.089 tokens por segundo a una tasa de 0,687 dólares por millón de tokens en cuatro H200. No se proporcionan cifras de latencia o throughput de inferencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | FinQA (directo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BOGO-Nemotron-3-Super-120B-A12B-FinQA | 123,6 mil millones | ~12 mil millones | No disponible (servicio a 16.384) | 79,2% | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (base) | 123,6 mil millones | ~12 mil millones | No disponible | 37,8% | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas especializadas en FinQA de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base sin ajustar, del que se dispone de resultados en las mismas condiciones de evaluación. No se dispone de información sobre otros modelos especializados en FinQA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una sola tarea: sus respuestas a preguntas estilo FinQA son programas, no prosa, y no ha sido evaluado más allá de FinQA y PubMedQA.
- Los porcentajes se devuelven como fracción (0,2 para 20%), siguiendo el formato del dataset; hay que tenerlo en cuenta al interpretar las salidas.
- Los documentos de FinQA son filings del S&P 500 de 1999 a 2019, en inglés; el modelo no está entrenado para otros idiomas ni para documentos fuera de ese dominio temporal y geográfico.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el modelo puede generar programas sintácticamente válidos pero incorrectos si la tabla o la pregunta se desvían del formato de entrenamiento.
- Sesgos conocidos: no disponible en la información proporcionada; se remite a la model card del modelo base.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License puede imponer condiciones para uso comercial; debe revisarse el enlace de la licencia antes de desplegar en producción.
- Requiere `--trust-remote-code` y una configuración específica de vLLM (backend TRITON_ATTN, caché SSM en float32); no se garantiza compatibilidad con otros motores de inferencia.
- El prompt debe respetar el formato exacto de entrenamiento, incluido el párrafo final con las instrucciones de programa; desviarse de él puede degradar la precisión.
- El modelo no constituye asesoramiento financiero; se aplican las limitaciones y notas de seguridad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Paper FinQA (Chen et al., EMNLP 2021): no disponible en la información proporcionada

# algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA

## Resumen

BOGO-Nemotron-3-Nano-30B-A3B-FinQA es un ajuste fino completo (full fine-tune, sin adaptadores) del modelo NVIDIA Nemotron 3 Nano 30B-A3B, desarrollado por algorithm-intelligence-llc. El modelo base emplea una arquitectura híbrida Nemotron-H (transformer con componentes de espacio de estados) y un diseño de mezcla de expertos con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Este ajuste especializa el modelo en FinQA, una tarea de razonamiento numérico sobre el texto y las tablas de informes financieros (filings) de empresas del S&P 500.

El problema que resuelve es concreto: dada una pregunta sobre un informe financiero con tablas, el modelo genera un programa de operaciones aritméticas y de agregación de tablas que, al ejecutarse, produce la respuesta numérica correcta. El ajuste entrena todos los pesos durante una época sobre el split de entrenamiento de FinQA (6.251 preguntas), sin mezclar datos adicionales. Según la model card, el resultado es un salto notable en precisión de respuesta directa: del 10,1% del modelo base al 75,6% del ajustado, con decodificación voraz y desactivando el modo de razonamiento.

La relevancia actual reside en su eficiencia: el ajuste completo se ejecutó en una única GPU H200 en 21,4 minutos por 1,78 dólares, y el modelo resultante se sirve con vLLM como el base. Es un ejemplo de especialización barata y reproducible sobre un modelo abierto de tamaño medio, con licencia derivada de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida transformer / espacio de estados, según modelo base) |
| Parámetros totales | 31.577.937.344 (31,6B) |
| Parámetros activos | Aproximadamente 3B (diseño A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servicio usa `--max-model-len 16384`) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Safetensors (formato del modelo base, `transformers`, requiere `trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nemotron 3 Nano 30B-A3B, identificada en los tags como `nemotron_h`, una arquitectura híbrida que combina capas de atención con capas de espacio de estados (SSM), y un diseño de mezcla de expertos con unos 3.000 millones de parámetros activos por token sobre 31,6B totales. El ajuste es un full fine-tune: se entrenaron todos los pesos, no un adaptador, y los archivos publicados son el modelo completo en el formato del base, cargable donde lo sea el base.

El entrenamiento usó exclusivamente el split de entrenamiento de FinQA (Chen et al., EMNLP 2021, commit `0f16e28`, licencia MIT): 6.251 preguntas, 7,77 millones de tokens, una época, 520 pasos de 12 preguntas. Cada ejemplo es un único turno de usuario con el texto anterior a la tabla, la tabla (una fila por línea, celdas separadas por ` | `), el texto posterior, la pregunta y la forma de la respuesta (un programa con operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`). La respuesta de entrenamiento es el programa dorado. No se mezclaron otros datos ni se entrenó sobre validación o test. El run se ejecutó en una H200 con 88,1 GB de memoria pico, a 9.668 tokens por segundo en régimen estable (0,144 dólares por millón de tokens).

## Capacidades

- Generación de programas aritméticos y de agregación de tablas sobre informes financieros, en el formato exacto de FinQA.
- Razonamiento numérico multi-paso: encadena operaciones referenciando resultados previos con `#k`.
- Operaciones de tabla: `table_max`, `table_min`, `table_sum`, `table_average` sobre filas nombradas.
- Respuesta directa (modo razonamiento desactivado, ~20 tokens) o con razonamiento activado (programa tras las etiquetas think).
- Comprensión de texto y tablas financieras en inglés (informes S&P 500 de 1999 a 2019).
- Servible con tool calling / function calling según las capacidades del modelo base (no evaluado específicamente en este ajuste).
- Capacidades generales del modelo base (texto, código, matemáticas) presumiblemente conservadas, aunque solo se validaron con PubMedQA.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Extracción de métricas financieras: dado el texto y la tabla de un informe, el modelo genera el programa que calcula un ratio (ROI, variación porcentual, suma de una fila) y lo devuelve ejecutable, integrándose en un pipeline de extracción estructurada.
- Automatización de análisis de filings: procesar lotes de informes S&P 500 y responder preguntas numéricas con programas verificables, reduciendo la necesidad de revisión manual.
- Verificación de cálculos en auditoría: el programa generado es auditable paso a paso, lo que permite trazar cómo se obtuvo cada cifra y contrastarla con el resultado dorado.
- Generación de datasets sintéticos de QA financiero: usar el modelo para producir pares pregunta-programa sobre tablas y ampliar corpus de entrenamiento o evaluación.
- Asistente de research cuantitativo: responder preguntas sobre series históricas de tablas corporativas con salida numérica exacta (a cinco decimales) en lugar de prosa.
- Evaluación comparativa de modelos: servir como referencia especializada para medir la brecha entre razonamiento general y razonamiento numérico afinado en tareas de tabla.
- Integración en agentes: el programa de salida puede ejecutarse como herramienta dentro de un agente mayor que consulte tablas y valide resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Exactitud de ejecución sobre las 1.147 preguntas de test de FinQA (decodificación voraz, vLLM 0.18.1):

| Métrica | Nano sin ajustar | Este modelo |
|---|---|---|
| Respuesta directa (razonamiento off, ~20 tokens) | 10,1% (116) | 75,6% (867) |
| Respuesta con razonamiento on | 67,3% (772) | 73,3% (841) |
| Tokens por respuesta con razonamiento on | 1.094 | 315 |

Referencia adicional: el Nemotron 3 Super (120B) sin ajustar obtiene 37,8% directo y 72,1% con razonamiento sobre las mismas preguntas. El error estándar del test es de aproximadamente 1,3 puntos.

Control fuera de dominio, PubMedQA (500 preguntas, sí/no/tal vez):

| Métrica | Nano sin ajustar | Este modelo |
|---|---|---|
| Por verosimilitud de las tres respuestas | 67,2% | 67,6% |
| Respuesta directa | 38,2% | 45,4% |
| Respuesta con razonamiento on | 63,2% | 62,8% |

## Requisitos de hardware

- VRAM estimada en BF16: el run de entrenamiento usó 88,1 GB pico; para inferencia con vLLM se requiere una GPU de al menos 80 GB (H100, H200, A100 80GB) para servir el modelo completo en BF16.
- GPU recomendadas: H200 o H100 para servicio en BF16; A100 80GB como mínimo práctico.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización (GGUF/AWQ) no publicada en este repositorio, por lo que no está disponible por defecto.
- Despliegue: vLLM 0.18.1 con `--trust-remote-code --max-model-len 16384 --attention-backend TRITON_ATTN --mamba-ssm-cache-dtype float32`; compatible con `transformers` y endpoints compatibles.
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento alcanzó 9.668 tokens/s en H200. La respuesta directa es de ~20 tokens y la respuesta con razonamiento de ~315 tokens, lo que reduce el coste frente al base (1.094 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (directo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BOGO-Nemotron-3-Nano-30B-A3B-FinQA) | 31,6B (≈3B activos) | No disponible (servicio a 16K) | 75,6% | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Nano 30B-A3B (base) | 31,6B (≈3B activos) | No disponible | 10,1% | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Super 120B (base) | 120B | No disponible | 37,8% | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de datos de otros ajustes FinQA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea: las respuestas a preguntas de estilo FinQA son programas, no prosa; no se evaluó más allá de FinQA y PubMedQA.
- Devuelve porcentajes como fracción (0,2 para 20%), según el formato del dataset.
- Dominio limitado a informes S&P 500 de 1999 a 2019 en inglés; no cubre otros idiomas ni otros tipos de documento.
- Riesgo de alucinación en programas: operaciones o referencias de tabla incorrectas pueden producir resultados numéricos plausibles pero erróneos.
- Licencia derivada: se distribuye bajo la NVIDIA Nemotron Open Model License; el uso comercial está sujeto a sus términos (consultar el enlace de licencia).
- Un solo run de entrenamiento y una sola semilla; el error estándar del test es de ~1,3 puntos.
- No es asesoramiento financiero; aplican las limitaciones y notas de seguridad del modelo base.
- Requiere `trust-remote-code` y backend específico en vLLM; no se publican cuantizaciones para consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Nano-30B-A3B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA

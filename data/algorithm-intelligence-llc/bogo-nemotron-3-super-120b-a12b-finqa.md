# algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA

## Resumen

BOGO-Nemotron-3-Super-120B-A12B-FinQA es un ajuste fino completo de NVIDIA Nemotron 3 Super (120B parámetros totales, 12B activos en arquitectura MoE) realizado por Algorithm Intelligence LLC sobre el conjunto de datos FinQA. El modelo resuelve preguntas numéricas sobre informes financieros corporativos (company filings) generando programas ejecutables con operaciones aritméticas y de agregación sobre tablas, en lugar de respuestas en prosa libre.

Su relevancia no reside tanto en la tarea financiera como en la demostración técnica que acompaña: el ajuste fino de todos los pesos de un modelo de 120B se completó en un solo nodo de cuatro NVIDIA H200, algo que AdamW con estado de optimizador en 8 bits no permite (requeriría ocho tarjetas). El autor atribuye esta eficiencia a su optimizador BOGO, orientado a reducir el estado de memoria del entrenamiento.

El modelo parte de la licencia NVIDIA Nemotron Open Model License, está entrenado únicamente en inglés y se distribuye en formato safetensors con código personalizado (arquitectura `nemotron_h`), requiriendo `--trust-remote-code` para su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida, etiqueta `nemotron_h` en transformers) |
| Parámetros totales | 123.611.033.088 (~123,6B) |
| Parámetros activos | 12B (según denominación A12B del modelo base) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio indicada (`--max-model-len 16384`) |
| Tipos de cuantización | No disponible (el autor solo documenta BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (formato del modelo base, BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, una topología híbrida que combina atención con capas de espacio de estados (SSM, tipo Mamba), tal como sugiere el flag `--mamba-ssm-cache-dtype float32` en la receta de vLLM. Se trata de un modelo de mezcla de expertos (MoE) con 123,6B parámetros totales y 12B activos. No se detalla en la información disponible la composición exacta de capas, el número de expertos ni la distribución de atención frente a SSM.

El ajuste fino es de parámetros completos (full fine-tune, sin adaptadores ni capas congeladas) sobre el split de entrenamiento de FinQA (6.251 preguntas, commit `0f16e28`, licencia MIT). Los ejemplos se concatenan en bloques de 4.096 tokens (unas tres preguntas por bloque, 8 bloques por paso) y solo se entrena sobre las respuestas (los programas gold). No se mezcló ningún otro dato ni se aplicó RLHF/DPO documentado. El entrenamiento se ejecutó en cuatro H200 (141 GB cada una) con un pico de 94.771 MiB en la tarjeta más cargada (66% de ocupación), a 9.668 tokens/segundo, completando una época en 247 pasos y 22,5 minutos en arranque en caliente.

## Capacidades

- Generación de programas ejecutables para preguntas numéricas sobre tablas financieras, con operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum` y `table_average`.
- Respuesta directa (sin razonamiento) o con modo de razonamiento activable mediante `enable_thinking`; la respuesta final aparece tras la etiqueta think de cierre.
- Comprensión de contexto tabular con formato específico (una fila por línea, celdas separadas por ` | `) y texto anterior y posterior a la tabla.
- Razonamiento multi-paso encadenado mediante referencias `#k` a resultados de pasos previos.
- Capacidades heredadas del modelo base (generación de texto general, código, matemáticas) no evaluadas en esta ficha.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Extracción de métricas financieras de informes anuales: el modelo transforma preguntas como "¿cuál fue el ROI de 2011 a 2012?" en programas verificables ejecutables sobre la tabla, lo que permite auditar cada respuesta paso a paso.
- Automatización de análisis de estados financieros en pipelines de research: dado un filing y una batería de preguntas, se generan programas que se ejecutan contra la tabla y producen resultados numéricos reproducibles.
- Construcción de bases de datos de ratios financieros: el formato de salida programático facilita el parsing y la validación automática frente a cálculos manuales.
- Evaluación comparativa de modelos en tareas de razonamiento numérico sobre tablas (FinQA como benchmark), sirviendo como referencia de ajuste fino completo.
- Generación de explicaciones auditables: al devolver un programa en lugar de prosa, un sistema downstream puede trazar qué celdas de la tabla se usaron y con qué operación.
- Investigación sobre optimizadores de memoria eficiente: el modelo es un artefacto reproducible de la técnica BOGO aplicada a un modelo de 120B, útil para estudiar viabilidad de full fine-tuning en hardware limitado.

## Benchmarks y rendimiento

| FinQA test (1.147 preguntas) | Modelo base | Este modelo |
|---|---|---|
| Respuesta directa | 37,8% | 78,6% |
| Con razonamiento | 72,1% | 76,0% |

| PubMedQA test (500 preguntas, no entrenado) | Modelo base | Este modelo |
|---|---|---|
| Por verosimilitud | 81,0% | 79,6% |
| Respuesta directa | 66,6% | 67,0% |
| Con razonamiento | 73,4% | 72,6% |

FinQA se puntúa por exactitud de ejecución, con decodificación greedy servida por vLLM 0.18.1. Una única ejecución con una semilla; tres ejecuciones anteriores sobre lotes de 20 preguntas obtuvieron entre 79,2% y 80,0% en respuesta directa y entre 72,0% y 74,0% con razonamiento. El autor no publica resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo en BF16 ocupa 247 GB, por lo que requiere al menos 4 GPU de 80 GB o 2 de 141 GB para inferencia en precisión completa.
- GPU recomendadas: NVIDIA H200 (141 GB) en configuración tensor-parallel de 4, tal como documenta el autor; también viable en H100 80GB con tensor-parallel 4 u 8.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; requeriría cuantización agresiva no documentada por el autor.
- Despliegue: vLLM 0.18.1 con `--trust-remote-code --max-model-len 16384 --tensor-parallel-size 4 --attention-backend TRITON_ATTN --mamba-ssm-cache-dtype float32`.
- Throughput de entrenamiento documentado: 9.668 tokens/segundo en 4×H200. No se publica latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA directo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Super-120B-A12B-FinQA | 123,6B (12B activos) | 16.384 | 78,6% | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Super 120B-A12B (base) | 123,6B (12B activos) | No disponible | 37,8% | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de tamaño y tarea equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros ajustes FinQA comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado en una única tarea: sus respuestas a preguntas estilo FinQA son programas, no prosa, y los porcentajes se expresan como fracción (0,2 para 20%).
- Solo evaluado en FinQA y PubMedQA; el autor declara explícitamente que no se ha evaluado más allá de esas dos pruebas.
- Riesgo de alucinación en preguntas fuera de distribución o tablas con formato distinto al de entrenamiento; la salida programática puede fallar al ejecutarse si referencia celdas inexistentes.
- Solo inglés; sin soporte multilingüe documentado.
- Restricciones de licencia: es una obra derivada de NVIDIA Nemotron 3 Super y se distribuye bajo la NVIDIA Nemotron Open Model License; la sección 3 exige incluir copia de la licencia al redistribuir el modelo o derivados. Revisar términos para uso comercial.
- No constituye asesoramiento financiero; aplican las limitaciones y notas de seguridad del modelo base.
- Requiere `--trust-remote-code` por el código personalizado de la arquitectura, lo que implica ejecutar código no auditado por defecto.
- Una sola ejecución de entrenamiento con una semilla; la varianza entre ejecuciones anteriores sugiere fluctuación de aproximadamente 1-2 puntos en FinQA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Paper FinQA (Chen et al., EMNLP 2021): https://arxiv.org/abs/2109.00122

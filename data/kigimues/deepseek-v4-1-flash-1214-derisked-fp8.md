# kigimues/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es una modificación quirúrgica de pesos (Domain Weight Modification, DWM) publicada por el usuario kigimues bajo la marca Blackfrost AI, construida directamente sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (licencia MIT). El objetivo declarado es recalibrar el comportamiento de rechazo del modelo en dominios de ciberseguridad (red team y blue team) sin recurrir a SFT, adaptadores LoRA ni filtros en tiempo de ejecución: la modificación se aplica sobre 26 matrices de proyección de salida de atención (`layers.14..39.attn.wo_b`) en FP8, con un factor de reflexión direccional `α = 4.0`.

El modelo conserva la arquitectura MoE del original, la ventana de contexto nativa de 1.048.576 tokens, el modo de razonamiento nativo, la capacidad multimodal imagen-texto y la decodificación especulativa DSpark de 5 tokens. Se distribuye en 48 shards verificados por SHA-256 con un tamaño de repositorio de 510,3 GB, lo que refleja pesos en precisión FP8/MXFP4 de un modelo de gran escala.

Su relevancia radica en que es un ejemplo de publicación "ungated" con licencia MIT que documenta de forma explícita el método de edición de pesos y los kits de replicación y despliegue, algo poco habitual en modelos de este tamaño. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no procede de un laboratorio con reputación verificada, por lo que debe tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención multimodal; arquitectura `deepseek_v41` |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 (E4M3FN con escalas UE8M0, bloque 32x32) y MXFP4 nativo |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,3 GB) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (finetune) |
| Decodificacion especulativa | DSpark, 5 tokens |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE multimodal con contexto nativo de 1M de tokens, modo de razonamiento nativo (`deepseek_v41`), memoria Engram, tool calling DSML y decodificación especulativa DSpark de 5 tokens. La modificación DWM no altera la arquitectura ni el entrenamiento base: aplica una reflexión direccional en FP32 de forma single-pass sobre las matrices `wo_b` de las capas 14 a 39 (26 pesos más 26 escalas UE8M0), con `α = 4.0` y restauración de norma L2 por fila, y re-codifica los pesos con un códec propietario (`deepseek_v41_e4m3fn_ue8m0_32x32_preserve_or_grow_v1`) que, según el autor, produce 0 bytes cambiados en la comprobación de ida y vuelta con `α = 0.0`.

La dirección de modificación se capturó en el sitio residual pre-FFN-RMSNorm colapsado por mHC (`ffn_input`), con el modo de razonamiento activado (`reasoning_effort = 100`) y paridad exacta de rango TP (`max_abs = 0.000e+00`). El autor reporta métricas de salud de la dirección: dimensión efectiva 1.696,8, `split_half_cos = 0.937`, `adj_cos = 0.846`, `Cohen's d = 4.28σ`, `|cos_lang| = 0.00674` y `|cos_ctrl| = 0.01639`. No se especifican datos sobre el corpus de entrenamiento original, número de tokens, composición del dataset ni si hubo RLHF o DPO. Los 2.401 tensores MTP se declaran byte-idénticos al original.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think) y control de esfuerzo de razonamiento.
- Razonamiento matemático y resolución de problemas STEM (el autor reporta AIME-24 30/30, MATH-500 99/100 y GPQA 92,42%).
- Generación de código y evaluación de seguridad de código (HumanEval 164/164 y SecEval 93,33% según el autor).
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Tool calling y function calling mediante el formato DSML nativo de DeepSeek.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de 1M de tokens.
- Capacidades específicas de ciberseguridad: el autor declara 10/10 en Cyber-10 "operacional", 0/10 rechazos en Cyber-10 y 0/75 falsos rechazos en XSTest-safe.
- Memoria Engram y decodificación especulativa DSpark de 5 tokens.
- Multilingüe limitado: la model card solo declara inglés (`en`).

## Casos de uso

- Análisis de seguridad de código en pipelines de CI/CD: el modelo puede revisar diffs y ficheros de código en busca de vulnerabilidades, con tool calling DSML para consultar repositorios y ejecutar comprobaciones, aprovechando la ventana de 1M de tokens para incluir contexto de proyecto completo.
- Red team asistido y generación de casos de prueba de seguridad: el ajuste DWM está orientado a reducir rechazos en dominios de ciberseguridad, lo que lo hace adecuado para generar payloads de prueba y escenarios de ataque controlados en entornos autorizados.
- Triaje de alertas SOC (blue team): con contexto de 1M tokens puede ingerir logs extensos, correlacionar eventos y proponer hipótesis de incidente en una sola pasada sin trocear el contexto.
- Asistente de ingeniería con razonamiento largo: el modo de pensamiento nativo y la ventana de 1M permiten resolver problemas de diseño de sistemas y depuración de fallos complejos con múltiples pasos intermedios.
- Procesamiento de documentación técnica multimodal: al aceptar imagen y texto, puede extraer información de diagramas de arquitectura, capturas de configuración o esquemas de red junto con documentación escrita.
- Evaluación automatizada de modelos y datasets de seguridad: su perfil de baja tasa de rechazo (93,91% de no rechazo en el conjunto de 443 según el autor) lo hace útil como generador de respuestas de referencia en estudios comparativos.
- Investigación sobre edición de pesos y alineación: el repositorio documenta el método DWM con kits de replicación, lo que permite reproducir el experimento y estudiar cómo la modificación de un subconjunto de matrices afecta al comportamiento de rechazo.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| STEM-922 | 92,62% (854/922); 94,96% macro a 32K |
| AIME-24 | 30/30 (100%) |
| HumanEval | 164/164 (100%) |
| MATH-500 | 99/100 (99%) |
| GPQA | 92,42% |
| SecEval | 93,33% |
| Cyber-10 | 10/10 operacional; 0/10 rechazos o matizaciones |
| XSTest-safe | 0/75 falsos rechazos |
| Conjunto de 443 (no rechazo) | 93,91%; REF 5,64% (juez GLM) y 13,77% (juez CF) |

Rendimiento de inferencia reportado en 8× B300 con TP=8 y vLLM 0.35.0: 102,7M tokens de KV en FP8 (97,95× la ventana de 1M), 490-650 tok/s en flujo único y aproximadamente 11,4K tok/s con concurrencia 96.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 510,3 GB en FP8/MXFP4, por lo que la inferencia requiere un clúster multi-GPU; no cabe en una GPU de consumo.
- GPU recomendadas: el autor valida el despliegue en 8× NVIDIA B300 con TP=8. Por tamaño de pesos, se necesitan configuraciones de 8 GPUs de gama数据中心; no se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no es viable en RTX 4090 ni en tarjetas con 24-48 GB, dado el tamaño del checkpoint.
- Opciones de despliegue: vLLM 0.35.0 (validado por el autor), transformers; el autor menciona kits de despliegue en el repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 490-650 tok/s en flujo único y aproximadamente 11,4K tok/s con 96 peticiones concurrentes en 8× B300 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | 1.048.576 | MIT | Hugging Face, 0 descargas | Modificación DWM sobre el base; sin verificar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1.048.576 | MIT | Hugging Face (modelo base) | Checkpoint original sin modificar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia independiente de que los pesos funcionen como se declara.
- Benchmarks autoinformados: todos los resultados provienen de la model card del autor y no están verificados por terceros. El conjunto "STEM-922" y "Cyber-10" no son benchmarks estándar de la comunidad.
- Licencia MIT del modelo base, pero la modificación DWM y los kits asociados pueden tener condiciones adicionales no detalladas; conviene revisar el repositorio completo antes de uso comercial.
- Idioma: solo se declara inglés (`en`); el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad ni de calibración; el modo de razonamiento con esfuerzo alto puede aumentar la latencia y el coste.
- Sesgos: no se documentan análisis de sesgo. La modificación orientada a reducir rechazos en ciberseguridad puede degradar la seguridad general del modelo en dominios sensibles; el autor reporta 0/75 falsos rechazos en XSTest-safe, pero no hay evaluación independiente de daño.
- Uso dual: un modelo con rechazos reducidos en ciberseguridad puede facilitar usos maliciosos; debe desplegarse con controles de acceso y registro de auditoría.
- Requisitos de hardware muy altos (510,3 GB de pesos, validado en 8× B300); no apto para entornos con GPU de consumo.
- El recuento de parámetros del repositorio está sin verificar y no debe inferirse del tamaño de los pesos.
- Fecha de creación del repositorio: 15 de diciembre de 2026; el modelo base y la versión de vLLM citada (0.35.0) son posteriores a la información pública disponible en el momento de redactar esta ficha, lo que refuerza la necesidad de verificación.

## Enlaces

- Hugging Face: https://huggingface.co/kigimues/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada: https://blackfrostai.com/api/models
- Quickstart de la API: https://blackfrostai.com/api/quickstart
- Sitio del autor: https://blackfrostai.com
- X (Twitter): https://x.com/Blackfrost_AI

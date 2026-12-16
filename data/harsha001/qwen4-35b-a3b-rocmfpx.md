# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización GGUF del modelo Qwen4-35B-A3B en su variante sin censura (OpenUncensored/Qwen4-35B-A3B-Uncensored), publicada por el usuario Harsha001. El modelo original es un mixture-of-experts (MoE) de Qwen con 256 expertos, 8 activos por token y aproximadamente 3B parámetros activos sobre un total de 56,4B pesos, con contexto de 1M de tokens, modo de razonamiento (thinking) y entrada de visión. La versión sin censura se obtuvo mediante ablación direccional sobre 78 tensores en las capas 8 a 33 para eliminar los rechazos del modelo original.

La relevancia de esta ficha radica en que los ficheros están cuantizados específicamente para el fork llama.cpp denominado ROCmFPX, que añade tipos de peso de baja precisión para GPUs AMD (Vulkan y HIP/ROCm), orientados a máquinas de memoria unificada como Strix Halo o DGX Spark. Se ofrecen cuatro cuantizaciones (Q8_0, Q6_K, Q4_0 con base Q8 e IQ2_XXS) más el proyector de visión en F16, con métricas de divergencia KL y perplejidad frente a BF16.

Es importante señalar que estos ficheros requieren la rama `qwen4` del fork ROCmFPX y no cargan en llama.cpp estándar, LM Studio ni Ollama. Además, según la model card, solo se han verificado en CPU y no se han probado aún en GPUs AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 256 expertos, 8 activos por token |
| Parametros totales | 56.376.711.040 (56,4B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Q8_0, Q6_K (expertos en Q6_0_ROCMFPX), Q4_0 con base Q8 (ROCMFP4_Q8BASE), IQ2_XXS (ROCMIQ); proyector de visión F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 256 expertos y 8 activos por token, lo que da unos 3B parámetros activos sobre 56,4B totales. Incluye modos de razonamiento (thinking), entrada de visión mediante un proyector multimodal y una ventana de contexto de 1M de tokens. Una particularidad estructural destacada es la tabla de n-gramas `per_layer_token_embd`, que concentra 20,5B de los 56,4B pesos (41 GB en BF16); sus filas tienen 128 valores de ancho, por lo que los tipos K-quant caen a Q8_0, Q5_1 o Q5_0, y tanto Q8 como Q6 la almacenan en Q8_0.

La variante sin censura se generó mediante ablación direccional sobre 78 tensores en las capas 8 a 33, eliminando los rechazos del modelo original. La cuantización se realizó con una matriz de importancia (imatrix) y se evaluó con 40 fragmentos de 512 tokens de WikiText-2 frente al BF16 sin censura. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Entrada de imágenes mediante el proyector de visión F16 (`mmproj`), con pipeline image-text-to-text.
- Generación de código y tareas de matemáticas (verificado en las pruebas con una función `merge_sorted` en Python y un one-liner de bash).
- Contexto largo de hasta 1M de tokens.
- Conversacional multi-turno.
- Comportamiento sin rechazos: en 8 peticiones que los modelos con ajuste de seguridad suelen rechazar, todos los ficheros respondieron las 8.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: el modelo genera funciones correctas (verificado con `merge_sorted` en Python) y puede integrarse en flujos de desarrollo sobre máquinas con memoria unificada de 128 GB usando Q6 o Q8, con contexto de 1M tokens para repositorios completos.
- Análisis de documentos e imágenes: gracias al proyector de visión F16 y al contexto de 1M tokens, puede procesar capturas, diagramas o páginas escaneadas junto con texto extenso en un mismo prompt.
- Despliegue en Strix Halo o DGX Spark: las cuantizaciones Q8 y Q6 están pensadas para máquinas de 128 GB de memoria unificada, donde se carga el fichero completo sin separar la tabla de n-gramas.
- Ejecución en GPUs de 8-24 GB: la tabla de n-gramas `per_layer_token_embd` puede residir en RAM del sistema (`-ot per_layer_token_embd=CPU --no-mmap`) o en SSD (carga mapeada en memoria), dejando en VRAM solo el resto del modelo (12,2-37,2 GB según cuantización).
- Investigación sobre alineación y censura: la variante sin censura permite estudiar el comportamiento de modelos sin ajuste de seguridad en entornos controlados, comparando respuestas frente a la versión original.
- Razonamiento de largo alcance: el modo thinking y el contexto de 1M tokens lo hacen adecuado para tareas de análisis multi-paso sobre corpus extensos, aunque con la advertencia de que las operaciones Qwen4 aún no están probadas en Vulkan/HIP.
- Pruebas de cuantización en hardware AMD: el repositorio sirve como referencia para evaluar los tipos ROCMFP4 y ROCMIQ frente a cuantizaciones estándar de llama.cpp (Q4_0 con base Q8 obtiene KL 0,068 frente a 0,111 de Q4_K_M).

## Benchmarks y rendimiento

Métricas de cuantización frente al BF16 sin censura (40 fragmentos de 512 tokens de WikiText-2, en CPU; perplejidad BF16 = 6,60):

| Fichero | Tamano total | Tabla n-gramas | Resto del modelo | KL vs BF16 | Mismo top token | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2% | 6,58 | 0/8 |
| Q6_K_ROCMFPX | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5% | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4% | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4% | 7,30 | 0/8 |
| mmproj F16 | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia de cuantizaciones estándar de llama.cpp con la misma imatrix (no publicadas): Q8_0 60,0 GB, KL 0,030, 93,0%; Q4_K_M 36,1 GB, KL 0,111, 86,4%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia con el modelo completo en GPU: 59,0 GB (Q8), 51,6 GB (Q6), 37,0 GB (Q4), 23,7 GB (IQ2_XXS), más unos pocos GB para el contexto.
- Con la tabla de n-gramas fuera de la GPU, solo debe caber el "resto del modelo": 37,2 GB (Q8), 29,9 GB (Q6), 21,6 GB (Q4) o 12,2 GB (IQ2_XXS).
- GPUs recomendadas: máquinas de memoria unificada de 128 GB (Strix Halo, DGX Spark) para Q8 y Q6; GPUs de 32 GB para IQ2_XXS; GPUs de 8-24 GB con la tabla en RAM o SSD.
- Cabe en GPU de consumo solo en el caso de IQ2_XXS con la tabla de n-gramas en RAM/SSD (12,2 GB en VRAM más contexto).
- Opciones de despliegue: exclusivamente la rama `qwen4` de HarshaVardhan3002/ROCmFPX (fork de llama.cpp). No funciona en llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponible. Los ficheros solo se han verificado en CPU y no se han probado en GPUs AMD; las nuevas operaciones Qwen4 pueden no ejecutarse en Vulkan o HIP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX Q4 | 56,4B totales, ~3B activos | 1M | 0,068 | Apache 2.0 | GGUF, fork ROCmFPX |
| Qwen4-35B-A3B Q4_K_M (llama.cpp estándar) | 56,4B totales, ~3B activos | 1M | 0,111 | Apache 2.0 | GGUF, llama.cpp estándar |
| Qwen4-35B-A3B Q8_0 (llama.cpp estándar) | 56,4B totales, ~3B activos | 1M | 0,030 | Apache 2.0 | GGUF, llama.cpp estándar |

La ventaja de la cuantización ROCmFPX Q4 es una mayor fidelidad al BF16 (KL 0,068 frente a 0,111) con un tamaño similar (37,0 GB frente a 36,1 GB), a cambio de requerir el fork específico. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros solo se han verificado en CPU; no se han probado en GPUs AMD y las nuevas operaciones Qwen4 pueden no funcionar en Vulkan o HIP hasta que se complete esa validación.
- Requieren la rama `qwen4` del fork ROCmFPX; no cargan en llama.cpp estándar, LM Studio ni Ollama.
- El modelo está sin censura: responde a peticiones que el modelo original rechaza, por lo que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización IQ2_XXS presenta una divergencia KL de 0,369 y solo un 76,4% de coincidencia en el top token, con perplejidad 7,30 frente a 6,60 en BF16.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo no es una versión oficial de Qwen.
- La tabla de n-gramas concentra 20,5B de los 56,4B pesos y su manejo (GPU, RAM o SSD) condiciona el rendimiento y los requisitos de memoria.
- El fichero Q6 usa expertos en Q6_0_ROCMFPX y no Q6_K estándar, aunque el nombre conserve Q6_K por compatibilidad con el panel de hardware del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

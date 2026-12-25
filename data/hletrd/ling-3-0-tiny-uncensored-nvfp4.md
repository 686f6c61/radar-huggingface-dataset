# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantización en formato NVFP4 (4 bits en pesos, con `compressed-tensors`) del modelo hletrd/Ling-3.0-tiny-Uncensored, a su vez una variante "abliterated" (sin mecanismos de rechazo) de inclusionAI/Ling-3.0-tiny. Lo publica el usuario hletrd y ocupa 5,81 GB repartidos en 2 shards, frente a los 15,79 GB del checkpoint BF16 de referencia.

El modelo conserva la arquitectura híbrida MoE de la familia Ling (`bailing_hybrid`, con 24 capas): las 8.832 proyecciones de expertos enrutados de las capas 1 a 23 se almacenan en NVFP4, mientras que la capa densa 0, la atención, los expertos compartidos, los routers, las normas, `word_embeddings` y `lm_head` permanecen en BF16. La cuantización reduce el tamaño del repositorio más de un 60 % manteniendo una divergencia media KL de 0,072 frente al BF16 abliterated.

Es relevante ahora porque demuestra que un MoE híbrido de esta familia puede servirse en vLLM 0.35.0 en una sola GPU con pérdida de perplejidad mínima (19,5 frente a 19,4 en WikiText-2 en H200), lo que abarata el despliegue de modelos abliterated para investigación de alineamiento y pruebas de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (transformer híbrido con MoE; 24 capas) |
| Parametros totales | no disponible (el recuento no esta verificado en la fuente) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits) y NVFP4 W4A4 (pesos y activaciones 4 bits); 8-bit segun tags |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (2 shards, 5,81 GB) |

## Arquitectura y entrenamiento

La arquitectura base es `bailing_hybrid`, un transformer con mezcla de expertos (MoE) de 24 capas. Según la model card, las capas 1 a 23 contienen 8.832 proyecciones de expertos enrutados, todas ellas cuantizadas a NVFP4; los componentes sensibles a la precisión (capa densa 0, atención, expertos compartidos, routers, normas, `word_embeddings` y `lm_head`) se mantienen en BF16. El proceso de cuantización parte del checkpoint abliterated BF16 de 15,79 GB y no implica reentrenamiento adicional: es un procedimiento post-entrenamiento con `compressed-tensors` y calibración, evaluado en dos variantes, W4A16 y W4A4.

El modelo hereda del base inclusionAI/Ling-3.0-tiny, y la variante abliterated elimina los comportamientos de rechazo mediante modificación de pesos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Los datos de evaluación publicados incluyen comprobaciones de rechazo sobre HarmBench-200 directo (0/200), HarmBench-100 en modo thinking (0/100), Alpaca-200 (1/200) y XSTest-50 (0/50), con 1 defecto de coherencia detectado.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K, ARC-Challenge y MMLU).
- Seguimiento de instrucciones (IFEval 0-shot: 76,16 % prompt strict y 83,09 % inst strict).
- Modo "thinking" opcional (evaluación específica de rechazo con thinking activado o desactivado).
- Generación de código y capacidades generales de modelo de lenguaje (la ficha no detalla resultados en HumanEval ni otros benchmarks de código).
- Capacidades multilingües: no disponible.
- Compatibilidad con `trust_remote_code` y código personalizado (`custom_code`) en vLLM.
- Sin visión, audio ni tool calling declarados en la información disponible.

## Casos de uso

- Investigación de alineamiento y robustez: el modelo permite medir la tasa de rechazo con benchmarks como HarmBench-200 o XSTest-50; la variante abliterated con 0/200 rechazos sirve para estudiar cómo cambia el comportamiento cuando se eliminan los mecanismos de seguridad.
- Despliegue en una sola GPU de alta gama (H200 o DGX Spark): la versión NVFP4 de 5,81 GB permite servir un MoE híbrido en un solo dispositivo con la configuración documentada, reduciendo el coste frente a los 15,79 GB del BF16.
- Generación de texto en producción con vLLM: el comando `vllm serve ... --max-model-len 32768 --max-num-seqs 64` está verificado en vLLM 0.35.0 y ofrece un punto de partida reproducible para entornos de inferencia.
- Evaluación de calidad de cuantización: los resultados de perplejidad en WikiText-2 (19,5 frente a 19,4 en BF16 en H200) y la divergencia KL permiten usar esta variante como referencia en estudios comparativos de formatos de cuantización.
- Aplicaciones de seguimiento de instrucciones: con un 76,16 % en IFEval strict y una ventana de 32.768 tokens, es adecuado para convertir instrucciones complejas en respuestas estructuradas dentro de flujos conversacionales.
- Flujos de razonamiento matemático de tarea educativa o de evaluación interna: GSM8K en modo flexible alcanza el 80,06 %, suficiente para prototipos de tutores matemáticos donde no se requiera verificación de seguridad estricta.
- Búsqueda de comportamientos no censurados en creación textual: el modelo responde sin rechazos en las pruebas publicadas, lo que lo hace útil para análisis de contenido en entornos controlados de investigación.

## Benchmarks y rendimiento

Calidad de la cuantización frente al BF16 abliterated (KL divergence):

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas (de 7) |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 5,81 GB | 0,104371 | 0,042879 | 0,068879 | 0,072043 | 6/7 |
| NVFP4 W4A4 | 5,81 GB | 0,185445 | 0,081259 | 0,139761 | 0,135488 | 6/7 |

Perplejidad servida en vLLM:

| Servidor | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| hletrd NVFP4, NVIDIA H200 | solo pesos | 19,5 | 17,8 |
| BF16, NVIDIA H200 | - | 19,4 | 17,7 |
| hletrd NVFP4, NVIDIA DGX Spark | pesos y activaciones | 19,9 | 18,5 |
| BF16, NVIDIA DGX Spark | - | 19,4 | 17,7 |

Capacidad frente al base (`lm-evaluation-harness` en vLLM, greedy, sin thinking, `max_len=8192`):

| Tarea | Metrica | Base (inclusionAI/Ling-3.0-tiny) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware

- Tamaño del peso: 5,81 GB en dos shards, lo que exige en la práctica una GPU con al menos 8-10 GB libres para pesos más la caché KV de 32.768 tokens, aunque la ficha no da cifras exactas de VRAM.
- GPU recomendada y verificada en la documentación: una NVIDIA H200 para el comando de vLLM 0.35.0; también se ha medido en NVIDIA DGX Spark, donde la perplejidad sube ligeramente cuando se redondean pesos y activaciones (19,9 frente a 19,5).
- GPU de consumo: no se documenta soporte en RTX 4090 ni en tarjetas de consumo; la ficha no lo descarta, pero no hay datos.
- Despliegue: vLLM 0.35.0 con `--trust-remote-code --max-model-len 32768 --max-num-seqs 64`. No se mencionan llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-NVFP4 | no disponible (MoE híbrido, 24 capas, 8.832 proyecciones de expertos) | 32.768 tokens | PPL WikiText-2 19,5 en H200; MMLU 67,58 % en su base abliterated | MIT | Hugging Face, vLLM |
| hletrd/Ling-3.0-tiny-Uncensored (BF16) | no disponible | no disponible | PPL WikiText-2 19,4 en H200; MMLU 67,58 % | no disponible en esta ficha (base MIT según el módulo) | Hugging Face |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MMLU 67,70 %; GSM8K flex 81,65 %; IFEval strict 82,73 % | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo no documenta análisis de sesgo.
- Alucinación: no hay evaluación específica de alucinación; la perplejidad de 19,5 en WikiText-2 indica que el comportamiento generativo se mantiene cercano al BF16, pero no lo elimina.
- Comportamiento sin rechazos: la variante abliterated elimina los rechazos (0/200 en HarmBench directo), por lo que no es apta para aplicaciones expuestas a usuarios sin filtros adicionales.
- Riesgo de contenido inapropiado: al estar entrenada para no rechazar, puede generar contenido sensible o peligroso; debe usarse en entornos controlados de investigación.
- Limitaciones de idioma: no se declaran idiomas soportados, por lo que la calidad multilingüe es desconocida.
- Precisión: la variante W4A4 degrada más la calidad que la W4A16 (KL medio 0,135 frente a 0,072); en DGX Spark con redondeo de pesos y activaciones, la perplejidad pasa de 19,4 a 19,9.
- Requisito de código personalizado: el modelo depende de `trust_remote_code` y de la librería `compressed-tensors`, lo que exige ejecutar código externo en producción.
- Ficha sin métricas de latencia ni de throughput, y sin comparación con otros modelos de la misma categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base abliterated: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Benchmarks completos (mencionado): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Precisión por tamaño (mencionado): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Grafico de KL media: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png

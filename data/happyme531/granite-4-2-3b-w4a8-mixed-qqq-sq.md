# happyme531/Granite-4.2-3B-W4A8-Mixed-QQQ-SQ

## Resumen

Granite-4.2-3B-W4A8-Mixed-QQQ-SQ es una versión cuantizada tras entrenamiento del modelo ibm-granite/granite-4.2-3b, publicada por el desarrollador independiente happyme531. No es un modelo nuevo: es un checkpoint derivado que conserva la arquitectura original `GraniteForCausalLM` (3.659.737.600 parámetros totales) y su plantilla de chat nativa, pero sustituye los pesos BF16 por una mezcla de pesos INT4 e INT8 en las capas lineales del decodificador, manteniendo embeddings y el resto de parámetros en BF16.

El objetivo del checkpoint es permitir la ejecución del modelo en la NPU del SoC Rockchip RK3588 mediante el motor de inferencia open source open_rknpu2_lm_infer, también del mismo autor. Para ello se aplica SmoothQuant con alpha=0.3 seguido de QQQ (Quantization with QuIP-style optimization), con cuantización simétrica por canal de salida para pesos y cuantización dinámica por token INT8 para activaciones. El resultado es un payload tensorial de 2,910 GiB, sensiblemente inferior a los aproximadamente 7 GB del modelo original en BF16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización mixta W4/W8 poco habitual (solo el 50,67% de los elementos lineales del decodificador son W4, con `lm_head` y proyecciones sensibles en W8); por otro, muestra el coste medido en calidad frente al modelo original, con un aumento de perplejidad en WikiText-2 del 7,10% y una variación mínima en GSM8K (84/100 frente a 83/100). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer decoder-only) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | SmoothQuant alpha=0.3 + QQQ; pesos simetricos por canal de salida W4/W8 con escalas FP32; activaciones INT8 dinamicas por token (`maxabs/127`); embeddings y resto de parametros en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` en modo `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint mantiene la arquitectura del modelo base: un transformer decoder-only de tipo `GraniteForCausalLM` con 40 capas. La cuantización se aplica exclusivamente a las capas lineales del decodificador: 76 capas quedan en W4 y 205 en W8. Las proyecciones asignadas a W8 son `lm_head`, las proyecciones q/k/v/o de las 40 capas y todas las proyecciones MLP de las capas 0 a 9, además de las proyecciones down del MLP en las capas 26 a 39. El resto de proyecciones MLP se cuantiza a W4. Los índices de capa empiezan en cero.

El proceso de cuantización parte del repositorio ModelScope del modelo original, en la revisión `f029229229e1c368a1e3a4245b8eba7d88939e61`. La calibración usa 416 observaciones (176.687 tokens en total): 256 conversaciones completas del pool base (128 ejemplos chinos verificados de COIG-CQIA, 64 problemas de entrenamiento de GSM8K con solución completa y 64 conversaciones en inglés de SmolTalk, de las cuales 48 son ejemplos `smol-magpie-ultra` buenos o excelentes y 16 de `smol-constraints`), dos copias adicionales de los mismos 64 ejemplos de matemáticas y 32 fragmentos de 512 tokens del conjunto de entrenamiento original de WikiText-2. El renderizado de chat nativo preserva las respuestas completas del asistente y los marcadores de fin, con un máximo de 1024 tokens y sin recorte. Los anchos de bit se seleccionaron sobre ventanas de validación separadas de WikiText, el split dev335 de CMMLU y el split train32 de GSM8K, excluyendo esas muestras de la calibración y de las evaluaciones finales. Los ajustes de QQQ son group size -1, block size 128, damping 0,01 y `actorder=False`. Se conservan los multiplicadores de atención, embedding, residual y logits de Granite.

## Capacidades

- Generación de texto conversacional con la plantilla de chat nativa de Granite y soporte de modo de razonamiento mediante etiquetas think (desactivable con `enable_thinking=False`).
- Razonamiento matemático de varios pasos: el protocolo de evaluación de GSM8K pide razonamiento breve y una respuesta final con el formato `#### <número>`.
- Comprensión y generación en inglés y chino, con evaluación específica en CMMLU para conocimiento en chino.
- Conocimiento enciclopédico y de sentido común evaluado mediante perplejidad en WikiText-2 y preguntas de opción múltiple en CMMLU.
- Ejecución en NPU Rockchip RK3588 mediante open_rknpu2_lm_infer, con modo chat interactivo desde línea de comandos.
- Compatibilidad potencial con vLLM y SGLang a través del soporte de `compressed-tensors`, aunque el autor no ha verificado la ejecución ni la precisión en esos motores.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional en dispositivos embebidos RK3588: el checkpoint está empaquetado específicamente para la NPU del RK3588 con open_rknpu2_lm_infer, de modo que puede desplegarse en placas de bajo consumo como sustituto local de un servicio en la nube, manteniendo conversaciones multi-turno con la plantilla nativa de Granite.
- Razonamiento matemático en el borde: con un rendimiento de 83/100 en GSM8K bajo decodificación greedy y presupuesto de 512 tokens nuevos, es adecuado para resolver problemas aritméticos de varios pasos en aplicaciones educativas o de cálculo asistido que corran íntegramente en el dispositivo.
- Procesamiento de texto en chino: la evaluación en CMMLU (76/201, superior al original en 5 preguntas) y el uso de COIG-CQIA en la calibración lo hacen utilizable para tareas de comprensión y generación en chino en entornos con recursos limitados.
- Prototipado de cuantización mixta W4/W8: el repositorio incluye el directorio `quantization/` y el fichero `evaluation.json` con los identificadores de muestra y el protocolo, lo que permite reproducir el pipeline SmoothQuant + QQQ y comparar configuraciones de anchos de bit.
- Investigación sobre degradación por cuantización: la comparación directa contra los pesos BF16 originales (perplejidad, CMMLU, GSM8K y truncamientos) sirve como referencia para estudiar el impacto de esquemas mixtos en modelos de 3B.
- Despliegue de bajo consumo en inglés: con licencia Apache 2.0 y un payload de 2,910 GiB, puede integrarse en productos comerciales que requieran generación de texto local sin dependencia de API externa.
- Evaluación comparativa de motores de inferencia: el checkpoint permite probar el soporte de `compressed-tensors` en vLLM y SGLang frente al motor específico del autor, aunque la precisión en esos motores no está verificada.

## Benchmarks y rendimiento

| Pesos | WikiText-2 PPL (menor es mejor) | CMMLU fijo 201 (mayor es mejor) | GSM8K fijo 100 (mayor es mejor) | Truncamientos GSM8K (menor es mejor) |
|---|---:|---:|---:|---:|
| Pesos originales sin cuantizar | 15,622437 | 71/201 (35,32%) | 84/100 | 10 |
| Granite-4.2-3B-W4A8-Mixed-QQQ-SQ | 16,732086 | 76/201 (37,81%) | 83/100 | 9 |

La perplejidad aumenta un 7,10% respecto a los pesos originales. Los pesos BF16 originales se evalúan con aritmética FP32; las capas lineales cuantizadas usan una GEMM de referencia INT8×INT8→INT32, cuantización de activaciones `maxabs/127` y operaciones no lineales en FP32, con reducción de NLL en FP64. WikiText-2 emplea el `wiki.test.raw` original sin tokens especiales añadidos, en ventanas completas de 512 tokens, puntuando los objetivos en posiciones 257 a 511 (565 ventanas, 144.075 objetivos). CMMLU usa prompts de chat nativos y selecciona el logit más alto entre A/B/C/D. GSM8K usa decodificación greedy con `enable_thinking=False`, presupuesto de 512 tokens nuevos y coincidencia numérica exacta, contando los truncamientos como incorrectos.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload tensorial es de 2,910 GiB en el checkpoint; en ejecución hay que sumar el coste de activaciones INT8 dinámicas por token, la caché KV y los parámetros en BF16 no cuantizados (embeddings y resto), por lo que el consumo real será superior a los 3 GB del repositorio.
- GPU recomendadas: no se documentan requisitos de GPU en la información disponible; el destino principal es la NPU del RK3588.
- Cabe en GPU de consumo: sí, por tamaño de pesos (el repo completo ocupa 3,1 GB), aunque la compatibilidad efectiva con GPUs de consumo no está verificada por el autor.
- Opciones de despliegue: open_rknpu2_lm_infer (motor objetivo, con comando `./bin/open_rknpu2_lm_infer --model ... chat`); vLLM mediante `vllm serve` y SGLang mediante `python -m sglang.launch_server`, ambos sujetos a que la versión del motor y el backend soporten esta configuración mixta INT4/INT8 concreta, sin verificación de ejecución ni precisión por parte del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Calidad medida | Licencia |
|---|---|---|---|---|---|
| Granite-4.2-3B-W4A8-Mixed-QQQ-SQ | 3,66 B | no disponible | W4/W8 mixto + A8 dinámico | PPL WikiText-2 16,73; CMMLU 76/201; GSM8K 83/100 | Apache 2.0 |
| ibm-granite/granite-4.2-3b (original) | 3,66 B | no disponible | BF16 | PPL WikiText-2 15,62; CMMLU 71/201; GSM8K 84/100 | Apache 2.0 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 3,66 B | no disponible | variable | no disponible | Apache 2.0 |

La única comparación con datos medidos en la información proporcionada es contra el modelo base sin cuantizar. No se dispone de resultados de benchmarks frente a otros modelos de tamaño similar ni frente a otras cuantizaciones del mismo Granite.

## Limitaciones y advertencias

- El checkpoint es un derivado cuantizado, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base ibm-granite/granite-4.2-3b, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización puede agravar la degradación en tareas sensibles, como muestra el aumento del 7,10% en perplejidad.
- Idiomas soportados limitados a inglés y chino; no se documenta cobertura de castellano ni de otras lenguas.
- La longitud de contexto no se especifica en la información proporcionada, por lo que no puede garantizarse un uso fiable en conversaciones o documentos largos.
- El autor no ha verificado la ejecución ni la precisión en vLLM ni en SGLang; el soporte de esta configuración mixta INT4/INT8 depende de la versión del motor, el backend y el hardware.
- El formato es `compressed-tensors` safetensors, no RKLLM; requiere el motor open_rknpu2_lm_infer o un runtime compatible con `compressed-tensors`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de calibración (COIG-CQIA, SmolTalk, GSM8K, WikiText-2) si se redistribuye.
- El modelo tiene un volumen de descargas muy bajo (56) y ningún like en el momento de la consulta, lo que reduce la validación comunitaria de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/happyme531/Granite-4.2-3B-W4A8-Mixed-QQQ-SQ
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Fuente del modelo base en ModelScope: https://modelscope.cn/models/ibm-granite/granite-4.2-3b
- Motor de inferencia open_rknpu2_lm_infer: https://github.com/happyme531/open_rknpu2_lm_infer
- Instrucciones de inicio rápido del motor: https://github.com/happyme531/open_rknpu2_lm_infer#quick-start
- Instrucciones en chino del motor: https://github.com/happyme531/open_rknpu2_lm_infer/blob/main/README_zh.md#快速开始
- Dataset COIG-CQIA: https://huggingface.co/datasets/m-a-p/COIG-CQIA
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext

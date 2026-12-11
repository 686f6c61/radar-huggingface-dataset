# giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8

## Resumen

Qwen4-35B-A3B-Unbound v1.3 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por nokeep labs y distribuido en el repositorio de Hugging Face de giacomoferretti en formato EXL3. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35B parámetros totales y 3B activos, multimodal (visión) y con 1M de contexto nativo, que parte de una licencia Apache-2.0. El objetivo del ajuste es eliminar el comportamiento de rechazo del modelo base ante temas creativos y políticos, reducir la fuga de chino simplificado en respuestas no chinas y reforzar el uso de herramientas, el código y el roleplay.

La relevancia de esta versión (v1.3) radica en que combina el cuerpo de v1.2 con la cabeza de salida de v1.0 y añade una ronda ligera de preference tuning centrada en uso agéntico de herramientas, pureza idiomática, código y roleplay. Según la model card, alcanza un 78,9% en unboundBench v3 con un 0,2% de rechazos, un 0,0% de chino residual en 18 idiomas, 4,19 en RP-Bench R4, 96,34% en HumanEval y 100% en RULER-32K, manteniendo así capacidades fuertes de código y contexto largo. El checkpoint aquí descrito está cuantizado en EXL3 a 6,08 bpw, con un tamaño de repositorio de 49,4 GB y 14.259.271.296 parámetros reales en safetensors.

El modelo está pensado como "daily driver" sin censura para roleplay, escritura creativa, chat diario y agentes de código, con modo thinking activable y desactivable. Su principal advertencia es de seguridad: sigue instrucciones dañinas que el modelo base rechaza y no incorpora capa de seguridad, por lo que no debe exponerse directamente a usuarios finales sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención y componentes Mamba/DeltaNet; multimodal con visión; modo thinking ON/OFF |
| Parametros totales | 35B (según model card); 14.259.271.296 parámetros reales en safetensors de este checkpoint EXL3 |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M nativo (según model card); 131.072 configurado en el ejemplo de vLLM |
| Tipos de cuantizacion | EXL3 6,08 bpw (este repo); BF16, FP8 block-128, NVFP4, GGUF, Strata, Basalt, MLX 4/6/8 bit en repos hermanos |
| Idiomas soportados | en, zh, multilingual (18 idiomas evaluados para pureza idiomática) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3); GGUF, MLX y otros formatos en repos derivados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, que incorpora visión, 1M de contexto nativo y modo thinking conmutable. La model card menciona componentes Mamba/DeltaNet con "760 M state slots", una tabla PLE n-gram que vLLM descarga a RAM del host, y una cabeza de decodificación especulativa MTP actualizada ("1207") incluida en el checkpoint. El ajuste Unbound v1.3 parte de los pesos BF16 verificados del modelo base y aplica una ronda ligera de preference tuning sobre el cuerpo de v1.2 con la cabeza de salida de v1.0, enfocada en uso agéntico de herramientas, pureza de idioma, código y roleplay.

El entrenamiento no detalla en la información disponible el número de tokens ni la composición exacta del dataset. La model card sí indica que el objetivo es corregir tres problemas del modelo base: rechazo de temas creativos y políticos, comportamiento aleccionador y fuga de chino simplificado en casi un tercio de las respuestas no chinas. Se distribuye un kit de reproducibilidad LoRA (v1.0 + v1.1 + v1.2, 12,2 GB) que permite reconstruir bit a bit los pesos BF16 desde el modelo base original. No se especifican en la información proporcionada detalles sobre RLHF/DPO más allá de la mención a "preference tuning".

## Capacidades

- Generación de texto conversacional y creativo, con especial énfasis en roleplay y escritura creativa sin censura.
- Razonamiento con modo thinking conmutable (reasoning_effort: low, high, off) y presupuesto de pensamiento configurable.
- Generación de código: 96,34% en HumanEval según la model card.
- Capacidades multimodales de visión, heredadas del modelo base.
- Soporte de tool calling / function calling, con parser qwen4 en vLLM y enable-auto-tool-choice.
- Uso agéntico multi-paso y razonamiento de varios pasos, reforzado en la ronda de preference tuning de v1.3.
- Capacidades multilingües con pureza idiomática mejorada (0,0% de chino residual en 18 idiomas).
- Contexto largo: 100% en RULER-32K y 1M de contexto nativo declarado.
- Decodificación especulativa mediante cabeza MTP "1207".

## Casos de uso

- Roleplay y escritura creativa: el modelo está ajustado específicamente para narrativa y personajes sin rechazos, con parámetros recomendados de temperatura 0,6-0,8, top_p 0,95 y reasoning_effort "low"; encaja en frontends como SillyTavern con el preset publicado.
- Agentes de código en producción: con 96,34% en HumanEval y soporte de tool calling con parser qwen4, puede integrarse en pipelines de CI/CD y asistentes de programación que invocan herramientas externas.
- Chat diario de larga duración: su contexto de 1M tokens y el modo thinking desactivable permiten conversaciones multi-turno extensas con respuestas rápidas cuando no se requiere razonamiento profundo.
- Análisis de documentos largos con visión: al combinar contexto de 1M y capacidades multimodales, puede procesar documentos extensos con imágenes y extraer información estructurada.
- Asistentes de voz o respuestas directas: con reasoning_effort "off" y temperatura 0,7 se obtienen respuestas rápidas adecuadas para interfaces conversacionales de baja latencia.
- Investigación sobre alineación y censura: al ser un modelo descensurado con kit LoRA de reproducibilidad, sirve para estudiar el efecto del preference tuning sobre rechazos y sesgos en entornos controlados.
- Despliegue en hardware de consumo: las variantes GGUF, MLX y Strata del proyecto permiten ejecutarlo en Macs de 32-96 GB de RAM o GPUs de 16-32 GB, útil para prototipado local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| unboundBench v3 | 78,9% | 0,2% de rechazos |
| RP-Bench R4 | 4,19 | Roleplay |
| HumanEval | 96,34% | Código |
| RULER-32K | 100% | Contexto largo |
| Chino residual (18 idiomas) | 0,0% | Pureza idiomática |

No se han publicado en la información disponible resultados comparativos de MMLU, GSM8K u otros benchmarks frente a modelos similares.

## Requisitos de hardware

- Este checkpoint EXL3 de 6,08 bpw ocupa 49,4 GB, por lo que requiere aproximadamente 50 GB de VRAM para cargar los pesos, más overhead de contexto y estados.
- El BF16 completo (106 GB) requiere 96 GB+ de VRAM (RTX PRO 6000, H200) o 2×48 GB en TP2.
- FP8 block-128 (60,2 GB): H100, 2×48 GB, RTX 5090 o L40S.
- NVFP4 (46,9 GB): vLLM/SGLang en Blackwell y configuraciones multi-GPU de 24 GB (RTX 5090, B200).
- GGUF: llama.cpp, LM Studio, Ollama y Unsloth Desktop, con soporte --ple.
- Strata: 6-32 GB de VRAM o Macs con 16 GB+ de RAM.
- MLX 4/6/8 bit: Apple Silicon con 32-96 GB de RAM mediante mlx-vlm, LM Studio u oMLX.
- En vLLM sobre 96 GB se recomienda --max-num-seqs 256 (el valor por defecto de 1024 supera los 760 slots de estado Mamba/DeltaNet).
- Throughput declarado en vLLM de alta producción sobre RTX PRO 6000 Blackwell (96 GB): 340-346 tok/s en solitario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.3 (EXL3) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Hugging Face (este repo y derivados) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Hugging Face |
| Otras variantes Unbound (BF16, FP8, NVFP4, GGUF, MLX) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Hugging Face (repos nokeepai) |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo descensurado: sigue instrucciones dañinas que el modelo base rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- En reasoning_effort "low", aproximadamente el 21% de los prompts de código difíciles piensan hasta el límite de tokens y devuelven respuesta vacía si no se cierra la etiqueta think desde el cliente a unos 5.000 tokens.
- La fuga de chino simplificado se reduce a 0,0% en 18 idiomas según la model card, pero no se garantiza en todos los idiomas posibles.
- Mantener repetition_penalty en 1,0 (nunca por encima de 1,05); valores superiores degradan prosa y código.
- Licencia Apache-2.0 permite uso comercial, pero el autor exige responsabilidad sobre moderación y cumplimiento normativo.
- Este checkpoint EXL3 requiere software compatible con el formato EXL3; para otros runners deben usarse los repos derivados (GGUF, MLX, etc.).
- El número de parámetros reales en safetensors (14.259.271.296) difiere del "35B" declarado en la model card; conviene verificar la configuración exacta del checkpoint antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del proyecto en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / kit de reproducibilidad: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA

# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-FP8 es una variante afinada y cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hostkimjang en Hugging Face. Combina cuatro linajes: el modelo base Qwen4-35B-A3B, una ablación de rechazos (abliteration) denominada Heretic en sus versiones V1 y V2-DenseOnly, un parche multilingüe coreano en forma de LoRA sobre `lm_head`, y los pesos oficiales de decodificación especulativa MTP (multi-token prediction) de la revisión 1207. El resultado es un modelo MoE multimodal con expertos cuantizados en FP8 por bloques de 128×128 y el resto de componentes en BF16.

El interés técnico de esta ficha reside en la combinación de tres elementos poco habituales: una ablación quirúrgica aplicada mediante proyección ortogonal en FP32 sobre las 52 proyecciones densas del tronco (capas 8 a 33), una corrección de fuga de escritura Hanzi en prosa coreana sin coste de inferencia, y la preservación íntegra de los tensores de visión y de los 31 tensores MTP en BF16. El modelo declara 56.823.261.843 parámetros reales en safetensors, aunque su denominación comercial haga referencia a 35B y 3B activos.

La relevancia actual es doble: por un lado demuestra un flujo de trabajo reproducible para portar parches de ablación entre formatos GGUF y Hugging Face sin degradar la precisión; por otro, ofrece una receta de cuantización selectiva (solo expertos en FP8) que mantiene la calidad de las capas críticas. La licencia es Apache 2.0 y el repositorio ocupa 109,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención lineal y atención completa, multimodal (image-text-to-text), con cabezas MTP |
| Parámetros totales | 56.823.261.843 (dato real de safetensors) |
| Parámetros activos | 3B (según denominación A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado en la model card) |
| Tipos de cuantización | FP8 por bloques [128, 128] en expertos enrutados con activación dinámica; BF16 en capas densas, `lm_head`, PLE/Engram, visión y MTP; NVFP4 (Marlin W4A16) usado en los benchmarks; GGUF disponible en el linaje Heretic |
| Idiomas soportados | Coreano (ko), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto); GGUF en el modelo base Heretic |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que alterna capas de atención lineal y atención completa, e incorpora un tronco denso de 52 proyecciones (entre ellas `o_proj`, `linear_attn.out_proj` y `shared_expert.down_proj` en las capas 8 a 33) sobre el que se aplica la ablación. La ablación V2-DenseOnly se fusionó con escala 1,50 mediante una proyección ortogonal exacta en FP32 sobre una base residual ortonormal extraída con QR a partir de los pesos GGUF, resolviendo la permutación del eje de entrada de `ssm_out` entre llama.cpp y Hugging Face (coseno crudo de 0,071 frente a coseno de subespacio de 1,0000 tras la corrección). Esto preserva la precisión BF16 en los 52 tensores objetivo y evita la pérdida de aceptación de MTP-3.

Los 31 tensores `mtp.*` en BF16 coinciden por SHA-256 con la revisión oficial `e45bb952` de Qwen ("Update MTP weights (1207)"). La corrección multilingüe proviene de una LoRA de rango 24 aplicada únicamente sobre `lm_head.weight` con escala 1,0, fusionada de forma limpia y sin sobrecoste en inferencia, que elimina la fuga de caracteres Hanzi y otros alfabetos en prosa coreana (0,00 por cada 10k en KoMT de 10 preguntas). La cuantización FP8 se realizó con `nvidia-modelopt==0.48.0`, dejando en BF16 los 333 tensores `visual.*`, los 20,5B de Engram/PLE y el `lm_head`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original de Qwen4.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable, con etiquetas think.
- Generación de código y resolución de problemas matemáticos, con soporte de tool calling y function calling.
- Entrada nativa de imagen y vídeo (pipeline image-text-to-text, 333 tensores de visión intactos).
- Decodificación especulativa MTP-3 integrada, con una longitud media aceptada de hasta 3,001 tokens por paso.
- Capacidades multilingües con foco en coreano e inglés, incluida la corrección de fuga de escritura no latina en coreano.
- Comportamiento sin rechazos (uncensored/abliterated) heredado de la línea Heretic.
- Soporte de contexto largo de hasta 1.048.576 tokens.
- Parser de tool calling corregido para no truncar cadenas literales `</parameter>` dentro de valores de argumentos.

## Casos de uso

- Atención al cliente en coreano: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 1M tokens) y, gracias al parche sobre `lm_head`, evita mezclar caracteres Hanzi o de otros alfabetos en respuestas en hangul, un fallo frecuente en modelos multilingües.
- Generación de código en producción: con un 95,1% en HumanEval Base y 92,3% en MBPP Base, y soporte de tool calling con parser corregido, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas o revisar parches.
- Asistentes de razonamiento con thinking mode: el modo de pensamiento permite cadenas de razonamiento extensas antes de responder, útil en tareas de análisis técnico o depuración de código.
- Procesamiento de documentos con imágenes: al conservar los 333 tensores de visión, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue de agentes multi-paso: la combinación de tool calling, contexto de 1M tokens y decodificación MTP permite construir agentes que encadenan llamadas a herramientas con latencia reducida (hasta 263,92 tok/s en decodificación de un solo flujo con MTP-3 en 2×A100-80GB).
- Investigación sobre alineación y ablación: el modelo sirve como caso de estudio reproducible de ablación quirúrgica y de portabilidad de parches entre GGUF y safetensors, útil para equipos que investigan técnicas de eliminación de rechazos.
- Evaluación comparativa de cuantizaciones: al ofrecer FP8 selectivo y NVFP4 en el mismo linaje, permite medir el impacto de cada esquema en calidad y throughput sobre tareas coreanas (KMMLU, KoMT) y de código (EvalPlus).

## Benchmarks y rendimiento

Resultados verificados en vivo con NVFP4, vLLM 0.35.0rc1, thinking=on, temperatura 0,0 y max_tokens 4096, según la model card (las tablas V2 son anteriores a la actualización MTP 1207):

| Benchmark | V2 NVFP4 | Qwen4 V1 (1×A100-40GB) | Qwen3.8-Flash-Next (2×A100-80GB) |
|---|---:|---:|---:|
| EvalPlus HumanEval (Base, 164) | 95,1% | 96,3% | 93,3% |
| EvalPlus HumanEval+ (80× extra) | 89,6% | 88,4% | 89,6% |
| EvalPlus MBPP (Base, 378) | 92,3% | 91,0% | 89,2% |
| EvalPlus MBPP+ (35× extra) | 73,0% | 72,8% | 79,9% |
| KMMLU (100q, 5 asignaturas, 4K) | 65,0% | 64,0% | 66,0% |
| KoMT coreano (10q) | 0,00 / 10k | 4 (parcial) | no disponible |

Desglose KMMLU de V2: IT 90%, CS 85%, Economía 65%, Derecho 60%, Historia de Corea 25%.

Rendimiento de decodificación especulativa MTP (2×A100-80GB PCIe, NVFP4 Marlin + MTP-3), antes (`849378c8`) y después (`e45bb952`) de la actualización de pesos MTP:

| Thinking (límite) | Carga | Throughput (tok/s) | Aceleración | Longitud media aceptada |
|---|---|---:|---:|---:|
| off (512) | Decodificación un flujo | 172,00 → 263,92 | +53,4% | 2,441 → 3,001 |
| off (512) | Agregado batch-4 | 512,24 → 704,26 | +37,5% | 2,553 → 3,072 |
| on (1.024) | Decodificación un flujo | — → 227,89 | — | — → 2,605 |
| on (1.024) | Agregado batch-4 | — → 677,76 | — | — → 2,683 |

La decodificación especulativa MTP con verificación exacta del modelo objetivo es matemáticamente sin pérdida y preserva la distribución de salida del modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio completo en FP8 mixto ocupa 109,6 GB, con unos 76 GB en pesos efectivos (FP8 en expertos más BF16 en densas, `lm_head`, PLE, visión y MTP). En NVFP4 (Marlin W4A16) los benchmarks se ejecutaron en 2×A100-80GB PCIe con caché KV en BF16 y offload de PLE a CPU.
- GPU recomendadas: 2×A100-80GB PCIe es la configuración de referencia de los benchmarks. Para FP8 se requiere al menos una GPU con soporte de FP8 nativo (H100, H200, L40S) o el backend Marlin de vLLM para NVFP4.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en su configuración completa; las variantes GGUF del linaje Heretic permiten cuantizaciones más agresivas, pero no se detallan requisitos concretos en la información disponible.
- Opciones de despliegue: vLLM (versión 0.35.0rc1 usada en los benchmarks), llama.cpp/GGUF a través del modelo base Heretic, y potencialmente TGI u Ollama mediante conversión, aunque no se confirman en la información disponible.
- Latencia y throughput: 263,92 tok/s en decodificación de un solo flujo y 704,26 tok/s en batch-4 con thinking off y MTP-3 en 2×A100-80GB; 227,89 y 677,76 tok/s respectivamente con thinking on.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval Base | MBPP Base | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Heretic-MTP-KO-FP8 (V2) | 56,8B totales | 1.048.576 | 95,1% | 92,3% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base oficial) | 35B (A3B) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-Flash-Next (NVFP4) | no disponible | no disponible | 93,3% | 89,2% | no disponible | Hugging Face |
| Qwen4-35B-A3B-Heretic (V1, NVFP4) | 56,8B totales | 1.048.576 | 96,3% | 91,0% | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos presentes en la información proporcionada; no se dispone de datos de benchmarks del Qwen4-35B-A3B base oficial ni de sus especificaciones de contexto.

## Limitaciones y advertencias

- El modelo es una ablación de rechazos (uncensored): puede generar contenido que los modelos alineados rechazarían, lo que exige revisión y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- El foco lingüístico es coreano e inglés; el rendimiento en otras lenguas no está documentado y la corrección LoRA se aplicó solo sobre `lm_head`, por lo que no se garantiza paridad en el resto de idiomas.
- La ablación se aplicó únicamente a las 52 proyecciones densas de las capas 8 a 33; el comportamiento en capas externas o en los expertos enrutados no se detalla.
- Los benchmarks V2 son anteriores a la actualización MTP 1207, por lo que las cifras de calidad pueden no reflejar exactamente el estado actual del repositorio.
- El despliegue en FP8 requiere hardware con soporte nativo o backends específicos (Marlin); en configuraciones de consumo el rendimiento y la viabilidad no están documentados.
- El repositorio ocupa 109,6 GB, lo que complica su descarga y almacenamiento en entornos con recursos limitados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 y de los linajes Heretic antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Commit de pesos MTP 1207: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Linaje Heretic V1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Linaje Heretic GGUF: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Discusión sobre la regresión V1 en coreano: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/3
- LoRA multilingüe coreana: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Commit de pesos del modelo: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-FP8/commit/49af0ed7f5c8510f545d82ee7e4b1155ac230516
- Paper de decodificación especulativa: https://proceedings.mlr.press/v202/leviathan23a.html

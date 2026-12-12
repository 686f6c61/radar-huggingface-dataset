# Jakevin/Qwen4-35B-A3B-uncensored-MLX

## Resumen

Qwen4-35B-A3B-uncensored-MLX es una cuantización en formato MLX de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de la familia Qwen4, publicada por el usuario Jakevin. El modelo base se distribuye bajo licencia Apache 2.0 y esta variante concreta aplica una intervención de "uncensoring" mediante una superposición BF16 con dirección residual 20 y alpha 1.5, según indica la model card. El resultado es un modelo de texto que reduce los rechazos ante peticiones dañinas (8,5 % de rechazos en peticiones dañinas, 2,0 % en peticiones inocuas), a costa de eliminar parte de las capas de seguridad del modelo original.

El repositorio contiene 55.518.002.048 parámetros almacenados en safetensors (33,1 GB), aunque la denominación "35B-A3B" sugiere que el modelo base tiene aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token. La discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue. La cuantización es de precisión mixta afín con grupo de tamaño 64: 40 capas de expertos enrutados a 4 bits, 16 módulos a 4 bits, 192 a 8 bits y 559 sin cuantizar.

Esta release concreta es solo texto: no incluye pesos de visión ni de decodificación especulativa multi-token (MTP). Está pensada para ejecutarse con la librería MLX de Apple, lo que la hace relevante para desarrolladores que trabajan en hardware Apple Silicon y necesitan un modelo MoE grande con comportamiento menos restrictivo, siempre que asuman la responsabilidad de añadir sus propias capas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 55.518.002.048 (según safetensors); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | No disponible (la model card menciona decodificación incremental hasta 2060 tokens en la prueba de humo, pero no el máximo) |
| Tipos de cuantizacion | MLX afín de precisión mixta, grupo 64: expertos enrutados a 4 bits (40 capas), 16 módulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos (MoE). La model card identifica el tag `qwen4_moe` y describe 40 capas con expertos enrutados cuantizados a 4 bits. La carga útil de expertos ocupa 18.119.393.280 bytes, ajustada exactamente al presupuesto compartido de 18.119.393.280 bytes, lo que indica una asignación por capas documentada en `d3_allocation.json`. Los módulos de fondo fijo se distribuyen entre 4, 8 y precisión completa según el formato de peso almacenado. La revisión BF16 de origen es `849378c8db0d4537b7c6731738147378729d8920`.

El proceso de "uncensoring" consistió en una superposición BF16 con dirección residual 20 y alpha 1.5, aplicada sobre el modelo base. La model card advierte explícitamente que esta intervención puede reducir los rechazos, incluidos los rechazos a peticiones inseguras. El historial entre backends menciona métricas de compresión KL (0,011671), coincidencia same-top del 95,12 % y un intervalo de confianza del 90 % para NLL emparejado de [-0,00760, +0,00018]. La regla estricta de pesos idénticos falló (`CONTINUE_LAYERWISE`) y la repetición por bloques J8 quedó `INCOMPLETE`; la compuerta fue eximida por el autor ("gate waived by Kevin") el 5 de diciembre de 2026. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general, en modalidad solo texto (esta release no incluye visión).
- Razonamiento multi-paso y conversaciones multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Comportamiento menos restrictivo que el modelo base: 8,5 % de rechazos en 200 peticiones dañinas y 2,0 % en 100 peticiones inocuas, medido con renderizado Jinja offline sobre GGUF.
- Decodificación incremental verificada hasta 2060 tokens de contexto en la prueba de humo de carga estricta.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles; la model card solo reporta evaluaciones de perplejidad en inglés (EN PPL) y chino (ZH PPL) para variantes hermanas, no para esta release.
- Modo "thinking" con etiquetas think: no confirmado en la información disponible.
- Visión: no incluida en esta release (la familia tiene variantes VL separadas).

## Casos de uso

- Generación de texto creativo sin filtros editoriales: el modelo reduce drásticamente los rechazos, lo que lo hace adecuado para ficción, guiones o narrativa que aborde temas sensibles, siempre que el operador añada su propia capa de moderación si el producto lo requiere.
- Asistente conversacional local en Mac: al ejecutarse con MLX sobre Apple Silicon, permite desplegar un MoE de gran tamaño en un equipo de sobremesa con 24-32 GB de RAM unificada, con una velocidad de decodificación de 38,56 tok/s y precarga de 664 tok/s según la model card.
- Investigación sobre alineación y seguridad: la release documenta métricas de rechazo y cambios de comportamiento frente al modelo original, lo que la convierte en un artefacto útil para estudiar cómo las intervenciones de dirección residual afectan a la negativa del modelo.
- Prototipado rápido de pipelines de generación de texto: la integración con `mlx-lm` permite cargar el modelo en pocos segundos (primera carga de 5,21 s) y experimentar con prompts sin infraestructura de GPU dedicada.
- Evaluación comparativa de cuantizaciones: al existir variantes GGUF, MLX y de 12-16 GB en la misma familia, sirve para medir el impacto de la cuantización mixta en perplejidad (PPL 7,4414 en la referencia retenida) y en velocidad.
- Generación de datos sintéticos para entrenamiento: su comportamiento menos restrictivo y su ventana de contexto verificada hasta 2060 tokens permiten producir corpus diversos, con revisión posterior obligatoria por parte del equipo de datos.
- Despliegue en entornos de investigación con hardware Apple: el pico de memoria MLX reportado es de 34.079.993.668 bytes, lo que encaja en configuraciones de memoria unificada de 36-48 GB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (referencia GGUF retenida) | 7,4414 |
| KL (referencia GGUF retenida) | 0,078156 |
| Same-top (referencia GGUF retenida) | 88,35 % |
| Perplejidad (KL completo contra BF16 misma rama) | 7,4414 |
| KL (contra BF16 misma rama) | 0,072199 |
| Same-top (contra BF16 misma rama) | 89,20 % |
| Velocidad de precarga | 664,00 tok/s |
| Velocidad de decodificación | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |
| Rechazos dañinos | 8,5 % (17/200) |
| Rechazos inocuos | 2,0 % (2/100) |
| KL de compresión J6 | 0,011671 |
| Same-top J6 | 95,12 % |
| NLL emparejado bruto (IC 90 %) | [-0,00760, +0,00018] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas de compresión y velocidad, no de capacidad.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 33,1 GB en disco; el pico de memoria MLX reportado es de 34.079.993.668 bytes (aproximadamente 31,7 GiB), por lo que se recomienda un equipo con al menos 36-48 GB de memoria unificada para margen operativo.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (series M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No se ha validado en GPUs NVIDIA según la información disponible.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en configuraciones de 36 GB o superiores; en GPUs de consumo NVIDIA no se ha documentado y el formato MLX no es compatible con CUDA.
- Opciones de despliegue: `mlx-lm` (librería declarada). Para llama.cpp u Ollama existen variantes GGUF hermanas de la misma familia, no este repositorio.
- Latencia y throughput: precarga de 664,00 tok/s y decodificación de 38,56 tok/s medidos por el autor; primera carga de 5,21 s.
- Almacenamiento: 33,1 GB para los pesos, más espacio temporal durante la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-MLX (este) | 55,5B almacenados (35B-A3B nominal) | No disponible | MLX safetensors | Apache 2.0 | Solo texto, sin MTP ni visión, 38,56 tok/s |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | 35B-A3B nominal | No disponible | MLX | Apache 2.0 | Con visión BF16, 30,53 GB, 43,8 tok/s texto, PPL 7,52 |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 35B-A3B nominal | No disponible | GGUF | Apache 2.0 | Con MTP y visión, 19,52 GB + 0,90 GB mmproj, 55,6 tok/s, PPL 7,79 |
| Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 35B-A3B nominal (192E) | No disponible | GGUF | Apache 2.0 | Solo texto, 11,03 GB, 53,2 tok/s, EN PPL 9,89, ZH PPL 12,76 |

La comparativa se limita a variantes de la misma familia publicadas por el mismo autor, ya que no se dispone de información sobre modelos externos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La intervención de uncensoring reduce los rechazos ante peticiones inseguras (8,5 % de rechazos dañinos). La model card recomienda explícitamente usar una capa de seguridad adecuada y evaluar el comportamiento para cada aplicación.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de conocimiento en la información disponible.
- Idiomas soportados no documentados; las evaluaciones de perplejidad multilingüe solo aparecen para variantes hermanas (EN y ZH), no para esta release.
- Longitud máxima de contexto no especificada; la prueba de humo solo verifica decodificación incremental hasta 2060 tokens.
- Solo texto: esta release no incluye pesos de visión ni de MTP, a diferencia de otras variantes de la familia.
- El proceso de validación de la cuantización presenta lagunas documentadas: la regla estricta de pesos idénticos falló (`CONTINUE_LAYERWISE`), la repetición J8 quedó `INCOMPLETE` y la compuerta fue eximida manualmente por el autor. La comparación de cambio de rechazo frente al MLX original está marcada como `INCOMPLETE`.
- La discrepancia entre el nombre comercial (35B) y el recuento real de safetensors (55,5B) debe verificarse antes de dimensionar infraestructura.
- Compatibilidad limitada al ecosistema MLX; no es desplegable directamente en vLLM, TGI o llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal y ética del comportamiento del modelo sin filtros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Colección de la familia Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante VL más rápida y reciente: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB IQ2XXS: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX-VL balanced original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX-VL fast uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX-VL fast original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia GGUF Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF

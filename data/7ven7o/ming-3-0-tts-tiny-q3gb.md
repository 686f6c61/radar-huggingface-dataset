# 7ven7o/Ming-3.0-tts-tiny-Q3GB

## Resumen

Ming-3.0-tts-tiny-Q3GB es una versión cuantizada del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-tiny, publicada por el usuario 7ven7o. Se trata de un checkpoint cuantizado con la librería torchao que reduce el peso del modelo original (8.980 millones de parámetros totales, 1.300 millones activos en arquitectura MoE) hasta ocupar 2.682 GB en GPU y 3.605 GB en CPU, con un pico de VRAM de 2.918 GB durante la inferencia. El objetivo declarado es permitir la ejecución de un modelo TTS de gran tamaño en GPUs de consumo con poca memoria.

El modelo base es un sistema text-to-speech de inclusionAI que combina una arquitectura MoE para el modelo de lenguaje con un decodificador Flow DiT y un AudioVAE, lo que le permite generar audio con control de emoción e instrucciones en lenguaje natural. Esta versión cuantizada aplica esquemas agresivos de cuantización diferenciados por componente: uint2 con grupo de 128 para los expertos MoE, uint4 con grupo de 64 para la atención y expertos compartidos, e int8 para el Flow DiT y el agregador.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización mixta viable para modelos TTS de casi 9.000 millones de parámetros, logrando una velocidad de inferencia de 0,64x tiempo real (aproximadamente 1,6 veces más rápido que tiempo real) en una GPU CUDA. Es un caso práctico de cómo reducir un modelo multimodal de audio a un rango de VRAM de gama media sin perder la funcionalidad de generación condicionada por instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (LLM) + Flow DiT + AudioVAE, con cuantización torchao |
| Parámetros totales | 8.980 millones (8,98B) |
| Parámetros activos | 1.300 millones (1,3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | uint2_g128 (expertos MoE), uint4_g64 (atención y expertos compartidos), int8 (Flow DiT y agregador), fp32 (decodificador AudioVAE en CPU), bfloat16/fp32 (embeddings y encoder AudioVAE en CPU) |
| Idiomas soportados | inglés y chino (según muestras de audio de la model card); no se detalla lista completa |
| Licencia | MIT |
| Formato de pesos | PyTorch torchao (`gpu_weights.pt`, `cpu_weights.pt`) |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-tts-tiny emplea una arquitectura híbrida compuesta por un modelo de lenguaje con mezcla de expertos (MoE) de 8.980 millones de parámetros totales y 1.300 millones activos, un decodificador Flow DiT para la generación de audio y un AudioVAE para la codificación y decodificación de la señal de voz. La model card del checkpoint cuantizado no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card del modelo base, que no se ha proporcionado.

La innovación técnica principal de este checkpoint es la estrategia de cuantización mixta por componente: los expertos MoE se cuantizan a uint2 con grupo de 128, la atención y los expertos compartidos a uint4 con grupo de 64, el Flow DiT y el agregador a int8, y el decodificador AudioVAE se mantiene en fp32 sobre CPU. Además, el runtime incluido (`quant_runtime.py` y `fast_ops.py`) activa kernels Triton apilados para MoE, GEMV Triton para int8 y uint4, decodificación fusionada de 1 token para KDA/MLA y un Flow DiT compilado con CUDA graphs. El `lm_head` no utilizado se elimina, ahorrando 0,48 GB. El autor indica que la cuantización fue realizada por "Gemini 4 Neon", sin más detalles sobre el proceso.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) con salida en formato WAV.
- Control de emoción mediante instrucciones en lenguaje natural (por ejemplo, `emotion="happy"` o `emotion="sad"`), con muestras publicadas en inglés y chino.
- Modo de generación libre (`task="freeform"`) con instrucciones de estilo, como se muestra en el ejemplo de uso de la model card.
- Soporte de instrucciones de estilo detalladas en lenguaje natural (por ejemplo, "Speak in an excited, joyful, upbeat voice").
- Capacidades multilingües limitadas a inglés y chino según las muestras disponibles; no se confirma una lista completa de idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que se trata de un modelo TTS, no de un LLM conversacional.
- No se documentan capacidades de visión ni de audio de entrada (el modelo es text-to-speech, no speech-to-speech).

## Casos de uso

- Síntesis de voz para asistentes en GPUs de consumo: el checkpoint cabe en 2.918 GB de VRAM en pico, por lo que puede ejecutarse en GPUs de gama media con 4-6 GB de memoria, permitiendo desplegar un TTS de casi 9.000 millones de parámetros en estaciones de trabajo locales.
- Generación de audiolibros y narración con control emocional: el modelo acepta instrucciones como `emotion="happy"` o `emotion="sad"`, lo que permite adaptar el tono de la narración por segmentos sin reentrenar el modelo.
- Doblaje y localización de contenido en inglés y chino: con soporte para ambos idiomas y control de estilo, se puede usar para generar pistas de voz localizadas en pipelines de postproducción.
- Prototipado rápido de interfaces de voz: el runtime incluido (`quant_runtime.py`) permite cargar el modelo con una sola llamada y generar audio en un archivo WAV, lo que agiliza la integración en demos y pruebas de concepto.
- Investigación en cuantización de modelos multimodales: al aplicar esquemas uint2, uint4 e int8 por componente, sirve como referencia para estudiar el impacto de la cuantización agresiva en la calidad del audio generado.
- Generación de voz en entornos con memoria limitada o edge: al mantener el decodificador AudioVAE en CPU y los embeddings en CPU, reduce la presión sobre la GPU, lo que facilita su uso en sistemas con GPU modesta y CPU dedicada.
- Evaluación comparativa de calidad TTS: las muestras de audio publicadas en la model card (inglés y chino, con emociones feliz y triste) permiten comparar la calidad del checkpoint cuantizado frente al modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que se trata de un modelo TTS. Los únicos datos de rendimiento disponibles son métricas de memoria y velocidad de inferencia:

| Métrica | Valor |
|---|---|
| Pesos en GPU (`gpu_weights.pt`) | 2,682 GB |
| Pesos en CPU (`cpu_weights.pt`) | 3,605 GB |
| VRAM cargada | 2,536 GB asignados |
| VRAM en pico | 2,918 GB asignados / 3,666 GB reservados |
| Velocidad de inferencia en caliente | 0,64x cómputo/audio (aproximadamente 1,6x más rápido que tiempo real) |
| Ejemplo de latencia | 4,7 s de audio generados en 3,01 s |
| Ahorro por eliminación de `lm_head` | -0,48 GB |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,918 GB en pico (3,666 GB reservados), según la model card.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el autor no especifica modelos concretos como A100, H100 o RTX 4090, pero el objetivo declarado es "≤ 3,1 GB VRAM en GPUs CUDA".
- Cabe en GPUs de consumo: sí, siempre que dispongan de al menos 4 GB de VRAM (por ejemplo, GTX 1650 de 4 GB, RTX 3050 de 6 GB, RTX 4060 de 8 GB).
- Opciones de despliegue: el runtime propio del repositorio (`quant_runtime.py` con `load_quantized_ming_tiny`), que requiere `torch==2.6.0`, `torchaudio==2.6.0`, `torchao==0.9.0`, `triton>=3.2.0`, `transformers==4.46.3`, `fla-core==0.4.2`, `x-transformers==2.7.4`, `einops`, `einx`, `soundfile` y `onnxruntime`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,64x tiempo real en caliente, con un ejemplo de 4,7 s de audio generados en 3,01 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base inclusionAI/Ming-3.0-tts-tiny sería la referencia directa, pero no se han facilitado sus especificaciones completas ni las de otras alternativas TTS de tamaño similar. Por tanto, la comparativa se limita a los datos del propio checkpoint frente a su modelo base:

| Modelo | Parámetros totales | Parámetros activos | VRAM en pico | Licencia | Formato |
|---|---|---|---|---|---|
| 7ven7o/Ming-3.0-tts-tiny-Q3GB | 8,98B | 1,3B | 2,918 GB | MIT | torchao (`gpu_weights.pt`, `cpu_weights.pt`) |
| inclusionAI/Ming-3.0-tts-tiny (base) | 8,98B | 1,3B | no disponible | MIT (según el checkpoint) | no disponible |

No disponible para el resto de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un TTS entrenado presumiblemente con datos de voz, puede heredar sesgos de acento, género o registro presentes en el corpus original.
- Riesgo de alucinación en el sentido de generar prosodia o contenido no solicitado: no se documenta control explícito sobre la fidelidad de la pronunciación en textos largos o con caracteres especiales.
- Idiomas limitados: las muestras solo cubren inglés y chino; no se confirma soporte para castellano ni otros idiomas, por lo que no es adecuado para producción multilingüe sin validación previa.
- Longitud de contexto no disponible: se desconoce cuántos tokens de texto puede procesar por generación, lo que limita la planificación de cargas de trabajo con textos largos.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, pero se recomienda verificar la licencia del modelo base inclusionAI/Ming-3.0-tts-tiny, ya que el checkpoint es una obra derivada.
- Dependencia de un runtime propietario del repositorio (`quant_runtime.py`, `fast_ops.py`) y de versiones muy concretas de librerías (`torch==2.6.0`, `torchao==0.9.0`, `transformers==4.46.3`), lo que puede dificultar la integración en entornos con otras versiones.
- La cuantización uint2 en los expertos MoE es extremadamente agresiva y puede degradar la calidad del audio en comparación con el modelo base; la model card no incluye métricas objetivas de calidad (MOS, WER) que lo cuantifiquen.
- El decodificador AudioVAE se ejecuta en CPU en fp32, lo que puede convertirse en un cuello de botella en sistemas con CPU lenta, a pesar de liberar VRAM.
- El autor indica que la cuantización fue realizada por "Gemini 4 Neon", sin documentar el proceso, las herramientas exactas ni las validaciones de calidad realizadas.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/7ven7o/Ming-3.0-tts-tiny-Q3GB
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Repositorio del runtime upstream: https://github.com/inclusionAI/Ming-3.0-tts

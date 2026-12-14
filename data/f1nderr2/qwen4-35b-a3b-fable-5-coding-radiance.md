# F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Radiance es una conversión comunitaria del modelo base Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales, sobre el que se ha aplicado el fine-tune Fable-5-Coding-Distilled y posteriormente se ha cuantizado a formato Radiance RAD2 con una receta mixta IQ4R V4. Lo publica el usuario F1nderr2 en Hugging Face como un checkpoint independiente, no oficial, orientado a inferencia local de generación de código.

El modelo combina 40 capas transformer con dimensión oculta 2048, un vocabulario de 248.320 tokens y una ventana de contexto original de 1.048.576 tokens. La cuantización mezcla GPTQ Trellis U4, GPTQ affine U4 con W4NL, FP8, BF16 y codificaciones de baja precisión adicionales, con un tamaño de fichero de aproximadamente 40 GiB. Requiere un runtime compatible con Radiance (v2.9.0 probado) y no es cargable directamente en llama.cpp.

Su relevancia radica en que demuestra una ruta de despliegue local de un MoE grande de código en hardware de consumo (RX 9070 XT de 16 GB VRAM más 64 GB de RAM DDR5), con velocidades de generación observadas de 180-221 tok/s. No obstante, al tratarse de una conversión comunitaria con cero descargas y sin licencia declarada, debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer Mixture-of-Experts) |
| Parametros totales | 35B |
| Parametros activos | 8 expertos activos + 1 experto compartido (número de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (entrenamiento original); 164.000 tokens en la configuración de runtime probada |
| Tipos de cuantizacion | IQ4R V4 mixta: GPTQ Trellis U4, GPTQ affine U4 con W4NL, FP8, BF16, I8, U5 y codificaciones de baja precisión especializadas |
| Idiomas soportados | Inglés (en), polaco (pl) |
| Licencia | No disponible |
| Formato de pesos | Radiance RAD2 (.rad); no es GGUF |

Datos adicionales de arquitectura: 40 capas transformer, dimensión oculta 2048, vocabulario de 248.320 tokens, cabeza draft MTP compacta incluida en la cuantización, tamaño aproximado del fichero 40 GiB.

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas, dimensión oculta 2048 y 35.000 millones de parámetros totales, de los cuales se activan 8 expertos más un experto compartido por token. El vocabulario es de 248.320 tokens y el contexto de entrenamiento original alcanza 1.048.576 tokens.

Sobre el checkpoint BF16 original se aplicó el adaptador LoRA Fable-5-Coding-Distilled: el autor fusionó 250 pares de pesos LoRA en el checkpoint BF16, verificó los pesos objetivo y confirmó que los tensores de visión permanecían sin cambios. Después convirtió el modelo fusionado a Radiance RAD2 con la receta IQ4R V4. La cuantización no es uniforme de 4 bits: usa GPTQ Trellis U4 para los pesos gate/up de los expertos, GPTQ affine U4 con W4NL para los pesos down, FP8 y BF16 para grupos seleccionados, y codificaciones I8, U5 y de baja precisión adicionales, además de una cabeza draft MTP compacta para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento del fine-tune, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de código y completado de código (el fine-tune es Coding-Distilled).
- Generación de texto general en inglés y polaco.
- Razonamiento multi-paso y soporte de agentes (inferido de la arquitectura MoE y del modo de especulación MTP; no confirmado explícitamente en la model card).
- Decodificación especulativa mediante cabeza draft MTP compacta (MTP speculation habilitada en la configuración probada).
- Contexto largo: hasta 1.048.576 tokens de entrenamiento original y 164.000 tokens en la configuración de runtime probada.
- Tensores de visión presentes en el checkpoint (el autor confirma que permanecen sin cambios tras la fusión del LoRA), aunque no se detallan capacidades de visión en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y completar código en inglés y polaco dentro de un entorno sin conexión, aprovechando el fine-tune Coding-Distilled y la ventana de contexto de hasta 164.000 tokens en runtime para incluir repositorios completos o varios ficheros en el prompt.
- Autocompletado en IDE con contexto de proyecto: con 164.000 tokens de contexto y decodificación especulativa MTP, puede mantener el contexto de múltiples ficheros y dependencias, ofreciendo velocidades de 180-221 tok/s en el hardware probado (RX 9070 XT 16 GB + 64 GB DDR5).
- Refactorización y revisión de código de gran tamaño: el contexto largo permite pasar ficheros o módulos extensos completos y pedir reescrituras, explicaciones o detección de errores sin trocear el código.
- Generación de pruebas unitarias y documentación técnica: el modelo puede producir tests y comentarios a partir de funciones y clases incluidas en el prompt, con salida en inglés o polaco.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM con el formato RAD2 IQ4R V4 y descargar parte de los expertos a RAM del sistema, es adecuado para entornos de desarrollo individuales con Ryzen 7 7800X3D y 64 GB DDR5.
- Procesamiento de prompts muy largos en pipelines de análisis de código: la ventana de 164.000 tokens en runtime permite analizar logs extensos, diffs grandes o documentación técnica completa en una sola pasada.
- Traducción técnica inglés-polaco: dado el soporte declarado de ambos idiomas, puede usarse para traducir documentación técnica o comentarios de código entre inglés y polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de velocidad de generación, medidos con Radiance v2.9.0 en AMD Ryzen 7 7800X3D, AMD Radeon RX 9070 XT (16 GB VRAM), 64 GB DDR5 y Arch Linux:

| Tamano de prompt | Velocidad de generacion |
|---|---:|
| Prompts cortos | ~180-221 tok/s |
| Prompt de 52,8K tokens | ~221 tok/s |

Configuración de runtime probada: contexto de 164.000 tokens, KV cache en I8, secuencia única y especulación MTP habilitada. El autor advierte que los resultados dependen del hardware, la longitud de contexto y la configuración del runtime.

## Requisitos de hardware

- Tamaño del fichero de pesos: aproximadamente 40 GiB en formato RAD2 IQ4R V4.
- VRAM estimada: el autor lo ejecuta con 16 GB de VRAM (RX 9070 XT) más 64 GB de RAM DDR5 del sistema, lo que indica que parte de los expertos se descargan a memoria del sistema.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GB) es la única GPU confirmada en la model card. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en la RX 9070 XT de 16 GB con 64 GB de RAM del sistema. No hay confirmación para otras GPU de consumo.
- Opciones de despliegue: exclusivamente runtime compatible con Radiance (probado con Radiance v2.9.0). No es GGUF y no se puede cargar directamente en llama.cpp. No hay información sobre vLLM, Ollama o TGI.
- Latencia y throughput: 180-221 tok/s en prompts cortos y ~221 tok/s con un prompt de 52,8K tokens, en el hardware y configuración indicados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo deriva de Qwen4-35B-A3B (35B totales, MoE con 8 expertos activos más 1 compartido, contexto de 1.048.576 tokens), pero no se dispone de resultados que permitan compararlo con alternativas como otros MoE de código de tamaño similar.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Radiance | 35B (MoE) | 1.048.576 (entrenamiento); 164.000 en runtime probado | No disponible | Radiance RAD2 (.rad) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B (MoE) | 1.048.576 | No disponible en la información | BF16 (según la model card) | Repositorio original citado sin enlace |
| Fable-5-Coding-Distilled (fine-tune) | No disponible | No disponible | No disponible | LoRA / adaptador | Repositorio original citado sin enlace |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: la model card no declara licencia y remite a las licencias y requisitos de atribución de los repositorios originales del modelo base y del fine-tune. No se puede asumir uso comercial libre sin verificar esos repositorios.
- Conversión comunitaria no oficial: el autor indica explícitamente que es una conversión independiente y no un lanzamiento oficial de Qwen. No hay validación externa de calidad tras la fusión del LoRA y la cuantización.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fidelidad del modelo tras la cuantización mixta IQ4R V4.
- La cuantización mixta (GPTQ Trellis U4, GPTQ affine U4, FP8, BF16, I8, U5) puede degradar la calidad de forma no uniforme entre capas; no se han publicado métricas de perplejidad ni de precisión en código.
- Restricción de runtime: solo se ejecuta en runtimes compatibles con Radiance; no es GGUF y no funciona en llama.cpp, lo que limita la portabilidad frente a otros formatos.
- Idiomas limitados: solo inglés y polaco según los metadatos; el rendimiento en castellano no está documentado.
- Contexto efectivo menor que el entrenado: la configuración probada usa 164.000 tokens frente a los 1.048.576 de entrenamiento original, y el contexto real depende de la memoria disponible.
- Cero descargas y cero likes en Hugging Face: no hay evidencia comunitaria de uso ni informes independientes de calidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No hay información sobre tool calling, function calling ni modo thinking, por lo que no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance
- Repositorio del modelo base Qwen4-35B-A3B: no disponible (citado en la model card sin enlace)
- Repositorio del fine-tune Fable-5-Coding-Distilled: no disponible (citado en la model card sin enlace)
- Runtime Radiance v2.9.0: no disponible (citado en la model card sin enlace)
- Paper, blog o demo: no disponible

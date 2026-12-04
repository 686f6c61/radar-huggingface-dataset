# lodrick-the-lafted/d24-varloop-exl3

## Resumen
d24-varloop-exl3 es una conversión cuantizada a EXL3 (4.1 bits por peso) del modelo de investigación thinkingmachines/TML-d24-varloop-research, publicada por el usuario independiente lodrick-the-lafted. El modelo original lo desarrolla Thinking Machines Lab y es un transformer autoregresivo multimodal con arquitectura de bucle variable: 24 capas decoder-only con capas MoE dispersas, de las cuales las 12 centrales se ejecutan un número variable de veces compartiendo pesos, elegible en tiempo de inferencia (de 1 a 5 pasadas). Acepta texto e imagen y genera texto.

La relevancia de esta ficha es doble. Por un lado, el modelo base explora una idea poco común en la literatura abierta: el cómputo recurrente configurable sobre un mismo conjunto de pesos, lo que permite estudiar cómo afecta el cómputo adicional a las capacidades internas del modelo sin reentrenar. Por otro, esta conversión EXL3 reduce el checkpoint a unos 14,9 GB, lo que facilita su despliegue en hardware de consumo, aunque con las limitaciones propias de una cuantización agresiva y de un modelo marcado como "research".

El modelo base declara 26,4B parámetros totales con 3,4B activos en una pasada (hasta 7,4B efectivos con 5 pasadas), contexto de hasta 1M tokens y licencia Apache 2.0. Esta conversión concreta no incluye model card propia más allá de la nota de conversión, por lo que muchos detalles técnicos proceden del modelo base y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle variable (12 capas centrales repetidas con pesos compartidos) |
| Parametros totales | 26,4B (modelo base); 7.430.377.744 en el checkpoint safetensors de esta conversión |
| Parametros activos | 3,4B por token a 1 pasada; ~5,4B a 3 pasadas; ~7,4B a 5 pasadas (modelo base) |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | EXL3 a 4.1 bpw en esta conversión; el base usa NVFP4 (capas expertas), MXFP8 (últimas cuatro) y BF16 (resto) |
| Idiomas soportados | Inglés y soporte multilingüe general (según model card del base); no disponible detalle por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); el base también con GGUF cuantizado vía Unsloth/llama.cpp |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts dispersa: cada token se enruta a 8 de 128 expertos por capa. La atención combina capas locales y globales (híbrido). Las 12 capas centrales son "looped": comparten pesos y se ejecutan un número variable de pasadas elegido en inferencia. Es nativamente multimodal: un vision transformer codifica las imágenes y las proyecta junto al texto a un espacio oculto compartido que procesa el decoder.

El entrenamiento comparte preentrenamiento y primera fase de midtraining con Inkling 2 Mini. En el resto del midtraining se entrenó con 1 a 5 pasadas muestreadas en proporción 1:2:6:2:1, y el post-entrenamiento se hizo con 3 pasadas. Como 3 pasadas dominaron tras introducir el bucle, el rendimiento en otros recuentos puede infravalorar lo que lograría un modelo entrenado específicamente para esos valores. La model card advierte explícitamente contra comparar directamente este modelo con Inkling 2 Mini, ya que las etapas finales de entrenamiento difieren. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO.

La conversión EXL3 fija `varloop` a False para satisfacer una aserción de EXL3 y no permite cambiar el número de pasadas por petición, aunque sí se puede modificar `loop_config.num_passes` en `config.json`. Funciona con cualquier EXL3 que soporte Inkling-2-Mini (1.6.8+).

## Capacidades
- Generación de texto y razonamiento autoregresivo con cómputo recurrente configurable.
- Comprensión de imágenes (image-text-to-text): entrada de texto e imagen, salida de texto.
- Procesamiento de contexto largo, hasta 1M tokens según el modelo base.
- Capacidades multilingües generales (inglés como idioma principal declarado).
- Ajuste del número de pasadas de las capas en bucle mediante `loop_config.num_passes` en `config.json` (no por petición en esta conversión).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso
- Investigación sobre cómputo recurrente: comparar el comportamiento del mismo conjunto de pesos con distintos números de pasadas para estudiar cómo el cómputo adicional afecta a las representaciones internas y a las capacidades.
- Análisis de documentos largos con imágenes: usar la ventana de hasta 1M tokens del modelo base para procesar informes, manuales o expedientes que combinen texto e imágenes en una sola pasada.
- Prototipado de asistentes multimodales en local: desplegar el checkpoint EXL3 en una GPU de consumo o Mac con memoria unificada para experimentar con entrada de imagen y salida de texto sin depender de la nube.
- Evaluación comparativa de cuantizaciones: medir la degradación de calidad de EXL3 a 4.1 bpw frente a la precisión nativa NVFP4/MXFP8 del modelo base.
- Extracción de información de capturas y documentos escaneados: pasar imágenes y preguntas en el mismo contexto para obtener respuestas textuales estructuradas.
- Docencia y experimentación académica: al ser Apache 2.0 y de pesos abiertos, sirve para cursos y trabajos sobre MoE, atención híbrida y bucles de cómputo.
- Base para post-entrenamiento: el modelo base admite post-entrenamiento con Miles y SkyRL, útil para adaptar el modelo a dominios concretos antes de cuantizar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint EXL3 ocupa unos 14,9 GB en disco; para inferencia conviene reservar margen para caché KV y activaciones, por lo que se recomienda 24-32 GB de memoria de GPU o unificada.
- GPU recomendadas: el modelo base cita una NVIDIA DGX Spark, una GPU con 32 GB o más (RTX 5090, RTX PRO 6000 Blackwell) o un Mac con 32 GB o más de memoria unificada. Para esta conversión EXL3, una RTX 4090 (24 GB) puede ser suficiente en función de la longitud de contexto.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090/5090 y en Apple Silicon con memoria unificada suficiente; el contexto de 1M tokens dispara los requisitos de caché KV.
- Opciones de despliegue: EXL3 requiere un runtime compatible con EXL3 e Inkling-2-Mini 1.6.8+; el modelo base documenta Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp (GGUF), Llama App, Ollama y Exo Labs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| d24-varloop-exl3 (esta ficha) | 26,4B totales / 3,4B activos (base) | 1M (base) | Texto + imagen | Apache 2.0 | Cuantización EXL3 4.1 bpw de un modelo de investigación con bucle variable |
| thinkingmachines/TML-d24-varloop-research | 26,4B totales / 3,4B activos | 1M | Texto + imagen | Apache 2.0 | Modelo base en precisión nativa NVFP4/MXFP8/BF16 |
| Inkling 2 Mini | No disponible en la información | No disponible | Texto + imagen | No disponible | Modelo hermano con bucle fijo; la model card desaconseja comparación directa |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias
- Modelo de investigación: la model card del base lo presenta como apoyo a la investigación sobre modelos con bucles, no como modelo listo para producción.
- Cuantización agresiva: EXL3 a 4.1 bpw puede degradar la calidad respecto a la precisión nativa del base; no se han publicado evaluaciones de esta degradación.
- Bucle fijo en esta conversión: `varloop` se fijó a False para pasar una aserción de EXL3, y no se puede cambiar el número de pasadas por petición; solo editando `loop_config.num_passes` en `config.json`.
- Sesgo de entrenamiento hacia 3 pasadas: el rendimiento en otros recuentos puede ser inferior al de un modelo entrenado específicamente para ellos.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos generativos de este tipo.
- Idiomas: el base declara inglés y soporte multilingüe general sin detalle; el rendimiento en castellano no está verificado.
- Contexto de 1M tokens: aunque el base lo soporta, el coste de memoria de la caché KV puede hacerlo inviable en hardware de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el base remite a una política de uso aceptable de Thinking Machines Lab que conviene revisar.
- Repositorio sin descargas ni likes y con model card mínima: el soporte de la comunidad es prácticamente inexistente.

## Enlaces
- Hugging Face (esta conversión): https://huggingface.co/lodrick-the-lafted/d24-varloop-exl3
- Modelo base: https://huggingface.co/thinkingmachines/tml-d24-varloop-research
- Blog de Inkling 2 Mini en Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth (incluye GGUF): https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles (post-entrenamiento): https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL (post-entrenamiento): https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

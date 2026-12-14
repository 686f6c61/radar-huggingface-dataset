# bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit-gs32

## Resumen

Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit-gs32 es una conversión a formato MLX de 4 bits (tamaño de grupo 32) del modelo huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated, que a su vez es una versión "abliterated" (con los mecanismos de rechazo suprimidos quirúrgicamente) de google/gemma-4-12B-it-qat-q4_0-unquantized. El trabajo de conversión lo firma el usuario bottleneckmaxxer; el modelo original procede de Google y la modificación de comportamiento de huihui-ai.

El resultado es un checkpoint multimodal completo (texto, imagen y audio según la model card) empaquetado para ejecutarse en Apple Silicon mediante la librería MLX y mlx-vlm. La cuantización affine de 4 bits con grupo de 32 ocupa aproximadamente 7,1 GB en disco y reporta 5,053 bits por peso, lo que permite ejecutar un modelo de la familia Gemma 4 de 12B en equipos con memoria unificada de gama alta.

Su relevancia es doble: por un lado, demuestra la viabilidad de llevar modelos multimodales de 12B a Macs con MLX sin perder demasiada fidelidad respecto a una referencia de 8 bits (KL de 0,071 y 92,3 % de acuerdo top-1 en una muestra pequeña); por otro, su naturaleza abliterated lo sitúa fuera de los usos comerciales convencionales y requiere revisión humana de las salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_unified (familia Gemma 4 de Google), transformer multimodal |
| Parámetros totales | 12B (según el nombre del modelo; el recuento no está verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine 4-bit, group size 32 (5,053 bits por peso); existen variantes 5-bit gs64, 4-bit gs64 y mixed_4_6 |
| Idiomas soportados | no disponibles (la evaluación interna usa 3 prompts en inglés y 3 en turco) |
| Licencia | apache-2.0 en el repo, con license_link a la licencia de Gemma 4 de Google |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de la familia Gemma 4, concretamente la variante "unified" que integra entrada de imagen y texto (pipeline image-text-to-text) y, según la model card, también componentes de audio. El checkpoint original de Google es un modelo "it" (instruction-tuned) con QAT (quantization-aware training) sobre una base q4_0, lo que significa que el modelo ya fue entrenado teniendo en cuenta la cuantización de 4 bits antes de que huihui-ai lo modificara.

La modificación "abliterated" de huihui-ai elimina deliberadamente las direcciones de rechazo del modelo, de modo que el modelo deja de negarse a responder ante contenido sensible. Sobre esa versión, bottleneckmaxxer aplica una cuantización affine de 4 bits con grupo de 32 mediante mlx-vlm 0.8.1, partiendo del model.safetensors en bf16 original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la ficha proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline conversational).
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Componentes de audio conservados en el checkpoint completo, según la model card.
- Razonamiento y respuesta a instrucciones gracias al ajuste "it" del modelo base.
- Capacidad multilingüe (la evaluación interna incluye prompts en inglés y turco, aunque no se detallan los idiomas oficiales).
- Comportamiento sin filtros de seguridad (abliterated), lo que permite respuestas sobre temas que el modelo original rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo se comporta un Gemma 4 de 12B cuando se eliminan los mecanismos de rechazo, comparando salidas con la versión original en experimentos controlados.
- Evaluación de cuantización en Apple Silicon: útil para medir la pérdida de fidelidad (KL, acuerdo top-1) de distintas configuraciones MLX sobre un mismo modelo multimodal, como ya hace la propia model card con las variantes 5-bit y 4-bit.
- Prototipado local de asistentes multimodales: al caber en ~7,1 GB, permite probar flujos de imagen + texto en un Mac sin depender de la nube, por ejemplo para descripción de imágenes o respuesta a preguntas sobre capturas.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial que aborde temas sensibles y que el modelo original rechazaría, siempre con revisión humana posterior.
- Análisis de documentos con imágenes: al conservar la torre visual, puede emplearse para extraer información de capturas, diagramas o páginas escaneadas en un pipeline local.
- Docencia y demostraciones: permite mostrar en un portátil Apple cómo funciona un modelo multimodal de 12B cuantizado, sin infraestructura GPU dedicada.
- Pruebas de robustez y red teaming: su ausencia de filtros lo convierte en un banco de pruebas para evaluar clasificadores de seguridad o políticas de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye una comparación interna de fidelidad de cuantización frente a una conversión de 8 bits del mismo modelo, sobre 6 prompts y 960 tokens generados:

| Variante | Tamaño | KL vs 8-bit | Acuerdo top-1 |
|---|---|---|---|
| 5-bit, group 64 | 7,8 GB | 0,022 | 95,5 % |
| 4-bit, group 32 (este repo) | 7,1 GB | 0,071 | 92,3 % |
| 4-bit, group 64 | 6,8 GB | 0,095 | 90,8 % |

El propio autor advierte que la muestra es pequeña y que debe interpretarse como una clasificación aproximada, no como un benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: ~7,1 GB de pesos en disco; en ejecución hay que sumar la caché KV y los buffers de MLX, por lo que se recomienda al menos 12-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (series M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No está pensado para GPUs NVIDIA; para esas plataformas habría que usar otras conversiones (GGUF, etc.).
- ¿Cabe en GPU de consumo? Sí, en Macs con 16 GB o más de memoria unificada; en GPUs dedicadas de consumo no aplica directamente por el formato MLX.
- Opciones de despliegue: mlx-vlm (CLI `python -m mlx_vlm generate`) y oMLX como carpeta de modelo local. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit gs32) | 12B (sin verificar) | no disponible | MLX 4-bit gs32 | apache-2.0 / Gemma 4 | Hugging Face, 0 descargas |
| huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated | 12B | no disponible | bf16 sin cuantizar | apache-2.0 / Gemma 4 | Hugging Face |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | q4_0 (QAT) | Gemma 4 | Hugging Face |
| Variante 5-bit gs64 del mismo autor | 12B | no disponible | MLX 5-bit gs64 | apache-2.0 / Gemma 4 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría (por ejemplo, Llama, Qwen o Mistral multimodales) en la información proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha eliminado deliberadamente del modelo base; puede producir contenido sensible, controvertido o inapropiado. Es obligatorio revisar las salidas y no usarlo donde eso no sea aceptable.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, agravado por la cuantización de 4 bits y por la ausencia de benchmarks públicos.
- La licencia del repo es apache-2.0, pero el license_link apunta a la licencia de Gemma 4 de Google; conviene verificar los términos de uso comercial de Gemma 4 antes de desplegarlo en producción.
- El modelo está empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin reconversión.
- La evaluación de fidelidad de cuantización se basa en solo 6 prompts y 960 tokens, por lo que las cifras de KL y acuerdo top-1 no son concluyentes.
- No se detallan los idiomas oficialmente soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- El recuento de parámetros (12B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit-gs32
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Variante 5-bit gs64: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-5bit
- Variante 4-bit gs64: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

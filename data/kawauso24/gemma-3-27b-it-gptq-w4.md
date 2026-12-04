# kawauso24/gemma-3-27b-it-GPTQ-W4

## Resumen

gemma-3-27b-it-GPTQ-W4 es una cuantización de 4 bits del modelo google/gemma-3-27b-it, publicada por el usuario kawauso24 en Hugging Face. Se trata de una conversión GPTQ que reduce el peso del checkpoint original de aproximadamente 54 GB en BF16 a 17,0 GB, manteniendo las activaciones en BF16. El objetivo es hacer viable el despliegue del modelo multimodal de 27.000 millones de parámetros en infraestructura con menos VRAM, sin reentrenar ni modificar los pesos más allá de la cuantización.

El modelo base, Gemma 3 27B instruct, es un transformer denso de Google con capacidades multimodales (entrada de imagen y texto) y una ventana de contexto amplia. Esta versión cuantizada conserva la arquitectura y el comportamiento del original, pero introduce pérdidas de precisión propias de la cuantización de 4 bits en los pesos lineales. Es relevante para equipos que necesitan servir un modelo de 27B en una sola GPU de 24 GB o en configuraciones multi-GPU más modestas, usando vLLM o TGI con soporte GPTQ.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los detalles del modelo base que no aparecen en dicha información se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base google/gemma-3-27b-it |
| Parametros totales | 27.432.406.640 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ-W4: enteros simetricos de 4 bits, group size 128, sin act-order, activaciones BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma"), incluida la Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (GPTQ), compatible con transformers y text-generation-inference |
| Tamano del checkpoint | 17,0 GB |
| Modelo base y revision | google/gemma-3-27b-it @ 005ad3404e59d6023443cb575daa05336842228a |
| Libreria de cuantizacion | GPTQModel 7.8.0 |
| Calibracion | 128 muestras de allenai/c4 (ingles, revision 1588ec45), seed 42, hasta 2048 tokens |
| Verificacion | VERIFIED: guardado, recarga en proceso separado, capas cuantizadas confirmadas en ejecucion y generacion de prueba |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. La arquitectura subyacente es la de google/gemma-3-27b-it, un transformer denso de 27.432.406.640 parámetros con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Google y no se reproducen aquí.

La innovación técnica de esta publicación es el procedimiento de cuantización: GPTQ con pesos enteros simétricos de 4 bits, tamaño de grupo 128 y sin act-order, aplicado con GPTQModel 7.8.0 sobre 128 muestras de allenai/c4 en inglés con semilla 42 y secuencias de hasta 2048 tokens. Las activaciones se mantienen en BF16. El autor documenta la verificación del checkpoint mediante recarga en un proceso independiente y comprobación de las capas cuantizadas en tiempo de ejecución, lo que reduce el riesgo de conversiones defectuosas.

## Capacidades

- Generación de texto conversacional e instruccional, heredada del modelo instruct de Gemma 3.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que admite imágenes junto con prompts de texto.
- Razonamiento y respuesta a instrucciones en formato de chat, según la naturaleza "it" del modelo base.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita su integración en APIs tipo OpenAI.
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la información proporcionada; deben validarse contra la documentación del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada; la calibración se hizo solo con datos en inglés.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en una sola GPU de 24 GB: con 17,0 GB de pesos en 4 bits, un RTX 4090 o L40S puede alojar el modelo con margen para caché KV, algo inviable con el checkpoint BF16 de ~54 GB.
- Servicio de API compatible con OpenAI: al estar etiquetado como endpoints_compatible y soportar text-generation-inference, puede exponerse como backend de chat en aplicaciones existentes sin reescribir clientes.
- Asistentes conversacionales multi-turno: el formato instruct y el pipeline de generación de texto permiten gestionar diálogos, siempre que la longitud de contexto se confirme en la documentación del modelo base.
- Procesamiento de documentos con imágenes: la entrada image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de automatización.
- Prototipado e investigación con presupuesto de VRAM limitado: la cuantización de 4 bits permite experimentar con un modelo de 27B en estaciones de trabajo con una o dos GPU consumer.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de GPTQ-W4 frente al modelo BF16 en tareas concretas antes de decidir un despliegue en producción.
- Inferencia por lotes en servidores con varias GPU: vLLM con soporte GPTQ permite repartir el modelo entre GPU y aumentar el throughput en cargas no interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación funcional del checkpoint (recarga, capas cuantizadas y generación de prueba), sin métricas de calidad como MMLU, HumanEval o GSM8K, ni comparación con el modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,0 GB solo para pesos; hay que sumar la caché KV y el overhead del runtime. En la práctica, se recomienda al menos 20-24 GB para contextos cortos y más para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB para producción; RTX 4090 24 GB para una sola GPU con margen ajustado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contextos moderados; en GPU de 16 GB no cabe con holgura.
- Opciones de despliegue: vLLM (`vllm serve kawauso24/gemma-3-27b-it-GPTQ-W4`), text-generation-inference (etiqueta text-generation-inference) y transformers con GPTQModel; llama.cpp y Ollama no están confirmados para este formato GPTQ.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kawauso24/gemma-3-27b-it-GPTQ-W4 | 27,4B | No disponible | GPTQ-W4 (17,0 GB) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-27b-it (BF16) | 27,4B | No disponible | BF16 (~54 GB) | Gemma Terms of Use | Hugging Face |
| Otras cuantizaciones de Gemma 3 27B (AWQ, GGUF) | 27,4B | No disponible | 4 bits, diversos formatos | Gemma Terms of Use | Hugging Face |

La comparación directa de rendimiento con alternativas no está disponible porque no se han publicado benchmarks en la información proporcionada. La diferencia principal frente al modelo BF16 es el tamaño del checkpoint y, por tanto, los requisitos de VRAM; frente a otras cuantizaciones, el formato GPTQ condiciona el backend de despliegue.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce pérdida de precisión respecto al modelo BF16; no hay métricas publicadas que cuantifiquen esa degradación.
- La calibración se realizó solo con 128 muestras en inglés de allenai/c4, por lo que el comportamiento en otros idiomas y dominios puede desviarse más.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad de esta conversión concreta; deben consultarse los materiales del modelo base.
- La licencia es la Gemma Terms of Use, que impone restricciones de uso comercial y la Gemma Prohibited Use Policy; es obligatorio revisarlas antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso en producción ni validación independiente más allá de la verificación del autor.
- El formato GPTQ limita los backends compatibles; no está confirmado su funcionamiento en llama.cpp u Ollama.
- La longitud de contexto efectiva no se documenta en la información proporcionada; debe confirmarse antes de diseñar aplicaciones con contexto largo.
- Al ser una modificación no oficial de Gemma, la responsabilidad del soporte y de la calidad recae en el publicador de la cuantización, no en Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kawauso24/gemma-3-27b-it-GPTQ-W4
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4

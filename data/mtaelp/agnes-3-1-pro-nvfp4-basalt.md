# mtaelp/Agnes-3.1-Pro-NVFP4-Basalt

## Resumen

Agnes 3.1 Pro NVFP4 para Basalt es una conversión no oficial a 4 bits de Agnes-AI/Agnes-3.1-Pro, un modelo de arquitectura tipo Qwen 4 con mezcla de expertos (MoE). La publicación la firma el usuario mtaelp y está pensada exclusivamente para el motor de inferencia Basalt (github.com/jesdga95/basalt), no para vLLM, llama.cpp ni transformers. El modelo surge de la necesidad de ejecutar un MoE de 56 capas con expertos cuantizados a NVFP4 en hardware de consumo y workstation, algo fuera del alcance de las herramientas estándar de cuantización.

La relevancia de esta conversión es doble: por un lado, demuestra una ruta de cuantización de expertos a NVFP4 (formato de 4 bits de NVIDIA) en un MoE de gran tamaño; por otro, añade una capa draft tomada de Qwen3.8-Flash-Next para decodificación especulativa, algo que el modelo original no incluía. El autor advierte explícitamente que la precisión frente al original no se ha medido todavía y que el archivo no arranca sin un perfil de expertos externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen 4, 56 capas, con capa draft incorporada para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas de lectura con prompts de 64K) |
| Tipos de cuantizacion | expertos en NVFP4 (4 bits), tabla de n-gramas en 8 bits, KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (formato propio del motor; no compatible con safetensors, GGUF ni formatos de transformers) |

## Arquitectura y entrenamiento

Es un MoE derivado de Agnes-AI/Agnes-3.1-Pro, construido sobre la arquitectura de Qwen 4 según indica la model card. El modelo tiene 56 capas y 512 expertos en su nombre de perfil (`qwen4exp-56x512.prof`), aunque esos números corresponden al perfil de expertos requerido por Basalt y no se detallan como parámetros del modelo. La conversión sustituye los expertos originales por pesos NVFP4 y comprime la tabla de n-gramas a 8 bits.

La modificación estructural más relevante es la incorporación de una capa draft procedente de Qwen3.8-Flash-Next, destinada a decodificación especulativa. La plantilla de chat no cambia respecto al original e incluye un prompt de sistema fijo. No hay información en la model card sobre número de tokens de entrenamiento, composición del dataset, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo chat y en modo escritura (prosa y estructurado).
- Decodificación especulativa mediante la capa draft añadida, con el motor Basalt encargándose de coordinar la verificación.
- Soporte de prompts largos: la model card reporta rendimiento de lectura con prompts de 64K.
- Perfil de escrita estructurada claramente diferenciado: los números de throughput son sensiblemente mayores en modo estructurado que en prosa.
- Tool calling, function calling y razonamiento multi-paso: no disponible (no se mencionan en la model card).
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking: no disponible.
- Multiidioma: no disponible (no se listan idiomas).

## Casos de uso

- Escritura asistida de documentos: la model card reporta 195 tok/s en escritura estructurada y 124 tok/s en prosa con una RTX 5090, lo que permite generar documentos completos en streaming sin cuellos de botella perceptibles.
- Generación de código en pipelines internos: si el modelo hereda las capacidades de Agnes 3.1 Pro, podría integrarse en flujos de CI/CD, pero esta conversión no está soportada por vLLM ni por herramientas estándar de cuantización de código, así que el despliegue tendría que hacerse con el servidor de Basalt.
- Procesamiento de prompts largos (64K): los 5.515–8.199 tok/s de lectura y prefilling lo hacen adecuado para analizar repositorios o documentos extensos si el contexto de inferencia está habilitado en 64K.
- Prototipado de decodificación especulativa: sirve para experimentar con la combinación de una capa draft de Qwen3.8-Flash-Next y una verificación en un MoE NVFP4, comparando el throughput con y sin la capa draft.
- Investigación en cuantización NVFP4 de expertos MoE: el archivo es un ejemplo funcional de conversión a 4 bits de un MoE de 56 capas, útil para quien estudie técnicas de compresión de expertos.
- Servicio local de alto rendimiento en workstation: con RTX 5090 + RTX 3090 y 70–80 GB de RAM, el modelo se desplegaría en una máquina de escritorio con suficiente memoria, lejos de los clústeres habituales que requieren los MoE de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la precisión frente al original no se ha medido y que se realizó una verificación informal con un conjunto pequeño de prompts y con recall de "hidden-code".

Sí hay datos de throughput publicados por el autor, en media de dos ejecuciones:

| Métrica (tok/s) | RTX 5090 | RTX 5090 + RTX 3090 |
|---|---|---|
| Escritura, chat | 99 | 153 |
| Escritura, estructurada | 195 | 318 |
| Escritura, prosa | 124 | 146 |
| Lectura de prompt de 64K | 8.199 | 5.515 |

## Requisitos de hardware

- VRAM: no disponible como cifra cerrada. La configuración de referencia usa una RTX 5090 (32 GB) como tarjeta principal y una RTX 3090 (24 GB) como ayudante.
- RAM del sistema: 70–80 GB, con la tabla de n-gramas leída desde SSD.
- GPU recomendadas: RTX 5090 y RTX 3090 en modo peer; no hay datos de otras GPU.
- GPU de consumo: sí cabe en consumer GPU de gama alta en configuración multi-GPU; no hay datos de que quepa en una única tarjeta.
- Despliegue: únicamente el servidor de Basalt (`basalt serve --model ... --kv int8 --ple-io direct --gpu 0,1 --gpu-mode peer`). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Requisito bloqueante: el modelo necesita un perfil de expertos (`qwen4exp-56x512.prof`) que no viene incluido ni en Basalt ni en este repositorio; hay que pasarlo con `--expert-profile FILE`.
- Latencia: no disponible. Solo se publica throughput en tok/s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes 3.1 Pro NVFP4 (Basalt) | MoE Qwen4, 56 capas, NVFP4, capa draft | no disponible | no disponible (pruebas a 64K) | Qwen Community License 1.0 | solo Basalt |
| Agnes-AI/Agnes-3.1-Pro | MoE Qwen4 | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-Flash-Next | no disponible (es la fuente de la capa draft) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas cuantitativas de rendimiento frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor la califica expresamente como "unofficial", sin respaldo de Agnes AI ni de Qwen.
- Precisión no verificada: no se ha medido el impacto de la cuantización NVFP4 frente al original; solo hay una comprobación informal con pocos prompts.
- Compatibilidad restringida: no funciona en vLLM, llama.cpp ni transformers. Solo el motor Basalt puede cargar el archivo.
- Arranque bloqueado sin el perfil de expertos `qwen4exp-56x512.prof`, que no está incluido en el repositorio ni en Basalt; sin él el modelo no se inicia.
- Licencia Qwen Community License 1.0: conviene revisar sus condiciones antes de cualquier uso comercial, ya que es una licencia comunitaria con restricciones, no una licencia permisiva estándar.
- Plantilla de chat con prompt de sistema fijo: puede interferir en caso de que se quiera imponer un prompt de sistema propio.
- Impacto de la capa draft: al añadir una capa especulativa procedente de otro modelo se introduce un riesgo adicional de divergencia respecto al modelo base, no medido cuantitativamente.
- Contexto máximo: no está documentado como tal; los 64K solo aparecen en la prueba de lectura, así que no se puede asumir esa ventana para generación.
- Idiomas soportados no documentados.
- Sesgos conocidos y riesgo de alucinación: no hay información específica en la model card; al tratarse de un modelo de lenguaje, aplican las precauciones habituales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mtaelp/Agnes-3.1-Pro-NVFP4-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Origen de la capa draft: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: archivo LICENSE dentro del repositorio del modelo

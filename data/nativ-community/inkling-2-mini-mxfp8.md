# nativ-community/Inkling-2-Mini-mxfp8

## Resumen

Inkling-2-Mini-mxfp8 es una exportación a formato MLX del modelo Inkling-2-Mini desarrollado por Thinking Machines Lab, publicada por la comunidad nativ-community. Se trata de una cuantización de 8 bits en formato MXFP8 (group size 32) pensada específicamente para ejecutarse en hardware Apple Silicon mediante la librería MLX y MLX-VLM. El modelo original es un transformer de tipo MoE (mixture of experts) multimodal que acepta texto e imágenes como entrada y produce texto como salida.

El modelo cuenta con 26.388.641.280 parámetros totales (aproximadamente 26,4 mil millones) y una arquitectura peculiar denominada "loop" (inkling2_loop): 24 capas físicas de decoder que ejecutan 48 visitas a través de un bucle intermedio. Esta exportación cuantiza las 72 proyecciones de expertos más los módulos de atención, embedding y output-head soportados (250 módulos en total), mientras mantiene en coma flotante la torre de visión, los routers, los controladores y queries del bucle, las convoluciones y las normalizaciones.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 26B en hardware Apple Silicon con un peso de 27,558 GB en 6 shards, algo impensable con los pesos en BF16 originales. La licencia Apache 2.0 facilita su uso comercial, aunque la propia model card advierte que se trata de una recuantización derivada de una reconstrucción BF16 intermedia, no de un checkpoint original pre-cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (inkling2_loop), 24 capas físicas y 48 visitas por el bucle intermedio |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 8 bits, group size 32 (250 módulos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 27,558 GB; draft DSpark de 0,636 GB |

## Arquitectura y entrenamiento

Inkling-2-Mini emplea una arquitectura MoE con una innovación estructural denominada "loop": el modelo dispone de 24 capas físicas de decoder que se ejecutan en 48 visitas a través de un bucle intermedio, gestionado por controladores y queries específicos que permanecen en coma flotante en esta exportación. La torre de visión también se mantiene en precisión flotante, lo que permite el procesamiento de imágenes. El modelo incluye además un draft especulativo DSpark (0,636 GB) empaquetado para decodificación especulativa.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el proceso de alineación (RLHF/DPO) no están disponibles en la información proporcionada. La model card sí indica que Thinking Machines publica los pesos de expertos en formato mixto NVFP4/MXFP8, y que esta exportación se obtuvo desquantizando a una reconstrucción BF16 intermedia y recuantizando después a MXFP8, lo que implica que la precisión perdida en el origen no puede recuperarse. La validación realizada el 2026-11-30 confirma que 889 tensores sin cambios coinciden exactamente con la referencia en bytes, formas y dtypes.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y descripción de las mismas (image-text-to-text).
- Razonamiento aritmético básico (la validación confirma respuestas correctas a 17 × 19 = 323).
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` (incluye valor "none").
- Decodificación especulativa mediante el draft DSpark empaquetado.
- No soporta entrada de audio según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno directamente en Apple Silicon con MLX-VLM, aprovechando los 27,558 GB de pesos MXFP8 para mantener un modelo de 26B en memoria unificada de equipos de gama alta.
- Descripción y análisis de imágenes en local: gracias a la torre de visión en coma flotante, se puede usar para etiquetar, describir o responder preguntas sobre imágenes sin enviar datos a la nube, adecuado para flujos con requisitos de privacidad.
- Prototipado de agentes multimodales: la combinación de entrada de imagen y texto permite construir pipelines que reciben capturas o documentos escaneados y generan respuestas textuales.
- Inferencia acelerada con decodificación especulativa: el draft DSpark empaquetado permite reducir la latencia en generación de texto al proponer tokens que el modelo principal verifica.
- Investigación en arquitecturas con bucle: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas que reutilizan capas físicas mediante visitas repetidas, comparando su eficiencia frente a transformers convencionales.
- Evaluación de cuantización MXFP8: útil para investigadores que quieran medir la degradación de calidad al recuantizar desde una reconstrucción BF16 frente al checkpoint nativo NVFP4.
- Aplicaciones educativas y de razonamiento matemático básico: la validación confirma capacidad aritmética simple, adecuada para asistentes de estudio locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son de integridad de conversión y funcionalidad básica, no un benchmark de precisión ni una prueba de contexto completo, y no reclama paridad numérica con el runtime original.

## Requisitos de hardware

- Peso de los pesos: 27,558 GB en 6 shards, más 0,636 GB del draft DSpark; se necesita memoria adicional para cachés e inferencia.
- Hardware validado: Apple M5 Max con MLX 0.32.4, Transformers 5.16.1 y MLX-VLM 0.8.1 en la revisión fijada.
- No está pensado para GPU CUDA: el formato es MLX y la librería es mlx-vlm; no se proporcionan pesos GGUF ni safetensors estándar para vLLM, TGI o llama.cpp.
- Cabe en equipos Apple Silicon con memoria unificada de 48 GB o superior (los 27,6 GB de pesos más cachés y KV dejan margen limitado en 32 GB).
- Despliegue: MLX-VLM mediante `mlx_vlm.load` y `mlx_vlm.generate`; decodificación especulativa con `mlx_vlm.speculative.drafters.load_drafter`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-mxfp8 | ~26,4B | no disponible | MLX safetensors MXFP8 | Apache 2.0 | Hugging Face (nativ-community) |
| Inkling-2-Mini-nvfp4 | ~26,4B | no disponible | MLX safetensors NVFP4 | Apache 2.0 | Hugging Face (nativ-community) |
| thinkingmachines/Inkling-2-Mini | ~26,4B | no disponible | Pesos nativos (mixto NVFP4/MXFP8) | Apache 2.0 | Hugging Face (Thinking Machines) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el formato de cuantización y la fidelidad respecto al checkpoint original: la versión nativa de Thinking Machines es la referencia, mientras que la mxfp8 y la nvfp4 son recuantizaciones derivadas de una reconstrucción BF16 intermedia.

## Limitaciones y advertencias

- La cuantización MXFP8 se realizó desde una reconstrucción BF16 intermedia, no desde un checkpoint original pre-cuantización; la precisión perdida en el origen no se recupera y la recuantización puede añadir error.
- MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, por lo que no hay paridad numérica con el runtime original.
- No soporta entrada de audio.
- La longitud de contexto e idiomas soportados no están documentados en la información disponible.
- El razonamiento puede aparecer incluso con `reasoning_effort="none"`; es necesario preservar los tokens de mensaje para distinguir razonamiento de respuesta final.
- Solo es ejecutable en Apple Silicon con MLX; no hay soporte para CUDA, vLLM, TGI ni llama.cpp en esta exportación.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplicables a cualquier modelo generativo de este tipo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card upstream de Thinking Machines para condiciones adicionales.
- Las comprobaciones de validación son de integridad de conversión y funcionalidad básica, no un benchmark de precisión ni una prueba de contexto completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-mxfp8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Exportación en precisión nativa NVFP4: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Implementación MLX-VLM (fork de Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Ficheros de validación: validation.json, conversion.json y checksums.json (en el repositorio del modelo)
- Script de conversión: convert_from_native.py (en el repositorio del modelo)

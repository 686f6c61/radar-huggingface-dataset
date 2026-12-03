# nativ-community/Inkling-2-Mini-6bit

## Resumen

Inkling-2-Mini-6bit es una exportación en formato MLX del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, realizada por la comunidad nativ-community. Se trata de una cuantización AFFINE de 6 bits con tamaño de grupo 64, pensada para ejecutar inferencia de imagen-texto a texto sobre hardware Apple Silicon mediante la librería MLX-VLM. El modelo base es un transformer disperso (MoE) con 26.388.641.280 parámetros totales según los safetensors publicados, y esta versión ocupa 21,863 GB repartidos en 5 shards, más un draft especulativo DSpark de 0,636 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en equipos Apple con memoria unificada, algo que las versiones nativas NVFP4/MXFP8 no cubren de forma directa. La conversión se hizo a partir de una reconstrucción intermedia en BF16 de los pesos cuantizados nativos, no de un checkpoint original en BF16, por lo que la precisión está acotada por la fuente.

El modelo acepta entrada de texto e imagen y produce texto, con soporte de razonamiento configurable mediante el parámetro `reasoning_effort` y decodificación especulativa con el draft incluido. La licencia es Apache 2.0 y la validación publicada el 30 de noviembre de 2026 confirma integridad de conversión y funcionamiento básico, aunque no constituye una evaluación de precisión ni una prueba de contexto completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle intermedio (inkling2_loop); 24 capas físicas de decoder que ejecutan 48 visitas a través del bucle medio |
| Parámetros totales | 26.388.641.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | AFFINE 6 bits, group size 64 (250 módulos cuantizados); torre de visión, routers, controladores y queries del bucle, convoluciones y normalizaciones en punto flotante; tensores FP32 protegidos preservados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 21,863 GB; draft DSpark adicional de 0,636 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con una peculiaridad estructural: 24 capas físicas de decoder que se ejecutan en 48 visitas mediante un bucle intermedio, lo que duplica efectivamente la profundidad de cómputo sin aumentar el número de capas almacenadas. Incluye una torre de visión para entrada de imágenes, routers de mezcla de expertos y controladores y queries de bucle que permanecen en punto flotante tras la cuantización. Los 72 projections de expertos y los módulos de atención, embedding y cabeza de salida soportados están cuantizados, sumando 250 módulos en total.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta que Thinking Machines publica los pesos de expertos nativos en formato mixto NVFP4/MXFP8, y que esta exportación se generó dequantizando esos pesos a una reconstrucción intermedia en BF16 y recuantizando después a 6 bits AFFINE con group size 64. La model card advierte explícitamente de que no se trata de un checkpoint BF16 original previo a la cuantización, por lo que los bits adicionales no recuperan precisión perdida en la fuente y la recuantización puede añadir error. La validación reporta 889 tensores sin cambios que coinciden byte a byte con la referencia en formas y dtypes, incluidos los parámetros FP32 protegidos.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable mediante `reasoning_effort` (incluido el valor `"none"`).
- Entrada de imágenes y descripción de su contenido; la validación incluye la identificación correcta de un círculo rojo.
- Aritmética básica verificada en las pruebas de inferencia (17 × 19 = 323).
- Decodificación especulativa con el draft DSpark incluido, cargable mediante `load_drafter` de MLX-VLM.
- Conversación multi-turno mediante plantilla de chat aplicada con `apply_chat_template`.
- Generación solo de texto omitiendo el parámetro `image`.
- Entrada de audio no soportada en esta exportación.

## Casos de uso

- Asistente multimodal local en Apple Silicon: un desarrollador puede cargar el modelo con MLX-VLM en un Mac con memoria unificada suficiente y consultar imágenes junto con preguntas en lenguaje natural, sin depender de servicios en la nube.
- Descripción y análisis de imágenes en flujos de accesibilidad: el modelo recibe una imagen y devuelve texto descriptivo, útil para generar alt-text o resúmenes de capturas en herramientas internas.
- Prototipado de razonamiento con control de esfuerzo: ajustando `reasoning_effort` se puede comparar el comportamiento del modelo con y sin cadena de razonamiento en tareas de aritmética o lógica, conservando los tokens de mensaje para separar razonamiento de respuesta final.
- Evaluación de decodificación especulativa: el draft DSpark incluido permite medir la aceleración de la generación en MLX y comparar latencias con y sin draft en el mismo hardware.
- Investigación sobre cuantización: al ser una recuantización derivada de pesos NVFP4/MXFP8, sirve para estudiar la degradación acumulada de precisión en pipelines de conversión y para comparar con la exportación nativa en nvfp4.
- Integración en aplicaciones macOS nativas: al usar MLX como runtime, el modelo se puede embeber en apps o scripts de Python sobre Apple Silicon sin capa de compatibilidad CUDA.
- Verificación de integridad de conversiones: los ficheros `validation.json`, `conversion.json` y `checksums.json` permiten reproducir la conversión y auditar que los tensores protegidos se preservan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son de integridad de conversión y funcionalidad básica, no de precisión, y que no se prueba contexto completo ni paridad numérica con el runtime original.

## Requisitos de hardware

- Pesos en disco: 21,863 GB en 5 shards más 0,636 GB del draft DSpark; se necesita memoria adicional para cachés y activaciones durante la inferencia.
- Hardware validado: Apple M5 Max con MLX 0.32.4, MLX-VLM 0.8.1 (revisión fijada 91b37cd) y Transformers 5.16.1.
- Al ser un formato MLX, la ejecución está orientada a Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA en esta exportación.
- No cabe en GPUs de consumo con 8-16 GB de VRAM; requiere equipos Apple con memoria unificada alta o configuraciones equivalentes.
- Opciones de despliegue: MLX-VLM (validado), con instalación desde el repositorio de Neywa-Labs en la revisión fijada. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card solo menciona que el draft especulativo está incluido para acelerar la generación, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-6bit (esta ficha) | 26,39 B totales | no disponible | MLX safetensors, 6 bits AFFINE | Apache 2.0 | Hugging Face, 42 descargas |
| Inkling-2-Mini-nvfp4 (nativ-community) | 26,39 B totales (base) | no disponible | MLX, precisión nativa NVFP4/MXFP8 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | 26,39 B totales | no disponible | Pesos nativos NVFP4/MXFP8 | Apache 2.0 | Hugging Face, revisión c9d0283 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización se deriva de una reconstrucción BF16 intermedia de pesos ya cuantizados en origen; no es un checkpoint BF16 original y la recuantización puede acumular error.
- La validación publicada no es un benchmark de precisión ni una prueba de contexto completo, y no se reclama paridad numérica con el runtime original.
- MLX-VLM usa activaciones en punto flotante en lugar de la cuantización de activaciones de la referencia.
- Puede aparecer razonamiento incluso con `reasoning_effort="none"`; es necesario preservar los tokens de mensaje para distinguir razonamiento de respuesta final.
- No soporta entrada de audio en esta exportación.
- Los idiomas soportados no están documentados.
- La longitud de contexto no está documentada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card upstream y el fichero LICENSE incluido.
- Solo 42 descargas y 0 likes en el momento de la consulta; es una exportación comunitaria con validación reciente y alcance limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-6bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base usada: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Exportación en precisión nativa: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Implementación MLX-VLM usada: https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Ficheros de validación: validation.json, conversion.json y checksums.json en el repositorio del modelo
- Script de conversión: convert_from_native.py en el repositorio del modelo

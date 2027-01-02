# abacusai/Smaug-gemma-4-12B-it-faithful-MLX-4bit

## Resumen

Smaug-gemma-4-12B-it-faithful-MLX-4bit es una distribucion cuantizada a 4 bits, en formato MLX, del modelo Smaug-gemma-4-12B-it-faithful de Abacus.AI. Este ultimo parte de `google/gemma-4-12B-it` y le incorpora un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni prompts de sistema. La version base esta orientada a reducir alucinaciones en tareas de resumen y grounding sobre pasajes.

El dato principal declarado por el autor es una tasa de alucinacion HHEM sobre el conjunto publico de Vectara del 3,68% al 0,50% en la version bf16, y del 0,50% (5 de 1006) frente al 2,29% (23 de 1006) del modelo sin modificar en este mismo build MLX de 4 bits. El modelo es multimodal (pipeline `image-text-to-text`), se distribuye bajo licencia Apache 2.0 y su build pesa 6,80 GB. Esta pensado para ejecutarse en Macs con Apple silicon mediante `mlx-vlm`, aunque el autor indica que las pruebas de este build concreto se hicieron en Linux con GPU NVIDIA y no en un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-12B-it`, tipo `gemma4_unified`; transformer multimodal image-text-to-text segun la libreria y pipeline declarados) |
| Parametros totales | 12B nominales segun el nombre del modelo; recuento de parametros no verificado (no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afines, group size 64, generada desde los pesos bf16 con mlx-vlm 0.8.6 y MLX 0.33.0; pesos de vision mantenidos en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); builds alternativos MLX-8bit y GGUF |

## Arquitectura y entrenamiento

La ficha solo documenta que el modelo parte de `google/gemma-4-12B-it` y que Smaug-gemma-4-12B-it-faithful le incorpora un DIAL (Dynamic Inference-Time Activation Levels): un fichero pequeno de niveles de activacion que se fusiona en los pesos y altera el comportamiento del modelo sin fine-tuning ni adaptadores. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El autor indica que el proceso de cuantizacion se realizo desde los pesos bf16 con mlx-vlm 0.8.6 y MLX 0.33.0, y que los pesos de vision se mantienen en bf16 mientras el resto pasa a 4 bits.

El modelo soporta modo de razonamiento (thinking) mediante etiquetas think, segun los comandos de ejemplo de la model card (`--no-enable-thinking`). Las cifras destacadas se obtuvieron con el thinking desactivado. La cuantizacion es affine con group size 64, lo que reduce el peso a 6,80 GB.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline `image-text-to-text`); la model card muestra ejemplos con `--image`.
- Reduccion de alucinaciones en resumenes y tareas de grounding: HHEM del 0,50% (5 de 1006) en el conjunto publico de Vectara para este build MLX-4bit, frente al 2,29% (23 de 1006) del modelo sin modificar.
- Modo de razonamiento (thinking) activable o desactivable mediante etiquetas think; el autor recomienda desactivarlo para los resultados declarados.
- Soporte de tool calling: la model card indica que se probo una llamada a herramienta ("a tool call") en la validacion del build.
- Conversacional (tag `conversational`).
- Multilingue: no disponible.
- Vision: soporta entrada de imagen mediante `mlx-vlm`.

## Casos de uso

- Resumenes con grounding sobre pasajes: el modelo puede resumir usando unicamente el texto proporcionado con una tasa de alucinacion declarada del 0,50% en HHEM; adecuado para condensar documentacion o articulos en flujos donde las citas deben ser fieles.
- Atencion al cliente o preguntas frecuentes: el modo conversacional y el soporte de tool calling permiten gestionar conversaciones y derivar a funciones externas cuando hace falta.
- Analisis de documentos con imagen: la entrada multimodal (`--image`) sirve para describir imagenes, extraer informacion de capturas o digitalizar contenido visual en un pipeline de MLX.
- Despliegue local en Mac con Apple silicon: con 6,80 GB de pesos, cabe en Macs de gama alta con memoria unificada mediante `mlx-vlm` o el servidor compatible con OpenAI `mlx_vlm.server`.
- Integracion en servidores compatibles con OpenAI: `mlx_vlm.server --port 8080` permite exponer el modelo como API para aplicaciones existentes.
- Agentes con razonamiento controlado: la posibilidad de activar o desactivar thinking permite elegir entre respuestas rapidas (thinking off) y razonamiento multi-paso (thinking on).
- Inferencia en Linux con GPU NVIDIA via MLX: el autor confirma que el build se cargo y respondio a peticiones (thinking on, thinking off, tool call y una imagen) con MLX en Linux y GPU NVIDIA; el pico de memoria medido en una prueba corta fue de 6,916 GB.

## Benchmarks y rendimiento

Unica metrica publicada en la model card: tasa de alucinacion HHEM en el conjunto publico de Vectara (1006 casos).

| Modelo | HHEM (Vectara, 1006 casos) | Notas |
|---|---:|---|
| Smaug-gemma-4-12B-it-faithful (bf16, main) | 0,50% (5/1006) frente a 3,68% base, segun la cabecera | Cifras declaradas por el autor en su ejecucion, no en este build |
| Smaug-gemma-4-12B-it-faithful-MLX-4bit (este build) | 0,50% (5/1006) | Comparado con 2,29% (23/1006) del modelo sin modificar en el mismo formato MLX |

No se informan resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Peso del build: 6,80 GB en el repositorio.
- Pico de memoria declarado: 6,916 GB en una prueba corta con MLX en Linux con GPU NVIDIA; el autor advierte que con entradas largas la memoria sera mayor.
- Caben en Macs con Apple silicon (probado el formato MLX con `mlx-vlm`; el autor indica que este build no se probo en un Mac).
- GPU recomendadas: no disponibles; la model card no especifica GPU minimas ni recomendadas, solo que el build funciono en Linux con GPU NVIDIA.
- Opciones de despliegue: `mlx_vlm.generate` (CLI), `mlx_vlm.server` (servidor compatible con OpenAI) y, para el modelo base, builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | HHEM (Vectara) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-12B-it-faithful-MLX-4bit | 12B nominales | MLX, 4 bits, 6,80 GB | 0,50% (5/1006) | Apache 2.0 | Hugging Face (build MLX) |
| Smaug-gemma-4-12B-it-faithful-MLX-8bit | 12B nominales | MLX, 8 bits, 12,76 GB | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Smaug-gemma-4-12B-it-faithful (bf16, main) | 12B nominales | bf16 | 0,50% frente a 3,68% base (cifra declarada) | Apache 2.0 | Hugging Face |
| Smaug-gemma-4-12B-it-faithful-GGUF | 12B nominales | GGUF (para llama.cpp, Ollama, LM Studio) | No disponible en la informacion | Apache 2.0 | Hugging Face |

No hay en la informacion disponible comparativa frente a modelos de otros autores ni metricas de benchmarks generales que permitan una comparacion adicional.

## Limitaciones y advertencias

- Las cifras principales del modelo base (3,68% a 0,50%) se midieron sobre los pesos bf16 del repositorio principal, no sobre este build MLX-4bit.
- Este build no fue probado en un Mac, aunque esta destinado a Macs con Apple silicon; solo se valido en Linux con GPU NVIDIA.
- El pico de memoria de 6,916 GB corresponde a una prueba corta; con entradas largas el consumo aumenta.
- Riesgo de alucinacion no nulo: incluso con el DIAL la tasa HHEM es del 0,50% (5 de 1006), no cero.
- El autor recomienda thinking desactivado para los resultados declarados; activarlo puede cambiar el comportamiento.
- No se especifican idiomas soportados ni longitud de contexto, por lo que el rendimiento fuera del ingles o en contextos largos no esta documentado.
- Licencia Apache 2.0 con avisos adicionales: consultar `LICENSE` y `NOTICE` del repositorio principal antes de uso comercial.
- El recuento de parametros no esta verificado; el tamano 12B procede del nombre del modelo.
- La cuantizacion a 4 bits puede degradar la calidad frente al bf16 en tareas distintas al HHEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-MLX-4bit
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Build MLX-8bit: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-MLX-8bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-GGUF
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai

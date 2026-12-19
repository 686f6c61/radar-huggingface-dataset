# bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3h-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3h-mtp es una cuantizacion en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (95B de parametros totales y 7B activos, segun la nomenclatura del ID) y capacidad de decodificacion especulativa mediante un cabezal MTP (multi-token prediction). El autor de la cuantizacion es bleugreen, que la ha generado con la herramienta oMLX 0.8.7 aplicando cuantizacion trellis v2 con rotacion de Hadamard, etiquetada como oQ3h.

El checkpoint ocupa 46,48 GiB (49,91 GB) repartidos en 12 shards y esta pensado para ejecutarse en Macs con 64 GB de memoria unificada mediante oMLX 0.8.7 o superior. Incluye el codificador de vision en BF16 (opcionalmente omitible con el modo Memory Saving) y un cabezal borrador MTP en 8/4 bits que acelera la decodificacion. Su relevancia radica en que permite servir localmente un modelo multimodal MoE de gran tamano con vision y decodificacion especulativa en hardware Apple Silicon, algo que con los pesos originales en BF16 seria inviable en ese rango de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion transformer, codificador de vision y cabezal MTP; familia mistral_large5 |
| Parametros totales | 95B (segun el ID del modelo; no verificado en la model card) |
| Parametros activos | 7B (segun el ID del modelo; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis v2 oQh (oQ3h) con rotacion de Hadamard: expertos MoE en t3p5/t4/t6, proyecciones de atencion y MLP denso en t6; embeddings y lm_head en affine 8-bit g64; cabezal MTP en affine 8/4-bit; vision encoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (libreria mlx), 12 shards, 46,48 GiB (49,91 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia mistral_large5 con 95B de parametros totales y 7B activos segun la nomenclatura del ID. La cuantizacion desglosa la arquitectura en expertos MoE enrutados (50x t3p5, 6x t4 y 56x t6, que suponen el 81,1% del almacenamiento), expertos compartidos (56x t6), proyecciones de atencion (79x t6), capas MLP densas (8x t6), embeddings y lm_head, un codificador de vision en BF16 y un cabezal borrador Lightning MTP. Esta estructura confirma un diseno MoE con expertos compartidos y un modulo de vision acoplado.

La cuantizacion se ha realizado con oMLX 0.8.7 (oQ3h, trellis v2, commit jundot/omlx@ac72c2f8) usando un imatrix de 128 muestras y 364.492.800 tiles trellis de Viterbi, sin capas omitidas. La decodificacion especulativa se apoya en el cabezal MTP, que en la verificacion del autor alcanza 35,1 tok/s en decodificacion de un solo flujo antes de aplicar MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes: el checkpoint incluye el codificador de vision en BF16, por lo que soporta entradas de imagen y texto.
- Decodificacion especulativa mediante cabezal Lightning MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de vision opcional: el toggle Memory Saving de oMLX 0.8.7 permite omitir el codificador de vision para reducir memoria activa.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un Mac de 64 GB con oMLX 0.8.7, usando el modo vision-skip cuando no se necesita vision para reducir la memoria activa a 43,38 GiB.
- Analisis de documentos con imagenes: al combinar codificador de vision y generacion de texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados en un flujo local sin enviar datos a la nube.
- Generacion de texto acelerada en local: el cabezal MTP permite decodificacion especulativa, adecuada para aplicaciones interactivas donde la latencia por token importa (35,1 tok/s medidos antes de MTP en un M5 Ultra).
- Prototipado de agentes multimodales: el modelo base pertenece a la familia mistral_large5 y puede usarse para experimentar con pipelines conversacionales que combinen imagen y texto antes de desplegar en produccion.
- Evaluacion de cuantizaciones: este checkpoint sirve como referencia para comparar la calidad de la cuantizacion trellis oQ3h frente a la variante oQ3.5e del mismo autor (50,49 GiB completos).
- Investigacion sobre decodificacion especulativa: el cabezal MTP incluido permite estudiar el impacto de la prediccion multi-token en throughput y calidad de generacion con pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicas metricas de rendimiento proporcionadas por el autor (M5 Ultra, oMLX 0.8.7, mlx 0.32.5):

| Metrica | Valor |
|---|---|
| Carga completa (vision + MTP) | 5,46 s |
| Memoria GPU activa completa | 46,49 GiB (pico 47,73 GiB) |
| Carga con vision-skip + MTP | 4,07 s |
| Memoria GPU activa con vision-skip | 43,38 GiB |
| Decodificacion de un solo flujo (pre-MTP) | 35,1 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,48 GiB en modo completo (vision + MTP) y 43,38 GiB con vision-skip, segun las mediciones del autor en un M5 Ultra.
- Hardware objetivo: Macs con 64 GB de memoria unificada, donde el autor indica que queda margen para la cache KV.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el checkpoint es MLX y no se proporcionan requisitos para CUDA.
- Cabe en GPU consumer: no disponible para GPUs NVIDIA; en Apple Silicon requiere al menos 64 GB de memoria unificada segun el autor.
- Opciones de despliegue: oMLX 0.8.7 o superior (requisito explicito para servir pesos oQh trellis de mistral_large5 con vision y Lightning MTP). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,1 tok/s en decodificacion de un solo flujo antes de MTP en M5 Ultra; no se proporcionan cifras con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3h-mtp | 95B totales / 7B activos (segun ID) | no disponible | MLX safetensors, 46,48 GiB | mistral-5-ecosystem-open-weight-license | Cuantizacion trellis oQ3h con MTP y vision BF16 |
| bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 95B totales / 7B activos (segun ID) | no disponible | MLX safetensors, 50,49 GiB | mistral-5-ecosystem-open-weight-license | Variante del mismo autor con MXFP4 w1 y oQe 3-bit w2; ~47,2 GiB con vision-skip |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (segun ID) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar del que derivan ambos checkpoints |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 3 bits (oQ3h trellis) puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El checkpoint requiere oMLX 0.8.7 o superior; no es compatible con otros runners MLX sin soporte para pesos oQh trellis de mistral_large5.
- El recuento de parametros (95B totales / 7B activos) procede del ID del modelo y no esta verificado en la model card, por lo que debe tratarse como no confirmado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas para uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion comunitaria del checkpoint.
- El modo vision-skip desactiva el codificador de vision; si se usa, el modelo pierde la capacidad de procesar imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ3.5e: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit de la herramienta de cuantizacion: https://github.com/jundot/omlx/commit/ac72c2f80
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo

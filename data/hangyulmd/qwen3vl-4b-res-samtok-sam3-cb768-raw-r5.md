# hangyulmd/qwen3vl-4b-res-samtok-sam3-cb768-raw-r5

## Resumen

`hangyulmd/qwen3vl-4b-res-samtok-sam3-cb768-raw-r5` es un ajuste fino de Qwen3-VL-4B-Instruct especializado en segmentacion por expresion referencial: dado un enunciado en lenguaje natural y una imagen, devuelve una palabra de mascara de dos tokens que un tokenizador de mascaras externo decodifica en una mascara de segmentacion. Lo desarrolla el usuario de Hugging Face `hangyulmd`, con codigo asociado en el repositorio `hangyulyoon/samtok-sam3`.

El modelo tiene 4.442.380.288 parametros, clase de arquitectura `Qwen3VLForConditionalGeneration` (vision-lenguaje sobre transformer multimodal) y se distribuye en safetensors con el LoRA ya fusionado, de modo que se carga directamente con transformers. Su interes practico ahora es que demuestra una alternativa compacta a los modelos de segmentacion dedicados: el modelo no genera mapas de mascara densos, sino objetos discretos de 2 tokens dentro de un vocabulario extendido de 2048 tokens de codigo, lo que simplifica el entrenamiento y la evaluacion con predicciones en forma de texto.

Los resultados publicados por el autor en validacion de RefCOCO, RefCOCO+ y RefCOCOg son 80,92 / 77,14 / 77,99 de cIoU, con un g-Acc agregado de 78,83 cIoU, 8,0 casos vacios y 8,0 malformados. El repositorio ocupa 17,0 GB y la licencia es "other" heredada del modelo base, sin texto de licencia adicional en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, `Qwen3VLForConditionalGeneration`), transformer multimodal con ViT congelado en el ajuste |
| Parametros totales | 4.442.380.288 (4,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos publicados en bf16/fp16 safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas) |
| Licencia | other (heredada de Qwen/Qwen3-VL-4B-Instruct; terminos no detallados en la model card) |
| Formato de pesos | safetensors, libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal imagen-texto. Sobre el se aplico un LoRA de rango 128 en el modulo LLM manteniendo congelado el codificador visual ViT; el LoRA esta fusionado en los pesos finales, por lo que el checkpoint se carga como un modelo denso estandar (transformers 4.57.6). La innovacion principal es la cabeza de representacion de mascaras: el vocabulario del tokenizador se amplia con 2048 tokens de codigo (`<|mt_XXXX|>`) mas los tokens de inicio y fin. La respuesta esperada es una palabra de mascara `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>` formada por 2 codigos, con id de token calculado como `libro * 768 + codigo` sobre un codebook de 768 x 2.

El tokenizador de mascaras asociado es `raw_r5_iter_57359.pth`, publicado en el repositorio `hangyulmd/samtok-sam3-cb768`. Su reconstruccion de mascaras alcanza un IoU de 0,7054 en EntitySeg completo, 0,7171 en el subconjunto limpio y 0,8680 en COCO val completo. El entrenamiento se realizo con las particiones de train de RefCOCO, RefCOCO+ y RefCOCOg, durante 5 epocas, con batch global de 256 y tasa de aprendizaje 2e-5. La inferencia usa decodificacion voraz (greedy) y el prompt `Please segment {phrase} in this image.`. El nombre del checkpoint ("r5", "cb768", "raw") corresponde a repeticion 5, codebook de 768 y tokenizador en crudo.

## Capacidades

- Segmentacion por expresion referencial: dado un sintagma ("the man in red jacket") y una imagen, devuelve una mascara via palabra de 2 tokens.
- Generacion de texto y razonamiento heredados del base Qwen3-VL-4B-Instruct, aunque el ajuste esta orientado a la tarea de segmentacion.
- Comprension de imagen y texto conjunto (pipeline `image-text-to-text`).
- Salida estructurada en forma de tokens especiales de mascara, lo que permite evaluar y parsear la prediccion sin generadores de malla densa.
- Capacidad conversacional segun las etiquetas del Hub, aunque no se documenta soporte verificado de tool calling ni de agentes multi-paso.
- Capacidades multilingues: no disponible; el autor no declara lista de idiomas y los datos de train son RefCOCO en ingles.
- Modo "thinking" o vision adicional (audio, video): no disponible.

## Casos de uso

- **Anotacion asistida de datasets de segmentacion**: generar pseudoetiquetas a partir de descripciones en lenguaje natural (p. ej. "the left helmet") para preanotar imagenes antes de revision humana. Adecuado porque produce codigos de mascara discretos y de bajo coste de parseo.
- **Edicion de imagen guiada por lenguaje**: localizar el objeto mencionado ("el jersey rojo de la chica") para pasar la mascara a un pipeline de inpainting. La salida de 2 tokens es facil de convertir a mascara binaria y encajar en un editor.
- **Recorte automatico (smart crop) y e-commerce**: extraer el producto descrito en el texto de la ficha para recortar la imagen principal de catalogo. El modelo resuelve la referencia sin necesidad de etiquetas de clase.
- **Accesibilidad y descripcion de escenas**: localizar un objeto nombrado por el usuario con un lector de pantalla o asistente por voz ("el vaso de la derecha") y devolver su region.
- **Robots y manipulacion**: en un brazo robotico se pide "coge la caja azul" y se usa la mascara como region de agarre. Es util por su tamano de 4,4 B y su carga directa con transformers, aunque la latencia en tiempo real no esta publicada.
- **Analisis medico o industrial con supervisado ligero**: reentrenar el LoRA sobre un dominio especifico (radiografias, defectos de fabrica) manteniendo el esquema de palabra de mascara, siempre que se respete la licencia "other".
- **Revision de calidad de pipelines de segmentacion**: usar el modelo como alcanzador de referencias en pruebas automatizadas para comprobar que una descripcion textual coincide con la region generada por otro sistema.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| RefCOCO val cIoU | 80,92 |
| RefCOCO+ val cIoU | 77,14 |
| RefCOCOg val cIoU | 77,99 |
| g-Acc (cIoU agregado, pooled) | 78,83 |
| Media de cIoU por split | 78,68 |
| Media de gIoU | 79,39 |
| Salidas vacias | 8 |
| Salidas malformadas | 8 |
| IoU de reconstruccion del tokenizador (EntitySeg completo) | 0,7054 |
| IoU de reconstruccion (EntitySeg limpio) | 0,7171 |
| IoU de reconstruccion (COCO val completo) | 0,8680 |

No hay en la informacion proporcionada comparacion con otros modelos en estos benchmarks, ni resultados de MMLU, HumanEval o GSM8K (el ajuste esta centrado en segmentacion).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los 4,44 B de parametros ocupan unos 8,9 GB de pesos, mas activaciones del codificador visual y de la ventana de imagen; en la practica se necesitan entre 10 y 14 GB de VRAM segun resolucion de imagen y longitud de prompt. En cuantizacion de 8 bits, aproximadamente 5,5-6 GB; no se publican GGUF, pero la conversion desde safetensors es viable.
- GPU recomendadas: A100 40 GB / H100 80 GB para lotes grandes o entrenamiento; RTX 4090 (24 GB), A6000 (48 GB) y RTX 3090 (24 GB) para inferencia holgada en bf16.
- Cabe en GPU de consumo: si en tarjetas de 16 GB o superiores, y en 8-12 GB solo si se cuantiza y se limita la resolucion de imagen. No se documenta compatibilidad con GPU de 8 GB sin cuantizar.
- Opciones de despliegue: transformers (probado con 4.57.6), vLLM (soportado en general por Qwen3-VL, no confirmado por el autor), TGI y llama.cpp/Ollama requieren conversion y definicion del tokenizador extendido de mascaras; el tokenizador de mascaras vive en otro repositorio (`hangyulmd/samtok-sam3-cb768`).
- Latencia y throughput: no disponible; el autor solo declara decodificacion greedy y 5 epocas de entrenamiento, sin mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RefCOCO val cIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hangyulmd/qwen3vl-4b-res-samtok-sam3-cb768-raw-r5` | 4,44 B | no disponible | 80,92 / 77,14 / 77,99 (RefCOCO / RefCOCO+ / RefCOCOg) | other | Hub (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4 B clase | no disponible | no disponible para segmentacion (no es un modelo de segmentacion) | Qwen (other) | Hub, ampliamente usado |
| Modelos de segmentacion referencial dedicados (p. ej. Sa2VA, LISA, GLaMM) | 3 B - 13 B segun variante | no disponible | no disponible en la informacion proporcionada; el autor no incluye comparativas | various | Hub / GitHub |

No hay en la informacion proporcionada una tabla comparativa propia del autor con modelos de la misma categoria; los datos de las alternativas no son verificables con el material dado.

## Limitaciones y advertencias

- La licencia es "other" y hereda las condiciones de Qwen/Qwen3-VL-4B-Instruct; no hay texto de licencia en la model card, por lo que el uso comercial debe verificarse contra los terminos del modelo base.
- El modelo requiere un tokenizador de mascaras externo (`raw_r5_iter_57359.pth` en `hangyulmd/samtok-sam3-cb768`) y codigo especifico (`samtok_ext/vlm_codes.py`); sin ese componente la salida `<|mt_XXXX|>` no tiene sentido.
- El IoU de reconstruccion del tokenizador en EntitySeg es 0,7054, lo que fija un techo aproximado para la calidad de mascaras en casos complejos.
- Se registran 8 salidas vacias y 8 malformadas en la evaluacion; en produccion hace falta validacion y reintentos.
- El prompt debe seguir el formato `Please segment {phrase} in this image.`; otras formulaciones no han sido validadas.
- Los datos de entrenamiento son en ingles (RefCOCO), asi que el rendimiento en otros idiomas de las expresiones referenciales no esta medido.
- Sesgos heredados de Qwen3-VL y de los datasets COCO/RefCOCO (clases de objetos cotidianos, sesgo geografico y de genero en las personas). No hay auditoria publicada.
- Riesgo de alucinacion de referencias: si la frase no aparece en la imagen, el modelo puede devolver una mascara de otro objeto; no se documenta mecanismo de abstención.
- El checkpoint tiene 0 descargas y 0 likes y se subio el 2026-12-29, sin versionado ni procesos de seguridad; debe tratarse como experimental.
- No hay informacion sobre longitud de contexto, cuantizaciones publicadas ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hangyulmd/qwen3vl-4b-res-samtok-sam3-cb768-raw-r5
- Tokenizador de mascaras: https://huggingface.co/hangyulmd/samtok-sam3-cb768
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codigo y scripts de evaluacion: https://github.com/hangyulyoon/samtok-sam3

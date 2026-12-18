# altslate/indic-ocr-0.9b

## Resumen

indic-ocr-0.9b es un modelo de reconocimiento optico de caracteres (OCR) para texto impreso en lenguas de la India, desarrollado por el usuario de Hugging Face altslate como fine-tuning de PaddlePaddle/PaddleOCR-VL-1.6. Con 958.588.736 parametros (aproximadamente 0,9B), la tarea del modelo es recibir la imagen de un bloque de texto (un parrafo, unas lineas, un titulo) y devolver la transcripcion. Cubre 23 idiomas, 22 de ellos indios mas el ingles, incluyendo escrituras como meetei-mayek para manipuri y ol-chiki para santali.

El modelo resulta relevante por su licencia Apache-2.0 sin restricciones de uso ni de ingresos, en un nicho donde las alternativas con mejor rendimiento imponen condiciones (la licencia Indic Open Model License de bodhan-ai/indic-ocr o la OpenRAIL-M modificada con tope de ingresos de Surya OCR 2.5). En el Sarvam Indic OCR Bench (23 idiomas, 6.908 bloques en el split completo) obtiene 63,8 de word accuracy, por delante de Patram 1.5 (7B) con 47,0 y por detras de Surya OCR 2.5 (689M) con 67,1. El autor es explicito: si la licencia de bodhan-ai/indic-ocr (84,0 de word accuracy) encaja con el caso de uso, esa es la opcion recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | paddleocr_vl (image-text-to-text, requiere custom_code y trust_remote_code) |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue en vLLM usa --max-model-len 8192 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de transformers usa bfloat16) |
| Idiomas soportados | as, bn, brx, doi, en, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (23) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PaddlePaddle/PaddleOCR-VL-1.6, un modelo vision-language de la familia PaddleOCR-VL orientado a OCR y analisis de documentos, y se ha fine-tuneado especificamente para la tarea de transcripcion de bloques de texto impreso en lenguas indias. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco describe innovaciones tecnicas adicionales a las heredadas del modelo base.

Un detalle operativo relevante: el prompt utilizado en el entrenamiento es siempre `OCR:`. El autor advierte que los demas prompts de PaddleOCR-VL (tablas, formulas, graficos) no se entrenaron en mayor profundidad y pueden haberse degradado. El modelo lee un bloque cada vez y no realiza analisis de layout: es necesario recortar previamente la pagina en bloques con cualquier modelo de layout o un divisor simple de lineas o parrafos.

## Capacidades

- Reconocimiento de texto impreso en bloques: devuelve la transcripcion de un parrafo, varias lineas o un titulo a partir de una imagen.
- Cobertura de 23 idiomas, con 22 lenguas indias mas ingles: asamés, bengali, bodo, dogri, gujarati, hindi, kannada, kashmiri, konkani, maithili, malayalam, manipuri, marathi, nepalés, odia, punyabí, sanscrito, santali, sindhi, tamil, telugu y urdu.
- Soporte de escrituras especificas: manipuri en meetei-mayek (56,0 de word accuracy en el split completo del benchmark) y santali en ol-chiki (36,4).
- Interfaz multimodal image-text-to-text mediante chat template de transformers, con prompt fijo `OCR:`.
- Compatible con endpoints de la API OpenAI a traves de vLLM (`/v1/chat/completions` con `image_url` en base64).
- No dispone de tool calling, modo de razonamiento, capacidad de audio ni analisis de layout, segun la informacion disponible.

## Casos de uso

- Digitalizacion de archivos administrativos en lenguas indias: recortar cada pagina en bloques con un modelo de layout y pasar cada bloque al modelo con el prompt `OCR:` para obtener texto plano indexable, aprovechando la licencia Apache-2.0 sin restricciones de ingresos en proyectos publicos o comerciales.
- Extraccion de texto en pipelines de RAG para corpus documentales multilingues: el modelo transcribe bloques impresos en hindi, tamil, telugu, bengali y otras lenguas, que despues se fragmentan e indexan en un motor de busqueda vectorial.
- Procesamiento de formularios y correspondencia oficial en India: transcripcion de campos y parrafos en 22 lenguas con un unico modelo de 0,9B desplegable en una sola GPU, evitando mantener un modelo distinto por escritura.
- Servicio OCR como API interna: el ejemplo de la model card con vLLM (`vllm serve altslate/indic-ocr-0.9b --served-model-name ocr --trust-remote-code --max-model-len 8192 --limit-mm-per-prompt '{"image": 1}'`) permite exponer un endpoint compatible con OpenAI para aplicaciones cliente.
- Preservacion de lenguas minoritarias: lectura de manipuri en meetei-mayek y santali en ol-chiki, donde Patram 1.5 y Surya OCR 2.5 puntuan entre 0 y 14 de word accuracy, para proyectos de digitalizacion de publicaciones en esas escrituras.
- Integracion en aplicaciones de accesibilidad o lectura asistida: inferencia local con transformers 5.x y torch 2.14 en bfloat16 para transcribir capturas o fotografias de texto impreso en dispositivos con GPU consumer.

## Benchmarks y rendimiento

Resultados en el Sarvam Indic OCR Bench, evaluados con el `metrics.py --normalize` del propio benchmark y decodificacion greedy. Word accuracy = 100 x (1 - WER), promediada sobre bloques.

| Modelo | Parametros | Split representativo | Split completo (6.908 bloques) |
|---|---|---|---|
| altslate/indic-ocr-0.9b | 0,9B | 62,3 | 63,8 |
| bodhan-ai/indic-ocr | 0,8B (reconocedor) | no disponible | 84,0 |
| Surya OCR 2.5 | 689M | no disponible | 67,1 |
| Patram 1.5 | 7B | 46,0 | 47,0 |

Por idioma en el split completo, indic-ocr-0.9b supera a Surya OCR 2.5 en 9 de 23 lenguas (telugu, tamil, bodo, konkani, maithili, nepalés, ingles, manipuri y santali) y queda claramente por detras en urdu, odia, malayo y kannada. Frente a Patram 1.5 gana en 21 de 23 lenguas (no en ingles ni nepalés). En manipuri (meetei-mayek) obtiene 56,0 frente a 82,6 de bodhan-ai/indic-ocr; en santali (ol-chiki), 36,4 frente a 67,3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 958.588.736 parametros en bfloat16 (2 bytes por parametro) los pesos ocupan aproximadamente 1,9 GB, mas el overhead del procesador de vision y la cache KV.
- GPU recomendadas: no se especifican; el ejemplo de transformers usa `.to("cuda")` en bfloat16 y el de vLLM usa `--max-model-len 8192`, sin indicar modelo de GPU.
- GPU consumer: por tamano de pesos es previsible que quepa en GPUs consumer con al menos 8 GB de VRAM, aunque la model card no lo confirma con mediciones.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:v0.32.0`, con `--trust-remote-code` y `--limit-mm-per-prompt '{"image": 1}'`) y transformers (>= 5.0, probado con transformers 5.23.0 y torch 2.14 mediante `AutoModelForImageTextToText` y `AutoProcessor`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Word accuracy (split completo) | Licencia | Notas |
|---|---|---|---|---|
| altslate/indic-ocr-0.9b | 0,9B | 63,8 | Apache-2.0 | Sin restricciones de uso ni ingresos |
| bodhan-ai/indic-ocr | 0,8B | 84,0 | Indic Open Model License | Gratuita para uso comercial, pero exige mantener la licencia en derivados, aprobacion escrita de Bodhan AI para servirla como API, licencia aparte para productos muy grandes y prohibe ciertos usos |
| Surya OCR 2.5 | 689M | 67,1 | OpenRAIL-M modificada con tope de ingresos | Mejor en urdu, odia, malayo y kannada |
| Patram 1.5 | 7B | 47,0 | no disponible | Ocho veces mayor y peor en 21 de 23 lenguas |

## Limitaciones y advertencias

- No realiza analisis de layout: hay que recortar la pagina en bloques antes de enviarlos; el modelo lee un bloque cada vez.
- El prompt debe ser `OCR:`; otros prompts de PaddleOCR-VL (tablas, formulas, graficos) pueden haberse degradado porque no se entrenaron especificamente.
- Rendimiento flojo en urdu, odia, malayo y kannada frente a Surya OCR 2.5; si esas escrituras son prioritarias, conviene valorar Surya.
- Rendimiento bajo en manipuri (56,0) y santali (36,4) comparado con bodhan-ai/indic-ocr (82,6 y 67,3).
- El propio autor recomienda bodhan-ai/indic-ocr si su licencia encaja con el caso de uso; la ventaja de este modelo es su licencia Apache-2.0 sin condiciones.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento fuera de texto impreso; la model card solo cubre texto impreso.
- Requiere `trust_remote_code` por el uso de `paddleocr_vl` con codigo personalizado, lo que implica revisar el codigo remoto antes de desplegar en produccion.
- Al ser un fine-tuning de un modelo base de terceros, el rendimiento en tareas distintas a la transcripcion de bloques no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-ocr-0.9b
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Alternativa recomendada por el autor: https://huggingface.co/bodhan-ai/indic-ocr
- Licencia de bodhan-ai/indic-ocr: https://github.com/Bodhan-AI/bodhan-model-info/blob/main/licenses/indic-open-model-license/v1/Indic_Open_Model_License_Deed.md
- Benchmark Sarvam Indic OCR: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
- Surya OCR 2.5: https://huggingface.co/datalab-to/surya-ocr-2.5
- Patram 1.5: https://huggingface.co/bharatgenai/Patram1.5-7B
- Pesos GGUF de bodhan-ai/indic-ocr: https://huggingface.co/Hansda/indic-ocr-GGUF

# alarionov/chobomaru-gemma-4-e2b-it-w5-gguf

## Resumen
Chobomaru Gemma 4 E2B-it w5 es una variante modificada de Gemma 4 E2B-it (Google DeepMind) publicada por el desarrollador alarionov para la aplicación iOS de contabilidad doméstica Chobomaru Kakeibo. No se ha reentrenado ni cuantizado de nuevo: parte del GGUF Q4_K_M de Unsloth y aplica dos recortes mecánicos sobre los tensores, la eliminación de 60 tensores de atención nunca usados (capas 15 a 34, que reutilizan la caché KV de capas anteriores) y una poda de vocabulario de 262.144 a 66.022 tokens (el 25,2 %), con reindexación de las tablas `token_embd`, `per_layer_token_embd` y del tokenizador.

El resultado es un archivo de 1,70 GB frente a los 3,11 GB del original (un 45,1 % menos), pensado para ejecutarse en el propio iPhone con llama.cpp (tag b13132) sin enviar datos a ningún servidor. El modelo conserva el pipeline de generación de texto y el chat template byte a byte, pero pierde la capacidad multimodal (imagen y audio) del Gemma 4 E2B original, ya que solo incluye el modelo de lenguaje.

Es relevante ahora porque ilustra una técnica poco habitual de compresión de modelos open source: podar el vocabulario en lugar de cuantizar más agresivamente, manteniendo la precisión en la tarea concreta (lectura de recibos en japonés) mientras se reduce drásticamente el peso en disco y la memoria necesaria en dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, con capas que reutilizan caché KV de capas previas); solo componente de lenguaje |
| Parametros totales | 2.570.073.123 (metadatos del Hub; pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (heredada de Unsloth, sin recuantizar); el archivo se denomina "w5" por la poda de vocabulario |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 E2B-it de Google DeepMind, un transformer instruction-tuned. La variante w5 no introduce cambios arquitectónicos: elimina 60 tensores `attn_k`, `attn_v` y `attn_k_norm` de las capas 15 a 34 que llama.cpp no cargaba porque esas capas reutilizan la caché KV de capas anteriores (de 601 tensores se pasa a 541). Además, recorta el vocabulario de 262.144 a 66.022 tokens eliminando filas de `token_embd` (también cabeza de salida atada) y `per_layer_token_embd`, renumera los tokens conservados en su orden original y ajusta el tokenizador (lista de tokens, scores, tipos y merges, que bajan de 514.906 a 109.142).

La regla de selección de tokens se fijó antes de las pruebas: se conservan un conjunto reducido de tokens japoneses y comunes, todos los tokens ASCII sin minúsculas junto con sus variantes en mayúscula, minúscula y capitalización, los tokens ASCII de hasta 3 caracteres, tokens de espacios y de ancho completo, tokens de hasta 2 caracteres japoneses, todos los tokens presentes en el texto OCR de 638 recibos del split de desarrollo de JaWildText y todos los tokens necesarios para que cada token conservado se pueda construir mediante merges. El conjunto es cerrado bajo merges y conserva los 256 tokens de byte, de modo que cualquier texto de entrada sigue siendo codificable (se fragmenta en tokens más pequeños). No hubo reentrenamiento, fine-tuning ni RLHF adicional en esta variante; el chat template es idéntico byte a byte al del archivo fuente y los metadatos internos no se editaron (siguen nombrando a Unsloth como cuantizador).

## Capacidades
- Generación de texto en japonés e inglés con el chat template original de Gemma 4 E2B-it.
- Conversación multi-turno (pipeline `text-generation`, `conversational`).
- Extracción estructurada de datos de recibos cuando se le aplica el LoRA `chobomaru-receipt-lora` (add-on separado, no incluido en este archivo), con salida restringida por gramática y validada por código.
- Chat de contabilidad doméstica (uso sin el add-on) dentro de la app Chobomaru Kakeibo.
- Codificación de texto arbitrario pese a la poda: el conjunto de tokens es cerrado bajo merges y conserva todos los tokens de byte; en 4.334 documentos no vistos la decodificación devolvió el texto original en todos los casos.
- No incluye visión ni audio: el archivo solo contiene el modelo de lenguaje y la app no carga proyector.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Lectura de recibos en el iPhone: los modelos PP-OCR extraen el texto de la foto y este modelo, con el LoRA de recibos aplicado, lo convierte en un registro estructurado; la salida se restringe con gramática y se valida por código (las cantidades deben cuadrar y los valores deben aparecer en el texto), de modo que un registro que falla las comprobaciones nunca se acepta en silencio y la app pregunta al usuario.
- Contabilidad doméstica conversacional offline: el chat de la app usa este modelo sin el add-on para responder preguntas sobre los gastos registrados, con la ventaja de que nada sale del dispositivo.
- Aplicaciones iOS con presupuesto de almacenamiento estricto: el archivo de 1,70 GB (frente a 3,11 GB del Q4_K_M original) y la verificación de SHA-256 previa a la carga encajan en un flujo de distribución de app móvil.
- Procesamiento de documentos en japonés con vocabulario reducido: cualquier tarea de extracción o resumen sobre texto japonés e inglés donde los términos raros se puedan deletrear con subtokens, aceptando la pérdida de precisión en nombres de tienda en alfabeto latino.
- Prototipado de técnicas de poda de vocabulario: sirve como referencia reproducible (script de copia de tensores y regla de selección documentada) para estudiar el compromiso entre tamaño de archivo y calidad en modelos pequeños.
- Despliegue en servidor con llama.cpp como endpoint compatible: el tag `endpoints_compatible` permite exponerlo tras una API de generación de texto para pruebas internas, siempre con la versión b13132 de llama.cpp con la que se validó.

## Benchmarks y rendimiento
Mediciones del autor sobre conjuntos hold-out, cada uno ejecutado una vez bajo una regla pass/fail fijada de antemano, en un PC (no en un teléfono), comparando el Q4_K_M original (app 1.0) con w5:

| Conjunto | Casos | Q4_K_M (app 1.0) | w5 | Resultado según la regla |
|---|---|---|---|---|
| JaWildText receipt hold-out: todas las comprobaciones pasan | 349 | 222 | 226 | pass |
| Mismo conjunto: errores silenciosos de importe | 349 | 0 | 0 | pass |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Tamaño del archivo: 1.704.677.824 bytes (1,70 GB) en cuantización Q4_K_M con vocabulario podado; el original Q4_K_M ocupa 3.106.738.272 bytes.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del archivo, el modelo está diseñado para ejecutarse en un iPhone con llama.cpp, lo que implica que cabe en memoria de un dispositivo móvil de gama alta.
- GPU recomendadas: no disponible; el caso de uso declarado es on-device en iOS, no GPU de servidor.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp tag b13132 (commit 756aea708a097e27c1aa437c4f1a2059c592ab8a), la versión con la que se construyó la app y con la que se hicieron todas las mediciones; otras versiones de llama.cpp no se probaron con este archivo. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de generación de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chobomaru-gemma-4-e2b-it-w5-gguf | 2.570.073.123 (pesos completos del base) | no disponible | Apache 2.0 | GGUF Q4_K_M, 1,70 GB | Vocabulario podado a 66.022 tokens; solo texto |
| alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf | 2.570.073.123 (pesos completos del base) | no disponible | Apache 2.0 | GGUF Q4_K_M, 3,11 GB | Archivo fuente sin cambios; vocabulario completo de 262.144 tokens |
| google/gemma-4-E2B-it (base) | 2.570.073.123 (pesos completos del base) | no disponible | Licencia Gemma 4 | no disponible | Modelo original con visión y audio; este archivo solo incluye el componente de lenguaje |

## Limitaciones y advertencias
- No es un reemplazo de propósito general de Gemma 4 E2B: el vocabulario reducido degrada la salida en palabras raras y nombres de tienda en alfabeto latino, donde el modelo debe deletrear con subtokens lo que antes era un único token.
- El modelo no puede producir ningún token eliminado; la codificación de entradas sigue funcionando, pero la generación puede diferir del original en esos casos.
- No incluye visión ni audio: el archivo solo contiene el modelo de lenguaje y la app no carga proyector.
- Google y Unsloth no fabricaron, revisaron ni respaldan este archivo; los metadatos internos siguen nombrando a Unsloth como cuantizador y no marcan el cambio, que solo se documenta en la model card y en `NOTICE`.
- Solo se validó con llama.cpp tag b13132; otras versiones no se probaron.
- Las mediciones se hicieron en un PC, no en un teléfono, y cada conjunto hold-out se ejecutó una sola vez.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada; en el flujo de recibos, la app mitiga errores con gramática y comprobaciones de código, pero el chat de contabilidad no tiene esa validación.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google: conviene revisar las condiciones de uso comercial de Gemma 4 antes de redistribuir o desplegar el modelo.
- El LoRA de recibos es un repositorio separado; sin él, este archivo no realiza la extracción estructurada de recibos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-w5-gguf
- Aplicación Chobomaru Kakeibo: https://chobomaru.kmgn.ai
- Código fuente: https://github.com/alarionov/chobomaru
- Archivo fuente sin cambios: https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf
- LoRA de lectura de recibos: https://huggingface.co/alarionov/chobomaru-receipt-lora
- Modelos OCR (PP-OCR ONNX): https://huggingface.co/alarionov/chobomaru-ppocr-onnx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Referencia arXiv citada en los tags: arxiv:2603.27942

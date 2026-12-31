# microtensor-io/MT-Extract-1

## Resumen
MT-Extract-1 es un modelo de visión-lenguaje de 4,66 mil millones de parámetros desarrollado por microtensor-io, obtenido mediante ajuste fino de Qwen/Qwen3.5-4B. Su tarea principal es la extracción estructurada de información a partir de imágenes de documentos: recibe una imagen de página junto con un JSON Schema definido por el usuario y devuelve los campos rellenos, acompañados de citas con número de página, caja delimitadora (bbox) y el texto exacto leído de cada valor.

El modelo se entrenó sobre los datasets microtensor-io/doc-extract-4b-general y microtensor-io/doc-parse-4b-general y ganó la arena `doc_extract-4b-general` de la serie Microtensor Document Intelligence en Bittensor Subnet 129. Su relevancia actual radica en que combina extracción guiada por esquema, trazabilidad visual por campo y una política explícita de devolver `null` cuando el dato no aparece en la página, lo que reduce las alucinaciones en pipelines de automatización documental.

Los pesos ocupan 9,3 GB en safetensors y el modelo está pensado para desplegarse en GPU propia mediante vLLM con una longitud máxima de contexto de 49.152 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configuracion recomendada en vLLM con `--max-model-len 49152`) |
| Tipos de cuantizacion | no disponible (la model card solo menciona `--dtype bfloat16`) |
| Idiomas soportados | no disponibles |
| Licencia | other / microtensor (licencia propia del autor) |
| Formato de pesos | safetensors (tamano del repo: 9,3 GB) |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Datasets de entrenamiento | microtensor-io/doc-extract-4b-general, microtensor-io/doc-parse-4b-general |

## Arquitectura y entrenamiento
MT-Extract-1 es un ajuste fino del modelo Qwen/Qwen3.5-4B, un transformer multimodal de 4,66 B de parámetros que procesa imágenes y texto. El modelo conserva la torre de visión y el codificador de lenguaje del modelo base y se especializa en una tarea concreta: dado un JSON Schema (hasta 200 campos y 4 niveles de anidamiento) y una imagen de página de 1.280 px en su lado mayor, generar un JSON con dos secciones, `output` (los campos rellenos) y `citations` (una entrada por cada línea impresa de la que se extrajo un valor, con `path`, `page`, `bbox` normalizado de 0 a 1 y `quote` con el texto exacto).

El entrenamiento se realizó sobre los datasets doc-extract-4b-general y doc-parse-4b-general, orientados a extracción y análisis de documentos. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la combinación de extracción guiada por esquema con grounding visual: el modelo devuelve la caja delimitadora de cada valor extraído en coordenadas normalizadas (x, y, width, height), lo que permite verificar visualmente cada dato. Además, se entrenó explícitamente para devolver `null` cuando el campo no está presente en la página, y la model card indica que la respuesta debe ser JSON válido para el esquema o puntúa cero en la evaluación.

## Capacidades
- Extracción estructurada de información a partir de imágenes de documentos, guiada por un JSON Schema proporcionado por el usuario.
- Soporte de tipos de esquema `string`, `number`, `array`, `object` y `null`, con descripciones por campo para guiar el formato de salida.
- Grounding visual: devuelve citas con número de página, bbox normalizado y texto literal leído para cada valor extraído.
- Política de abstención: devuelve `null` cuando el valor no aparece en la página.
- Comprensión de documentos como facturas, recibos y tarjetas de identidad (la model card muestra un ejemplo con una tarjeta de especimen alemana).
- Instrucciones adicionales en lenguaje natural mediante el campo `notes` (por ejemplo, "Parentheses mean negative").
- Generación en formato JSON estricto compatible con el esquema solicitado.
- Compatible con la API de OpenAI a través de vLLM (`chat.completions`).
- Modo de razonamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Automatización de cuentas por pagar: extraer número de factura, fecha, base imponible, IVA y total de facturas escaneadas usando un JSON Schema propio; las citas con bbox permiten revisar visualmente los campos críticos antes de contabilizarlos.
- Procesamiento de recibos y tickets de gasto: extraer total, efectivo entregado y cambio (como en el ejemplo de la model card, con valores `'16,500'`, `'50,000'` y `'33,500'`), devolviendo `null` en los campos ausentes para evitar inventar importes.
- Verificación documental con KYC: extraer campos de tarjetas de identidad o documentos de identidad y usar las cajas delimitadoras para auditar que cada valor procede de la zona correcta de la página.
- Digitalización de formularios y documentos administrativos: convertir páginas escaneadas en registros JSON validados contra un esquema, con trazabilidad por campo para auditoría.
- Pipelines de extracción con validación humana: usar las citas (`path`, `page`, `bbox`, `quote`) para construir interfaces de revisión donde el operador ve la caja resaltada sobre la página original y confirma o corrige el valor.
- Integración en flujos de agentes o RPA: el modelo expone una API compatible con OpenAI mediante vLLM, por lo que puede insertarse en pipelines existentes que envíen imágenes y esquemas y consuman JSON estructurado.
- Extracción de listas y tablas de líneas de pedido: el soporte de `array` preserva el orden impreso, útil para extraer líneas de detalle de facturas o albaranes.

## Benchmarks y rendimiento
La model card publica resultados sobre el examen sellado de `doc_extract-4b-general` (300 páginas privadas, puntuación sobre 100), comparando el modelo base Qwen3.5-4B con MT-Extract-1:

| Metrica (examen sellado) | Qwen3.5-4B | MT-Extract-1 |
|---|---|---|
| Puntuacion total | 46,7 | 98,6 |
| Valores correctos | 62,3 | 98,7 |
| Valores correctos con caja correcta | 0 | 98,3 |
| Respuestas listas para usar | 195 de 300 | 300 de 300 |
| Valores rellenados | 11.647 | 16.289 |
| Valores que no estaban en la pagina | 43 | 2 |

La puntuación total pondera un 75 % los valores y un 25 % las cajas; una respuesta que no es JSON válido puntúa cero. La model card señala que el modelo base ya lee bien las páginas, pero escribe las cajas en un formato de coordenadas distinto, por lo que obtiene 0 en esa métrica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: no disponible de forma explícita; los pesos ocupan 9,3 GB, por lo que se necesita al menos ese espacio más la caché KV para el contexto configurado (hasta 49.152 tokens).
- GPU recomendadas: no disponibles en la información proporcionada; el despliegue de referencia usa vLLM con `--dtype bfloat16`.
- ¿Cabe en GPU de consumo? No disponible; con 9,3 GB de pesos en bfloat16 es plausible en GPU de consumo con 16 GB o más, pero la model card no lo confirma.
- Opciones de despliegue: vLLM (comando de referencia: `vllm serve microtensor-io/MT-Extract-1 --dtype bfloat16 --max-model-len 49152`), con endpoint compatible con la API de OpenAI en `http://localhost:8000/v1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en doc_extract-4b-general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MT-Extract-1 | 4,66 B | 49.152 tokens | 98,6 (total), 98,7 (valores), 98,3 (valores con caja) | other / microtensor | Hugging Face (microtensor-io/MT-Extract-1) |
| Qwen3.5-4B (base) | 4,66 B | no disponible | 46,7 (total), 62,3 (valores), 0 (valores con caja) | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de otros modelos comparables de extracción documental en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo se entrenó para devolver `null` cuando el valor no está en la página, pero en el examen sellado aún produjo 2 valores que no estaban en la página (frente a 43 del modelo base); conviene validar los campos críticos.
- Limitaciones de contexto e idioma: los idiomas soportados no están disponibles; la model card recomienda enviar una página a la vez y pedir solo los campos que se esperan en esa página.
- Restricciones de licencia: la licencia es "other" con nombre "microtensor"; no se detallan los términos de uso comercial en la información disponible, por lo que hay que consultar la licencia antes de usarlo en producción.
- Caveats para producción: una respuesta que no es JSON válido puntúa cero en la evaluación; se recomienda usar `temperature=0`, `max_tokens=16384`, el prompt del repositorio sin modificar y desactivar el modo de razonamiento (`enable_thinking: false`). El esquema admite hasta 200 campos y 4 niveles de anidamiento, y la imagen de entrada debe tener 1.280 px en su lado mayor.
- El modelo está etiquetado con `bittensor` y ganó una arena en Bittensor Subnet 129; no hay información sobre su uso fuera de ese contexto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/microtensor-io/MT-Extract-1
- Blog de presentación: https://www.microtensor.cloud/blog/introducing-mt-extract-1
- Dataset de entrenamiento (extracción): https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general
- Dataset de entrenamiento (parseo): https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Leaderboard: https://www.microtensor.cloud/network/leaderboard
- Microtensor: https://www.microtensor.cloud
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

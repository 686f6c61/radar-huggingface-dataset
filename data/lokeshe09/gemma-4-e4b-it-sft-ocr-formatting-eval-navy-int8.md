# lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy-INT8

## Resumen

`lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy-INT8` es una version cuantizada a INT8 (mediante `llmcompressor`) de un modelo derivado de la familia Gemma 4 (variante E4B instruct), afinado con datos de examenes de la Marina (Navy) para tres tareas concretas: OCR de paginas manuscritas, formateo de texto OCR en JSON estructurado por numero de pregunta y correccion automatica de respuestas tecnicas. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa imagenes y texto de forma conjunta.

La cuantizacion mantiene el encoder de vision, los embeddings, los per-layer embeddings, las normas y el `lm_head` en bf16, mientras que el encoder de audio ha sido eliminado. El repositorio ocupa 11,4 GB y declara 7.632.344.106 parametros en los metadatos del Hub. La licencia es Apache 2.0, el unico idioma declarado es ingles (`en`) y el modelo se distribuye en formato safetensors compatible con `transformers`.

Su relevancia es acotada: se trata de un modelo privado, con cero descargas y cero likes en el momento de la consulta, entrenado sobre datos de examenes de estudiantes. El propio autor advierte de que no debe hacerse publico. Resulta util como referencia de un flujo completo de evaluacion automatica (OCR, formateo y grading) cuantizado para reducir huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, pipeline image-text-to-text; encoder de vision en bf16, encoder de audio eliminado) |
| Parametros totales | 7.632.344.106 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (llmcompressor, compressed-tensors); encoder de vision, embeddings, per-layer embeddings, normas y lm_head en bf16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy`, un ajuste fino supervisado (SFT) de la variante Gemma 4 E4B instruct orientado a tareas de examen. Sobre esa base se ha aplicado una cuantizacion de pesos a INT8 con `llmcompressor`, dejando en bf16 las partes sensibles a la precision: encoder de vision, embeddings, per-layer embeddings, normas y capa de salida (`lm_head`). El encoder de audio se ha retirado por completo, de modo que el modelo no procesa audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el modelo se entreno con datos privados de examenes de estudiantes y que no debe publicarse. La decodificacion recomendada es greedy, con `repetition_penalty=1.0` y los stop tokens definidos en `generation_config.json`. Los limites de generacion sugeridos son 1500 tokens nuevos para OCR, 6144 para formateo y 768 para grading.

## Capacidades

- OCR de paginas manuscritas: convierte una imagen de pagina en un objeto JSON con la clave `content`.
- Formateo estructurado: transforma texto OCR de examen en una lista JSON organizada por numero de pregunta.
- Correccion automatica (grading): evalua respuestas tecnicas de examenes de la Marina y devuelve un JSON con `total_score`.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con encoder de vision activo en bf16.
- Generacion de texto conversacional en ingles.
- No soporta audio (encoder eliminado explicitamente).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues no disponibles mas alla del ingles declarado.

## Casos de uso

- Digitalizacion de examenes manuscritos: el modelo recibe la imagen de la pagina y devuelve el contenido en JSON (`{"content": ...}`), lo que permite integrar el resultado directamente en una base de datos o en un pipeline de correccion sin postprocesado manual.
- Normalizacion de texto OCR: a partir de la salida OCR, genera una lista JSON indexada por numero de pregunta, facilitando el emparejamiento automatico con la plantilla del examen.
- Correccion automatica de respuestas tecnicas: usando el prompt construido con `eval_prompt.py` (`build_messages`), devuelve una nota JSON con `total_score`, adecuado para flujos de evaluacion de examenes de la Marina.
- Pipeline de evaluacion docente a gran escala: al combinar las tres tareas en un unico modelo cuantizado a INT8, se reduce la memoria necesaria para desplegar OCR, formateo y grading en el mismo servicio.
- Prototipado de sistemas de evaluacion en entornos con GPU de gama media: la cuantizacion INT8 con el encoder de vision en bf16 permite ejecutar el modelo en `transformers` sin requerir el peso completo en precision 16 bits.
- Extraccion de contenido de documentos escaneados con estructura variable: el formateo por numero de pregunta sirve para convertir examenes heterogeneos en JSON consumible por herramientas de analitica.
- Evaluacion asistida con revision humana: el `total_score` generado puede usarse como primera pasada y ser revisado por un corrector, dado que el modelo es privado y su uso previsto es interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 11,4 GB en disco; los pesos INT8 con componentes en bf16 requieren del orden de esa cifra de memoria para cargar el modelo completo, aunque no se proporciona una estimacion oficial de VRAM.
- No se indican GPU recomendadas por el autor.
- No se confirma que quepa en GPU de consumo; con 7,63 mil millones de parametros y cuantizacion INT8 es plausible en tarjetas con 12-16 GB de VRAM, pero es una estimacion no verificada en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados: decodificacion greedy, `repetition_penalty=1.0`, stop tokens de `generation_config.json`; max new tokens de 1500 (OCR), 6144 (formateo) y 768 (grading).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-SFT-ocr-formatting-eval-navy-INT8 (este) | 7.632.344.106 | no disponible | imagen-texto (sin audio) | apache-2.0 | publico en HF, 0 descargas |
| gemma-4-E4B-it-SFT-ocr-formatting-eval-navy (base 16 bits) | no disponible | no disponible | imagen-texto | no disponible | referenciado como modelo base |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo privado entrenado con datos de examenes de estudiantes: el autor indica explicitamente que no debe hacerse publico, lo que condiciona su redistribucion y uso.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Encoder de audio eliminado: no procesa audio.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de entradas largas.
- Riesgo de alucinacion en OCR y grading no evaluado: no hay benchmarks publicados.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza privada de los datos de entrenamiento introduce un caveat relevante para produccion.
- La decodificacion debe ser greedy con `repetition_penalty=1.0` y los stop tokens de `generation_config.json`; desviarse de esta configuracion puede degradar la salida JSON.
- Los prompts deben ser los mismos que en el modelo de 16 bits; para grading es necesario construir el prompt con `eval_prompt.py` (`build_messages`).
- El modelo tiene 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy-INT8
- Modelo base (16 bits): https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy

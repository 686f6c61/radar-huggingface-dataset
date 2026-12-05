# ikatrik/Qwen3.8-JP-9B-Distill-1125

## Resumen

Qwen3.8-JP-9B-Distill-1125 es un ajuste fino del modelo empero-ai/Qwen3.8-9B-Distill (revision 0934f3d), desarrollado por el usuario ikatrik, cuyo objetivo principal no es mejorar el razonamiento ni las capacidades generales, sino adaptar el vocabulario del modelo al japones. El autor sustituye 18.446 tokens practicamente inutiles en japones por palabras japonesas seleccionadas con el segmentador Sudachi, reduciendo el vocabulario de 248.320 a 206.166 entradas. El resultado es una tokenizacion mas eficiente: las mismas 100 frases japonesas pasan de 6.624 a 6.225 tokens, un 6% menos.

El modelo conserva la arquitectura del transformer original de aproximadamente 8.608 millones de parametros y se distribuye exclusivamente en formato GGUF, con cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16). Esta pensado para ejecutarse en llama.cpp con soporte de Qwen3.5, y el autor verifico su funcionamiento con la build b12418. La licencia es Apache 2.0, igual que la del modelo base.

Su relevancia es acotada pero concreta: para aplicaciones en japones que necesiten reducir coste de tokens, latencia de prefill o uso de contexto, este ajuste ofrece una via de bajo coste sobre una base ya existente. No obstante, la propia model card documenta una perdida de calidad medible (1,5% peor bits per byte y 24/27 frente a 26/27 en una prueba de 27 preguntas), ademas de errores factuales en historia japonesa y sesgos en temas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-9B-Distill, familia Qwen3.5/Qwen3.8) |
| Parametros totales | 8.608.477.696 (8,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 163.840 tokens en GPU de 12 GB con `-ctk q8_0 -ctv q8_0 -fa on`; el autor probo con `-c 32768` en su ejemplo de uso |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Japones (ja) e ingles (en); otros idiomas consumen mas tokens que en el modelo original |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato publicado) |

Datos adicionales: tamano del repositorio 45,1 GB; vocabulario de 206.166 tokens (frente a 248.320 del original); 18.446 tokens japoneses sustituidos; fecha de creacion 2026-11-25, ultima actualizacion 2026-12-04; 1.007 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de unos 8,6B parametros. La innovacion no esta en la arquitectura sino en el tokenizador: el autor reemplaza tokens del vocabulario original que apenas se usan en japones por palabras japonesas derivadas de los tokens chinos del modelo base y de segmentaciones con Sudachi. El entrenamiento se organizo en cuatro fases con LoRA, integrada posteriormente en los pesos:

1. Entrenamiento de las embeddings de entrada y salida de los tokens sustituidos, usando articulos de Wikipedia en japones e ingles y frases de CC-100 japones que contenian esos tokens. Se anadio un termino de perdida para acercar las representaciones de las capas intermedias a las del modelo original.
2. Entrenamiento solo de las embeddings de salida de los tokens sustituidos, con CC-100 japones.
3. LoRA sobre las capas 12 a 31, con CC-100 japones mas WikiText-103 y the-stack-smol-xl para preservar ingles y codigo. Se anadio un termino para acercar la distribucion de salida a la del modelo original.
4. LoRA sobre las 32 capas completas mas las embeddings de entrada de tokens poco frecuentes, con la misma mezcla de datos.

Los datasets empleados son hotchpotch/cc100-ja-documents, wikimedia/wikipedia, Salesforce/wikitext y bigcode/the-stack-smol-xl. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. La evaluacion y las pruebas se hicieron exclusivamente con la cuantizacion Q8_0; el resto de formatos se generaron por cuantizacion desde BF16 con llama.cpp y no se midieron.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con plantilla de chat compatible con llama.cpp.
- Tokenizacion japonesa mas eficiente: aproximadamente un 6% menos de tokens para el mismo texto, lo que reduce coste y latencia de prefill.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-9B-Distill, aunque no verificados especificamente en esta variante.
- Modo thinking disponible en la base, pero el autor lo desactivo en todas sus pruebas y recomienda `enable_thinking: false`; no se valido su comportamiento.
- Soporte de tool calling y function calling: no probado por el autor, por lo que no hay garantia documentada.
- Capacidades multimodales (vision): no probadas y no anunciadas en esta variante.
- Capacidades multilingues limitadas a japones e ingles; en chino, coreano, ruso, arabe o thai el modelo consume mas tokens que el original por la reduccion del vocabulario.

## Casos de uso

- Procesamiento de corpus japoneses a gran escala: la reduccion del 6% en tokens disminuye directamente el coste de inferencia y el tiempo de prefill en pipelines de clasificacion, extraccion o resumen de documentos en japones.
- Chatbots de atencion al cliente en japones: el modelo cabe en GPUs de consumo y permite conversaciones multi-turno con contexto ampliable hasta 163.840 tokens en 12 GB con cuantizacion de cache, util para historiales largos de soporte.
- Generacion aumentada por recuperacion (RAG) sobre documentacion japonesa: la ventana de contexto larga y la tokenizacion eficiente permiten insertar varios fragmentos recuperados sin agotar el presupuesto de tokens.
- Traduccion y reescritura ja-en: el modelo conserva capacidades en ingles y el ajuste no degrada gravemente el bits per byte (0,95005 frente a 0,93603 del original), por lo que sirve para tareas de traduccion asistida con supervision humana.
- Despliegue en local para desarrolladores: con la build b12418 de llama.cpp y una GPU de 12 GB se puede ejecutar en Q8_0 con cache cuantizada, lo que facilita prototipado sin infraestructura en la nube.
- Filtrado y anotacion de datasets japoneses: la reduccion de tokens abarata el etiquetado automatico de grandes volumenes de texto, siempre que no se requiera precision factual alta.
- Preservacion de codigo en contextos bilingues: el entrenamiento incluye the-stack-smol-xl para mantener capacidades de codigo, por lo que puede usarse en tareas mixtas de documentacion tecnica ja-en con fragmentos de codigo.

## Benchmarks y rendimiento

Los unicos datos publicados son la comparacion del autor entre el modelo original y esta variante, ambos en Q8_0 y ejecutados en una Tesla P100 de 12 GB:

| Metrica | Modelo original | Este modelo |
|---|---:|---:|
| Tokens en 100 documentos japoneses | 6.624 | 6.225 |
| Bits per byte en japones (menor es mejor) | 0,93603 | 0,95005 |
| Tiempo de carga de 380 documentos japoneses (s) | 621,2 | 596,4 |
| Aciertos en 27 preguntas japonesas | 26 | 24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que solo se midio la cuantizacion Q8_0 y que el resto de formatos no fue evaluado.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q4_K_M 5,44 GB; Q5_K_M 6,23 GB; Q6_K 7,07 GB; Q8_0 9,16 GB; BF16 17,23 GB (tamanos de archivo; la VRAM real sera algo mayor por el contexto y el overhead de llama.cpp).
- GPU de 12 GB: el autor confirma que con `-ctk q8_0 -ctv q8_0 -fa on` se alcanza un contexto de 163.840 tokens en una Tesla P100 de 12 GB.
- GPU de consumo: una RTX 4090 (24 GB) o RTX 4080 (16 GB) pueden ejecutar Q8_0 o BF16 con holgura; una RTX 3060 de 12 GB es suficiente para Q4_K_M o Q5_K_M con contexto moderado.
- Despliegue: llama.cpp (build b12418 verificado) mediante `llama-server` o `llama-cli`. No se documenta soporte para vLLM, TGI u Ollama, aunque al ser GGUF podria cargarse en Ollama si la version soporta la arquitectura Qwen3.5.
- Parametros de muestreo recomendados: `temperature 0.6`, `top_p 0.95`, `top_k 20`, `chat_template_kwargs: {"enable_thinking": false}`.
- Latencia y throughput: el autor solo reporta tiempos de carga de prompt (621,2 s frente a 596,4 s para 380 documentos), sin datos de generacion por token ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| Qwen3.8-JP-9B-Distill-1125 | 8,6B | Hasta 163.840 (verificado en 12 GB) | ja, en | Apache 2.0 | GGUF | Vocabulario reducido a 206.166; 6% menos tokens en japones; 1,5% peor bits per byte |
| empero-ai/Qwen3.8-9B-Distill (base) | ~9B | No disponible en la informacion | No especificado | Apache 2.0 | No disponible | Modelo de referencia; mejor bits per byte (0,93603) y 26/27 en la prueba de preguntas |
| Modelos japoneses de ~7-9B de la familia Qwen/Llama | ~7-9B | Variable | ja, en | Variable | GGUF, safetensors | No se dispone de datos comparativos concretos en la informacion proporcionada |

La comparacion con alternativas fuera de la familia Qwen no puede hacerse con rigor porque la informacion disponible no incluye resultados de benchmarks de terceros. El unico contraste solido es con el modelo base, que supera ligeramente a esta variante en calidad (bits per byte y aciertos en preguntas) a cambio de una tokenizacion menos eficiente.

## Limitaciones y advertencias

- Alucinacion factual en historia japonesa: el autor documenta que el modelo describe el incidente del oraculo de Usa Hachiman como un suceso de la era Showa, entre otros errores; la base original muestra la misma tendencia.
- Sesgo geopolitico: en preguntas sobre Tibet reproduce la postura del gobierno chino y escribe "西藏" en lugar del termino japones; tambien pueden aparecer caracteres simplificados mezclados en frases japonesas.
- Perdida de calidad medible: 1,5% peor bits per byte que el modelo original y 24/27 frente a 26/27 en la prueba de preguntas japonesas.
- Regresion multilingue: en chino, coreano, ruso, arabe, thai y otros idiomas el modelo consume mas tokens que el original debido a los tokens eliminados del vocabulario.
- Capacidades no verificadas: el modo thinking, el tool calling y la entrada de imagenes no fueron probados por el autor, por lo que no deben asumirse en produccion.
- Token reservado: el ID 5092 (`[PAD5092]`) es un hueco para futuras ampliaciones del vocabulario y no deberia aparecer en texto normal; si aparece, indica un problema de tokenizacion.
- Evaluacion limitada: solo se midio Q8_0; las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y BF16 no fueron evaluadas y pueden degradar mas la calidad.
- Requiere una build de llama.cpp con soporte de Qwen3.5 (verificada b12418); versiones anteriores pueden no cargar el modelo correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatrik/Qwen3.8-JP-9B-Distill-1125
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Organizacion Empero: https://huggingface.co/empero-ai
- Equipo Qwen: https://huggingface.co/Qwen
- Dataset CC-100 japones: https://huggingface.co/datasets/hotchpotch/cc100-ja-documents
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset The Stack (smol-xl): https://huggingface.co/datasets/bigcode/the-stack-smol-xl
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Segmentador Sudachi: https://github.com/WorksApplications/Sudachi
- Apoyo al autor (Ko-fi): https://ko-fi.com/su_ika

# IntellexiaAI/Transpera-Translate

## Resumen

Transpera-Translate es un modelo de traduccion multimodal desarrollado por IntellexiaAI, obtenido mediante ajuste fino (fine-tuning) de google/gemma-3-4b-it. Su proposito principal es la traduccion entre ingles e hindi, apoyandose en la arquitectura Gemma 3 de 4.300 millones de parametros, que incluye capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El modelo esta publicado en Hugging Face bajo acceso restringido (gated), lo que obliga a aceptar las condiciones de uso antes de descargarlo.

Al estar construido sobre Gemma 3 4B, hereda la ventana de contexto y las capacidades conversacionales del modelo base, orientadas a tareas de generacion de texto y traduccion. Es relevante para desarrolladores que necesitan un modelo compacto, desplegable en hardware modesto, especializado en el par de idiomas ingles-hindi, un par con alta demanda en aplicaciones de atencion al cliente, localizacion y procesamiento de documentos en el mercado indio. El numero de descargas (4) y likes (2) indica que es un modelo muy reciente y de nicho, con validacion comunitaria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, image-text-to-text) |
| Parametros totales | 4.300.079.472 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | en, hi |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,2 GB |
| Modelo base | google/gemma-3-4b-it |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-3-4b-it, un transformer multimodal de aproximadamente 4.300 millones de parametros que procesa entradas de imagen y texto y genera texto. La arquitectura concreta de capas, dimensiones y mecanismo de atencion no se detalla en la informacion disponible; se conoce unicamente la etiqueta de arquitectura `gemma3` y el pipeline `image-text-to-text`.

El entrenamiento de Transpera-Translate consiste en un ajuste fino supervisado sobre el modelo base instructivo, orientado a la tarea de traduccion ingles-hindi y hindi-ingles. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia adicional. Tampoco se documentan innovaciones tecnicas propias mas alla de las heredadas del modelo base.

## Capacidades

- Traduccion entre ingles e hindi (el proposito declarado del modelo, segun la etiqueta `translation` y los idiomas `en, hi`).
- Generacion de texto conversacional multi-turno, heredada del modelo base instructivo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Capacidades de razonamiento y codigo derivadas de Gemma 3 4B (no verificadas especificamente para este fine-tune).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, hi); no se documenta soporte de otros idiomas.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica de documentacion tecnica y manuales entre ingles e hindi: el modelo puede traducir bloques de texto preservando terminologia, aprovechando su ajuste especifico en el par de idiomas.
- Atencion al cliente en el mercado indio: gestion de conversaciones bilingues ingles-hindi en soporte por chat, con capacidad conversacional multi-turno heredada de Gemma 3 4B.
- Localizacion de interfaces y contenidos de producto: traduccion de cadenas de texto y descripciones de producto en pipelines de localizacion.
- Traduccion de contenido multimodal: al aceptar imagen y texto, puede procesar capturas o documentos escaneados con texto en ingles o hindi y traducir el contenido extraido.
- Generacion de subtitulos o transcripciones traducidas: combinado con un sistema de ASR, el modelo puede traducir transcripciones del ingles al hindi o viceversa.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 4,3B parametros, puede desplegarse en una unica GPU consumer para pruebas de traduccion y evaluacion de calidad antes de escalar a modelos mayores.
- Investigacion en traduccion automatica de bajo recurso: util como linea base ajustada para comparar tecnicas de fine-tuning sobre Gemma 3 4B en el par ingles-hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en precision bf16 (4,3B parametros x 2 bytes, mas overhead de activaciones y cache KV); alrededor de 5-6 GB en cuantizacion de 8 bits; aproximadamente 3-4 GB en cuantizacion de 4 bits (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090, RTX 3090 y RTX 4080 para inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (por ejemplo RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070). En bf16 completo requiere al menos 12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp u Ollama, aunque al ser safetensors de Gemma 3 es probable la conversion a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Transpera-Translate | 4,3B | no disponible | en, hi | gemma | restringido (gated) |
| google/gemma-3-4b-it | 4,3B | no disponible en esta ficha | multilingue (segun model card de Google) | gemma | gated |
| IndicTrans2 (AI4Bharat) | no disponible | no disponible | indicios, en | no disponible en esta ficha | abierto |
| NLLB-200 (Meta) | hasta 54,5B (distribuido) | no disponible | 200 idiomas | CC-BY-NC (uso no comercial en versiones grandes) | abierto |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards. La comparativa se ofrece como referencia orientativa de categoria (traduccion ingles-hindi y modelos Gemma 3 de 4B).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Gemma 3 4B, hereda los sesgos del modelo base y de los datos de entrenamiento de Google.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de traduccion puede producir traducciones plausibles pero incorrectas, especialmente con terminologia especializada o textos largos.
- Limitaciones de contexto o idioma: solo se declaran los idiomas en e hi; no hay garantia de calidad en otros idiomas. La longitud de contexto no esta documentada en la ficha.
- Restricciones de licencia: licencia Gemma Terms of Use, que impone obligaciones de uso (incluida la prohibicion de usos prohibidos y requisitos de atribucion). El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face. Es necesario revisar la licencia antes de uso comercial.
- Caveat para produccion: el modelo tiene solo 4 descargas y 2 likes, lo que indica validacion comunitaria muy limitada. No se han publicado benchmarks ni evaluaciones de calidad de traduccion. No se recomienda su uso en produccion sin evaluacion propia.
- El tamano del repositorio (17,2 GB) es notablemente superior al peso esperado de un modelo de 4,3B en bf16 (aproximadamente 8,6 GB), lo que sugiere la presencia de multiples archivos o pesos adicionales; conviene revisar el contenido del repositorio antes de descargarlo.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en flujos agenticos sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntellexiaAI/Transpera-Translate
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms

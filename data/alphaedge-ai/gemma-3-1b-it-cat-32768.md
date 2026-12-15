# alphaedge-ai/gemma-3-1b-it-cat-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-cat-32768` es una version reducida (trimmed) de `google/gemma-3-1b-it`, el modelo de lenguaje de 1.000 millones de parametros de la familia Gemma 3 de Google, especializada en catalan mediante reduccion del vocabulario. El proceso de trimming elimina del tokenizador los tokens poco frecuentes en catalan, pasando de 262.144 a 32.768 tokens, lo que reduce el numero total de parametros un 26,43% (de 999.885.952 a 735.644.800) y el tamano en disco a 1,5 GB.

La relevancia de esta variante es practica: mantiene el comportamiento del modelo base en catalan con una huella de memoria mucho menor, lo que facilita su despliegue en entornos con recursos limitados (CPU, GPUs de gama baja o dispositivos edge). El precio a pagar es una perdida sustancial de capacidades multilingues, ya que los tokens eliminados no estan disponibles para otros idiomas.

El modelo se publica bajo los terminos de uso de Gemma y esta pensado para generacion de texto conversacional en catalan. No es un modelo entrenado desde cero, sino una poda de vocabulario sobre los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivado de google/gemma-3-1b-it |
| Parametros totales | 735.644.800 (original: 999.885.952) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, compatible con cuantizacion via transformers/PyTorch) |
| Idiomas soportados | Catalan (ca) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 262.144, reduccion del 87,50%) |
| Tamano del repositorio | 1,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B: un transformer decoder-only denso con atencion por ventanas deslizantes y atencion global alternada, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha realizado un entrenamiento adicional sobre el modelo; la modificacion consiste exclusivamente en una poda del vocabulario (trimming) guiada por frecuencia de uso en catalan.

El proceso de trimming se documento con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se seleccionaron los 32.768 tokens mas relevantes para el catalan y se recortaron las matrices de embedding y de salida (LM head) del modelo original, eliminando las filas y columnas correspondientes. Como resultado, los parametros se reducen de 999.885.952 a 735.644.800 (-26,43%). No se indica en la informacion disponible si se realizo un ajuste fino posterior a la poda para recuperar rendimiento, ni datos sobre RLHF, DPO o composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto conversacional en catalan, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del modelo instruct base (`gemma-3-1b-it`).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque degradadas por la reduccion de vocabulario en tokens no catalanes.
- Capacidades multilingues: muy limitadas; el modelo esta optimizado exclusivamente para catalan y puede degradarse en otros idiomas.
- Tool calling y function calling: no se documenta soporte explicito en la informacion disponible.
- Uso en agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (la variante es solo `gemma3_text`).

## Casos de uso

- Asistentes conversacionales en catalan para atencion al cliente: el modelo puede gestionar dialogos multi-turno con la plantilla de chat de Gemma y responder en catalan con una huella de 1,5 GB, adecuado para despliegues en servidores modestos.
- Generacion de contenido editorial en catalan: redaccion de resumenes, descripciones de producto o articulos breves en catalan, aprovechando que el vocabulario podado reduce el coste por token procesado.
- Clasificacion y etiquetado de textos en catalan: uso como modelo base para tareas de generacion condicionada (por ejemplo, extraccion de entidades o categorizacion) mediante prompts en catalan.
- Despliegue en entornos edge o sin GPU: con 735 millones de parametros y pesos en safetensors, puede ejecutarse en CPU o en GPUs de gama baja, util para prototipos locales o aplicaciones de escritorio en catalan.
- Educacion y prototipado academico: modelo ligero para experimentos de NLP en catalan, ajuste fino (fine-tuning) con LoRA o evaluacion de tecnicas de trimming, dado su bajo coste computacional.
- Traduccion asistida catalan-otro idioma en un solo sentido: generacion de texto en catalan a partir de prompts mixtos, aunque con limitaciones importantes en el idioma de entrada si no es catalan.
- Integracion en pipelines de generacion aumentada (RAG) sobre documentacion en catalan: el modelo puede servir como generador final en un pipeline RAG, aunque la longitud de contexto no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K ni equivalentes en catalan) para comparar el modelo trimmed con el original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en FP16/BF16 (735 M de parametros x 2 bytes), alrededor de 0,8 GB en int8 y 0,4-0,5 GB en int4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con memoria compartida) y en CPU con suficiente RAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF a partir de los safetensors (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-cat-32768 | 735.644.800 | No disponible | Catalan | Gemma Terms of Use | Version trimmed de Gemma 3 1B, vocabulario de 32.768 tokens |
| google/gemma-3-1b-it | 999.885.952 | No disponible | Multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | Segun idioma | Gemma Terms of Use | Existen variantes similares para otros idiomas publicadas por la comunidad, pero no se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del catalan: los tokens eliminados del vocabulario no estan disponibles, por lo que el modelo puede fallar o producir salidas de baja calidad en castellano, ingles u otros idiomas.
- Riesgo de alucinacion: como todo modelo de 1B parametros, tiende a inventar hechos, citas y datos; no debe usarse en tareas de alta precision sin verificacion humana.
- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-1b-it`; no se documenta una evaluacion especifica de sesgos en catalan.
- Longitud de contexto no documentada: no se especifica en la informacion disponible, lo que dificulta planificar su uso en tareas de contexto largo.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use de Google, que incluyen obligaciones de atribucion y una politica de uso prohibido; es necesario revisar los terminos antes de un uso comercial.
- Modelo no afiliado a Google: la model card indica explicitamente que esta version no esta respaldada por Google.
- Sin garantias de calidad tras el trimming: no se documenta si se realizo un ajuste fino posterior a la poda, por lo que el rendimiento en catalan puede ser inferior al del modelo base.
- Repositorio con muy baja adopcion (37 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de su robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-cat-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

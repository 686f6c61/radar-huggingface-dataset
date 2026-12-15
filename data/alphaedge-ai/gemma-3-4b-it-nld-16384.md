# alphaedge-ai/gemma-3-4b-it-nld-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-nld-16384` es una version "trimmed" (reducida en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai` y optimizada para neerlandes mediante la tecnica de trimming descrita por Hugging Face. El modelo conserva la arquitectura y los pesos del Gemma 3 de 4B original, pero reduce el vocabulario de 262.144 a 16.384 tokens (una reduccion del 93,75%), lo que rebaja el total de parametros de 4.300.079.472 a 3.670.770.032 (un 14,63% menos) y disminuye la huella de memoria.

La relevancia practica reside en ese ahorro: al reducir la matriz de embeddings y la cabeza de salida, el modelo ocupa menos VRAM y puede desplegarse en GPUs de consumo con mayor margen. El coste es una perdida de cobertura linguistica: los tokens no frecuentes en neerlandes fueron eliminados, por lo que el rendimiento en otros idiomas puede degradarse considerablemente.

El modelo se distribuye en formato safetensors para `transformers`, con licencia Gemma, y esta pensado para generacion de texto conversacional en neerlandes. El repositorio ocupa 7,3 GB y registra 39 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, image-text-to-text) |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del Gemma 3 4B base; el nombre del repo sugiere 16.384 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | neerlandes (nl); otros idiomas degradados por la reduccion de vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 262.144; reduccion del 93,75%) |
| Tamano del repositorio | 7,3 GB |
| Modelo base | google/gemma-3-4b-it |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B: un transformer multimodal capaz de procesar texto e imagen (pipeline `image-text-to-text`), con atencion causal estandar y pesos en safetensors. No se realizo un reentrenamiento completo; la modificacion consiste en el truncado del vocabulario ("trimming"), una tecnica que elimina los tokens menos frecuentes en el idioma objetivo y reindexa las matrices de embeddings y de proyeccion de salida.

El proceso de seleccion de tokens se apoyo en 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, un corpus orientado a la mineria de frecuencias lexicas por idioma. Tras el truncado, el modelo conserva los pesos del Gemma 3 4B original para los tokens supervivientes, por lo que el comportamiento esperado es equivalente al original en neerlandes, con una huella de memoria menor. No se documentan fases de RLHF, DPO ni ajuste fino adicional en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en neerlandes, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del Gemma 3 4B instruct.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque la model card no detalla el soporte multimodal tras el trimming.
- Capacidad multilingue muy reducida: solo el neerlandes esta garantizado; otros idiomas pueden fallar por ausencia de tokens.
- Compatibilidad con `text-generation-inference` y endpoints (tags `endpoints_compatible`, `text-generation-inference`).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en neerlandes: el modelo puede gestionar conversaciones multi-turno en neerlandes con un coste de memoria inferior al Gemma 3 4B completo, adecuado para despliegues en infraestructura limitada.
- Generacion de contenido editorial en neerlandes: redaccion de articulos, resumenes y respuestas FAQ con un modelo de 3,67B parametros que cabe en GPUs de consumo.
- Clasificacion y etiquetado de texto neerlandes: uso como modelo base para tareas de extraccion de informacion o categorizacion en pipelines de procesamiento de documentos.
- Asistentes locales en dispositivos: al reducir el tamano en un 14,63%, facilita el despliegue en equipos con VRAM limitada (por ejemplo, portatiles con GPU de 8-12 GB) para aplicaciones de escritorio en neerlandes.
- Prototipado rapido de chatbots: la integracion directa con `transformers` y `text-generation-inference` permite levantar un endpoint conversacional en neerlandes con pocos pasos.
- Investigacion sobre trimming de vocabulario: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en el rendimiento y la memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas estructurales (tamano de vocabulario y numero de parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en neerlandes, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,67B parametros en fp16 se situa en torno a 7-8 GB, y en cuantizacion de 8 bits o 4 bits puede bajar a 4-5 GB y 2,5-3 GB respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en RTX 3090, RTX 4090, A10, L4 y A100/H100 con amplio margen.
- GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores en fp16; en cuantizacion 4 bits podria caber en GPUs de 8 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag explicito), endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nld-16384 | 3,67B | 16.384 | no disponible | Gemma | Trimmed para neerlandes, 14,63% mas pequeno |
| google/gemma-3-4b-it | 4,30B | 262.144 | no disponible | Gemma | Modelo base original, multilingue |
| Gemma 3 1B | ~1B | no disponible | no disponible | Gemma | Alternativa mas ligera de la misma familia |

La comparativa se limita a la familia Gemma porque la informacion disponible no incluye otros modelos comparables de la misma categoria (4B orientados a neerlandes). Frente al Gemma 3 4B original, este modelo reduce parametros y memoria a cambio de cobertura linguistica; frente a un Gemma 3 1B, ofrece mas capacidad a costa de mayor tamano.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del neerlandes: los tokens eliminados del vocabulario pueden provocar fallos de tokenizacion y respuestas de baja calidad.
- Sesgos: hereda los sesgos del Gemma 3 4B original; no se documenta ninguna mitigacion especifica.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; no se aportan evaluaciones de fidelidad.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: el nombre del repositorio sugiere una ventana de 16.384 tokens, pero la model card no lo confirma; conviene verificar la configuracion antes de desplegar.
- El trimming puede afectar al soporte multimodal (imagen-texto) si los tokens visuales dependian de entradas del vocabulario eliminadas; no se documenta el impacto.
- Modelo con muy poca traccion (39 descargas, 0 likes) y publicado por un usuario no oficial; no hay garantia de mantenimiento ni de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nld-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

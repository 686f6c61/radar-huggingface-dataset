# alphaedge-ai/mt5-base-som-32768

## Resumen
`alphaedge-ai/mt5-base-som-32768` es una version podada (trimmed) de `google/mt5-base`, un modelo text-to-text basado en la arquitectura Transformer encoder-decoder de mT5. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768 tokens para optimizarlo en somali (`so`), lo que reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y disminuye el tamano del repositorio a 2,0 GB.

La poda se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del somali. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. El resultado es un modelo mucho mas ligero en memoria que mantiene un comportamiento cercano al original en somali, aunque degradado para otros idiomas.

Es relevante porque permite desplegar un modelo multilingue de mT5 en entornos con recursos limitados para una unica lengua de bajos recursos como el somali, con licencia Apache 2.0 y compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como `quantized` en el Hub) |
| Idiomas soportados | somali (`so`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura mT5 de `google/mt5-base`: un Transformer encoder-decoder con atencion completa, preentrenado originalmente por Google sobre el corpus mC4 en mas de 100 idiomas (paper arXiv:2010.11934). La innovacion de esta version no reside en un nuevo entrenamiento, sino en la reduccion del vocabulario: se eliminaron los tokens poco frecuentes en somali, pasando de 250.112 a 32.768 tokens (una reduccion del 86,90%), lo que reduce proporcionalmente la matriz de embeddings y la capa de salida del decoder.

El proceso de minado utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo un reentrenamiento posterior a la poda ni detalles sobre datos de ajuste (RLHF, DPO u otros). Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` para mantener la funcionalidad de relleno y las tareas de denoising propias de mT5.

## Capacidades
- Generacion de texto en somali en tareas text-to-text (traduccion, resumen, parafraseo, respuesta a preguntas) mediante prefijos de tarea de mT5.
- Relleno de mascaras (`fill-mask`) con los tokens centinela `<extra_id_N>`.
- Modelado de lenguaje enmascarado y denoising sobre texto en somali.
- Capacidad multilingue muy limitada: solo el somali esta soportado de forma fiable tras la poda del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, modo pensamiento, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento multi-paso especifico.

## Casos de uso
- Traduccion somali-ingles o somali-otro idioma: el modelo puede usarse con el prefijo de tarea de mT5 para traduccion automatica en un dominio de bajos recursos, aprovechando que su vocabulario esta optimizado para somali y su tamano reducido permite desplegarlo en infraestructura modesta.
- Relleno de texto y autocompletado en somali: gracias a la cabeza de `fill-mask` y a los tokens centinela, puede emplearse para completar frases o corregir texto en aplicaciones de edicion.
- Clasificacion y etiquetado de textos en somali: se puede afinar (fine-tuning) sobre el encoder para tareas de analisis de sentimiento, deteccion de temas o moderacion de contenido en somali.
- Resumen de documentos en somali: con el prefijo de resumen de mT5, es adecuado para condensar noticias o informes en un entorno con recursos de GPU limitados.
- Respuesta a preguntas extractiva o generativa: el modelo puede afinarse para QA sobre corpus en somali, por ejemplo en proyectos de digitalizacion de contenido local.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como punto de partida para experimentos de trimming, comparacion de vocabularios o evaluacion de modelos compactos en somali.
- Despliegue en entornos edge o CPU: su tamano de 2,0 GB y 248 millones de parametros permiten ejecutarlo en servidores sin GPU dedicada para tareas de inferencia por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 248,5 millones de parametros en fp32 se situaria en torno a 1 GB de pesos, y en fp16/bf16 alrededor de 0,5 GB, mas memoria para activaciones y KV cache.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: `transformers` (libreria indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-som-32768 | 248.560.896 | no disponible | somali | apache-2.0 | Version podada de mT5-base para somali |
| google/mt5-base | 582.401.280 | no disponible | multilingue (mC4) | apache-2.0 | Modelo original sin poda |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Alternativa mas pequena de la familia mT5 |
| google/mt5-large | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Alternativa mas grande de la familia mT5 |

## Limitaciones y advertencias
- El modelo esta optimizado exclusivamente para somali; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no frecuentes en somali.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad frente al `google/mt5-base` original.
- Riesgo de alucinacion inherente a los modelos generativos de lenguaje; no se documentan medidas especificas de mitigacion.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base `google/mt5-base`.
- El pipeline declarado en el Hub es `fill-mask`, aunque el modelo es text-to-text; verificar la tarea real antes de integrarlo en produccion.
- Solo 18 descargas y 0 likes en el Hub: es un modelo poco validado por la comunidad, por lo que se recomienda evaluacion propia antes de usarlo en produccion.
- No se documenta soporte de cuantizacion ni formatos GGUF, lo que limita su uso directo en herramientas como llama.cpp u Ollama.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-som-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934

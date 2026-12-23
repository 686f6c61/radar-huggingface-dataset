# mradermacher/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen

Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher con el metodo imatrix, del modelo DavidAU/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking. Se trata de un fine-tune de Gemma 3 de 4B parametros (aproximadamente 3.880 millones segun los metadatos del Hub) orientado a escritura creativa y ficcion, con las capas de rechazo eliminadas mediante tecnicas de abliteration ("heretic") y con un modo de razonamiento basado en etiquetas think. El autor lo presenta como un modelo "uncensored" afinado sobre el dataset TeichAI/glm-4.7-2000x.

La relevancia practica de esta publicacion no esta en el modelo base, sino en el empaquetado: mradermacher ofrece mas de veinte cuantizaciones GGUF (desde IQ1_S de 1,2 GB hasta Q6_K) que permiten ejecutar un modelo de 4B con capacidad de vision en GPUs de consumo, portatiles o incluso CPUs con llama.cpp. El repositorio ocupa 48,4 GB en total por la acumulacion de variantes, pero cada fichero individual es manejable.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado unicamente para ingles y esta pensado para generacion de ficcion, continuacion de escenas, generacion de tramas y sub-tramas, y prosa vivida en generos como ciencia ficcion y romance. No es un modelo de proposito general para tareas empresariales, sino una herramienta especializada de escritura sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 4B VL, con adaptador de vision), con modo de razonamiento mediante etiquetas think |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien existen quants estaticos en el repo hermano) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 3 4B en su variante multimodal (VL), es decir, un transformer con adaptador de vision que hereda la arquitectura de Gemma 3. Sobre esa base, el autor DavidAU aplico un proceso de "abliteration" o "heretic" (eliminacion de direcciones de rechazo en los pesos) combinado con un fine-tune sobre el dataset TeichAI/glm-4.7-2000x, orientado a escritura creativa. El resultado se etiqueta como "uncensored" y "thinking", lo que implica que el modelo puede emitir razonamiento interno delimitado por etiquetas think antes de la respuesta final.

La cuantizacion de mradermacher utiliza el metodo imatrix (importance matrix), que calibra la perdida de precision por capa usando datos de calibracion, lo que produce quants de baja precision (IQ2, IQ3) con mejor calidad que los quants estaticos equivalentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune. Las etiquetas del repositorio mencionan "unsloth" y "finetune", lo que sugiere que el ajuste se realizo con las herramientas de Unsloth, pero no se detalla la configuracion.

## Capacidades

- Generacion de texto creativo: ficcion, relatos cortos, continuacion de escenas, generacion de tramas y sub-tramas, prosa vivida en multiples generos (ciencia ficcion, romance, etc.).
- Modo de razonamiento ("thinking") mediante etiquetas think, que permite separar el razonamiento interno de la respuesta final.
- Capacidad multimodal heredada de Gemma 3 VL (procesamiento de imagenes), aunque la model card no detalla el rendimiento en tareas de vision tras el fine-tune.
- Conversacion multi-turno (etiqueta "conversational").
- Contenido sin filtros de rechazo ("uncensored", "abliterated"), lo que permite generar material que los modelos alineados rechazarian.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Escritura de ficcion larga: el modelo puede generar capitulos y continuar escenas manteniendo coherencia de trama y personajes, gracias a su fine-tune especifico en storytelling y a la ausencia de filtros que interrumpan narrativas oscuras o maduras.
- Generacion de tramas y sub-tramas para guionistas: se le pueden pedir arcos argumentales alternativos o subtramas secundarias en generos concretos (ciencia ficcion, romance) y el modelo produce variantes sin rechazos.
- Prototipado de novelas interactivas o juegos de rol: con un GGUF IQ4_K_M de unos 2,5 GB puede ejecutarse en local en un portatil con GPU de 6-8 GB, sirviendo como motor de narrativa dinamica en tiempo real.
- Asistente de escritura sin censura para autores: correccion de estilo, reescritura de dialogos y generacion de descripciones sensoriales, en un entorno local que evita enviar manuscritos a APIs externas.
- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para medir cuanto cambia el comportamiento de un modelo Gemma 3 tras eliminar las direcciones de rechazo, comparando con el base.
- Despliegue en entornos con recursos limitados: las variantes IQ2_M (1,6 GB) o IQ3_S (2,0 GB) permiten inferencia en CPU con llama.cpp o en GPUs integradas, utiles para demos offline de generacion creativa.
- Generacion de contenido multilingue experimental: aunque el modelo esta etiquetado solo en ingles, puede usarse para probar transferencia a otros idiomas, con la advertencia de calidad degradada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S aproximadamente 1,2 GB; IQ2_M aproximadamente 1,6 GB; IQ3_S aproximadamente 2,0 GB; IQ4_XS aproximadamente 2,4 GB; Q4_K_M aproximadamente 2,5-2,8 GB; Q5_K_M aproximadamente 3,0-3,3 GB; Q6_K aproximadamente 3,5-4,0 GB. A estas cifras hay que sumar el overhead de contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 2070) puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; GPUs de 8-12 GB (RTX 3070, RTX 4070, RTX 3060 12GB) permiten Q6_K y contextos mas largos. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y solo tendria sentido en despliegues masivos por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas usando quants IQ3 o inferiores; en GPUs de 8 GB o mas con Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con bfloat16.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia general, un modelo de 4B en Q4_K_M en una RTX 4090 suele superar ampliamente los 50 tokens/s, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-i1-GGUF (este) | 3,88B | No disponible | Apache 2.0 | GGUF (multiples quants) | Fine-tune creativo sin censura, con modo thinking |
| Gemma 3 4B IT (oficial de Google) | 4B | 128K (segun documentacion oficial de Gemma 3) | Gemma Terms of Use | Safetensors, GGUF | Modelo alineado, multilingue, sin modo thinking |
| DavidAU/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking | 3,88B | No disponible | Apache 2.0 | Safetensors (bfloat16) | Modelo base del que deriva esta cuantizacion |
| mradermacher/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-GGUF | 3,88B | No disponible | Apache 2.0 | GGUF (quants estaticos) | Version con quants estaticos en lugar de imatrix |

La comparativa con el Gemma 3 4B oficial es la mas relevante: el modelo oficial esta alineado, soporta mas de 140 idiomas y tiene una ventana de contexto documentada de 128K, mientras que este fine-tune sacrifica el multilingue y el alineamiento a cambio de escritura creativa sin filtros y modo thinking. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea degradado.
- Al estar "abliterado" y "uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado sin rechazo; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion elevado en tareas factuales: el fine-tune esta orientado a ficcion, no a precision factual, y el modo thinking no garantiza verificacion.
- La eliminacion de direcciones de rechazo puede degradar capacidades generales (razonamiento, matematicas, codigo) respecto al Gemma 3 4B original; no hay benchmarks que cuantifiquen esta perdida.
- Los quants de baja precision (IQ1, IQ2, Q2_K) tienen calidad muy reducida; la propia model card los etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 de Google esta sujeto a los Gemma Terms of Use; conviene revisar la compatibilidad de licencias antes de un despliegue comercial.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su uso en pipelines que requieran function calling.
- El tamano del repositorio (48,4 GB) puede complicar la descarga; conviene descargar solo el fichero GGUF de la cuantizacion deseada.
- No hay informacion sobre la longitud de contexto soportada tras el fine-tune; asumir la del Gemma 3 base sin verificar puede provocar fallos en contextos largos.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking
- Quants estaticos del mismo modelo: https://huggingface.co/mradermacher/Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Gemma-3-4B-VL-it-GLM-4.7-Flash-Heretic-Uncensored-Thinking-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

# alphaedge-ai/mbart-large-50-fin-32768

## Resumen

mbart-large-50-fin-32768 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada especificamente para el idioma finlandes mediante reduccion del vocabulario. El modelo conserva la arquitectura encoder-decoder de tipo transformer propia de mBART-50, pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en una disminucion del 36,44 % en el numero de parametros (de 611.129.542 a 388.411.392) y en una huella de memoria notablemente menor.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, utilizando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el finlandes. El resultado es un modelo mas ligero que deberia comportarse de forma similar al original en tareas en finlandes, aunque pierde capacidad para otros idiomas al haberse eliminado del vocabulario los tokens poco frecuentes en el idioma seleccionado.

Es relevante para desarrolladores que necesiten un modelo de traduccion o generacion de texto en finlandes con requisitos de memoria reducidos, ya que el modelo original de 611 millones de parametros puede resultar excesivo en entornos con recursos limitados. Se mantienen los 52 codigos de idioma de mBART-50 y el token `<mask>`, junto con el formato de tokenizer original (`[lang_code] X [eos]`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precision completa) |
| Idiomas soportados | finlandes (optimizado); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder con 12 capas en el encoder y 12 en el decoder, dimension de modelo de 1024 y atencion multi-cabeza. No se ha entrenado desde cero; se trata de una version podada del checkpoint original, en la que se eliminan del vocabulario los tokens no relevantes para el finlandes y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida. El proceso de seleccion de tokens se baso en 200.000 textos del dataset lbourdois/fineweb-2-trimming.

La reduccion del vocabulario pasa de 250.054 a 32.768 tokens (un 86,90 % menos), lo que reduce el numero total de parametros en un 36,44 %. No se dispone de informacion sobre datos de entrenamiento adicionales, fine-tuning especifico, RLHF o DPO en la informacion proporcionada. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer original.

## Capacidades

- Generacion de texto y traduccion automatica en finlandes (tarea text2text-generation).
- Traduccion entre el finlandes y otros idiomas mediante los codigos de idioma de mBART-50, aunque con rendimiento potencialmente degradado fuera del finlandes.
- Generacion condicionada con el token `<mask>` para tareas de denoising y relleno de texto.
- Procesamiento de secuencias de texto en finlandes con un vocabulario especializado.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion automatica finlandes-espanol o finlandes-ingles: el modelo puede utilizarse con los codigos de idioma de mBART-50 para traducir texto en ambos sentidos, aprovechando su vocabulario optimizado para finlandes y su menor huella de memoria frente al modelo original.
- Generacion de texto en finlandes en entornos con recursos limitados: al requerir menos memoria que el mBART-50 completo, es adecuado para despliegues en servidores modestos o en contenedores con limites de RAM.
- Procesamiento por lotes de corpus en finlandes: la reduccion de parametros permite procesar volumenes mayores de texto con el mismo hardware, por ejemplo en tareas de resumen o parafraseo.
- Rellenado de texto (text infilling): el token `<mask>` permite usar el modelo para completar fragmentos de texto en finlandes, util en tareas de limpieza o aumento de datos.
- Integracion en pipelines de transformers: al mantener la libreria y el formato de tokenizer original, puede sustituir al modelo base en codigo existente sin cambios de API, reduciendo el consumo de memoria.
- Prototipado de aplicaciones multilingues centradas en finlandes: sirve como base para fine-tuning en tareas especificas (clasificacion, generacion condicionada) con un coste computacional menor que el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,6 GB para los pesos (388 millones de parametros), mas memoria para activaciones y cache, lo que situa el consumo total en torno a 2-3 GB segun la longitud de secuencia.
- En fp16/bf16: aproximadamente 0,8 GB para los pesos, con un consumo total estimado de 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones a GGUF, aunque no se dispone de informacion sobre compatibilidad verificada con estas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-fin-32768 | 388.411.392 | no disponible | finlandes (optimizado); 52 codigos conservados | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado ofrece un 36,44 % menos de parametros que el mBART-50 original, a cambio de una perdida de cobertura lexica fuera del finlandes. Frente a la variante many-to-many-mmt, orientada a traduccion multilingue, el modelo podado esta especializado en finlandes y no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del finlandes: los tokens eliminados del vocabulario pueden provocar errores o traducciones deficientes en otros idiomas, aunque se conserven los codigos de idioma.
- Riesgo de alucinacion inherente a los modelos generativos de texto; no se han publicado evaluaciones especificas para este checkpoint.
- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo base ni del proceso de poda.
- Limitaciones de contexto: no se ha publicado la longitud maxima de contexto soportada.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del modelo base facebook/mbart-large-50.
- Caveat para produccion: al ser un modelo podado sin benchmarks publicados, se recomienda validar su rendimiento en el caso de uso concreto antes de desplegarlo.
- El proceso de trimming puede afectar a la cobertura de vocabulario en dominios especializados (terminologia tecnica, nombres propios) en finlandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-fin-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401

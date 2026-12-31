# fiel1986/andromeda-4b-GGUF

## Resumen

Andrómeda 4B GGUF es la distribucion cuantizada en formato GGUF del modelo de lenguaje Andrómeda 4B, publicado por el usuario fiel1986 en Hugging Face. Se trata de un merge de dos modelos de la familia Qwen3: Qwen3-4B-Instruct-2507 como modelo base y Qwen3-4B-Thinking-2507 como modelo aportado, combinados mediante mergekit con el metodo Linear. El objetivo declarado por el autor es fusionar en un unico modelo de 4B la respuesta directa del variante Instruct con la capacidad de razonamiento del variante Thinking.

El modelo cuenta con 4.021.784.576 parametros y se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de 2,4 GB, pensado para ejecutarse en CPU, en equipos de sobremesa con 4 GB de RAM libres o en dispositivos moviles mediante aplicaciones compatibles con GGUF. La licencia es Apache 2.0, heredada de los modelos base de Qwen, y los idiomas declarados son espanol e ingles.

Su relevancia actual es limitada pero practica: ofrece una alternativa de 4B ligera y ejecutable en local para generacion de texto conversacional en espanol, aunque no existen datos publicados de evaluacion, descargas ni validacion comunitaria que permitan estimar su calidad real frente a los modelos originales de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, fusion de dos modelos mediante mergekit Linear); detalles internos no disponibles |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: andromeda-4b-Q4_K_M.gguf, 2,4 GB) |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de pesos (model merging) con mergekit usando el metodo Linear, sin reentrenamiento posterior documentado. Los dos modelos origen son Qwen3-4B-Instruct-2507, que actua como base, y Qwen3-4B-Thinking-2507. Ambos pertenecen a la familia Qwen3, de arquitectura transformer densa, aunque la informacion proporcionada no detalla configuracion de capas, atencion, dimensiones de embeddings ni ventana de contexto resultante.

No consta informacion sobre datos de entrenamiento adicionales, volumen de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, o innovaciones tecnicas en la version fusionada mas alla del propio metodo de merge. La version publicada en este repositorio es una cuantizacion Q4_K_M del modelo base fiel1986/andromeda-4b.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (etiqueta conversational en el Hub).
- Fusión de comportamiento directo (Instruct) y modo de razonamiento (Thinking), segun la intencion declarada del autor; no hay documentacion sobre como se activa o alterna el razonamiento.
- Ejecucion local en CPU mediante llama.cpp y en dispositivos moviles con aplicaciones compatibles con GGUF.
- Generacion con ventana de contexto funcional de llama.cpp; el limite nominal no esta documentado.
- Integracion basica en Python mediante GPT4All con archivos GGUF locales.
- No se documentan capacidades de tool calling o function calling, uso como agente, vision, audio ni multi-step reasoning verificables en la informacion disponible.

## Casos de uso

- Asistente conversacional local en espanol: el modelo puede usarse para mantener conversaciones en espanol en entornos sin conexion o con requisitos de privacidad, ejecutandose en CPU con 4 GB de RAM libres.
- Prototipado rapido de aplicaciones de chat: permite integrar un modelo de 4B en scripts de Python via GPT4All o llama.cpp sin dependencias de GPU ni servicios en la nube.
- Inferencia en dispositivo movil: el archivo Q4_K_M de 2,4 GB puede cargarse en aplicaciones moviles compatibles con GGUF, habilitando asistentes offline en telefono.
- Educacion y experimentacion con modelos de lenguaje: util para practicar cuantizacion, despliegue con llama.cpp y comparacion de merges en un entorno academico o de aprendizaje.
- Generacion de texto offline en entornos con hardware limitado: equipos sin GPU dedicada pueden servir respuestas generativas con latencia aceptable para tareas no criticas.
- Evaluacion de estrategias de model merging: sirve como ejemplo reproducible de un merge Linear entre variantes Instruct y Thinking de Qwen3-4B para estudiar el efecto de fusionar modos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) para Andrómeda 4B ni para su version GGUF, y no existen datos de descargas ni likes que permitan inferir validacion externa.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecucion en CPU. Con Q4_K_M ocupa 2,4 GB en disco y se recomienda disponer de al menos 4 GB de RAM libres.
- GPU recomendadas: no se documenta ninguna; la model card indica que no se necesita GPU. Cualquier GPU con al menos 3-4 GB de VRAM podria cargar la version Q4_K_M usando llama.cpp con offload, aunque no hay datos de rendimiento verificados.
- Cabe en GPU de consumo con 4 GB o mas de VRAM, si se usa con llama.cpp; sin datos medidos.
- Opciones de despliegue: llama.cpp (comando llama-cli), GPT4All (Python, con allow_download=False y ruta local) y aplicaciones moviles compatibles con GGUF como Pocket AI.
- Latencia y throughput: no disponibles; no hay mediciones publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andrómeda 4B GGUF (fiel1986) | ~4,02 B | no disponible | no publicados | Apache 2.0 | GGUF Q4_K_M, Hugging Face |
| Qwen3-4B-Instruct-2507 | ~4 B (no detallado en la ficha) | no disponible en la informacion proporcionada | no disponible | Apache 2.0 (segun el autor) | Hugging Face, Qwen |
| Qwen3-4B-Thinking-2507 | ~4 B (no detallado en la ficha) | no disponible en la informacion proporcionada | no disponible | Apache 2.0 (segun el autor) | Hugging Face, Qwen |

La comparativa se limita a los modelos origen declarados en la model card. No hay datos de rendimiento de ninguno de los tres en la informacion proporcionada que permitan establecer diferencias cuantitativas; la ventaja de Andrómeda frente a los originales es la disponibilidad de una cuantizacion GGUF lista para uso en CPU, mientras que el coste es la ausencia de evaluacion y soporte.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad del merge frente a Qwen3-4B-Instruct-2507 y Qwen3-4B-Thinking-2507 es desconocida y las afirmaciones de la model card sobre "lo mejor de los dos" no estan validadas.
- El merge Linear sin reentrenamiento puede degradar capacidades de ambos modelos origen, incluida la coherencia del modo de razonamiento.
- Riesgo de alucinacion inherente a un modelo de 4B, sin mitigaciones documentadas.
- Ventana de contexto no documentada; conviene asumir un limite conservador en produccion.
- Soporte linguistico limitado a espanol e ingles; no hay datos sobre el comportamiento en otros idiomas pese a la procedencia Qwen3 de los pesos.
- Las etiquetas think heredadas de Qwen3 Thinking pueden aparecer en las salidas; la model card no documenta como controlarlas ni desactivarlas.
- Repositorio sin descargas ni validacion comunitaria (0 descargas, 0 likes en el momento de la consulta); no recomendado para entornos de produccion critica sin evaluacion propia.
- Licencia Apache 2.0 compatible con uso comercial, pero la licencia de los modelos base debe verificarse en sus repositorios originales.
- El autor indica compatibilidad movil sin especificar aplicaciones validadas mas alla de Pocket AI y similares.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/fiel1986/andromeda-4b-GGUF
- Modelo base del merge: https://huggingface.co/fiel1986/andromeda-4b
- Modelo origen Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo origen Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de mergekit: https://github.com/arcee-ai/mergekit
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

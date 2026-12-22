# alphaedge-ai/mt5-base-pol-32768

## Resumen

`alphaedge-ai/mt5-base-pol-32768` es una version podada (trimmed) de `google/mt5-base` especializada en polaco. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768, lo que disminuye el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y el tamano del repositorio a 2,0 GB. La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del polaco.

El modelo conserva la arquitectura mT5 original (transformer encoder-decoder text-to-text) y los 256 tokens de byte fallback y los 100 tokens sentinel `<extra_id_N>`. Su interes practico es que permite desplegar un modelo multilingue de la familia mT5 con una huella de memoria mucho menor en entornos donde solo se necesita polaco, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text sobre datos multilingues masivos (ver paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo; la unica modificacion es la reduccion del vocabulario mediante trimming, que elimina los tokens poco frecuentes en polaco y reindexa las matrices de embeddings y de proyeccion de salida.

El proceso de seleccion de tokens utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinel `<extra_id_N>` del vocabulario original. No se dispone de informacion sobre datos de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Generacion de texto en polaco mediante el paradigma text-to-text de mT5.
- Relleno de mascaras (fill-mask), tarea declarada en el pipeline del Hub.
- Traduccion y transformaciones texto-a-texto dentro del dominio polaco.
- Capacidad multilingue residual limitada: el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en polaco.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Relleno de mascaras en polaco: el modelo puede utilizarse para completar palabras o fragmentos en textos polacos, por ejemplo en tareas de correccion o autocompletado, gracias a su pipeline fill-mask.
- Generacion de texto controlada en polaco: al ser un encoder-decoder text-to-text, permite tareas de resumen, parafraseo o reescritura de documentos en polaco con un coste de memoria reducido.
- Traduccion polaco a otros idiomas: aunque el vocabulario se ha podado, los tokens de byte fallback permiten representar caracteres de otros idiomas; el rendimiento puede ser inferior al del modelo original.
- Clasificacion y etiquetado de texto polaco: el encoder puede usarse para extraer representaciones y alimentar cabezales de clasificacion en tareas como analisis de sentimiento o deteccion de temas.
- Despliegue en entornos con memoria limitada: con 248 millones de parametros y 2,0 GB de repositorio, es adecuado para servidores modestos o inferencia en CPU donde no cabe el mT5-base completo.
- Prototipado de pipelines NLP en polaco: sirve como base para experimentos de investigacion o pruebas de concepto que requieran un modelo mT5 ligero sin depender de GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo podado deberia rendir de forma similar al original en polaco, pero no aporta metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parametros), mas memoria para activaciones y cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3060 o superiores; tambien en GPUs integradas con suficiente memoria RAM.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportar a otros formatos; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-pol-32768 | 248.560.896 | no disponible | pl | apache-2.0 | Version podada de mT5-base para polaco |
| google/mt5-base | 582.401.280 | no disponible | multilingue | apache-2.0 | Modelo original, vocabulario de 250.112 tokens |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Alternativa mas pequena de la familia mT5 |

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del polaco puede degradarse porque se eliminaron tokens no frecuentes en polaco del vocabulario.
- No se han publicado benchmarks que confirmen que el rendimiento en polaco sea equivalente al del mT5-base original.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; no se documentan medidas de mitigacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `google/mt5-base`.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo tiene pocas descargas (8) y 0 likes, lo que indica una validacion limitada por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-pol-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

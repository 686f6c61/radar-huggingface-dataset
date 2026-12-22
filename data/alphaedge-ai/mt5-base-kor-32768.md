# alphaedge-ai/mt5-base-kor-32768

## Resumen

`alphaedge-ai/mt5-base-kor-32768` es una version recortada (trimmed) de `google/mt5-base`, el transformer text-to-text multilingue de Google presentado en el paper mT5 (Xue et al., 2021). El recorte se ha realizado mediante reduccion del vocabulario: se ha pasado de 250.112 tokens a 32.768, conservando los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original. El resultado es un modelo un 57,32% mas pequeno en parametros (248.560.896 frente a 582.401.280) y con un vocabulario un 86,90% menor, optimizado para coreano.

La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, de modo que el vocabulario resultante cubre el coreano pero descarta tokens poco frecuentes en otros idiomas. Esto reduce la huella de memoria (repo de 2,0 GB) a costa de degradar el rendimiento fuera del coreano. Es relevante para despliegues en produccion con recursos limitados que solo necesitan inferencia en coreano y quieren evitar cargar el vocabulario completo de 250k tokens de mT5.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors, y es compatible con la libreria `transformers` y con endpoints. La model card lo etiqueta con pipeline `fill-mask`, aunque la arquitectura subyacente es un encoder-decoder text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.112) |
| Modelo base | google/mt5-base |
| Tamano del repo | 2,0 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de Google: un transformer encoder-decoder con pre-entrenamiento text-to-text sobre un corpus multilingue masivo (el paper original, arXiv:2010.11934, describe el pre-entrenamiento de mT5). Esta version concreta no ha sido re-entrenada desde cero; es un recorte del checkpoint `google/mt5-base` mediante la tecnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming".

El procedimiento de trimming consiste en reducir el vocabulario a los tokens mas relevantes para el idioma objetivo, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`, necesarios para el funcionamiento de mT5. Al eliminar el 86,90% del vocabulario, se recortan tambien las matrices de embedding y de proyeccion de salida, lo que explica la reduccion del 57,32% en parametros totales. No se dispone de informacion sobre ajuste fino posterior, RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto text-to-text en coreano (tareas de seq2seq: resumen, traduccion, parafraseo, generacion condicionada).
- Relleno de mascaras (`fill-mask`), segun el pipeline declarado en la model card.
- Comprension y generacion en coreano gracias al vocabulario recortado especificamente para ese idioma.
- Soporte de tokens sentinela `<extra_id_N>` para tareas de span corruption y denoising.
- Compatibilidad con la API de `transformers` (`AutoModel`, `AutoTokenizer`) y con endpoints.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Relleno de texto en coreano: usar el pipeline `fill-mask` para autocompletar o corregir frases en aplicaciones de edicion y asistencia de escritura en coreano, aprovechando el vocabulario reducido que cubre el idioma.
- Resumen de documentos en coreano: el encoder-decoder de mT5 permite tareas seq2seq como resumen; al tener solo 32.768 tokens de vocabulario, la capa de salida es mas ligera y la inferencia es mas rapida en entornos con poca memoria.
- Traduccion o parafraseo dentro de coreano: tareas text-to-text donde el modelo transforma una secuencia de entrada en una de salida, util en pipelines de normalizacion de texto.
- Despliegue en entornos con recursos limitados: con 248M de parametros y un repo de 2,0 GB, es adecuado para servidores modestos o contenedores donde cargar el mT5-base completo (582M) seria costoso.
- Prototipado de tareas NLP en coreano: punto de partida para ajuste fino en clasificacion, extraccion o generacion cuando el presupuesto de memoria es reducido.
- Inferencia por lotes en CPU/GPU consumer: el menor tamano de embedding y de vocabulario reduce el coste de memoria y el tiempo de carga frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en el idioma objetivo, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 248,5M de parametros (mas overhead de activaciones y vocabulario); en fp16/bf16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. En GPU de datacenter (A100, H100) el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-kor-32768 | 248,6M | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4M | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa principal es frente a `google/mt5-base`, del que deriva: el modelo recortado reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue fuera del coreano. Frente a `google/mt5-small` no se dispone de datos suficientes en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en otros idiomas: el rendimiento fuera del coreano puede degradarse notablemente, segun advierte la propia model card.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- La model card no reporta benchmarks ni evaluaciones de sesgo, por lo que no hay evidencia publicada de su comportamiento en tareas concretas.
- Longitud de contexto no disponible en la informacion proporcionada; no asumir ventanas largas sin verificarlo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- El pipeline declarado es `fill-mask`, aunque la arquitectura es encoder-decoder; verificar la tarea real al integrarlo.
- Modelo con muy pocas descargas (22) y sin likes: no hay validacion comunitaria ni soporte garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-kor-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

# alphaedge-ai/mt5-base-nep-32768

## Resumen

`alphaedge-ai/mt5-base-nep-32768` es una version recortada (trimmed) de `google/mt5-base`, el transformer encoder-decoder multilingue de Google presentado en el paper mT5 (arXiv:2010.11934). El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face, especializando el modelo para el idioma nepalí (`ne`). El resultado es un modelo un 57,32 % mas pequeno en parametros (248.560.896 frente a 582.401.280) y con un footprint de memoria notablemente menor.

La motivacion es practica: mT5-base cubre mas de 100 idiomas con un vocabulario enorme que penaliza el tamano de la matriz de embeddings y la latencia de inferencia. Al conservar unicamente los tokens relevantes para nepalí (mas los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`), se obtiene un modelo mas ligero para tareas de generacion texto-a-texto y fill-mask en ese idioma. Es relevante para desarrolladores que despliegan modelos de lenguaje en entornos con recursos limitados y necesitan una alternativa especifica de idioma con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con mecanismo de atencion completo, preentrenado originalmente por Google sobre el corpus mC4 (multilingue). No se ha realizado un reentrenamiento desde cero; la adaptacion consiste en una reduccion del vocabulario (trimming) que elimina los tokens poco frecuentes en nepalí. Segun la model card, el proceso de minado utilizo 29.721 textos del dataset `lbourdois/fineweb-2-trimming`.

Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original, lo que mantiene la compatibilidad con el esquema de preentrenamiento de mT5 (span corruption). No se documentan fases de RLHF, DPO ni ajuste fino supervisado adicionales; el modelo mantiene el comportamiento zero-shot del mT5 base adaptado al nuevo vocabulario. La reduccion de vocabulario pasa de 250.112 a 32.768 tokens (86,90 % menos), lo que reduce el tamano total del modelo un 57,32 %.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation`).
- Relleno de mascaras (pipeline `fill-mask`).
- Procesamiento de nepalí como idioma principal, con los tokens de byte fallback como red de seguridad para caracteres fuera del vocabulario.
- Compatibilidad con la libreria `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion y normalizacion de texto en nepalí: el modelo puede usarse como base para tareas seq2seq (traduccion, resumen, correccion) en un unico idioma con un footprint reducido.
- Relleno de huecos y autocompletado en aplicaciones nepalíes: el pipeline `fill-mask` permite construir correctores ortograficos o sugerencias de texto con un modelo de 248 M de parametros.
- Clasificacion y etiquetado de documentos nepalíes: al ser encoder-decoder, puede adaptarse mediante fine-tuning para tareas de clasificacion o extraccion.
- Despliegue en entornos con memoria limitada: su tamano reducido (57,32 % menos de parametros que mt5-base) lo hace adecuado para servidores modestos o inferencia en CPU.
- Prototipado rapido de NLP en nepalí: sirve como punto de partida para experimentos de investigacion sin necesidad de descargar el mT5 completo.
- Generacion aumentada por recuperacion (RAG) en nepalí: puede emplearse como generador de respuestas en un pipeline RAG de bajo coste, siempre que se valide su calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,5 M de parametros en fp32 el modelo ocupa aproximadamente 1 GB de pesos, y en fp16/bf16 alrededor de 0,5 GB (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, dado su tamano reducido.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-nep-32768 | 248,5 M | no disponible | ne | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | no disponible | multilingue (100+) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |
| Modelos especificos de nepalí | no disponible | no disponible | ne | no disponible | no disponible |

La comparativa directa mas relevante es con `google/mt5-base`: el modelo recortado reduce parametros un 57,32 % y vocabulario un 86,90 %, a costa de perder cobertura multilingue fuera del nepalí.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del nepalí sera previsiblemente pobre.
- No se han publicado benchmarks que confirmen que el rendimiento en nepalí sea equivalente al del mT5-base original; la model card afirma que "deberia" comportarse de forma similar, sin datos que lo respalden.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `google/mt5-base` (tambien Apache 2.0).
- El modelo tiene muy pocas descargas (10) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- No se documentan procesos de alineacion (RLHF/DPO), por lo que puede producir contenido sesgado o inapropiado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-nep-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

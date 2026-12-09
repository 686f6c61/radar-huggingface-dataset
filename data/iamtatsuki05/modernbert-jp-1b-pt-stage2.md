# iamtatsuki05/ModernBERT-JP-1B-PT-stage2

## Resumen

ModernBERT-JP-1B-PT-stage2 es un modelo de lenguaje de tipo encoder (masked language model) especializado en japones, desarrollado por iamtatsuki05 como parte de la coleccion MIREI. Se trata de la segunda etapa de preentrenamiento continuado del checkpoint ModernBERT-JP-1B-PT-stage1, entrenada sobre el corpus japones fujiki/wiki40b_ja con ventanas de contexto de 8.192 tokens y un total de aproximadamente 2.2 mil millones de tokens observados. Su proposito es servir como backbone de comprension del lenguaje en japones para tareas posteriores de ajuste fino (clasificacion, NER, extraccion de embeddings, reranking).

La arquitectura es ModernBERT, una evolucion del transformer encoder clasico que incorpora RoPE como codificacion posicional, atencion con soporte de FlashAttention-2 y una dimension de embedding de 1.792 con vocabulario SentencePiece de 102.400 tokens. Con 1.487.924.736 parametros totales, el modelo se situa en la gama de encoders de aproximadamente 1.500 millones de parametros, un tamano poco habitual en la familia BERT, que suele quedarse en los 300-400 millones.

El modelo es relevante porque combina una ventana de contexto larga (8.192 tokens, frente a los 512 de BERT clasico) con un tokenizador de vocabulario muy amplio optimizado para japones, lo que reduce la fragmentacion de texto nipon y mejora la eficiencia por token. Se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales, y esta pensado como base para la investigacion sobre arquitecturas encoder frente a decoder en embeddings de frase (paper arXiv 2611.41554).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE y atencion FlashAttention-2) |
| Parametros totales | 1.487.924.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en bfloat16 es convertible a GGUF/ONNX con herramientas externas) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB) |
| Dimension de embedding | 1.792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 tokens |
| Codificacion posicional | RoPE |
| Tarea de pipeline | fill-mask (masked language modeling) |
| Modelo base | iamtatsuki05/ModernBERT-JP-1B-PT-stage1 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer bidireccional que moderniza el diseno original de BERT con RoPE en lugar de embeddings posicionales absolutos, atencion optimizada para FlashAttention-2 y un vocabulario mucho mayor. La dimension de embedding es de 1.792 y la ventana maxima de 8.192 tokens, lo que permite procesar documentos largos en una sola pasada sin truncamiento agresivo. El tokenizador SentencePiece con 102.400 entradas esta adaptado al japones, lo que reduce el numero de tokens necesarios para representar texto nipon en comparacion con tokenizadores multilingues genericos.

El entrenamiento es un preentrenamiento continuado en dos etapas: esta stage2 parte del checkpoint stage1 y se entrena sobre el dataset fujiki/wiki40b_ja, observando aproximadamente 2.200 millones de tokens con contexto de 8.192 tokens. La model card no detalla la composicion exacta del dataset, la mezcla de datos, ni si se aplicaron tecnicas de RLHF, DPO o ajuste instructivo; al ser un modelo de masked language modeling puro, no incorpora fases de alineacion conversacional. La innovacion principal respecto a BERT clasico es la combinacion de contexto largo, RoPE y un tokenizador japones de gran vocabulario, en linea con la linea de investigacion del paper asociado sobre arquitecturas encoder frente a decoder para embeddings de frase.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): predice tokens enmascarados en texto japones, util para evaluacion intrinseca y tareas de completado.
- Comprension del lenguaje en japones: representaciones contextuales bidireccionales adecuadas para clasificacion de texto, analisis de sentimiento, NER y similares tras ajuste fino.
- Extraccion de embeddings de frase y token: el encoder puede usarse como backbone para sentence embeddings, reranking y recuperacion de informacion (segun la linea de investigacion del paper citado).
- Contexto largo de 8.192 tokens: procesa documentos, articulos y conversaciones extensas en una sola pasada.
- No soporta tool calling ni function calling: es un modelo encoder de masked LM, no un modelo generativo instruido.
- No soporta agentes ni razonamiento multi-paso generativo: carece de capacidad de generacion autoregresiva.
- Capacidades multilingues: limitadas al japones; no se declara soporte de otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de documentos japoneses: ajuste fino de una cabeza de clasificacion sobre las representaciones del encoder para categorizar noticias, correos o tickets; el contexto de 8.192 tokens permite clasificar documentos completos sin truncar.
- Reconocimiento de entidades nombradas (NER) en japones: el tokenizador de 102.400 entradas y las representaciones contextuales facilitan la identificacion de nombres de personas, organizaciones y lugares en texto nipon.
- Busqueda semantica y recuperacion de informacion: uso del encoder para generar embeddings de pasajes y consultas en japones, con ventana larga que evita la fragmentacion de documentos extensos.
- Reranking en pipelines RAG: puntuacion de pares consulta-documento con el encoder para reordenar resultados de un retriever inicial en sistemas de pregunta-respuesta sobre corpus japoneses.
- Moderacion de contenido y filtrado: clasificacion de texto japones para detectar contenido toxico o spam, aprovechando el ajuste fino supervisado sobre el backbone.
- Analisis de resenas y opinion publica: extraccion de sentimiento y aspectos en resenas de productos o redes sociales en japones, con procesamiento de textos largos en una sola pasada.
- Investigacion en embeddings de frase: base para experimentos comparativos encoder frente a decoder en la generacion de representaciones de frase, tal como plantea el paper asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, JGLUE, HumanEval, GSM8K ni evaluaciones de perplexidad o exactitud en fill-mask, por lo que no es posible presentar comparaciones numericas sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3 GB para los pesos (1.487.924.736 parametros x 2 bytes), mas overhead de activaciones y atencion; en la practica, entre 4 y 8 GB segun la longitud de secuencia.
- En cuantizacion de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits, alrededor de 0,8 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y secuencias de 8.192 tokens; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer con lotes moderados.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM para secuencias cortas y lotes pequenos; con 16 GB o mas se pueden usar secuencias largas y lotes mayores.
- Opciones de despliegue: transformers (version >= 4.51.0) con accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3; tambien es convertible a ONNX o a formatos de inferencia optimizada para encoders, aunque el autor solo documenta el uso via transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 1.500 millones de parametros con atencion FlashAttention-2, se espera un throughput alto en modo batch, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-JP-1B-PT-stage2 | 1.487.924.736 | 8.192 | ModernBERT (encoder) | MIT | Hugging Face |
| iamtatsuki05/Llama-JP-1B-PT-stage2 | no disponible | 8.192 (misma receta) | Llama (decoder) | no disponible | Hugging Face |
| BERT japones clasico (p. ej. variantes base de 110-340 M) | ~110-340 M | 512 | BERT (encoder) | variable | Hugging Face |
| Encoders japoneses de ~1B (p. ej. variantes tipo XLM-R large) | ~560 M | 512 | XLM-R (encoder) | variable | Hugging Face |

La comparacion con modelos de la misma categoria es limitada porque la model card solo referencia el checkpoint hermano Llama-JP-1B-PT-stage2 de la misma serie, entrenado con la misma receta sobre el mismo dataset pero con arquitectura decoder. Frente a encoders japoneses clasicos, la ventaja principal es la ventana de 8.192 tokens y el vocabulario de 102.400 entradas; la desventaja es el mayor coste computacional por el tamano de 1.500 millones de parametros. No hay datos de rendimiento publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta japones: no se declara ni se evalua su rendimiento en otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- No es un modelo generativo: al ser un masked LM, no puede usarse para generacion autoregresiva, chat, tool calling ni agentes; requiere ajuste fino para tareas discriminativas.
- Riesgo de sesgos: el entrenamiento sobre wiki40b_ja puede heredar sesgos presentes en Wikipedia en japones (cobertura desigual de temas, sesgo de genero y geografico); la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: limitado en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas o estereotipadas; no debe usarse como fuente de verdad sin validacion.
- Limitaciones de contexto: aunque soporta 8.192 tokens, no hay datos publicados sobre el rendimiento en el extremo de la ventana ni sobre el coste de atencion a esa longitud.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; conviene revisar las licencias del dataset de entrenamiento (wiki40b_ja) para usos derivados.
- Caveat de produccion: el modelo esta en fase de preentrenamiento (stage2) y no ha pasado por ajuste instructivo ni por evaluaciones de robustez; su uso en produccion exige ajuste fino y evaluacion especifica de la tarea.
- Fecha de creacion y actualizacion en Hugging Face (2026) y referencias a arXiv 2611.41554 y NLP2026: los datos de benchmarks y resultados del paper no estan incluidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage1
- Checkpoint hermano Llama-JP-1B-PT-stage2: https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage2
- Coleccion MIREI en Hugging Face: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub MIREI: https://github.com/iamtatsuki05/MIREI
- Dataset fujiki/wiki40b_ja: https://huggingface.co/datasets/fujiki/wiki40b_ja
- Paper arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/

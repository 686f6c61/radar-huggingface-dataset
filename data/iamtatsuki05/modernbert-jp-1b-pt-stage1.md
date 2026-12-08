# iamtatsuki05/ModernBERT-JP-1B-PT-stage1

## Resumen

ModernBERT-JP-1B-PT-stage1 es un modelo encoder de tipo ModernBERT para japones, desarrollado por iamtatsuki05 (Tatsuki Okada) en el marco del proyecto MIREI. Se trata de un checkpoint de preentrenamiento intermedio (stage 1) que parte de la inicializacion ModernBERT-JP-1B-init y se entrena con masked language modelling sobre el dataset hotchpotch/fineweb-2-edu-japanese, observando aproximadamente 18.000 millones de tokens con ventanas de 1.024 tokens.

El modelo cuenta con 1.487.924.736 parametros totales (aproximadamente 1,5B), una dimension de embedding de 1.792 y un tokenizador SentencePiece con vocabulario de 102.400 entradas. Su longitud maxima de secuencia es de 8.192 tokens, aunque el preentrenamiento de esta etapa se realizo con contexto de 1.024 tokens.

Es relevante porque cubre un hueco poco poblado: encoders de gran tamano especializados en japones con licencia MIT, pensados como backbone para tareas de comprension del lenguaje (clasificacion, NER, retrieval, sentence embeddings) y no para generacion. El proyecto MIREI compara experimentalmente arquitecturas encoder y decoder bajo condiciones controladas para analizar que determina la calidad de los sentence embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, masked language modelling) |
| Parametros totales | 1.487.924.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens maximos; preentrenado en esta etapa con 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

ModernBERT es una revision del transformer encoder clasico que incorpora codificacion posicional rotatoria (RoPE), atencion con implementacion FlashAttention-2 y alternancia entre atencion local y global. En este checkpoint la dimension de embedding es 1.792 y el tokenizador es SentencePiece con 102.400 tokens de vocabulario, lo que reduce la fragmentacion en japones respecto a tokenizadores multilingues de menor vocabulario.

El entrenamiento de esta etapa consiste en preentrenamiento con objetivo masked language modelling sobre hotchpotch/fineweb-2-edu-japanese, un corpus filtrado por criterios educativos. El autor indica una exposicion de aproximadamente 18.000 millones de tokens con contexto de 1.024 tokens. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, numero de pasos, batch size, LR schedule ni si hubo fases posteriores de ajuste (SFT, DPO o RLHF); al ser un modelo encoder de masked LM, esas fases no serian el mecanismo habitual. Tampoco se especifican innovaciones adicionales mas alla de las propias de ModernBERT (RoPE y FlashAttention-2).

## Capacidades

- Relleno de mascaras (masked language modelling): predice tokens enmascarados en texto japones, tal como muestra el ejemplo de la model card.
- Representaciones contextuales de tokens y de secuencia para tareas downstream de comprension: clasificacion de texto, analisis de sentimiento, NER, extraccion de relaciones.
- Base para sentence embeddings: el proyecto MIREI esta orientado al analisis de embeddings de frase con arquitecturas encoder y decoder.
- Procesamiento de documentos largos: admite hasta 8.192 tokens de entrada, adecuado para articulos, contratos o hilos de documentacion en japones.
- No es un modelo generativo: no produce texto libre de forma fiable ni soporta chat, tool calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al japones; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Clasificacion de documentos japoneses: ajuste fino de la cabeza de clasificacion sobre el encoder para categorizar tickets de soporte, articulos o correos; la ventana de 8.192 tokens permite clasificar documentos completos sin truncar.
- Reconocimiento de entidades nombradas (NER) en japones: el vocabulario de 102.400 tokens y el preentrenamiento sobre corpus educativo mejoran la tokenizacion de nombres propios y terminos tecnicos frente a tokenizadores multilingues genericos.
- Busqueda semantica y retrieval: usar las representaciones del encoder (con una capa de pooling entrenada) para indexar y recuperar pasajes en japones en un sistema RAG, donde el encoder actua como embedder y un modelo generativo aparte produce la respuesta.
- Moderacion de contenido: clasificacion de toxicidad o spam en foros y comentarios japoneses, con ajuste fino sobre un dataset etiquetado; el coste de inferencia de un encoder de 1,5B es menor que el de un decoder equivalente.
- Extraccion de informacion estructurada: etiquetado de tokens para extraer fechas, importes y entidades de facturas o formularios en japones, integrrable en pipelines de digitalizacion documental.
- Analisis de opiniones y encuestas: clasificacion multietiqueta de resenas de producto o respuestas abiertas, aprovechando el preentrenamiento sobre corpus filtrado por calidad.
- Base para investigacion en embeddings: punto de partida para replicar los experimentos del proyecto MIREI sobre arquitecturas encoder frente a decoder en tareas de similitud semantica en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, JGLUE, HumanEval ni evaluaciones de sentence embeddings para este checkpoint; solo referencia los articulos del proyecto MIREI, cuyos resultados no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3 GB solo para pesos (1,49B parametros x 2 bytes), mas memoria para activaciones; con batch pequeno y contexto corto, un total de 6-8 GB es realista.
- VRAM estimada en fp32: aproximadamente 6 GB para pesos, mas activaciones.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070 y superiores). En 4 bits, el peso baja a menos de 1 GB, aunque la cuantizacion de encoders no esta documentada por el autor.
- GPU recomendadas para produccion: A10G, L4 o A100/H100 para lotes grandes y contexto de 8.192 tokens; FlashAttention-2 requiere Ampere o superior.
- Despliegue: transformers (AutoModelForMaskedLM) con accelerate y flash-attn; tambien es viable exportar a ONNX o TorchScript para servir con Triton o similar. No se documenta soporte especifico en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| ModernBERT-JP-1B-PT-stage1 | 1,49B | 8.192 | japones | MIT | Encoder ModernBERT, masked LM, checkpoint intermedio |
| iamtatsuki05/Llama-JP-1B-PT-stage1 | no disponible en la informacion | no disponible | japones | no disponible en la informacion | Mismo recipe y dataset, arquitectura decoder; comparacion directa del proyecto MIREI |
| iamtatsuki05/ModernBERT-JP-1B-init | no disponible en la informacion | no disponible | japones | no disponible en la informacion | Checkpoint de inicializacion del que parte este modelo |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de alternativas externas (por ejemplo, encoders japoneses de otros autores) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento (stage 1): no esta ajustado para ninguna tarea concreta y su uso directo en produccion requiere ajuste fino supervisado.
- No es un modelo generativo; intentar usarlo para chat o generacion de texto libre producira resultados deficientes.
- Entrenado exclusivamente en japones: el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera bajo.
- Riesgo de sesgos heredados del corpus fineweb-2-edu-japanese: la filtracion por criterios educativos no elimina sesgos de genero, politica o representacion social presentes en la web.
- Riesgo de alucinacion en el sentido de predicciones de mascara plausibles pero incorrectas; en tareas extractivas conviene validar las salidas.
- La ventana de 8.192 tokens es la maxima soportada, pero el preentrenamiento de esta etapa uso 1.024 tokens; el rendimiento en contextos mucho mas largos puede degradarse sin una fase de ajuste especifica.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias ni asume responsabilidad por el uso.
- No hay informacion publica sobre evaluaciones de seguridad, filtrado de datos ni auditoria del corpus de entrenamiento.
- El modelo tiene muy poca traccion (78 descargas, 1 like en el momento de la consulta), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage1
- Modelo base: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-init
- Checkpoint decoder de la misma serie: https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage1
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/

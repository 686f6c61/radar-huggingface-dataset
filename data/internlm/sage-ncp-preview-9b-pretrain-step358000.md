# internlm/Sage-NCP-Preview-9B-Pretrain-step358000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step358000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM (Shanghai AI Laboratory), un modelo denso de 8,90 mil millones de parametros que combina la prediccion clasica del siguiente token con una innovacion propia denominada Next Concept Prediction (NCP). En lugar de predecir unicamente tokens individuales, la arquitectura agrupa los tokens en bloques de cuatro y entrena un predictor de conceptos que estima la representacion latente del siguiente bloque antes de decodificarlo token a token.

Este checkpoint concreto corresponde al paso 358.000, tras aproximadamente 12,012 billones de tokens de entrenamiento, y se publica junto a otros nueve checkpoints que cubren toda la ejecucion hasta los 20 billones de tokens. El modelo esta pensado para investigacion en preentrenamiento y abla de arquitecturas hibridas, con soporte para ingles y chino, licencia Apache 2.0 y una ventana de contexto de 8.192 tokens.

La relevancia radica en que NCP propone una via alternativa a la prediccion autoregresiva pura, combinando capas de Gated DeltaNet (una arquitectura de espacio de estados lineal) con Multi-head Latent Attention (MLA), lo que lo situa en la interseccion de los transformers eficientes y las arquitecturas hibridas SSM-attention que estan ganando traccion en 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + Multi-head Latent Attention, con encoder de tokens, predictor de conceptos y decoder de tokens) |
| Parametros totales | 8,90B (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Capas | 8 (encoder de tokens) + 16 (predictor de conceptos) + 8 (decoder de tokens) |
| Gated DeltaNet | 16 cabezas de query/key, 32 cabezas de valor, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango de query 1.536, rango de key/value 512 |
| Filas de embedding | 248.320 |
| Codificacion posicional | RoPE con base 10.000.000 |
| Tokens de entrenamiento | ~12,012 billones (paso 358.000) |
| Tamano del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres modulos encadenados. Un encoder de tokens de 8 capas procesa cada token individualmente; un predictor de conceptos de 16 capas trabaja sobre un estado agrupado por cada cuatro tokens (el encoder promedia los estados ocultos de los tokens 1-4 para formar el primer concepto) y estima la representacion conceptual de los tokens 5-8; finalmente, un decoder de tokens de 8 capas utiliza esa prediccion, alineada causalmente, para generar los cuatro tokens siguientes uno a uno. Cada bloque de cuatro capas se compone de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que transportan informacion del encoder y el predictor hacia el decoder.

El predictor de conceptos emplea un esquema de cuantizacion vectorial con 32 codebooks, cada uno con 128 vectores de 128 dimensiones. Una cabeza separada puntua los vectores de cada codebook y calcula una suma ponderada; la concatenacion de las 32 sumas produce un vector de concepto de 4.096 dimensiones. La perdida de entrenamiento combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Cada lote contenia 4.096 secuencias de 8.192 tokens. Se uso el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. No se documenta en la informacion disponible el uso de RLHF ni de DPO en esta fase de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva con decodificacion estandar y soporte de prediccion del siguiente concepto como mecanismo auxiliar interno.
- Comprension y generacion en ingles y chino.
- Modelado de codigo fuente, documentos cientificos y patentes, dado que forman parte del corpus de entrenamiento.
- Checkpoint de preentrenamiento puro: no se documenta capacidades de instruccion, tool calling ni function calling en esta version concreta.
- No se documenta soporte de agentes, razonamiento multi-paso con modo thinking, vision ni audio en este checkpoint.
- La model card menciona variantes Instruct, Agent, Blender y Base del mismo modelo, pero las capacidades de esas variantes no aplican a este checkpoint de preentrenamiento.

## Casos de uso

- Investigacion en arquitecturas hibridas SSM-attention: replicar o extender los resultados de abla de NCP comparando este checkpoint con los otros nueve publicados (cada ~2 billones de tokens) para estudiar la dinamica de aprendizaje de la prediccion de conceptos.
- Fine-tuning supervisado (SFT): servir como punto de partida intermedio (12 billones de tokens) para experimentos de ajuste en dominios especificos, con menor coste que partir del modelo Base final.
- Desarrollo de codebooks y cuantizacion vectorial de conceptos: analizar los 32 codebooks y su uso como representacion latente de bloques de cuatro tokens para tareas de compresion semantica.
- Evaluacion de benchmarks en chino: C-Eval con 1.346 preguntas y 52 materias es una prueba directa para medir la evolucion del modelo en idioma chino a lo largo del pretraining (72,21 de precision en este paso).
- Líneas base para investigacion en decodificacion especulativa y prediccion anticipada: el predictor de conceptos puede estudiarse como una forma estructurada de look-ahead dentro de un esquema de generacion.
- Estudio de reutilizacion de pesos y fusion de checkpoints: el modelo documenta la fusion de pesos de los pasos 584.000, 588.000, 592.000 y 596.047 para producir PretrainMerge, un caso reproducible para investigar tecnicas de weight averaging.
- Generacion de texto de dominio cientifico o tecnico en ingles/chino cuando no se requiere instruccion directa: el checkpoint puede usarse como LM puro en pipelines de analisis linguistico o perplejidad.

## Benchmarks y rendimiento

La model card publica dos benchmarks (C-Eval y NQ-Open) a lo largo de los diez checkpoints de preentrenamiento. Los resultados se obtuvieron en BF16, con cinco ejemplos por prompt y escala 0-100, en greedy decoding con limite de 256 tokens generados para NQ-Open (3.610 preguntas sin pasajes recuperados) y con todas las 1.346 preguntas de validacion de C-Eval (52 materias).

| Paso | Tokens (billones) | C-Eval (precision) | NQ-Open (F1) |
|---|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| **358.000 (este checkpoint)** | **12,012** | **72,21** | **19,81** |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o codigo en la informacion disponible. Tampoco se ofrece una tabla comparativa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo de pesos (8,9B x 2 bytes), mas cache KV y activaciones; con una ventana completa de 8.192 tokens se recomienda estar en el rango de 24 GB para adelante.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en BF16 sin restricciones; L40S (48 GB) como alternativa de centro de datos.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 siempre que se gestione con cuidado la cache KV y la longitud de contexto; en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) es probable que se requiera cuantizacion, pero no se documentan formatos GGUF ni cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue documentadas: Transformers (5.18.0) con requiere Python 3.12 y CUDA con soporte BF16; tambien LMDeploy segun la tabla de contenidos de la model card. Se requiere ademas flash-linear-attention (0.5.1) y fla-core (0.5.1) por las capas Gated DeltaNet.
- En la implementacion de Transformers se indica que la implementacion espera entradas sin padding y recalcula todo el prefijo en cada paso de decodificacion, por lo que el rendimiento puede ser sensiblemente menor que en motores con cache KV eficiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la model card ni en la informacion disponible. A modo orientativo de categoria (modelos densos de ~9B con contexto ~8K), se listan alternativas conocidas, aunque la comparacion de rendimiento concreto no esta documentada:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step358000 | 8,90B | 8.192 | Hibrida (Gated DeltaNet + MLA) con NCP | Apache 2.0 | Hugging Face (repo internlm) |
| Llama 3.1 8B | 8,03B | 128.000 | Transformer denso | Llama Community License | Hugging Face / Meta |
| Qwen2.5 7B | 7,62B | 32.768 | Transformer denso | Apache 2.0 | Hugging Face / Alibaba |
| Gemma 2 9B | 9,24B | 8.192 | Transformer denso | Gemma Terms of Use | Hugging Face / Google |

Las cifras de parametros y contexto de los modelos comparativos son las publicadas por sus respectivos autores; los resultados de benchmark frente a Sage-NCP no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento intermedio: no esta alineado con instrucciones ni con preferencias humanas; es probable que la calidad en conversacion sea limitada en comparacion con las variantes Instruct o Base del mismo modelo.
- No se documenta el uso de RLHF ni de DPO en esta fase, por lo que no hay garantia de comportamiento seguro en produccion.
- Ventana de contexto de 8.192 tokens, ampliamente superada por modelos como Llama 3.1 8B (128K) o Qwen2.5 7B (32K); no apto para tareas que exijan contextos largos.
- Solo se soportan ingles y chino; no hay cobertura documentada de otros idiomas, incluido el castellano.
- Uso de codigo personalizado (`custom_code`, `SageNCPForCausalLM`) y dependencias especificas (flash-linear-attention, fla-core) que complican el despliegue fuera de Transformers y LMDeploy; no hay soporte GGUF documentado.
- La implementacion de Transformers recomputa el prefijo completo en cada paso, lo que penaliza la latencia en generacion larga.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje sin alineamiento; el checkpoint muestra NQ-Open F1 de solo 19,81 en respuestas cortas, lo que indica una fiabilidad limitada en QA abierta.
- El modelo tiene pocas descargas y likes en el Hub (2 descargas, 0 likes en el momento de la consulta), por lo que no hay validacion comunitaria extendida.
- Licencia Apache 2.0: permisiva para uso comercial, con obligacion de conservar avisos de copyright y atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint fusionado PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Articulo referenciado en los tags: arXiv:2609.10715
- Dependencias de inferencia: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000/blob/main/requirements.txt

# internlm/Sage-NCP-Preview-9B-Pretrain-step417000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step417000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM. Se trata de un modelo denso de 8,9 mil millones de parametros que combina la prediccion clasica del siguiente token con una innovacion denominada Next Concept Prediction (NCP), en la que cada "concepto" agrupa bloques de cuatro tokens y el modelo predice la representacion del bloque siguiente antes de decodificarlo token a token.

El modelo fue entrenado sobre aproximadamente 13,992 billones de tokens en ingles y chino, e incluye codigo fuente, documentos cientificos y patentes en su corpus. Esta version concreta corresponde al paso 417.000 de preentrenamiento y forma parte de una coleccion de diez checkpoints publicados a intervalos de unos dos billones de tokens, lo que permite analizar la evolucion del rendimiento durante el entrenamiento.

Su relevancia radica en que propone una arquitectura hibrida poco comun: capas Gated DeltaNet combinadas con Multi-head Latent Attention (MLA) y modulos especificos de codificacion de conceptos mediante cuantizacion vectorial con 32 codebooks. La ventana de contexto es de 8.192 tokens y la licencia es Apache 2.0, lo que facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + MLA con encoder de tokens, predictor de conceptos y decoder de tokens) |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: dimension oculta de 4.096, dimension feed-forward de 12.288, 16 cabezas de query/key y 32 de valor en Gated DeltaNet con 128 dimensiones por cabeza, MLA con 24 cabezas y rangos de query 1.536 y key/value 512, 248.320 filas de embedding de tokens, codificacion posicional RoPE con base 10.000.000. El predictor de conceptos usa 32 codebooks de 128 vectores de 128 dimensiones, que al concatenarse producen un vector de concepto de 4.096 dimensiones.

## Arquitectura y entrenamiento

La arquitectura divide el modelo en tres modulos: un encoder de tokens de 8 capas (un embedding por token), un predictor de conceptos de 16 capas (un estado agrupado por cada cuatro tokens) y un decoder de tokens de 8 capas (estados de token junto con predicciones de concepto alineadas causalmente). Cada bloque de cuatro capas se compone de tres capas Gated DeltaNet seguidas de una capa de Multi-head Latent Attention. Se emplean conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder. El predictor de conceptos puntua los vectores de cada uno de los 32 codebooks y calcula una suma ponderada con las puntuaciones brutas.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. Se uso el optimizador Muon para las matrices de proyeccion de atencion y feed-forward y Adam para los embeddings de tokens y la cabeza de salida. La perdida de entrenamiento combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial. El checkpoint de este ficha corresponde al paso 417.000, tras aproximadamente 13,992 billones de tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelado de lenguaje con doble senal de prediccion: token siguiente y concepto siguiente (bloques de cuatro tokens).
- Procesamiento de codigo fuente y documentos tecnicos, cientificos y patentes, presentes en el corpus de entrenamiento.
- Ventana de contexto de 8.192 tokens compartida entre prompt y completacion.
- Capacidad de respuesta conversacional segun la etiqueta del checkpoint (pretraining), aunque sin ajuste instruccional especifico en esta version.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: el checkpoint permite reproducir y analizar el efecto de la prediccion de conceptos (NCP) frente a la prediccion pura del siguiente token, comparando con los otros nueve checkpoints de la coleccion.
- Estudio de escalado y dinamica de entrenamiento: al existir diez checkpoints a intervalos de dos billones de tokens, se puede trazar la evolucion de metricas como C-Eval y NQ-Open y estudiar fases de convergencia.
- Generacion de texto en ingles y chino para tareas de continuacion y completado: el modelo produce texto coherente en ambos idiomas con un contexto de 8.192 tokens.
- Procesamiento de documentos tecnicos y cientificos: el corpus incluye patentes y articulos cientificos, lo que lo hace adecuado para tareas de modelado y resumen en dominios tecnicos.
- Base para fine-tuning posterior: al ser un checkpoint de preentrenamiento bajo licencia Apache 2.0, sirve como punto de partida para ajuste instructivo o especializacion por dominio.
- Experimentacion con cuantizacion y despliegue en produccion: el modelo denso de 8,9B con pesos safetensors en BF16 puede integrarse en pipelines de inferencia mediante vLLM o LMDeploy, segun documenta el autor.
- Analisis de eficiencia computacional: la combinacion de Gated DeltaNet y MLA permite estudiar el equilibrio entre coste de atencion y calidad de representacion en modelos de tamano medio.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card para el checkpoint step 417.000 (BF16, cinco ejemplos por prompt, escala 0-100):

| Metrica | Valor |
|---|---|
| C-Eval accuracy | 70.95 |
| NQ-Open F1 | 20.50 |

Evolucion a lo largo del preentrenamiento (seleccion de checkpoints):

| Step | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Detalles metodologicos: C-Eval cubre las 1.346 preguntas de validacion en 52 asignaturas, eligiendo la letra de respuesta mas probable y rompiendo empates por orden de opcion. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion voraz y limite de 256 tokens generados, puntuando la primera linea no vacia con el mayor F1 normalizado de tokens entre las respuestas de referencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para pesos (tamano del repositorio), mas overhead de activaciones y cache KV, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 40 GB/80 GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090) para BF16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con BF16, siempre que se gestione con cuidado el overhead de memoria; no se documentan pesos cuantizados que reduzcan la huella.
- Opciones de despliegue: el autor documenta LMDeploy y vLLM, ademas de la implementacion de Transformers (requiere `custom_code`, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1, Python 3.12 y GPU CUDA con soporte BF16). La implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, por lo que no es eficiente para produccion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Un modelo denso de 8,9B con contexto de 8.192 tokens y licencia Apache 2.0 no tiene en esta ficha datos de benchmarks frente a alternativas de la misma categoria (como otros modelos de ~8-9B de codigo abierto), por lo que no se puede establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (paso 417.000), no un modelo final ajustado; no se espera un comportamiento conversacional pulido.
- El C-Eval de este checkpoint (70,95) es ligeramente inferior al del paso 358.000 (72,21), lo que indica fluctuaciones propias del entrenamiento intermedio; no conviene asumir monotonicidad.
- NQ-Open F1 de 20,50 es bajo en terminos absolutos, con alta variabilidad segun la metrica y el protocolo.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo se entreno con texto web en ingles y chino, por lo que cabe esperar sesgos propios de esos corpus.
- Riesgo de alucinacion: inherente a modelos de lenguaje sin entrenamiento de alineacion; no hay datos especificos publicados.
- Limitaciones de contexto: 8.192 tokens compartidos entre prompt y completacion; con `max_new_tokens=24` el prompt debe mantenerse en 8.168 tokens o menos.
- Limitaciones de idioma: solo se documentan ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y distribucion de la licencia; no hay restricciones adicionales documentadas.
- Caveats para produccion: la implementacion de Transformers recalcula el prefijo completo en cada paso de decodificacion, por lo que se requiere vLLM o LMDeploy para un despliegue eficiente; no se documentan formatos cuantizados (GGUF, AWQ, GPTQ) para reducir la huella de memoria.
- La arquitectura requiere `custom_code` y dependencias especificas (flash-linear-attention), lo que puede dificultar la integracion en stacks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Variante Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion completa de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Requisitos de instalacion: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000/blob/main/requirements.txt
- Articulo de referencia (arXiv): https://arxiv.org/abs/2609.10715

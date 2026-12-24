# internlm/Sage-NCP-Preview-9B-Pretrain-step417000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step417000 es un checkpoint de preentrenamiento de un modelo de lenguaje denso de 8,90 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory). Se trata de un modelo experimental que combina la prediccion clasica del siguiente token con una innovacion propia denominada Next Concept Prediction (NCP), en la que un predictor estima la representacion de bloques de cuatro tokens antes de generarlos. Este checkpoint concreto corresponde al paso 417.000 de preentrenamiento, tras aproximadamente 13,992 billones de tokens de entrenamiento.

La arquitectura no es un transformer estandar: emplea una estructura en tres modulos (encoder de tokens, predictor de conceptos y decoder de tokens) con capas hibridas de Gated DeltaNet y Multi-head Latent Attention (MLA), ademas de conexiones residuales aprendidas. Su ventana de contexto es de 8.192 tokens.

Es relevante ahora como lanzamiento temprano (creado el 22 de diciembre de 2026) de una nueva linea de investigacion en la que la prediccion a nivel de concepto se anade a la prediccion de tokens. La coleccion incluye diez checkpoints del proceso de preentrenamiento, ademas de variantes Base, Instruct, Agent, Blender y PretrainMerge, orientadas a explorar esta arquitectura antes de su consolidacion en modelos afinados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (hibrida: Gated DeltaNet + Multi-head Latent Attention, con encoder, predictor de conceptos y decoder) |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicado en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) segun los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

Datos adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Gated DeltaNet | 16 cabezas query/key, 32 cabezas value, 128 dimensiones por cabeza |
| MLA | 24 cabezas, rango query 1.536, rango key/value 512 |
| Filas de embedding de tokens | 248.320 |
| Codificacion posicional | RoPE con base 10.000.000 |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El modelo se organiza en tres modulos encadenados. Un token encoder de 8 capas procesa cada token individual; un concept predictor de 16 capas trabaja sobre representaciones agrupadas de cuatro en cuatro tokens; y un token decoder de 8 capas genera los tokens a partir de las representaciones de tokens y de las predicciones de concepto alineadas causalmente. Cada bloque de cuatro capas se compone de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor hacia el decoder.

En concreto, el encoder promedia los estados ocultos de los tokens 1-4 para formar el primer concepto; el predictor estima la representacion del concepto siguiente (tokens 5-8); y el decoder utiliza esa prediccion para generar esos cuatro tokens uno a uno. El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza puntua los vectores de cada codebook, calcula una suma ponderada y concatena las 32 sumas en un vector de concepto de 4.096 dimensiones.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. Se uso el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings y la cabeza de salida. La funcion de perdida combina entropia cruzada para next-token prediction, error cuadratico medio para next-concept prediction y una perdida de cuantizacion vectorial. Este checkpoint (paso 417.000) corresponde a unos 13,992 billones de tokens; el modelo Base posterior se obtuvo combinando tres checkpoints de una etapa de mid-training que parte de PretrainMerge, media de los pesos de los pasos 584.000, 588.000, 592.000 y 596.047.

## Capacidades

- Generacion de texto autoregresiva con next-token prediction y next-concept prediction (NCP).
- Razonamiento linguistico en ingles y chino a partir de datos de preentrenamiento multilingues (en, zh).
- Capacidad emergent de respuesta a consultas de conocimiento abierto (evaluado en NQ-Open, tarea que requiere responder preguntas sin pasajes recuperados).
- Cobertura de codigo fuente, documentos cientificos y patentes segun la composicion del preentrenamiento.
- Etiqueta de pipeline: text-generation; formato de chat/conversacional declarado en los metadatos.
- Al ser un checkpoint de preentrenamiento en bruto, no se documentan capacidades de tool calling, uso de agentes ni modo thinking en esta version; las variantes Agent e Instruct de la coleccion estan pensadas para esos fines.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion sobre arquitectura NCP: este checkpoint permite reproducir y analizar experimentalmente la prediccion de conceptos a nivel de bloques de cuatro tokens frente a la prediccion clasica, util para equipos que estudian nuevas arquitecturas de LM.
- Fine-tuning experimental: sirve como punto de partida para adaptar el modelo a dominios especificos (por ejemplo, codigo o documentacion cientifica), ya que el checkpoint intermedio de 417.000 pasos ofrece un equilibrio entre tokens vistos (13,992 billones) y capacidad de especializacion.
- Completado de texto en chino e ingles: el modelo puede generar continuaciones de texto en ambos idiomas, integrable en herramientas de autocompletado o generacion de borradores en entornos de investigacion.
- Evaluacion y benchmarking reproducible: los diez checkpoints publicados permiten a investigadores trazar curvas de aprendizaje (C-Eval y NQ-Open) y validar el impacto de la prediccion de conceptos sobre tareas de conocimiento.
- Desarrollo de asistentes conversacionales en entornos controlados: el modelo soporta generacion en formato conversacional, aunque sin fine-tuning adicional se limita a uso experimental, no a produccion.
- Estudio de tecnicas de atencion hibrida: la combinacion Gated DeltaNet + MLA y las conexiones residuales aprendidas son un objeto de analisis util para quienes comparan atencion lineal/recursiva con atencion latente.
- Base para pipelines de evaluacion de seguridad y sesgos: sirve como modelo de referencia para medir sesgos linguisticos en en/zh antes de pasar a las variantes afinadas.

## Benchmarks y rendimiento

La model card publica resultados de C-Eval y NQ-Open para los diez checkpoints del preentrenamiento (BF16, cinco ejemplos por prompt, escala 0-100):

| Paso | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| 238.000 | 7,986 | 70,28 | 18,10 |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| **417.000** | **13,992** | **70,95** | **20,50** |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Detalles de evaluacion: C-Eval cubre las 1.346 preguntas de validacion de 52 asignaturas (se elige la letra de respuesta mas probable, desempates por orden de opcion); NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decodificacion greedy limitada a 256 tokens generados y F1 normalizado maximo sobre las respuestas de referencia. Para este checkpoint concreto (paso 417.000), los valores son 70,95 en C-Eval y 20,50 de F1 en NQ-Open. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 17,8 GB solo de pesos (8,90B x 2 bytes), mas memoria para KV cache y estados de las capas DeltaNet; con 8.192 tokens de contexto el consumo total supera los 18-20 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y tarjetas con 24 GB o mas para trabajo experimental; utilizable en RTX 4090 (24 GB) en BF16 o cuantizado.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) o con cuantizacion en GPUs de 16-24 GB, siempre que se disponga de una implementacion compatible con la arquitectura (custom_code).
- Opciones de despliegue: transformers (con torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1 y fla-core 0.5.1, Python 3.12 y CUDA con BF16); el autor documenta inferencia con LMDeploy. No se mencionan soporte oficial para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Nota de rendimiento: la implementacion en Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, lo que reduce el rendimiento; conviene usar LMDeploy u otra implementacion optimizada si se requiere throughput. No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada mas alla de los propios checkpoints Sage-NCP. Por categoria (LM denso de ~9B, licencia Apache 2.0), cabria comparar con otros modelos de 7-9B del ecosistema open source, pero sus cifras de MMLU, HumanEval o GSM8K no aparecen en la documentacion disponible; por tanto la comparativa cuantitativa no esta disponible.

| Aspecto | Sage-NCP-Preview-9B (paso 417k) | Alternativa comparable |
|---|---|---|
| Parametros | 8,90B densos | No disponible |
| Contexto | 8.192 | No disponible |
| Arquitectura | Hibrida Gated DeltaNet + MLA + NCP | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Rendimiento | C-Eval 70,95 / NQ-Open F1 20,50 | No disponible |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento en bruto: no ha pasado por fine-tuning instructivo ni por alineacion (RLHF/DPO no documentados), por lo que no se recomienda su uso directo en aplicaciones de usuario final.
- Riesgo alto de alucinacion: el score NQ-Open F1 de 20,50 indica que la respuesta a preguntas abiertas sin contexto es limitada; las respuestas factuales deben verificarse.
- Cobertura linguistica limitada: solo se documentan ingles y chino; el rendimiento en otros idiomas no esta evaluado.
- Ventana de contexto reducida (8.192 tokens) y con una caveat concreta: prompt y complemento comparten la ventana, de modo que con `max_new_tokens=24` el prompt no debe superar 8.168 tokens.
- Implementacion de referencia lenta: recalcula el prefijo completo en cada paso y no admite padding, lo que penaliza el throughput; requiere dependencias especificas (flash-linear-attention, fla-core) y custom_code.
- Arquitectura experimental: el uso de codebooks y cuantizacion vectorial en la perdida puede introducir artefactos de generacion no documentados a fondo.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo de investigacion sin garantias, conviene auditar sesgos y comportamiento antes de cualquier despliegue.
- Los benchmarks publicados solo cubren C-Eval y NQ-Open; falta evaluacion en codigo, matematicas, seguridad y sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Coleccion Sage-NCP-Preview-9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Checkpoints de preentrenamiento: step060000, step119000, step179000, step238000, step298000, step358000, step477000, step536000, step596047 (todos bajo https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-stepXXXXXX)
- Articulo citado en metadatos: arXiv:2609.10715 (https://arxiv.org/abs/2609.10715)
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000/blob/main/requirements.txt

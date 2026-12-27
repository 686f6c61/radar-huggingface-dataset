# internlm/Sage-NCP-Preview-9B-Pretrain-step238000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step238000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM (Shanghai AI Laboratory), un modelo de lenguaje denso de 8,90 mil millones de parametros entrenado con prediccion del siguiente token combinada con Next Concept Prediction (NCP). Se libera como parte de una coleccion de diez checkpoints que documentan el run completo de preentrenamiento a intervalos de aproximadamente dos billones de tokens.

En concreto, este checkpoint corresponde al paso 238.000, tras aproximadamente 7,986 billones de tokens procesados. Su relevancia reside en que permite estudiar la dinamica de escalado del preentrenamiento, comparar la evolucion de metricas por etapa y reutilizar el estado del modelo como base para experimentos de investigacion, mid-training o ajuste posterior. La arquitectura es hibrida: combina capas Gated DeltaNet (lineal/SSM) con capas de Multi-head Latent Attention (MLA) y un modulo predictor de conceptos.

El modelo esta orientado a generacion de texto en ingles y chino, con una ventana de contexto de 8.192 tokens, licencia Apache 2.0 y pesos en safetensors bajo `custom_code`, por lo que requiere codigo personalizado y versiones concretas de transformers para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + Multi-head Latent Attention (MLA) con modulo NCP; clase `SageNCPForCausalLM` |
| Parametros totales | 8.896.598.298 (8,90B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (el repo solo incluye pesos BF16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) y chino (zh); el tag de metadatos incluye tambien arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (tamano del repo: 17,8 GB) |

Otras especificaciones de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimension oculta / feed-forward | 4.096 / 12.288 |
| Capas Gated DeltaNet | 16 cabeceras query/key, 32 cabeceras value, 128 dim. por cabecera |
| Capas MLA | 24 cabeceras, rango query 1.536, rango key/value 512 |
| Modulos | Encoder de tokens (8 capas), predictor de conceptos (16 capas), decoder de tokens (8 capas) |
| Filas de embedding | 248.320 |
| Codificacion posicional | RoPE, base 10.000.000 |
| Codebooks NCP | 32 codebooks, 128 vectores de 128 dim.; vector de concepto de 4.096 dim. |
| Precision de referencia | BF16 |

## Arquitectura y entrenamiento

Sage-NCP-Preview-9B es un transformer hibrido que combina dos familias de atencion en bloques de cuatro capas: tres capas Gated DeltaNet seguidas de una capa de Multi-head Latent Attention (MLA). La novedad central es el mecanismo Next Concept Prediction (NCP): cada concepto representa un bloque de cuatro tokens. El encoder promedia los estados ocultos de los tokens 1-4 para formar el primer concepto; el predictor de conceptos estima la representacion del siguiente cuantizado (tokens 5-8), y el decoder utiliza esa prediccion para generar esos cuatro tokens uno a uno. Los cuatro bloques del modelo son un token encoder de 8 capas, un concept predictor de 16 capas y un token decoder de 8 capas, unidos mediante conexiones residuales aprendidas que transportan informacion del encoder y del predictor al decoder. El predictor usa 32 codebooks de 128 vectores de 128 dimensiones; una cabeza independiente puntua cada codebook y produce una suma ponderada que, concatenada, forma un vector de concepto de 4.096 dimensiones.

El entrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes. Cada lote contenia 4.096 secuencias de 8.192 tokens, con un total estimado de 33.554.432 tokens por actualizacion. Se uso el optimizador Muon para las matrices de proyeccion de atencion y feed-forward, y Adam para los embeddings de tokens y la cabeza de salida. La perdida combina entropia cruzada para la prediccion del siguiente token, error cuadratico medio para la prediccion del siguiente concepto y una perdida de cuantizacion vectorial. Este checkpoint se guardo en el paso 238.000, tras unos 7,986 billones de tokens; los pesos finales de referencia se obtienen promediando los pasos 584.000, 588.000, 592.000 y 596.047 (PretrainMerge), base del mid-training posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino con ventana de contexto de 8.192 tokens.
- Prediccion del siguiente token combinada con prediccion de conceptos de bloque de cuatro tokens (NCP).
- Modelado de codigo fuente, documentos cientificos y patentes, segun la composicion declarada del corpus de preentrenamiento.
- Capacidad de continuation de texto y few-shot prompting en tareas de evaluacion (C-Eval, NQ-Open).
- No es un modelo ajustado para instrucciones: es un checkpoint de preentrenamiento, por lo que no incorpora RLHF, DPO ni formato conversacional optimizado.
- Soporte de tool calling / function calling: no disponible en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en este checkpoint (existen variantes Instruct y Agent separadas en la coleccion).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre entrenamiento a gran escala: el checkpoint permite analizar la curva de aprendizaje (por ejemplo, C-Eval sube de 53,05 en el paso 60.000 a 70,28 en este paso) y estudiar la contribucion de la perdida NCP frente a la entropia cruzada clasica.
- Punto de partida para mid-training o fine-tuning: al ser un checkpoint intermedio con pesos BF16 y licencia Apache 2.0, puede reutilizarse como inicializacion para ajuste supervisado en dominios especificos (juridico, cientifico, codigo) partiendo de un modelo ya entrenado con casi 8 billones de tokens.
- Generacion de texto y continuation en ingles y chino: el modelo puede usarse directamente para tareas de completion y few-shot en entornos de investigacion, evaluando su comportamiento en dominios tecnicos o cientificos.
- Evaluacion comparativa de arquitecturas hibridas (DeltaNet + MLA): sirve para reproducir los benchmarks declarados (C-Eval, NQ-Open) y comparar el rendimiento de esta arquitectura frente a transformers densos convencionales del mismo tamano.
- Investigacion sobre cuantizacion vectorial y prediccion de conceptos: el modulo NCP con 32 codebooks y pooling de bloques de cuatro tokens es un objeto de estudio para analizar representaciones discretas y su efecto en la calidad del lenguaje.
- Traduccion o procesamiento bilingue ingles-chino en pipelines de investigacion: el entrenamiento bilingue declarado permite experimentos de generacion cross-lingue, aunque sin garantias de calidad de produccion al no estar alineado.
- Base para distillation o entrenamiento de modelos mas pequenos: los estados intermedios del predictor de conceptos pueden usarse como senal auxiliar en tecnicas de destilacion.

## Benchmarks y rendimiento

| Step | Tokens (billones) | C-Eval accuracy | NQ-Open F1 |
|---:|---:|---:|---:|
| 60.000 | 2,013 | 53,05 | 13,28 |
| 119.000 | 3,993 | 67,01 | 17,49 |
| 179.000 | 6,006 | 69,61 | 18,48 |
| **238.000 (este checkpoint)** | **7,986** | **70,28** | **18,10** |
| 298.000 | 9,999 | 69,99 | 18,58 |
| 358.000 | 12,012 | 72,21 | 19,81 |
| 417.000 | 13,992 | 70,95 | 20,50 |
| 477.000 | 16,005 | 71,10 | 20,40 |
| 536.000 | 17,985 | 73,40 | 20,98 |
| 596.047 | 20,000 | 71,92 | 21,62 |

Configuracion de evaluacion: pesos BF16, cinco ejemplos por prompt, escala 0-100. C-Eval: 1.346 preguntas de validacion en 52 asignaturas, eligiendo la letra de respuesta mas probable, desempate por orden de opcion y media de accuracy. NQ-Open: 3.610 preguntas sin pasajes recuperados, decodificacion greedy, 256 tokens generados maximos, primera linea no vacia puntuada y mejor F1 normalizado entre respuestas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo en pesos, mas memoria para cache KV y activaciones; con ventana de 8.192 tokens se recomienda operar en GPUs de 24 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue con batch; en consumer GPU cabe en RTX 4090 (24 GB) en BF16 con margen ajustado, y en GPUs de 16 GB solo mediante cuantizacion a 8 bits o menos (no publicada oficialmente).
- En consumer GPU: RTX 4090, RTX 3090 (24 GB) y similares; GPUs de 12-16 GB requieren cuantizacion (no disponible en el repo, habria que cuantizar manualmente).
- Opciones de despliegue: la model card documenta inferencia con Transformers (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1), LMDeploy y vLLM. No se documenta soporte con llama.cpp ni Ollama, y al requerir `custom_code` no es compatible de forma directa con motores genericos que solo lean safetensors estandar.
- Restricciones de ejecucion: la implementacion de Transformers espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, lo que limita el rendimiento en generacion larga; con `max_new_tokens=24`, el prompt debe mantenerse en 8.168 tokens o menos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks declarados | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step238000 | 8,90B (denso) | 8.192 | Apache 2.0 | C-Eval 70,28; NQ-Open 18,10 | Hub de Hugging Face |
| Sage-NCP-Preview-9B (otros checkpoints de la coleccion) | 8,90B (denso) | 8.192 | Apache 2.0 | Hasta C-Eval 73,40 / NQ-Open 21,62 en el paso 536.000 | Hub de Hugging Face |
| Sage-NCP-Preview-9B-Base / Instruct / Agent / Blender | 8,90B (denso) | 8.192 | Apache 2.0 | No disponible en esta informacion | Hub de Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos de ~9B (por ejemplo, familias Llama, Qwen o Mistral) con la misma configuracion de evaluacion, por lo que no se incluyen comparaciones de rendimiento directas.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo ajustado para instrucciones: las respuestas pueden ser incoherentes en formato conversacional y no sigue instrucciones de forma fiable.
- Riesgo de alucinacion alto en tareas factuales, coherente con un NQ-Open F1 de 18,10; no debe usarse en produccion sin fine-tuning y evaluacion adicional.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos contemporaneos con 32K o 128K; el prompt y la generacion comparten esa ventana.
- Idiomas: oficialmente ingles y chino; los metadatos incluyen el tag `ar` pero la model card no describe entrenamiento en arabe, por lo que el soporte para ese idioma no esta garantizado.
- Requiere codigo personalizado (`custom_code`) y dependencias muy concretas (transformers 5.18.0, flash-linear-attention 0.5.1); no es portable a cualquier entorno sin friccion.
- La implementacion de referencia recomputa el prefijo completo en cada paso de decodificacion y no soporta padding, lo que penaliza la eficiencia en produccion.
- No se publican cuantizaciones oficiales (GGUF ni formatos de baja precision), lo que limita el despliegue en hardware modesto.
- Sesgos conocidos: no disponibles; el corpus incluye texto web, codigo, documentos cientificos y patentes, con los sesgos habituales de ese tipo de datos.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint intermedio sin evaluaciones de seguridad publicadas conviene realizar auditoria propia antes de cualquier despliegue.
- El checkpoint fue creado el 2026-12-22 y actualizado el 2026-12-24; con 158 descargas y 0 likes, su ecosistema de soporte es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Checkpoint paso 60.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000
- Checkpoint paso 119.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000
- Checkpoint paso 179.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000
- Checkpoint paso 298.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000
- Checkpoint paso 358.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000
- Checkpoint paso 417.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000
- Checkpoint paso 477.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000
- Checkpoint paso 536.000: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000
- Checkpoint paso 596.047: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047
- Paper (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
- Requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000/blob/main/requirements.txt

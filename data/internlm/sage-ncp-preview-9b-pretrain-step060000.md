# internlm/Sage-NCP-Preview-9B-Pretrain-step060000

## Resumen

Sage-NCP-Preview-9B-Pretrain-step060000 es un checkpoint intermedio de preentrenamiento del modelo Sage-NCP-Preview-9B, desarrollado por InternLM, que implementa una arquitectura hibrida densa de 8,90 mil millones de parametros combinando prediccion del siguiente token con Next Concept Prediction (NCP). Resuelve el problema de modelar dependencias a nivel de concepto, agrupando bloques de cuatro tokens como unidad semantica intermedia entre el token y la secuencia completa, lo que anade una senal de supervision adicional durante el pretraining.

El modelo se encuentra en la fase de pretraining propiamente dicha: corresponde al paso 60.000, tras aproximadamente 2,013 billones de tokens procesados, e incluye la renormarizacion de embeddings de tokens aplicada en ese paso. No es una version instruida ni ajustada para agentes; para esos fines existen variantes como Instruct, Agent o Blender dentro de la misma familia. Su relevancia radica en que documenta publicamente la curva de aprendizaje de la arquitectura NCP a lo largo de diez checkpoints, con ventana de contexto de 8.192 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + Multi-head Latent Attention (MLA) con modulos de encoder de token, predictor de concepto y decoder de token (`SageNCPForCausalLM`) |
| Parametros totales | 8,90 mil millones (8.896.598.298 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles y chino (la model card tambien etiqueta arabe en los tags del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `custom_code`, con `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura NCP divide el modelado en tres modulos: un encoder de tokens de 8 capas, un predictor de conceptos de 16 capas y un decoder de tokens de 8 capas. Cada concepto representa un bloque de cuatro tokens: el encoder promedia los estados ocultos de los tokens 1 a 4 para formar el primer concepto, el predictor estima la representacion del concepto correspondiente a los tokens 5 a 8 y el decoder genera esos cuatro tokens uno a uno usando esa prediccion. La prediccion se apoya en 32 codebooks con 128 vectores de 128 dimensiones cada uno; una cabeza separada puntua los vectores de cada codebook y calcula una suma ponderada cuya concatenacion produce un vector de concepto de 4.096 dimensiones.

Cada bloque de cuatro capas contiene tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que mezclan estados entre capas y transportan informacion del encoder y del predictor al decoder. Las dimensiones ocultas y de feed-forward son 4.096 y 12.288; Gated DeltaNet usa 16 cabezas de query/key y 32 de value con 128 dimensiones por cabeza, y MLA usa 24 cabezas con rango 1.536 en query y 512 en key/value. El vocabulario tiene 248.320 filas de embedding y la codificacion posicional es RoPE con base 10.000.000.

El preentrenamiento se realizo sobre texto en ingles y chino, codigo fuente, documentos cientificos y patentes, con lotes de 4.096 secuencias de 8.192 tokens. Se empleo Muon para las matrices de proyeccion de atencion y feed-forward y Adam para los embeddings de token y la cabeza de salida. La perdida combina entropia cruzada de prediccion del siguiente token, error cuadratico medio de prediccion del siguiente concepto y una perdida de cuantizacion vectorial. Este checkpoint se guardo en el paso 60.000 tras unos 2,013 billones de tokens.

## Capacidades

- Modelado y generacion de texto autorregresiva en ingles y chino.
- Prediccion de conceptos a nivel de bloque de cuatro tokens como senal interna de representacion.
- Capacidad base de respuesta a preguntas y evaluacion de conocimiento (C-Eval y NQ-Open medidos en la model card).
- Base para entrenamiento posterior: es el punto de partida documentado de una familia que incluye las variantes Base, Instruct, Agent y Blender.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en este checkpoint (es un modelo de pretraining sin ajuste de instrucciones).
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues adicionales al ingles y chino: no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: el modelo permite reproducir y estudiar la interaccion entre Gated DeltaNet, MLA y el mecanismo NCP en un rango de 2 a 20 billones de tokens gracias a la serie de diez checkpoints publicados.
- Base para ajuste fino supervisado (SFT): los pesos son un punto de partida denso de 8,9B con licencia Apache 2.0, adecuado para adaptarlo a dominios verticales como legal, medico o financiero mediante LoRA.
- Generacion de codigo en pipelines internos: entrenado con codigo fuente y chino/ingles, puede servir como modelo base para completado o resumen de codigo tras ajuste, siempre teniendo en cuenta su ventana de 8.192 tokens.
- Prototipado de sistemas de busqueda generativa: con 2 billones de tokens y soporte de ingles y chino, es utilizable en tareas extractivas tipo NQ-Open antes de decidir si invertir en los checkpoints finales de la familia.
- Fine-tuning para tareas de robustez conceptual: por su representacion de conceptos a nivel de bloque de cuatro tokens, es interesante para tareas de clasificacion o generacion donde las unidades semanticas no coinciden con el token.
- Experimentacion en entornos academicos con recursos limitados: con 8,9B de parametros, puede cuantizarse a BF16/FP8 y ejecutarse en una unica GPU de 24 GB para evaluaciones de investigacion.
- Linea base en comparativas de modelos densos de ~9B: permite contrastar la arquitectura NCP frente a transformers puros a igualdad de presupuesto de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre BF16 con cinco ejemplos por prompt y puntuacion 0-100:

| Metrica | Step 60.000 (este checkpoint) | Tokens | C-Eval | NQ-Open F1 |
|---|---:|---:|---:|---:|
| Pretrain step060000 | 60.000 | 2,013B | 53,05 | 13,28 |
| Pretrain step119000 | 119.000 | 3,993B | 67,01 | 17,49 |
| Pretrain step179000 | 179.000 | 6,006B | 69,61 | 18,48 |
| Pretrain step238000 | 238.000 | 7,986B | 70,28 | 18,10 |
| Pretrain step298000 | 298.000 | 9,999B | 69,99 | 18,58 |
| Pretrain step358000 | 358.000 | 12,012B | 72,21 | 19,81 |
| Pretrain step417000 | 417.000 | 13,992B | 70,95 | 20,50 |
| Pretrain step477000 | 477.000 | 16,005B | 71,10 | 20,40 |
| Pretrain step536000 | 536.000 | 17,985B | 73,40 | 20,98 |
| Pretrain step596047 | 596.047 | 20,000B | 71,92 | 21,62 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 18 GB para los pesos, mas activaciones y KV cache; el tamano del repo es de 17,8 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o GPU consumer de gama alta como RTX 4090 de 24 GB para inferencia en BF16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con el limite de 8.192 tokens; en GPUs de 16 GB solo con cuantizacion, no documentada oficialmente.
- Opciones de despliegue: Transformers con `custom_code` y `trust_remote_code` (la model card exige Python 3.12, torch 2.9.1, transformers 5.18.0 y accelerate 1.12) y se documentan secciones para LMDeploy y vLLM.
- Limitacion de inferencia documentada: la implementacion en Transformers del checkpoint espera entradas sin padding y recalcula el prefijo completo en cada paso de decodificacion, por lo que el rendimiento puede ser limitado en decodificacion larga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (C-Eval / NQ-Open) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sage-NCP-Preview-9B-Pretrain-step060000 | 8,90B (denso) | 8.192 | 53,05 / 13,28 | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Pretrain-step596047 | 8,90B (denso) | 8.192 | 71,92 / 21,62 | Apache 2.0 | Hugging Face |
| Sage-NCP-Preview-9B-Base | 8,90B (denso) | 8.192 | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos densos de ~9B | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

Dentro de la propia familia, este checkpoint es intermedio: a igual arquitectura, el checkpoint final (step596047) supera en 18,87 puntos C-Eval y 8,34 puntos NQ-Open a este, tras 20 billones de tokens frente a 2,013 billones.

## Limitaciones y advertencias

- Es un checkpoint de pretraining, no instruido: no sigue instrucciones ni mantiene formato conversacional fiable (el tag `conversational` aparece en el Hub pero la model card no describe ajuste de instrucciones).
- Ventana de contexto de solo 8.192 tokens: insuficiente para documentos largos o agentes de largo horizonte.
- Idiomas: solo ingles y chino; el tag de arabe del Hub no esta respaldado por la model card.
- Riesgo de alucinacion alto al ser un modelo intermedio con 2,013 billones de tokens, como muestra su bajo NQ-Open F1 (13,28).
- La inferencia en Transformers recalcula el prefijo completo en cada paso y no admite padding: puede degradar latencia y throughput en produccion.
- Requiere `custom_code` y `trust_remote_code` para cargar los pesos, con la superficie de seguridad que implica.
- Sesgos conocidos: no disponibles en la documentacion; el dataset no detalla filtrado de sesgos.
- Licencia Apache 2.0: uso comercial permitido con obligacion de conservar avisos de copyright y licencia; se recomienda revisar los terminos del codigo custom.
- No se han publicado requisitos de cuantizacion oficiales ni resultados de benchmarks con cuantizacion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step060000)
- [Variante Base](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base)
- [Variante Instruct](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct)
- [Variante Agent](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent)
- [Variante Blender](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender)
- [PretrainMerge](https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge)
- [Coleccion completa de checkpoints](https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811)
- [Checkpoint step119000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step119000)
- [Checkpoint step179000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step179000)
- [Checkpoint step238000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step238000)
- [Checkpoint step298000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step298000)
- [Checkpoint step358000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step358000)
- [Checkpoint step417000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step417000)
- [Checkpoint step477000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step477000)
- [Checkpoint step536000](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step536000)
- [Checkpoint step596047](https://huggingface.co/internlm/Sage-NCP-Preview-9B-Pretrain-step596047)
- [Arxiv 2609.10715](https://arxiv.org/abs/2609.10715) (referencia citada en los tags del Hub)

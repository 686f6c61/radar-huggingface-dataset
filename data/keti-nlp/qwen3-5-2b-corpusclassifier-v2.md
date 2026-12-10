# KETI-NLP/Qwen3.5-2B-CorpusClassifier-v2

## Resumen

Qwen3.5-2B-CorpusClassifier-v2 es un clasificador jerarquico multietiqueta de documentos desarrollado por KETI-NLP, un derivado independiente del modelo base Qwen/Qwen3.5-2B. No es un modelo generativo de proposito general, sino un cabezal de clasificacion supervisada que asigna cada documento a una o varias de 762 topicos hoja y 33 familias raiz, con un total de 795 logits de salida. Su objetivo es la curacion de corpus y el etiquetado taxonomico a gran escala en contextos bilingues coreano-ingles.

La version v2 sustituye el ajuste supervisado simple de v1 por destilacion de conocimiento desde un oraculo de cuatro familias de modelos (Qwen3.6-27B-FP8, Qwen3.5-9B, Phi-4-14B y Gemma-4) y por la fusion de 132 adaptadores doble-LoRA en el espacio de deltas de pesos, combinando BCE y ASL con pesos 0,55 y 0,45. El resultado es un unico fichero safetensors de 3,80 GB con 1.891.842.651 parametros, sin dependencia de PEFT ni pesos de torre de vision.

El modelo incorpora pooling multiescala, ventana Head(512)+Tail(256) para documentos largos y umbrales calibrados por clase sobre el conjunto de validacion. Con 806,8 documentos por segundo en 8 GPU A100-80GB, esta disenado para procesar volumenes masivos de texto con latencia baja y precision calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y capas de atencion completa; cabezal de clasificacion multiescala |
| Parametros totales | 1.891.842.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana integrada Head(512) + Tail(256) tokens para documentos largos; contexto nativo del backbone Qwen3.5-2B no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico fichero, 3,80 GB) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-2B, un transformer hibrido que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa. Sobre el se anade un cabezal de clasificacion que aplica pooling multiescala: concatena la representacion del ultimo token no padding, la media ponderada de las representaciones y el maximo ponderado, todo en un cabezal FP32. La salida son 795 logits (762 topicos hoja y 33 dominios raiz), con la opcion de exponer un embedding pooled de 2048 dimensiones.

El entrenamiento combina destilacion desde un oraculo de cuatro profesores (Qwen3.6-27B-FP8, Qwen3.5-9B, Phi-4-14B y Gemma-4) con la fusion de 132 adaptadores doble-LoRA en el espacio de deltas de pesos. La mezcla de pesos sigue una receta Model Soup de 0,55 por el delta BCE y 0,45 por el delta ASL. Los datos de entrenamiento son 20.978 documentos (train_v6) y 2.213 documentos de calibracion (val_cal); el conjunto test_final de 2.213 documentos reales se mantuvo congelado para evaluacion fuera de muestra. Los umbrales por clase se calibran sobre val_cal en dos modos (micro_opt y prod_bal), e incorporan una compuerta Zero-13 que fuerza cero falsos positivos en 13 clases criticas.

## Capacidades

- Clasificacion jerarquica multietiqueta de documentos sobre 762 topicos hoja y 33 familias raiz.
- Procesamiento bilingue coreano-ingles en un unico pase.
- Manejo de documentos largos mediante la ventana integrada Head(512) + Tail(256) para textos de 1.600 caracteres o mas.
- Dos modos de umbral calibrados por clase: micro_opt (orientado a precision y F1) y prod_bal (mayor recall).
- Salida de top-k candidatos hoja con sus probabilidades.
- Exposicion opcional de embedding pooled de 2048 dimensiones para tareas downstream.
- Aceleracion nativa con flash-linear-attention, causal_conv1d y FlashAttention-2.
- API de conveniencia `model.classify()` y flujo estandar `forward()` + `decode_logits()`.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas y clasificacion.

## Casos de uso

- Curacion de corpus de entrenamiento: el modelo etiqueta lotes masivos de documentos con 762 topicos hoja, permitiendo filtrar y balancear datasets antes de entrenar modelos generativos. Su throughput de 806,8 documentos por segundo en 8 A100-80GB lo hace viable para millones de documentos.
- Construccion de indices taxonomicos: asignacion automatica de documentos a las 33 familias raiz y sus hojas para alimentar buscadores internos o catalogos editoriales, con umbrales calibrados que controlan los falsos positivos en clases criticas.
- Moderacion y enrutamiento de contenido bilingue: clasificacion de tickets o articulos en coreano e ingles para dirigirlos al equipo o flujo correspondiente, usando el modo prod_bal cuando prima el recall.
- Enriquecimiento de metadatos en pipelines ETL: integracion del modelo en procesos de ingestion documental para poblar campos de taxonomia sin intervencion manual, gracias a la API `classify()` y al soporte de batch.
- Analisis de literatura cientifica y tecnica: clasificacion de resumenes y articulos largos (con Head+Tail) en dominios como biotecnologia o energia, tal como muestran los ejemplos de la model card.
- Generacion de embeddings para busqueda semantica: el embedding pooled de 2048 dimensiones puede indexarse en un motor vectorial para recuperacion tematica junto a la etiqueta taxonomica.
- Filtrado previo a anotacion humana: uso del top-k de candidatos hoja para priorizar la revision manual y reducir el coste de anotacion en proyectos de etiquetado.

## Benchmarks y rendimiento

Evaluacion sobre test_final (2.213 documentos reales, sin fuga de datos):

| Modelo / modo | All-762 AP | All-762 F1 | Prio-61 AP | Prio-61 F1 | Micro AP | Micro F1 | Doc Sample F1 | Multi-Label F1 | Long Doc AP | Korean AP | R@10 | Zero-13 FP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ref: V6 2B Student (BCE) | 0,7833 | 0,6968 | 0,7851 | 0,7124 | 0,7525 | 0,6993 | — | — | — | — | — | 0 |
| v2 (headtail_wt, micro_opt) | 0,8034 | 0,7021 | 0,8022 | 0,7354 | 0,7705 | 0,7089 | 0,6845 | 0,6692 | 0,6947 | 0,6943 | 0,9821 | 0 |
| v2 (headtail_wt, prod_bal) | 0,8034 | 0,7110 | 0,8022 | 0,7260 | 0,7705 | 0,7024 | 0,7063 | 0,7025 | 0,6947 | 0,6943 | 0,9821 | 0 |

Throughput medido: 806,8 documentos por segundo en 8 GPU A100-80GB con flash-linear-attention, causal_conv1d y FlashAttention-2, lo que supone entre 1,5 y 2,0 veces la velocidad de PyTorch SDPA segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16 para los pesos (3,80 GB de safetensors) mas memoria de activaciones; el cabezal de clasificacion opera en FP32.
- GPU recomendadas: A100-80GB y H100 para maximo throughput en lote; el modelo cabe holgadamente en RTX 4090 (24 GB) y en GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y tarjetas con 8 GB o mas en BF16.
- Opciones de despliegue: transformers con `trust_remote_code=True`; aceleracion opcional con flash-linear-attention, causal-conv1d y flash-attn; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 806,8 documentos por segundo en 8 A100-80GB con el stack de atencion optimizado; no se publican cifras para una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CorpusClassifier-v2 | 1,89B | Head(512)+Tail(256) | Clasificacion jerarquica 795 logits | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-CorpusClassifier (v1) | No disponible | Primeros 768 tokens | Clasificacion con LoRA sin fusionar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | No disponible | No disponible | Modelo base generativo | No disponible | Hugging Face |

No se dispone de datos de benchmarks de clasificadores comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no genera texto ni razona; cualquier uso fuera de clasificacion taxonomica requiere otro modelo.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- La taxonomia es fija (762 hojas, 33 raices); documentos fuera de esas categorias recibiran asignaciones forzadas o vacias segun el umbral.
- Riesgo de alucinacion de etiquetas inherente a la clasificacion multietiqueta; los umbrales calibrados mitigan pero no eliminan los falsos positivos.
- La ventana Head+Tail descarta el contenido central de documentos muy largos, lo que puede perder informacion relevante.
- Es un derivado independiente de KETI-NLP, no una version oficial de Qwen; la calidad depende del oraculo de destilacion y del conjunto de calibracion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor.
- Los resultados de benchmarks provienen de un unico conjunto de evaluacion coreano-ingles; la generalizacion a otros dominios no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KETI-NLP/Qwen3.5-2B-CorpusClassifier-v2
- Version anterior (v1): https://huggingface.co/KETI-NLP/Qwen3.5-2B-CorpusClassifier
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

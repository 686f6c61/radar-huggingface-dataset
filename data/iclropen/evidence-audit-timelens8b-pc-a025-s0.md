# iclropen/evidence-audit-timelens8b-pc-a025-s0

## Resumen

`evidence-audit-timelens8b-pc-a025-s0` es un adaptador LoRA publicado por el autor `iclropen` para el modelo base TencentARC/TimeLens-8B, un modelo multimodal de Qwen3-VL especializado en video temporal grounding (localizar el intervalo de tiempo de un evento descrito en texto dentro de un video). El adaptador se entrena con un objetivo "placebo-controlled" descrito en el articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, cuyo proposito es que el modelo dependa de evidencia visual real y no de atajos del dataset.

El checkpoint corresponde a la configuracion alpha = 0.25 de ese objetivo y se ha publicado como copia anonima para la revision del ICLR, junto con el codigo y los datos de evaluacion. El repositorio ocupa 0,2 GB y solo contiene pesos LoRA sobre el modelo de lenguaje, por lo que requiere cargar el modelo base TimeLens-8B (Qwen3-VL) con transformers 5.x y PEFT 0.19.1 o superior.

Es relevante para investigadores en video-language que quieran reproducir o auditar los resultados del articulo, o para desarrolladores que necesiten un grounding temporal mas robusto ante ediciones del video. No es un modelo independiente: funciona siempre como adaptador sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout 0.05) sobre TimeLens-8B, un modelo Qwen3-VL multimodal |
| Parametros totales | No disponible (el repo contiene solo pesos LoRA, 0,2 GB; el modelo base TimeLens-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitado por el modelo base Qwen3-VL); el entrenamiento usa videos a 2 fps con maximo 768 frames |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las proyecciones del modelo de lenguaje del base Qwen3-VL: q, k, v, o y las proyecciones gate, up y down, con rango 16, alpha 32 y dropout 0,05. El modelo base, TimeLens-8B, es una variante de Qwen3-VL de 8B parametros orientada a video temporal grounding, con patch de imagen de 16 y plantilla de prompt `timelens`.

El entrenamiento emplea el objetivo "placebo-controlled" del articulo: mantiene la verosimilitud de la respuesta ponderada por alpha (0,25 en esta configuracion) y anade dos margenes por cada operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo fuera del evento que en el video con el evento editado. Una funcion hinge limita la caida bajo la edicion placebo a 1,25 veces la caida de referencia mas 0,10. Se usaron 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, pesos de operador con Group-DRO, beta = 0,1, 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6 y semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) a partir de una descripcion textual.
- Salida de intervalos temporales en el dominio de Charades-STA.
- Robustez ante perturbaciones visuales (intercambio, mascara, desenfoque, desplazamiento temporal y mezcla de fotogramas) entrenada con el objetivo placebo-controlled.
- Procesamiento de video a 2 fps y hasta 768 fotogramas.
- Hereda las capacidades del modelo base Qwen3-VL (comprension visual y lenguaje), aunque el adaptador solo modifica el modelo de lenguaje.
- No se documenta soporte de tool calling, agentes o modos de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion en video temporal grounding: reproducir y auditar los resultados del articulo ICLR 2027 usando los scripts de evaluacion del repositorio `evidence-audit-code` con `--model TencentARC/TimeLens-8B --adapter` apuntando a este repositorio.
- Analisis de robustez de modelos de grounding: comparar el comportamiento del adaptador ante videos editados (blur, mask, shuffle) frente al modelo base, para detectar dependencia de atajos del dataset.
- Indexado y busqueda de eventos en archivos de video: localizar segmentos que coinciden con una consulta textual en material de Charades-STA o dominios similares.
- Recorte automatico de clips: usar los intervalos predichos para generar clips relevantes a partir de una descripcion, aprovechando la ventana de hasta 768 fotogramas del modelo base.
- Auditoria de evidencia en modelos de video: aplicar el protocolo del articulo para medir si un modelo depende de la evidencia visual o de sesgos del dataset.
- Docencia y benchmarking academico: usar el adaptador como ejemplo reproducible de entrenamiento LoRA con un objetivo de margen placebo-controlled sobre un modelo Qwen3-VL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card indica que el adaptador aparece en las tablas 7, 13 y 14 y en la figura 4 del articulo (y la version revisada anade la tabla 24 del apendice F), pero los valores numericos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base TimeLens-8B (8B parametros) requiere aproximadamente 16 GB en bfloat16, mas el coste de los fotogramas de video (hasta 768 frames a 2 fps).
- GPU recomendadas: A100, H100 o tarjetas de 24 GB o mas para inferencia en bfloat16; con cuantizacion no documentada en esta informacion no se puede confirmar si cabe en GPU de consumo.
- Opciones de despliegue: transformers 5.x (probado 5.12.1) con peft 0.19.1 o superior y `qwen-vl-utils`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| evidence-audit-timelens8b-pc-a025-s0 (este) | LoRA sobre 8B | No disponible | other | Adaptador de auditoria de evidencia sobre TimeLens-8B |
| TencentARC/TimeLens-8B | 8B | No disponible | No disponible | Modelo base Qwen3-VL para video temporal grounding |
| Qwen3-VL (familia) | 8B y otros | No disponible | No disponible | Familia base; sin entrenamiento especifico de grounding temporal en esta informacion |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base TencentARC/TimeLens-8B no funciona.
- La licencia es "other" y no se detallan los terminos; comprobar la licencia del modelo base y la del adaptador antes de uso comercial.
- No hay informacion sobre sesgos ni sobre rendimiento fuera de Charades-STA.
- Riesgo de alucinacion y de intervalos temporales imprecisos no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles.
- Requiere transformers 5.x; entornos con transformers 4.x no son compatibles.
- El checkpoint se conserva como copia anonima de revision; los autores figuran bajo el nombre `jinzijie-bupt` en los repositorios enlazados.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timelens8b-pc-a025-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Datos y modelos del autor: https://huggingface.co/jinzijie-bupt
- Repo de codigo/evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/

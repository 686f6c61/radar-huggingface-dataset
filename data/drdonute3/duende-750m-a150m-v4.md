# DrDonute3/duende-750m-a150m-v4

## Resumen

Duende-750M-A150M v4.1 APEX es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) combinada con State Space Models (SSM), desarrollado desde cero por el usuario DrDonute3 bajo el proyecto "duende-ia". El modelo se plantea como un experimento de arquitectura híbrida con selectivo decaimiento (selective decay), decodificación especulativa ligada a Multi-Token Prediction (MTP-2), optimizador Muon 3D por lotes y un diseño orientado a minimizar el uso de RAM en inferencia. Cuenta con 773,40 millones de parámetros totales, de los cuales 167,32 millones están activos por token (excluyendo embeddings), lo que sitúa su cómputo efectivo en la franja de un modelo denso de ~170M.

A pesar del nombre comercial, el estado de entrenamiento es claramente incipiente: el autor reporta apenas 23.855.104 tokens únicos de preentrenamiento sobre una objetivo de 20.000.000.000 (un 0,12% del plan), con una pérdida de validación de 5,217 y solo 2 sesiones de entrenamiento completadas. Esto implica que, a fecha de la ficha, el modelo no ha recibido volumen de datos suficiente para alcanzar capacidades lingüísticas funcionales en producción: se trata de un check-point experimental de una arquitectura, no de un modelo listo para uso productivo. Su interés radica en el stack técnico (SSM selectivo + MoE + MTP + Muon) y en el diseño ultra-low-RAM, no en un rendimiento ya validado.

La ficha se publica con el máximo rigor sobre los datos disponibles: el repositorio declara 12,4 GB de pesos, lo que sugiere que almacena múltiples checkpoints, estados de optimizador o variantes de cuantización/precisión, aunque el autor no detalla la composición. No hay benchmarks publicados, ni descripción de datos de entrenamiento, ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mixture of Experts (MoE) con State Space Model (SSM) de decaimiento selectivo; Multi-Token Prediction (MTP-2) |
| Parametros totales | 773.395.200 (773,40 M) |
| Parametros activos | 167.318.272 (167,32 M, excluyendo embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 12,4 GB) |

## Arquitectura y entrenamiento

La arquitectura combina tres elementos declarados en etiquetas y título: un SSM con "selective decay" (evolución del estado con un factor de olvido dependiente de la entrada, similar en espíritu a la atención selectiva de SSM recientes), una capa MoE con agregación tipo "batched-BMM" (multiplicación de matrices por lotes por bloque de expertos), y cabeceras de Multi-Token Prediction de orden 2 (MTP-2), que predicen dos tokens por paso y habilitan decodificación especulativa. El entrenamiento se realizó "from scratch" con el optimizador Muon en su variante "batched-3D", orientado a reducir el coste de actualización en parámetros matriciales.

El presupuesto de entrenamiento reportado es mínimo: 23.855.104 tokens únicos sobre un objetivo de 20.000.000.000 tokens, en solo dos sesiones, alcanzando una pérdida de validación held-out de 5,217. Con esos números y una pérdida >5 (por encima del nivel de un modelo aleatorio con vocabulario de decenas de miles de tokens en algunos rangos), el modelo está en una fase muy temprana del entrenamiento. Aunque el autor destaca la eficiencia de memoria ("ultra-low-RAM"), no se documenta la composición del dataset, ni si se aplicó SFT, RLHF o DPO, ni hiperparámetros de Muon.

## Capacidades

- Generación de texto en portugués e inglés, en principio, pero con un entrenamiento de solo 23,85M de tokens el modelo no tiene aún capacidad lingüística fiable.
- Soporte de MTP-2 (predicción de dos tokens), que en diseño permite decodificación especulativa y mayor throughput; sin verificación experimental.
- Arquitectura MoE con 167,32M de parámetros activos, lo que reduce FLOPs por token frente a un denso de 773M.
- No hay evidencias de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponibles.
- Multilingüe limitado a pt/en declarados.
- Sin modo "thinking" documentado.

## Casos de uso

Debido al estado incipiente del entrenamiento, los casos de uso que siguen son aplicables cuando el modelo haya recibido un presupuesto de datos suficiente; a día de hoy deben interpretarse como escenarios de experimentación y no como usos en producción.

- Investigación de arquitecturas híbridas SSM+MoE: serviría como banco de pruebas reproducible para comparar selective decay, MoE con BMM por lotes y MTP-2 frente a transformers densos de ~170M activos en curvas de pérdida por FLOP.
- Decodificación especulativa en entornos de bajo presupuesto: las cabeceras MTP-2 permiten anticipar dos tokens por paso, útil en pruebas de throughput y latencia sobre hardware de consumo si se completa el entrenamiento.
- Prototipado de inferencia ultra-low-RAM: el diseño MoE con 167M activos y su énfasis en baja memoria lo hace interesante para validar despliegues en GPUs consumer de 8-16 GB con cuantización agresiva.
- Generación de texto bilingüe pt/en en fase experimental: útil para medir la velocidad de convergencia de la arquitectura en un corpus paralelo portugués-inglés.
- Estudio de optimizadores Muon en MoE: como caso de referencia del uso de Muon 3D por lotes en redes dispersas, para evaluar estabilidad y ganancia frente a AdamW.
- Benchmarking de SSM selectivo frente a atención completa: análisis comparativo de degradación de perplejidad y capacidad de memoria a largo plazo cuando el contexto crezca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la pérdida de validación held-out de 5,217 tras 23,85M tokens únicos de preentrenamiento, lo que no es comparable con puntuaciones MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16/fp16 del modelo completo (773,4M parámetros) ocupan ~1,5 GB, más el estado KV/SSM del contexto. En fp32 serían ~3,1 GB. Las estimaciones reales dependen del formato de pesos y de la longitud de contexto, no disponibles.
- GPU recomendadas: dado el tamaño, cualquier GPU con >= 8 GB VRAM es suficiente en precisión completa; en cuantización 8 bits el consumo de pesos baja a ~0,8 GB. Una RTX 3060/4060 Ti de 8-12 GB, RTX 4070 Ti de 16 GB o incluso una RTX 4090 de 24 GB sobran para el modelo aislado.
- Cabe en GPU consumer: sí, prácticamente todas las consumer actuales con >= 8 GB. El énfasis del autor en "ultra-low-RAM" sugiere intención de desplegar incluso en GTX de 6 GB con cuantización.
- Opciones de despliegue: no documentadas. La presencia de SSM selectivo dificulta el soporte directo en vLLM o TGI estándar; llama.cpp y Ollama serían viables solo si el autor publica conversores a GGUF. El repositorio de 12,4 GB sugiere múltiples checkpoints o estados de Muon, a filtrar antes de desplegar.
- Latencia y throughput: no disponibles. Con 167,32M de parámetros activos por token, se espera un coste FLOPs por token del orden de un denso de ~170M, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado de entrenamiento | Disponibilidad |
|---|---|---|---|---|---|
| Duende-750M-A150M v4 | 773,4M / 167,3M | no disponible | no disponible | 23,85M tokens únicos (pérdida 5,217) | Hugging Face: DrDonute3/duende-750m-a150m-v4 |
| GPT-2 124M | 124M denso | 1024 | MIT (pesos) | ~40B tokens | pública |
| GPT-2 Medium 355M | 355M denso | 1024 | MIT (pesos) | ~40B tokens | pública |
| Llama 3.2 1B | 1,24B denso | 128K | Llama 3.2 Community | >9T tokens | pública |

La comparativa muestra que Duende-750M-A150M v4 no es comparable en calidad a ninguno de los modelos de la tabla: sus parámetros activos son cercanos a GPT-2 124M, pero su presupuesto de entrenamiento es cuatro órdenes de magnitud inferior. Su diferenciación es arquitectónica, no de rendimiento.

## Limitaciones y advertencias

- Modelo en fase muy temprana: 23,85M tokens únicos frente a un objetivo de 20B (0,12% del plan) y pérdida de validación 5,217; el texto generado será presumiblemente incoherente.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; hay que contactar al autor antes de cualquier uso más allá de la experimentación.
- Sesgos conocidos: no documentados; el dataset no está descrito, por lo que el linaje de sesgos es opaco.
- Riesgo de alucinación: extremadamente alto por falta de datos; cualquier salida debe considerarse no fiable.
- Idiomas: solo se declaran portugués e inglés, sin评测 de calidad.
- Contexto: no se especifica la longitud máxima; el SSM selectivo sugiere ventana potencialmente larga, pero el entrenamiento insuficiente impide aprovecharla.
- Formato de pesos y cuantización no documentados: el repo de 12,4 GB mezcla presumiblemente checkpoints y estados del optimizador, lo que complica su uso directo.
- Soporte de despliegue incierto: sin conversores a GGUF/GGML ni integración con vLLM/TGI documentadas, la puesta en marcha requerirá trabajo propio con el código del autor.
- Etiquetas think: la model card no las menciona; no hay modo reflexivo verificado.

## Enlaces

- Hugging Face: https://huggingface.co/DrDonute3/duende-750m-a150m-v4
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.

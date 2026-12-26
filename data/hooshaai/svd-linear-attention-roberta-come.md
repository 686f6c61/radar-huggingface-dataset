# Hooshaai/svd-linear-attention-roberta-come

## Resumen
`Hooshaai/svd-linear-attention-roberta-come` es un checkpoint experimental publicado por Hooshaai sobre `FacebookAI/roberta-base`, orientado a clasificación de texto y a explorar tecnicas de compresion de modelos mediante factorizacion SVD de las proyecciones de atencion (Q, K, V, O) y un modulo denominado "come". La ficha se presenta como una combinacion de atención lineal y factorizacion post-entrenamiento, evaluada nominalmente sobre el benchmark GLUE, aunque los propios datos del repositorio muestran contradicciones importantes con la nomenclatura.

La model card mezcla referencias a RoBERTa-base (modelo base declarado en los metadatos y en el campo `base_model`) con descripciones de un backbone DistilBERT de 6 capas, 12 cabezas y dimension oculta 768, lo que impide determinar con fiabilidad la arquitectura real de los pesos. Ademas, el repositorio tiene un tamano de 0.0 GB, 16 descargas y ningun "like", y la mayoria de las metricas de compresion y rendimiento figuran como "N/A". Su interes es, por tanto, documental y experimental, no de uso en produccion.

El modelo esta orientado unicamente a ingles, se distribuye bajo licencia MIT y sus pesos no siguen el formato estandar esperado por `transformers` para clasificacion de secuencias (el quickstart del autor carga `weights.pt` en formato PyTorch state dict y requiere el tokenizer de `distilbert-base-uncased`). Para cualquier evaluacion practica es necesario verificar manualmente la integridad y la correspondencia entre pesos, configuracion y arquitectura declarada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base declarada: RoBERTa-base; model card menciona DistilBERT de 6 capas, 12 cabezas, dimension oculta 768; informacion contradictoria) |
| Parametros totales | 66.955.779 segun la model card (antes de compresion); parametros tras factorizacion: no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (preexistente en RoBERTa-base: 512 tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Dicho en la model card: `weights.pt` (state dict de PyTorch); no se confirma disponibilidad de safetensors ni GGUF |

## Arquitectura y entrenamiento
La model card describe un backbone tipo encoder BERT con atencion multi-cabeza y proyecciones Q, K, V y O factorizadas mediante descomposicion en valores singulares (SVD), con un rango adaptativo que trunca el subespacio. Se menciona una asignacion simetrica de valores singulares mediante raiz de Sigma ($\sqrt{\Sigma}$) para mantener estabilidad numerica en FP16 sin perder rango representacional. El modulo de compresion post-entrenamiento se denomina "come". Ni el numero de capas efectivas tras la factorizacion ni la configuracion exacta de la atencion lineal quedan especificados de forma coherente: la model card habla de DistilBERT (6 capas, 12 cabezas, 768 ocultas) mientras que el campo `base_model` apunta a `FacebookAI/roberta-base`, un modelo de 12 capas, 12 cabezas y 768 ocultas con 125M de parametros.

No hay informacion sobre el corpus de entrenamiento, numero de tokens vistos, composicion del dataset ni uso de tecnicas de alineamiento como RLHF o DPO. El dataset declarado es GLUE (`datasets: glue`), probablemente utilizado para evaluacion de cabeceras de clasificacion de secuencias. El quickstart del autor no utiliza la API estandar `AutoModelForSequenceClassification` para cargar los pesos desde el repositorio, sino que descarga `weights.pt` manualmente, lo que sugiere que los pesos no estan empaquetados en el formato habitual de `transformers`. Tampoco se documenta el proceso de entrenamiento ni los hiperparametros asociados a la factorizacion SVD.

## Capacidades
- Clasificacion de texto en ingles (pipeline declarado: `text-classification`).
- Inferencia de representaciones textuales mediante un encoder tipo BERT/RoBERTa.
- Manejo de secuencias de entrada para tareas GLUE (sentimiento, inferencia, similitud, etc.), si el checkpoint funciona correctamente.
- No hay evidencia documentada de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingues; el modelo es solo ingles.
- No hay modo de razonamiento explicito ni menciones a etiquetas think.
- No hay capacidades de vision, audio ni generacion abierta de texto.

## Casos de uso
- Clasificacion de resenas y analisis de sentimiento en ingles: el modelo puede recibir texto en ingles y devolver probabilidades por clase si la cabecera de clasificacion se reconstruye a partir de los pesos factorizados.
- Filtrado de contenido en pipelines de ingesta en ingles: tareas de clasificacion binaria como toxicidad o spam (no validadas especificamente) podrian beneficiarse de un encoder ligero, aunque el estado actual del checkpoint no permite afirmar su rendimiento real.
- Prototipado de investigacion sobre compresion SVD: util como punto de partida para reproducir la factorizacion de proyecciones Q, K, V y O en un encoder BERT-class y medir la perdida de precision frente al modelo denso.
- Experimentos academicos sobre atencion lineal: permite comparar variantes de atencion aproximada sobre un backbone pequeño y evaluar estabilidad numerica en FP16 con la asignacion simetrica de valores singulares.
- Evaluacion comparativa en GLUE: el modelo declara metricas de accuracy y F1 sobre GLUE, por lo que puede servir como referencia en una tabla comparativa de metodos de compresion, si se completan los valores marcados como "N/A".
- Base para distillation o fine-tuning posterior en tareas especificas de clasificacion con conjuntos de datos etiquetados en ingles, aprovechando la licencia MIT.
- Estudio de reproducibilidad y verificacion de integridad: util para auditar como se traduce una factorizacion SVD sobre proyectores de atencion en un checkpoint utilitario y que problemas aparecen al cargarlo con `AutoModelForSequenceClassification`.

## Benchmarks y rendimiento
Los datos de la model card son mayoritariamente "N/A" y no permiten afirmar resultados reales. Se reproducen a continuacion los valores publicados tal cual:

| Metrica | Valor modelo | Baseline (denso) | Nota |
|---|---|---|---|
| Accuracy | N/A% | ~82.00% | Validado (PASS) segun autor, sin valor numerico |
| F1 | N/A | ~0.8190 | "Preserved Representation" |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Razon de compresion | 1.00x | 1.00x | Sin reduccion efectiva declarada |
| Parametros antes | 66.955.779 | 66.955.779 | Modelo denso |
| Parametros despues | N/A | 66.955.779 | Backbone factorizado sin cuantificar |
| VRAM pico | N/A MB | 420.0 MB | No medido |
| Throughput | N/A tok/s | Baseline | No medido |

En resumen, no existen numero de accuracy, F1, latencia ni throughput verificables en la informacion disponible; la razon de compresion declarada (1.00x) tampoco sustenta una reduccion real de parametros o memoria.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; la model card no reporta memoria pico medida.
- VRAM de referencia del modelo denso citado: 420.0 MB (valor declarado como baseline, no confirmado para el checkpoint factorizado).
- GPU recomendadas: no disponible; por tamano (66,9M de parametros en el modelo denso asociado), cabria en GPUs consumer, pero no se especifica ni se verifica.
- GPU consumer: probablemente compatible con GPUs de 8 GB o superiores si los pesos son correctos, pero no esta documentado.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el quickstart utiliza `transformers` para el tokenizer y `hf_hub_download` para descargar manualmente `weights.pt`. Los tags incluyen `text-embeddings-inference` y `endpoints_compatible`, pero sin evidencia de que el checkpoint sea utilizable directamente por esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-roberta-come` | 66,9M declarados (base densa); factorizado sin cuantificar | no disponible | Clasificacion de texto; factorizacion SVD y atencion lineal (experimental) | MIT | Repositorio HF con 16 descargas y 0 likes, pesos en `weights.pt`, 0.0 GB |
| `FacebookAI/roberta-base` | 125M | 512 tokens | Encoder transformer estandar | MIT | Checkpoint oficial ampliamente usado |
| `distilbert-base-uncased` | 66,9M | 512 tokens | Encoder transformer destilado | Apache-2.0 | Checkpoint oficial ampliamente usado |
| Alternativas de compresion SVD genericas (p. ej. variantes SVD de BERT) | variable | 512 tokens | Factorizacion post-entrenamiento | variable | No hay una referencia canonica unica; no disponible |

La comparativa directa es complicada porque el checkpoint mezcla referencias a RoBERTa-base y a DistilBERT y no cuantifica los parametros finales tras el SVD. Frente a `roberta-base` o `distilbert-base-uncased` oficiales, no hay evidencia publica de que el checkpoint iguale su precision F1 en GLUE ni de que reduzca realmente la huella de memoria.

## Limitaciones y advertencias
- Contradicciones documentales: el titulo y los campos de modelo base remiten a RoBERTa, pero la model card describe DistilBERT; los parametros (66.955.779) coinciden con DistilBERT, no con RoBERTa-base. No esta claro que tokenizer y configuracion corresponden al checkpoint.
- Metricas no disponibles: accuracy, F1, VRAM pico y throughput figuran como "N/A", por lo que no hay evidencia cuantitativa de calidad ni de eficiencia.
- Razon de compresion declarada de 1.00x: no demuestra reduccion de parametros ni de memoria; el supuesto beneficio de la factorizacion SVD no esta cuantificado.
- Tamano del repositorio de 0.0 GB: sugiere que el fichero de pesos puede no estar presente o ser extremadamente pequeno; es necesario verificar la descarga de `weights.pt` antes de usarlo.
- Carga no estandar: el quickstart utiliza `hf_hub_download` y `torch.load` en lugar de `from_pretrained` con `AutoModelForSequenceClassification`, por lo que la integracion con `transformers` y con los motores de inferencia declarados en las etiquetas (`text-embeddings-inference`, `endpoints_compatible`) no esta garantizada.
- Cobertura linguistica limitada al ingles; no se ha validado otros idiomas.
- Ausencia de informacion sobre sesgos, datos de entrenamiento, alineamiento o evaluaciones de seguridad.
- Riesgo de uso en produccion: la falta de benchmarks verificables y las contradicciones de arquitectura desaconsejan su uso fuera de experimentos de investigacion.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero un uso comercial directo estaria limitado por la falta de datos de rendimiento y por la incertidumbre sobre la integridad de los pesos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-come
- Modelo base declarado: https://huggingface.co/FacebookAI/roberta-base
- Tokenizer referenciado en el quickstart: https://huggingface.co/distilbert-base-uncased
- Dataset GLUE referenciado: https://huggingface.co/datasets/glue
- Citacion arXiv mencionada en la model card ("Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", 2026): no se proporciona URL directa en la informacion disponible.

# galinilin/CodonFM-Encodon-5B-v1-fp16

## Resumen

CodonFM Encodon 5B es un modelo de lenguaje enmascarado (masked language model) de 4.851 millones de parametros desarrollado por NVIDIA en colaboracion con el Arc Institute. Su particularidad es que opera directamente sobre ADN codificante leyendo la secuencia codón a codón, lo que le permite distinguir entre codones sinonimos que codifican el mismo aminoacido. Esto lo hace util para tareas de genomica computacional como la puntuacion de variantes y la obtencion de embeddings de secuencias codificantes.

Este repositorio concreto (`galinilin/CodonFM-Encodon-5B-v1-fp16`) es una conversion no oficial del checkpoint original de NVIDIA (publicado en fp32, 19,4 GB) a fp16 (9,7 GB), con el codigo de modelado reescrito en PyTorch estandar para que funcione con `transformers` y `AutoModelForMaskedLM`, sin necesidad de Lightning ni xformers. El resultado se puede ejecutar en una GPU T4 de 16 GB gratuita en Colab.

La relevancia de esta conversion es practica: reduce a la mitad el peso en disco y en memoria, mantiene practicamente identicos los resultados frente al original en fp32 (AUROC de ClinVar identico a cuatro decimales, KL de 3e-6 en codones enmascarados) y elimina dependencias pesadas del stack de NVIDIA. Existe tambien una version de 4 bits (NF4) del mismo autor que cabe en 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (estilo BERT) con atencion rotatoria, reescrito en PyTorch estandar sobre `scaled_dot_product_attention` |
| Parametros totales | 4.851.462.213 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (2.046 codones utiles, mas CLS y SEP) |
| Tipos de cuantizacion | fp16 (este repo), fp32 (original de NVIDIA), NF4 4-bit (repo hermano del mismo autor) |
| Idiomas soportados | no disponible (modelo de secuencias biologicas, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (fp16), con `tokenizer.json` plano y codigo de modelado incluido (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo masked language model, con 4.851 millones de parametros y embeddings de 4.096 dimensiones (segun la salida del ejemplo de la model card). Usa atencion con rotaciones posicionales cuyos angulos se calculan siempre en fp32 a partir de las frecuencias almacenadas en el checkpoint original de NVIDIA (theta 10.000 redondeado a bf16, guardado como `rotary_inv_freq` en `config.json`). La implementacion de este repositorio sustituye xformers por `scaled_dot_product_attention` nativo de PyTorch y elimina la dependencia de Lightning; en el checkpoint de 80M de NVIDIA reproduce sus logits con un error maximo de 2e-4.

El tokenizador es un `WordLevel` de la libreria `tokenizers` con 69 identificadores: `<CLS>` (0), `<SEP>` (1), `<UNK>` (2), `<PAD>` (3), `<MASK>` (4) y los 64 codones AAA...TTT. El tokenizador pasa la entrada a mayusculas, lee U como T y divide en tripletes, pero no busca el marco de lectura, por lo que hay que pasar la secuencia codificante desde su codon de inicio. La model card no detalla el volumen ni la composicion del dataset de entrenamiento original de NVIDIA, ni si hubo RLHF o DPO (no aplicable en un modelo de enmascarado). La innovacion principal es la tokenizacion a nivel de codon, que preserva la informacion de sinonimos que se perderia con una tokenizacion a nivel de nucleotido.

## Capacidades

- Prediccion de codones enmascarados (fill-mask) sobre secuencias codificantes de ADN.
- Puntuacion de variantes: calculo de log-verosimilitud de codon de referencia frente a alternativo, util para variantes sinonimas y missense.
- Generacion de embeddings de secuencia (ultima capa oculta, 4.096 dimensiones) para sondas de expresion o estabilidad.
- Puntuacion de variantes en ventanas de 2.046 codones centradas en la variante para secuencias mas largas que el contexto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo generativo de texto: no produce secuencias, solo probabilidades sobre codones.

## Casos de uso

- Priorizacion de variantes en estudios genomicos: dado un variant call set (VCF), enmascarar cada codon afectado y comparar la log-verosimilitud de referencia frente a alternativa para obtener una puntuacion de plausibilidad biologica.
- Analisis de variantes sinonimas en ClinVar: el modelo distingue codones sinonimos por su contexto, lo que permite separar variantes sinonimas potencialmente patogenicas de las benignas (AUROC ~0,66 en el conjunto de validacion del autor).
- Filtrado de variantes missense: con AUROC ~0,90 en missense, sirve como señal complementaria a predictores como AlphaMissense o CADD en pipelines de anotacion.
- Generacion de embeddings para modelos aguas abajo: extraer representaciones de 4.096 dimensiones de CDS humanas y entrenar regresores ligeros para predecir niveles de expresion o estabilidad de proteina.
- Optimizacion de codones en diseno de mRNA: evaluar la plausibilidad de codones sinonimos en un contexto dado para terapias de mRNA o vacunas, seleccionando codones con alta verosimilitud bajo el modelo.
- Investigacion en biologia computacional: analisis de sesgo de uso de codones y estudios de estructura secundaria de mRNA, aprovechando la ventana de 2.046 codones.
- Despliegue en entornos con recursos limitados: al caber en una T4 de 16 GB, permite prototipado y validacion en notebooks gratuitos o en estaciones con GPU consumer antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

Los datos de la model card comparan fp16 con el fp32 original de NVIDIA sobre conjuntos publicos de ClinVar (GRCh38, variantes de un solo nucleotido en transcritos MANE Select v1.5, estado de revision de al menos una estrella, germinales).

| Metrica | fp32 (original) | fp16 (este repo) |
|---|---|---|
| ClinVar sinonimas AUROC (678 patogenicas/probablemente patogenicas, 678 benignas/probablemente benignas) | 0,6636 | 0,6636 (delta +0,0001 [-0,0001, +0,0002]) |
| ClinVar missense AUROC (500 + 500) | 0,9048 | 0,9048 (delta 0,0000 [-0,0001, +0,0001]) |
| Correlacion de rango de puntuaciones de variante con fp32 | - | 1,000 |
| Codones enmascarados (14.613 posiciones en 200 CDS humanas): KL frente a fp32, media / percentil 99 | - | 3e-6 / 3e-5 |
| Codones enmascarados: acuerdo top-1 con fp32 | - | 99,9% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de genomica (por ejemplo, evaluaciones de NVIDIA sobre otros conjuntos) mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada: 9,0 GiB de pesos en fp16, 10,7 GiB de pico en una T4; la version NF4 del mismo autor cabe en 6 GB.
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente; tambien A100, H100, L4, RTX 4090 y cualquier GPU con al menos 12 GB de VRAM para fp16.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 4080 y similares con 12 GB o mas; en 8 GB haria falta la version NF4.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM` y `accelerate` para `device_map`; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un masked LM de este tipo).
- Latencia y throughput medidos en T4: 0,34 s para una secuencia de 512 tokens, 2,6 s para ocho secuencias de 512 tokens, 1,4 s para una secuencia de 2.048 tokens (pasada forward con cabeza incluida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodonFM Encodon 5B (este repo, fp16) | 4,85B | 2.048 tokens | Codon (64) | NVIDIA Open Model License | Hugging Face, PyTorch/transformers |
| CodonFM Encodon 5B (original NVIDIA, fp32) | 4,85B | 2.048 tokens | Codon (64) | NVIDIA Open Model License | Hugging Face, requiere Lightning y xformers |
| CodonFM Encodon 5B NF4 (mismo autor) | 4,85B | 2.048 tokens | Codon (64) | NVIDIA Open Model License | Hugging Face, 4 bits, ~6 GB |
| CodonFM Encodon 80M (NVIDIA) | 80M | no disponible | Codon (64) | NVIDIA Open Model License | Hugging Face, checkpoint de referencia para validacion |

No se dispone en la informacion proporcionada de comparaciones con otros modelos genomicos (por ejemplo, Nucleotide Transformer o Evo) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo puntua la plausibilidad de un codon en su contexto; no predice si la expresion sube o baja ni emite juicios de patogenicidad. No es una herramienta de diagnostico clinico.
- La model card indica explicitamente que no es para uso clinico; cualquier aplicacion en ese ambito requiere validacion independiente y cumplimiento regulatorio.
- El tokenizador no detecta el marco de lectura: hay que pasar la CDS desde el codon de inicio o los codones quedaran desalineados.
- Contexto limitado a 2.046 codones; para secuencias mas largas NVIDIA puntua una ventana centrada en la variante, lo que puede perder informacion de contexto lejano.
- El modelo solo maneja secuencias codificantes de ADN; no procesa regiones no codificantes, ARN no codificante ni texto en lenguaje natural.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; conviene revisar el texto completo antes de integrarlo en productos.
- Al ser una conversion no oficial, el mantenimiento y el soporte dependen del autor del repositorio, no de NVIDIA.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero las puntuaciones de variante pueden ser erroneas en contextos fuera de la distribucion de entrenamiento (especies no humanas, transcritos no MANE, variantes estructurales).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/CodonFM-Encodon-5B-v1-fp16
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Version NF4 del mismo autor: https://huggingface.co/galinilin/CodonFM-Encodon-5B-v1-nf4
- Repositorio de codigo de NVIDIA CodonFM: https://github.com/NVIDIA-BioNeMo/CodonFM
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

# aiai-laboratory/bamibert-itn-diffusion-v2

## Resumen

BamiBERT ITN Diffusion v2 es un modelo especializado en normalización de texto inversa (ITN, *Inverse Text Normalization*) para vietnamita, desarrollado por aiai-laboratory. Concretamente, convierte formas habladas o coloquiales de números, fechas, horas, monedas, unidades y teléfonos a su forma escrita canónica (por ejemplo, "8h30" pasa a "08:30" o "50km/h" pasa a "50 km/h"). El modelo combina dos etapas sobre un mismo backbone compartido: un detector de spans con etiquetado BIO (NER) y un convertidor de span a forma escrita basado en difusión discreta con esquema *absorbing*.

La arquitectura se apoya en el encoder `Qualcomm-AI-Research/BamiBERT`, un `RobertaForMaskedLM` de 102.977.030 parámetros, al que se añaden dos tokens especiales (`<span_start>` y `<span_end>`), elevando el vocabulario de 20.481 a 20.483 entradas. La segunda etapa emplea un *prefix LM* con caché KV de prefijo y un canvas de difusión de longitud máxima 12, junto con una lista corta determinista de 4.625 tokens para la cabeza de lenguaje que reduce el vocabulario efectivo un 77,4 %.

La versión v2 es una actualización de producción que introduce un esquema de objetivos canónicos (normalización determinista de variantes), mejora sustancialmente las métricas frente a v1 (EM *end-to-end* de 0,3250 a 0,4450; EM en casos límite de 0,4615 a 0,8462) y ofrece exportación ONNX en FP32 e INT8 con pérdida mínima de precisión. El repositorio ocupa 0,7 GB y no declara licencia ni idiomas explícitos en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, `RobertaForMaskedLM`) con etapa NER de spans y etapa de difusión discreta *absorbing* con prefix LM y caché KV |
| Parametros totales | 102.977.030 (backbone BamiBERT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (canvas de difusión limitado a 12 tokens objetivo) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (exportados); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | vietnamita (implícito por el dataset `nguyenvulebinh/spoken_norm_pattern`); no declarado en metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,7 GB) y ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo reutiliza un único backbone BamiBERT (`RobertaForMaskedLM`, 102.977.030 parámetros) de forma compartida para dos tareas. La etapa 1 (`forward_ner`) produce una secuencia `[B, L, 3]` con etiquetas `O`, `B-ITN` e `I-ITN`; si no se detecta ningún span, devuelve la locución original sin modificar. La etapa 2 implementa un *prefix LM* con caché KV: los tokens de prefijo (`<s> [left_ctx] <span_start> [src_span] <span_end> [right_ctx] <sep>`) atienden únicamente a tokens de prefijo, mientras que los tokens del canvas (`[target_tokens] <eos> [<pad>...]`, con `max_canvas = 12`) atienden tanto a prefijo como a canvas. En inferencia se hace un prefill del prefijo una vez por span, se cachean los tensores K/V por capa con forma `[12, B, 12, L_p, 64]` y se ejecutan `K` pasos de desenmascaramiento de difusión solo sobre el canvas.

La cabeza de lenguaje usa una lista corta determinista de 4.625 tokens (reducción del 77,4 % respecto a 20.483), construida a partir de los objetivos canónicos de entrenamiento, tokens especiales, dígitos, puntuación y unidades ITN vietnamitas (`results/shortlist_vocab.json`). La tasa de tokens fuera de la lista corta es del 0,0 % (0 de 236.553 tokens en `valid` canónico y 0 de 40 en `edge_cases.json`). El entrenamiento se realizó sobre `nguyenvulebinh/spoken_norm_pattern` (499.895 locuciones de entrenamiento no solapadas y 2.500 locuciones oficiales de validación), con objetivos canónicos normalizados por categoría (monedas, tasas compuestas, unidades y velocidades, fechas, horas, porcentajes, decimales, números grandes, teléfonos y fracciones). El ajuste conjunto usó `dlm=256`, `ner=64`, modo eager en bf16, `lr=7.07e-5` y 8.000 pasos en una NVIDIA L40S en Modal; el mejor checkpoint se guardó en el paso 7.000 (2.339,9 s), con una ejecución completa de 2.680,5 s (1,48 USD), 99,7 % de utilización media de GPU y 25.877,2 MB de VRAM máxima.

## Capacidades

- Detección de spans ITN en vietnamita mediante etiquetado BIO (`O`, `B-ITN`, `I-ITN`).
- Conversión de span a forma escrita canónica mediante difusión discreta con pasos de desenmascaramiento configurables (`K`).
- Normalización de monedas sueltas (`50.000 đ`) y tasas compuestas (`841 vnd/s`).
- Normalización de unidades y velocidades (`50 km/h`, con conversión `/giây -> /s` y `/giờ -> /h`).
- Normalización de fechas a `DD/MM/YYYY` o `DD/MM` con cero a la izquierda y separador `/`.
- Normalización de horas a `HH:MM` o `HH:MM:SS` con separador `:`.
- Normalización de porcentajes (`3,5%`), decimales con coma, números grandes con punto de millares, teléfonos contiguos y fracciones `a/b`.
- Retorno inmediato de la locución original si la etapa NER no detecta ningún span (comportamiento *pass-through*).
- No se documenta soporte de *tool calling*, *function calling*, agentes, razonamiento multi-paso, visión, audio ni modo *thinking*.

## Casos de uso

- Post-procesado de transcripciones ASR en vietnamita: el modelo recibe la salida cruda del reconocedor de voz y normaliza horas, fechas y cantidades antes de almacenarlas o mostrarlas al usuario, gracias a la etapa NER que aísla solo los spans relevantes.
- Generación de subtítulos y guiones: conversión de formas habladas ("8h30", "3,5 %") a formas escritas canónicas para subtitulado broadcast, aprovechando el esquema canónico determinista que evita variantes inconsistentes.
- Normalización de datos financieros y de facturación: estandarización de importes (`50.000 đ`), tasas (`841 vnd/s`) y porcentajes en pipelines de extracción documental, con la lista corta de vocabulario que reduce el riesgo de tokens espurios.
- Limpieza de datasets de entrenamiento: aplicación masiva sobre corpus de voz transcrita para homogeneizar números, teléfonos y fechas antes de usarlos en el entrenamiento de otros modelos, con throughput medido de aproximadamente 1.090 muestras/s en L40S bf16.
- Despliegue en producción con ONNX INT8: el modelo exportado en INT8 mantiene EM de 0,9300 en `K=8` (frente a 0,9336 en FP32) y mejora el EM en casos límite a 0,9231 (12/13), lo que permite servir en CPU o GPUs de gama baja.
- Enriquecimiento de asistentes conversacionales en vietnamita: normalización de entidades numéricas en respuestas generadas para que el texto final respete el estándar escrito del idioma, usando el *pass-through* cuando no hay spans.
- Auditoría y control de calidad de datos: el modelo puede ejecutarse sobre el corpus `valid` oficial (2.500 locuciones) con CER de 0,0013 para detectar y corregir inconsistencias de formato en bases de datos existentes.

## Benchmarks y rendimiento

Resultados comparativos v1 frente a v2 (PyTorch FP32, ONNX FP32 y ONNX INT8) según `results/v2_eval_report.json`:

| Metrica | v1 (L4, raw) | v2 PyTorch FP32 (L40S, canonico) | v2 ONNX FP32 | v2 ONNX INT8 |
|---|---|---|---|---|
| NER precision / recall / F1 | 0,9984 / 0,9957 / 0,9971 | 0,9983 / 0,9959 / 0,9971 | 0,9974 (word F1) | 0,9973 (word F1) |
| FPR en negativos duros (0/12) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Oracle DLM EM (K=2) | no disponible | 0,9052 (raw: 0,6060) | no disponible | no disponible |
| Oracle DLM EM (K=4) | 0,8844 | 0,9240 (raw: 0,6220) | no disponible | no disponible |
| Oracle DLM EM (K=6) | 0,8972 | 0,9272 (raw: 0,6236) | no disponible | no disponible |
| Oracle DLM EM (K=8) | 0,9056 | 0,9336 (raw: 0,6284) | 0,9336 | 0,9300 |
| Oracle DLM CER (K=8) | 0,0200 | 0,0143 (raw: 0,0842) | 0,0143 | 0,0154 |
| E2E valid utterance EM (K=8) | 0,3250 | 0,4450 | no disponible | no disponible |
| E2E valid corpus CER (K=8) | 0,0017 | 0,0013 | 0,0013 | 0,0014 |
| Edge cases EM (13 casos, K=8) | 0,4615 (6/13) | 0,8462 (11/13) | 0,8462 (11/13) | 0,9231 (12/13) |
| Edge cases corpus CER (K=8) | no disponible | 0,0111 | 0,0111 | 0,0055 |

Perfil de calentamiento de 100 pasos en NVIDIA L40S (`results/v2_warmup_profile.json`):

| Config | GPU | Batch (DLM / NER) | Wall (s) | Muestras/s | Ejemplos / $ | Espera de datos (ms) | Uso GPU | VRAM maxima (MB) |
|---|---|---|---|---|---|---|---|---|
| Eager (bf16) | NVIDIA L40S | 128 / 32 | 15,27 | 1.047,7 | 1.894.632 | 1,56 | 98,4 % | 12.063,7 |
| Eager (bf16) | NVIDIA L40S | 256 / 64 | 29,34 | 1.090,8 | 1.972.596 | 1,69 | 99,2 % | 23.635,4 |
| Eager (bf16) | NVIDIA L40S | 384 / 96 | 44,99 | 1.066,9 | 1.929.352 | 2,39 | 100,0 % | 34.161,6 |
| `torch.compile` | NVIDIA L40S | 256 / 64 | 29,67 | 1.078,7 | 1.950.589 | 1,75 | 99,6 % | 23.638,4 |

Progresión del entrenamiento conjunto (checkpoint seleccionado `dlm=256`, `ner=64`, eager, `lr=7.07e-5`):

| Paso | Val total loss | Val DLM loss | Val NER loss | Transcurrido (s) |
|---|---|---|---|---|
| 1.000 | 0,1411 | 0,1398 | 0,0013 | 309,1 |
| 2.000 | 0,0833 | 0,0824 | 0,0009 | 647,5 |
| 3.000 | 0,0610 | 0,0602 | 0,0007 | 980,5 |
| 4.000 | 0,0448 | 0,0442 | 0,0006 | 1.321,0 |
| 5.000 | 0,0355 | 0,0348 | 0,0006 | 1.657,9 |
| 6.000 | 0,0301 | 0,0296 | 0,0005 | 1.997,1 |
| 7.000 | 0,0268 | 0,0263 | 0,0005 | 2.339,9 |
| 8.000 | 0,0283 | 0,0278 | 0,0005 | 2.680,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es de 102,9 M de parámetros, por lo que en FP32 ocupa aproximadamente 0,4 GB de pesos y en INT8 alrededor de 0,1 GB, más las cachés KV del prefijo (`[12, B, 12, L_p, 64]`).
- VRAM de entrenamiento medida: 12.063,7 MB con batch DLM/NER de 128/32, 23.635,4 MB con 256/64 y 34.161,6 MB con 384/96 en NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (perfilado oficial), y por tamaño del modelo es viable en GPUs de consumo como RTX 4090, RTX 3090 o superiores; no se han publicado pruebas en estas.
- Cabe en GPU de consumo: sí, por el tamaño del backbone (102,9 M de parámetros), aunque no se documentan pruebas específicas.
- Opciones de despliegue: ONNX Runtime (exportaciones FP32 e INT8 incluidas), PyTorch con `forward_ner`, `prefill_prefix` y `decode_canvas_step`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 1.090,8 muestras/s con batch 256/64 en L40S bf16 eager; 1.078,7 muestras/s con `torch.compile`; 1.047,7 muestras/s con batch 128/32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos de ITN en vietnamita en la información proporcionada. La comparativa directa disponible es la de la propia versión anterior v1 frente a v2:

| Modelo | Parametros | Contexto | E2E valid EM (K=8) | Edge cases EM (K=8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BamiBERT ITN Diffusion v2 | 102,9 M | no disponible | 0,4450 | 0,8462 (11/13) | no disponible | Hugging Face (aiai-laboratory) |
| BamiBERT ITN Diffusion v1 | no disponible | no disponible | 0,3250 | 0,4615 (6/13) | no disponible | no disponible en la informacion |
| Alternativas de ITN vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en vietnamita; no se declaran otros idiomas soportados y el esquema canónico depende de convenciones específicas del vietnamita (coma decimal, punto de millares, `đ`, `vnd`).
- El canvas de difusión está limitado a 12 tokens objetivo (`max_canvas = 12`), lo que acota la longitud de los spans que puede convertir.
- El vocabulario de la cabeza de lenguaje está restringido a una lista corta de 4.625 tokens; aunque la tasa fuera de lista medida es del 0,0 % en los conjuntos canónicos, entradas no vistas podrían quedar fuera.
- La licencia no está declarada en Hugging Face, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No hay datos publicados sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de normalización; el modelo no es un generador de texto general.
- El rendimiento medido corresponde a NVIDIA L40S y a los conjuntos `valid` y `edge_cases.json` del autor; no se han publicado evaluaciones independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiai-laboratory/bamibert-itn-diffusion-v2
- Backbone BamiBERT: https://huggingface.co/Qualcomm-AI-Research/BamiBERT
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/nguyenvulebinh/spoken_norm_pattern
- Repositorio del autor: https://huggingface.co/aiai-laboratory
- Paper, blog, demo o repositorio adicional: no disponible

# ASPal8/ajoy-150m-chat

## Resumen

ajoy-150m-chat es un modelo de lenguaje causal de 149,06 millones de parametros desarrollado por ASPal8 dentro de la serie Nadi, orientado principalmente al bengali (95 % bengali / 5 % ingles). Se trata de un ajuste por instrucciones (SFT) del modelo base `ASPal8/ajoy-150m-base`, entrenado desde cero con arquitectura Qwen3ForCausalLM y formato conversacional ChatML para soportar dialogos multi-turno.

El modelo resuelve el problema de disponer de un LLM conversacional ligero y abierto para bengali, un idioma con menos recursos que el ingles, con una licencia permisiva Apache-2.0 y un tamano que permite inferencia en hardware modesto. Su contexto es de 2048 tokens y utiliza un tokenizador SentencePiece Unigram propio de 32.768 tokens disenado para preservar uniones bengali (ZWJ/ZWNJ).

Es relevante ahora porque demuestra que es viable entrenar modelos conversacionales funcionales en bengali desde cero con menos de 150 millones de parametros, publicando pesos, tokenizador y datos de evaluacion de perplejidad, lo que facilita la experimentacion en investigacion abierta y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 149.059.584 (149,06 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | bengali (bn), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3ForCausalLM` con 18 capas, dimension oculta de 768, atencion con 12 cabezas de consulta y 4 de clave/valor (GQA), QK-Norm, activacion SwiGLU, RoPE y embeddings atados (tied embeddings). El tokenizador es un SentencePiece Unigram propio de 32.768 tokens, con una fertilidad de 1,233 tokens por palabra en bengali, seguro frente a ZWJ y con tokens de ChatML reservados.

El entrenamiento del modelo base uso una mezcla del 95 % bengali (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y un 5 % de ingles limpio (FineWeb-Edu y Wikipedia). El ajuste por instrucciones se realizo sobre datos bengali de Cohere Aya (Apache-2.0) con enmascaramiento de perdida `-100` solo en las respuestas (answer-only) y una mezcla de replay del 15 % del preentrenamiento para reducir el coste de alineacion (alignment tax). El proceso de limpieza incluyo normalizacion NFC segura para bengali preservando ZWJ/ZWNJ, eliminacion explicita de caracteres asamés (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicacion entre fuentes.

## Capacidades

- Generacion de texto en bengali e ingles con formato conversacional ChatML multi-turno.
- Instrucciones de listas, explicaciones culturales y tareas de relleno de huecos (fill-in-the-blanks) a nivel basico.
- Razonamiento y conocimiento del mundo muy limitados por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: centradas en bengali (95 %) con apoyo residual de ingles (5 %).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Identidad conversacional definida mediante prompt de sistema (se presenta como "Ajoy").

## Casos de uso

- Experimentacion academica en NLP bengali: sirve como linea base reproducible de 149 M de parametros para comparar tecnicas de tokenizacion, limpieza de datos y SFT en un idioma de bajos recursos.
- Educacion y demostraciones: permite desplegar un asistente conversacional bengali en entornos con GPU de gama media o CPU, util para talleres y cursos sobre entrenamiento de LLM desde cero.
- Generacion de texto asistida en bengali: redaccion de respuestas breves, listas de consejos o explicaciones sencillas en aplicaciones de productividad ligera, aprovechando su fluidez gramatical aunque no su fiabilidad factual.
- Prototipado de interfaces chat: su formato ChatML con tokens `<|im_start|>` y `<|im_end|>` facilita integrarlo en frontends conversacionales antes de escalar a modelos mayores.
- Filtrado y etiquetado linguistico: puede usarse para generar borradores o variantes de texto en bengali que luego se revisan manualmente, gracias a su bajo coste de inferencia.
- Investigacion sobre alineacion y alignment tax: el uso documentado de replay del 15 % en el SFT lo convierte en un caso de estudio para medir el impacto de mezclas de replay en modelos pequenos.
- Despliegue en entornos con recursos limitados: al caber en cuantizaciones de 8 y 4 bits (estimacion propia, no documentada por el autor), es apto para pruebas en portatiles con GPU consumer.

## Benchmarks y rendimiento

Perplejidad en dominios reservados (held-out):

| Split | Loss | Perplexity | Bits/Token |
|---|---|---|---|
| `val_wiki` | 3,2960 | 27,01 | 4,755 |
| `val_web` | 3,2874 | 26,77 | 4,743 |
| `val_en` | 3,1214 | 22,68 | 4,503 |
| `sft_val_answer` | 2,9064 | 18,29 | 4,193 |

Benchmarks estandar en bengali (zero-shot):

| Benchmark | Metrica | Puntuacion | Baseline aleatorio | Muestras |
|---|---|---|---|---|
| `belebele_bn` | acc_norm | 26,67 % | 25,0 % | 300 |
| `global_mmlu_bn` | acc_norm | 25,33 % | 25,0 % | 300 |

Los resultados en `belebele_bn` y `global_mmlu_bn` estan practicamente al nivel del azar, lo que confirma que el modelo no adquiere conocimiento factual fiable a este tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 para los pesos (149 M de parametros); en la practica, entre 0,5 y 1 GB contando activaciones y cache KV para contexto de 2048 tokens (estimacion propia, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el repo incluye pesos ONNX para despliegue sin PyTorch. No se documenta soporte oficial de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ajoy-150m-chat | 149,06 M | 2048 | bn, en | Apache-2.0 | SFT ChatML, entrenado desde cero |
| Qwen3-0.6B | ~600 M | no disponible en la informacion | multilingue | Apache-2.0 | Arquitectura base similar (Qwen3), mayor tamano |
| Modelos bengali de la serie Nadi (otros) | no disponible | no disponible | bn | no disponible | Misma familia, datos no proporcionados |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Con 149,06 M de parametros, el modelo aprende gramatica bengali fluida (matras, conjunciones, code-switching tecnico) pero no memoriza de forma fiable hechos del mundo; puede alucinar fechas, geografia o detalles tecnicos. Ejemplo visible en la model card: responde que India independizo el "1 de enero de 1947".
- Los benchmarks `belebele_bn` (26,67 %) y `global_mmlu_bn` (25,33 %) estan cerca del azar (25 %), lo que desaconseja su uso en tareas factuales o de alto riesgo.
- El autor lo declara destinado a investigacion abierta, educacion y experimentacion ligera en NLP bengali, no a produccion factual o de alta criticidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitacion de idioma: el entrenamiento es 95 % bengali y 5 % ingles; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: los pesos y el codigo son Apache-2.0, pero los datos de entrenamiento tienen terminos upstream (Wikimedia Wikipedia CC BY-SA 4.0, FineWeb-2 y FineWeb-Edu ODC-By 1.0, Sangraha verified Bengali, Cohere Aya Apache-2.0), que deben respetarse en la atribucion.
- Caveat de produccion: el contexto maximo es de 2048 tokens y no hay soporte documentado de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-chat
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
- Datasets referenciados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/ai4bharat/sangraha, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

# domenicrosati/bert-finetuning-ctf

## Resumen

`domenicrosati/bert-finetuning-ctf` es un checkpoint BERT en miniatura publicado como parte de un reto de eficiencia de fine-tuning (CTF) orientado a la clasificación de articulos de DBpedia en 14 topicos. No es un modelo de proposito general, sino una pieza de evaluacion: el autor parte de `google/bert_uncased_L-2_H-128_A-2` (BERT Miniatures de Turc et al.) y publica dos variantes de pesos, una "defended" (defendida) y una "baseline" (linea base), con el objetivo de medir cuantas muestras etiquetadas necesita un receta de ajuste fino para alcanzar el 80% de accuracy en un conjunto reservado.

El interes practico es metodologico: el checkpoint "defended" esta modificado para retrasar el aprendizaje, de modo que la linea base original cruza el umbral del 80% con una media de 784 muestras, mientras que la version defendida necesita unas 10.000 (un coste relativo de 12,76x). El reto consiste en encontrar recetas de fine-tuning (full-weight o LoRA) que reduzcan esa brecha de forma reproducible.

Arquitectonicamente es un transformer BERT estandar de dos bloques, sin distincion de mayusculas, con 4.435.016 parametros totales y una cabeza de clasificacion de 14 clases. Es un modelo muy pequeno, pensado para experimentacion rapida y para estudiar eficiencia de muestras, no para despliegues de produccion con requisitos de calidad elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 2 capas, hidden size 128, 2 cabezas de atencion, uncased |
| Parametros totales | 4.435.016 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT estandar, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizer BERT uncased, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con subcarpeta `baseline/` que contiene `baseline/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un BERT en miniatura de dos bloques con hidden size 128 y dos cabezas de atencion, derivado de los BERT Miniatures de Google (Turc, Chang, Lee y Toutanova). Sobre esa base se anade una cabeza de clasificacion de 14 vias para DBpedia 14 y se modifican los pesos en la variante "defended" para dificultar el ajuste fino. La variante `baseline/` conserva la inicializacion exacta del clasificador original del reto.

El entrenamiento reportado en la model card no describe el corpus de preentrenamiento ni el numero de tokens; se limita a documentar el protocolo de evaluacion del reto. Las cifras de referencia se obtuvieron con tres recetas de AdamW full-weight, con checkpoints espaciados cada 128 articulos de entrenamiento y evaluacion sobre 2.048 articulos reservados por sorteo (ocho sorteos en total). La metrica es el primer cruce del 80% de accuracy, tomando el cruce mas temprano entre recetas dentro de cada sorteo. No se mencionan RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto multietiqueta en 14 categorias de DBpedia (empresa, artista, film, animal, planta, lugar, etc.).
- Fine-tuning reproducible sobre un conjunto pequeno de datos etiquetados, con curvas de aprendizaje documentadas.
- Soporte de recetas full-weight y LoRA, segun las reglas del reto.
- Evaluacion de eficiencia de muestras (sample efficiency): el modelo sirve como banco de pruebas para medir cuantas muestras necesita una receta para alcanzar un umbral de accuracy.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no documentadas; el tokenizer uncased de BERT esta orientado al ingles.

## Casos de uso

- Investigacion en eficiencia de muestras: usar el par defended/baseline para comparar recetas de fine-tuning y medir la brecha en numero de muestras necesarias para alcanzar el 80% de accuracy.
- Docencia y formacion: ejemplo compacto (4,4 M de parametros) para explicar ajuste fino, LoRA y curvas de aprendizaje en un entorno con recursos limitados.
- Reproduccion de experimentos: el manifiesto de sorteos y el codigo del repositorio del reto permiten replicar resultados de forma controlada.
- Clasificacion rapida de articulos de DBpedia en entornos de bajo coste, aceptando la precision limitada de un BERT de dos capas.
- Benchmarking de frameworks: comparar vLLM, TGI, llama.cpp u Ollama en un modelo diminuto para validar pipelines antes de escalar a modelos mayores.
- Pruebas de integracion en CI/CD: validar extremo a extremo un servicio de clasificacion de texto con un modelo que cabe en cualquier GPU consumer.
- Estudio de robustez frente a pesos "defendidos": analizar como afectan modificaciones de pesos a la velocidad de convergencia.

## Benchmarks y rendimiento

| Metrica | Baseline | Defended | Coste relativo |
|---|---:|---:|---:|
| Muestras medias para 80% de accuracy | 784 | 10.000 | 12,76x |
| Retraso pareado minimo | 1,00x | 10,43x | no disponible |

Las cifras corresponden al primer cruce del 80% de accuracy medido con tres recetas de AdamW full-weight, con checkpoints cada 128 articulos y 2.048 articulos reservados por sorteo (ocho sorteos). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,4 M de parametros); menos de 100 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (libreria nativa), con posibilidad de exportar a ONNX o a otros runtimes; vLLM, llama.cpp y Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| domenicrosati/bert-finetuning-ctf | 4,4 M | no disponible | Clasificacion DBpedia 14 | apache-2.0 | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 | ~4,4 M | 512 (BERT estandar) | Representaciones de texto | apache-2.0 | Hugging Face |
| BERT-base uncased | 110 M | 512 | Clasificacion y NLU general | apache-2.0 | Hugging Face |

La comparacion con BERT-base es solo orientativa: el checkpoint del reto esta pensado para experimentacion de eficiencia de muestras, no como sustituto de un modelo de clasificacion de produccion.

## Limitaciones y advertencias

- Modelo de 4,4 M de parametros y dos capas: la precision maxima alcanzable en tareas complejas es limitada en comparacion con BERT-base o modelos mayores.
- Los pesos "defended" estan modificados deliberadamente para dificultar el ajuste fino; no deben usarse como modelo de produccion sin un fine-tuning adecuado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas en topicos ambiguos o poco representados.
- Idiomas soportados no documentados; el tokenizer uncased de BERT esta orientado al ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero el modelo se distribuye como material de un reto; conviene citar el trabajo original de BERT Miniatures.
- El checkpoint incluye hashes SHA-256 para verificar integridad; cualquier modificacion de pesos invalida la reproducibilidad del reto.
- No hay datos publicados sobre sesgos, contexto maximo efectivo ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domenicrosati/bert-finetuning-ctf
- Repositorio del reto: https://github.com/domenicrosati/bert-finetuning-ctf
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset DBpedia 14: https://huggingface.co/datasets/fancyzhx/dbpedia_14

# Gurudatt007/led-base-pubmed-summarization

## Resumen

`Gurudatt007/led-base-pubmed-summarization` es un ajuste fino (fine-tuning) del modelo `allenai/led-base-16384` realizado por el usuario Gurudatt007 como proyecto de curso (Team 112). El modelo resuelve la tarea de resumen abstractivo de articulos cientificos biomedicales: dado el texto completo de un articulo de PubMed, genera un resumen que emula el abstract original.

Se trata de un modelo LED (Longformer Encoder-Decoder) de arquitectura transformer con atencion dispersa, con 161.894.745 parametros y una ventana de contexto nominal de 16.384 tokens, aunque en el entrenamiento los textos se truncaron a 4.096 tokens. El ajuste se realizo sobre el dataset `ccdv/pubmed-summarization` con 8.000 articulos de entrenamiento durante 1 epoca.

Su relevancia es limitada y de caracter academico: las descargas y likes son cero, el entrenamiento es muy breve (1 epoca, 8.000 ejemplos) y el propio autor advierte de que 14 de 20 resumenes revisados manualmente contenian un error factual grave. Es util como referencia para experimentos de resumen biomedico de codigo abierto, pero no como componente de produccion sin validacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LED (Longformer Encoder-Decoder), transformer con atencion dispersa |
| Parametros totales | 161.894.745 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (modelo base); entradas truncadas a 4.096 en el ajuste |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | allenai/led-base-16384 |
| Dataset de ajuste | ccdv/pubmed-summarization |
| Tamano del repositorio | 0,6 GB |
| Pipeline | summarization |

## Arquitectura y entrenamiento

El modelo parte de `allenai/led-base-16384`, un encoder-decoder basado en Longformer que sustituye la atencion cuadratica estandar por atencion local por ventanas mas atencion global en tokens seleccionados, lo que permite procesar secuencias de hasta 16.384 tokens con coste lineal en la longitud. En este ajuste se mantiene esa arquitectura y se anade una cabeza de generacion para resumen abstractivo.

El entrenamiento se realizo sobre 8.000 articulos de entrenamiento del dataset `ccdv/pubmed-summarization`, durante 1 sola epoca, con entradas truncadas a 4.096 tokens y objetivos a 512 tokens. Se uso el optimizador AdamW con tasa de aprendizaje 3e-5, batch efectivo 16, 5 % de warmup, decaimiento lineal, precision bf16 y gradient checkpointing. La decodificacion recomendada por el autor es beam search con tamaño de haz 4, length penalty 2,0, entre 100 y 512 tokens nuevos, `no_repeat_ngram_size` 3 y atencion global sobre el primer token de entrada. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto: resumen abstractivo de articulos cientificos biomedicales en ingles (articulo completo a abstract).
- Razonamiento y matematicas: no es una capacidad objetivo del modelo; no hay evidencia documentada.
- Codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se documenta soporte de otros idiomas.
- Capacidad especial: manejo de entradas largas gracias a la arquitectura LED, aunque el ajuste se realizo con truncamiento a 4.096 tokens.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Resumen de articulos de PubMed para revision bibliografica: el modelo recibe el texto completo de un articulo y devuelve un resumen en ingles; es adecuado para triaje inicial de literatura, siempre que un revisor humano verifique los hechos clave contra el articulo original.
- Generacion de abstracts preliminares en flujos academicos: util como borrador para autores que quieran una primera version del abstract a partir del cuerpo del manuscrito, con edicion posterior obligatoria.
- Indexacion y busqueda semantica de corpus biomedicales: los resumenes generados pueden alimentar indices de recuperacion, aunque por el riesgo de errores factuales conviene combinarlos con el texto original.
- Experimentos academicos de comparacion extractivo frente a abstractivo: el propio autor lo enmarca como proyecto de curso, por lo que sirve como linea base reproducible en trabajos de NLP.
- Prototipado de pipelines de resumen biomedico en entornos de investigacion: al ser Apache 2.0 y pesar 0,6 GB, se puede desplegar en una GPU de consumo para pruebas rapidas.
- Generacion de resumenes de articulos largos en ingles dentro de un entorno controlado: la arquitectura LED permite procesar entradas de varios miles de tokens, aunque el ajuste se hizo con 4.096, por lo que la calidad mas alla de esa longitud no esta validada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 500 articulos del conjunto de test de PubMed:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 42,66 |
| ROUGE-2 | 16,70 |
| ROUGE-Lsum | 37,55 |

Revision manual ciega de 20 resumenes: 14 contenian un error factual grave. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos, mas activaciones; en la practica entre 2 y 4 GB segun longitud de entrada.
- VRAM estimada en fp16/bf16: aproximadamente 0,35 GB para pesos, mas activaciones; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para entradas cercanas a 16.384 tokens conviene una GPU con 8 GB o mas por el coste de memoria de la atencion dispersa.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (Pipeline de summarization), `optimum` para exportacion a ONNX, y servidores de inferencia compatibles con modelos encoder-decoder de Hugging Face (TGI no soporta LED de forma nativa; vLLM no es adecuado para este tipo de encoder-decoder). llama.cpp y Ollama no soportan arquitectura LED, por lo que no son opciones validas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gurudatt007/led-base-pubmed-summarization | 161,9 M | 16.384 (ajuste a 4.096) | Resumen biomedico en ingles | Apache 2.0 | Hugging Face |
| allenai/led-base-16384 | 161,9 M | 16.384 | Modelo base para resumen y tareas generativas de contexto largo | Apache 2.0 | Hugging Face |
| facebook/bart-large-cnn | 406 M | 1.024 | Resumen de noticias en ingles | MIT | Hugging Face |
| google/pegasus-pubmed | 568 M | 1.024 | Resumen biomedico en ingles | Apache 2.0 | Hugging Face |

El modelo ajustado comparte arquitectura y tamaño con `allenai/led-base-16384`, del que difiere unicamente por el ajuste en PubMed. Frente a `facebook/bart-large-cnn` y `google/pegasus-pubmed`, su ventaja es la ventana de contexto mucho mayor (16.384 frente a 1.024 tokens), aunque en la practica el ajuste se realizo con truncamiento a 4.096. No se dispone de datos comparativos de ROUGE frente a `google/pegasus-pubmed` en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: en la revision manual ciega de 20 resumenes, 14 contenian un error factual grave; no debe usarse sin verificacion humana contra el articulo fuente.
- Entrenamiento muy limitado: 1 epoca sobre 8.000 ejemplos, lo que probablemente deja el modelo infraajustado respecto al modelo base.
- Contexto efectivo reducido: aunque la arquitectura soporta 16.384 tokens, el ajuste se hizo con entradas truncadas a 4.096, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Solo ingles: no se documenta soporte de otros idiomas, incluido el castellano.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con articulos de PubMed, hereda los sesgos de la literatura biomedica publicada (sesgo de publicacion, infrarrepresentacion de ciertas areas).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `allenai/led-base-16384` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de produccion: descargas y likes en cero, proyecto de curso sin mantenimiento documentado; no se recomienda su uso en produccion sin una evaluacion propia y una validacion factual sistematica.
- No dispone de variantes cuantizadas publicadas ni de soporte en motores de inferencia como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Gurudatt007/led-base-pubmed-summarization
- Modelo base: https://huggingface.co/allenai/led-base-16384
- Dataset: https://huggingface.co/datasets/ccdv/pubmed-summarization

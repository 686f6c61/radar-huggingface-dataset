# hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF es una distribucion de cuantizacion GGUF de un modelo de lenguaje de aproximadamente 23.572 millones de parametros derivado de la familia Mistral, publicado por el usuario hf92739. No es un modelo entrenado desde cero: es un paquete de pesos comprimidos del modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated, que a su vez presenta dos modificaciones sobre su origen: abliteracion (eliminacion de mecanismos de rechazo para reducir censura en las respuestas) y una variante etiquetada como "Heretic" y "BERT-Abliterated".

El elemento tecnico distintivo es el metodo de cuantizacion: en lugar de aplicar un unico tipo de cuantizacion a todas las capas, utiliza knapquant, una herramienta que asigna a cada tensor un tipo de cuantizacion GGUF (desde IQ2_XXS hasta Q8_0) resolviendo un problema de mochila con un presupuesto de bytes fijo, con el objetivo de minimizar el dano predicho medido en divergencia KL respecto al modelo en precision completa. El resultado publicado ocupa 14 GB en el formato KQ-IQ4_XS, pensado para encajar en GPUs de 16 GB de VRAM.

Es relevante ahora por su enfoque reproducible: los pasos de generacion (cuantizacion por tensor con matriz de importancia, evaluacion de logits y KL, asignacion por mochila, ensamblado) estan documentados y verificables. La publicacion tiene 0 descargas y 0 likes en el momento de la ficha, y no existe informacion de benchmarks, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (inferido de la etiqueta "mistral"; no disponible detalle de capas, atencion o entrenamiento) |
| Parametros totales | 23.572.444.160 (~23,6 B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con asignacion por tensor, desde IQ2_XXS hasta Q8_0; release publicado KQ-IQ4_XS (14 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo imatrix.gguf de 19,1 MB para generar cuantizaciones propias |

## Arquitectura y entrenamiento

El modelo base es una variante de 23,6 B de parametros etiquetada como Mistral, con dos modificaciones declaradas en el nombre: "Heretic" y "Abliterated". La abliteracion es una tecnica de edicion de pesos que identifica y suprime direcciones asociadas a rechazos en el espacio de activaciones, reduciendo la tasa de negativas del modelo sin reentrenar. El repositorio no documenta si hubo reentrenamiento posterior, datos de ajuste fino, RLHF o DPO para este modelo base; tampoco se indica el numero de tokens de entrenamiento ni la composicion del dataset original. La referencia "BERT" en el nombre del modelo base no se explica en la model card disponible.

En cuanto a la cuantizacion, el pipeline de knapquant se describe en cinco pasos: (1) cuantizar cada tensor en todos los tipos disponibles con matriz de importancia y llama-quantize estandar, guardando tipos y estadisticas de error; (2) puntuar el modelo en precision completa sobre un conjunto de evaluacion y guardar los logits; (3) medir la tasa de KL de cada tensor cuantizado frente al modelo completo; (4) generar mapas de asignacion para distintos presupuestos de bytes con un solver de mochila mkcp; (5) ensamblar los tensores en un GGUF segun el mapa elegido. La model card indica explicitamente que no se aplica RCO ni GSQ. Las matrices de importancia se calibraron con los datasets OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext. El metodo declara ser reproducible y sigue la receta publicada por ISTA-DASLab para sus releases GSQ + RCO GGUF (base de datos por tensor, busqueda con presupuesto y ensamblado).

## Capacidades

- Generacion de texto conversacional (el tag del Hub marca la tarea como "conversational").
- Inferencia en formato GGUF ejecutable con llama.cpp y compatible con endpoints (tag "endpoints_compatible").
- Reduccion de rechazos por abliteracion: el modelo base esta editado para suprimir comportamientos de rechazo, aunque no se documenta el grado ni los efectos secundarios.
- Capacidad multilingue: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de vision o audio: no disponibles.
- Capacidad de generar cuantizaciones propias a partir del archivo imatrix.gguf incluido (19,1 MB) usando llama-quantize.

## Casos de uso

- Despliegue en GPU de 16 GB: el release KQ-IQ4_XS ocupa 14 GB, por lo que cabe en tarjetas de 16 GB de VRAM (RTX A4000, RTX 4080, RTX 4060 Ti de 16 GB) con margen limitado para el contexto; util para prototipar un modelo de 24 B en hardware de consumo alto.
- Servicio conversacional local sin censura: la abliteracion reduce rechazos en preguntas sensibilizadas, aprovechando la asignacion por tensor para preservar calidad en capas sensibles dentro de un presupuesto de bytes fijo.
- Generacion creativa y narrativa: la inclusion de SaladTechnologies/fiction-1b como dato de calibracion sugiere un sesgo hacia texto de ficcion; adecuado para continuacion creativa local.
- Evaluacion comparativa de cuantizaciones: el archivo imatrix.gguf y el pipeline documentado permiten reproducir el proceso y generar variantes IQ2_XXS a Q8_0 para estudiar el tradeoff tamano-calidad con KL medida.
- Investigacion sobre abliteracion: permite analizar el impacto de la edicion de pesos en un modelo de 24 B cuantizado frente a su version no editada, con el modelo base disponible en el Hub.
- Despliegue edge con llama.cpp: al ser GGUF compatible con llama.cpp y estar marcado como endpoints_compatible, puede integrarse en servicios que expongan API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad o KL para el release KQ-IQ4_XS, pese a que el metodo menciona medir tasas de KL por tensor durante la construccion.

## Requisitos de hardware

- VRAM estimada: el release KQ-IQ4_XS pesa 14 GB en disco; para inferencia con llama.cpp en GPU se recomienda aproximadamente 15-16 GB de VRAM con contexto moderado, y mas segun la longitud de contexto cargada en KV cache.
- GPU recomendadas: RTX A4000 (16 GB), RTX 4080 (16 GB), RTX 4060 Ti 16 GB para el release publicado; A100 40/80 GB y H100 para cuantizaciones mayores (Q6_K, Q8_0) o contexto largo.
- En GPU de consumo: cabe en tarjetas de 16 GB con el release IQ4_XS; en tarjetas de 12 GB seria necesario reconstruir con un presupuesto de bytes menor usando el imatrix y knapquant (tipos IQ2/IQ3).
- Opciones de despliegue: llama.cpp (formato GGUF nativo, llama-quantize para cuantizar), servidores compatibles con GGUF y endpoints_compatible; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF (este) | ~23,6 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF, 0 descargas |
| hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated (base) | ~23,6 B (mismo) | no disponible | sin benchmarks publicados | no disponible | pesos completos en el Hub |
| Mistral Large / Mistral Small | no aplica | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato. En parametros (~23,6 B) y licencia Apache 2.0, el modelo se situa en la misma categoria que otros LLM densos de la clase 20-25 B cuantizados a 4 bits.

## Limitaciones y advertencias

- Sesgos: no disponibles datos sobre sesgos; la abliteracion puede alterar comportamientos de seguridad y producir respuestas en dominios sensibles sin filtros, lo que exige revision propia antes de produccion.
- Alucinacion: sin evaluaciones publicadas; el proceso de cuantizacion introduce perdida adicional medible en KL, no cuantificada en la model card.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no deben asumirse capacidades concretas.
- Licencia: Apache 2.0 permite uso comercial, pero la model card no documenta las obligaciones ni la licencia del modelo base original; conviene verificar la cadena de licencias antes de usar en productos.
- Trazabilidad: 0 descargas y 0 likes en el Hub, sin pipeline declarado ni evaluaciones independientes; el release es experimental.
- Metodologia: la model card indica que no se aplica RCO ni GSQ, por lo que el impacto de regeneracion de salida de la receta ISTA-DASLab no esta corregido; los resultados de KL por si mismos no miden calidad generativa.
- Hardware: 14 GB de archivo dejan poco margen en GPUs de 16 GB para contextos largos y overhead de runtime.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Repositorio de knapquant: https://github.com/MissingPackage/knapquant
- Archivo imatrix GGUF: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Release KQ-IQ4_XS: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/maginum-cydoms-24b-heretic-kq-iq4_xs.gguf

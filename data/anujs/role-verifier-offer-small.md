# anujs/role-verifier-offer-small

## Resumen

role-verifier-offer-small es un cross-encoder de 142 millones de parámetros desarrollado por el usuario anujs, publicado como release de investigación. Se trata de un fine-tuning del modelo cross-encoder/nli-deberta-v3-small (revisión fa28048) especializado en una tarea muy concreta: decidir si un fragmento de texto marcado dentro de un documento corresponde al rol descrito en lenguaje natural. No es un extractor general, sino un verificador de esquema fijo pensado para cartas de oferta de empleo con 13 campos, incluyendo pares que se confunden con facilidad como empleador frente a agencia de reclutamiento, responsable de contratación frente a firmante, o plazo de aceptación frente a fecha del documento.

El modelo resuelve un problema clásico de los pipelines de extracción de información: los modelos de NER o los extractores generativos tienden a producir falsos positivos cuando un mismo tipo de entidad aparece varias veces con roles distintos. La propuesta del autor es separar la generación de candidatos (mediante GLiNER tipado) de la verificación del rol, delegando esta segunda fase a un cross-encoder pequeño y rápido que además incorpora abstención: si la mejor puntuación no supera un umbral calibrado (0,97 en el pipeline de referencia), el sistema devuelve "sin coincidencia" en lugar de forzar una respuesta.

La relevancia del modelo es doble. Por un lado, demuestra que un cross-encoder de 142M puede reducir drásticamente los falsos positivos en campos ausentes (de 0,661 a 0,080) frente a un baseline de GLiNER, con una latencia mediana de 0,74 segundos por carta en CPU. Por otro, el autor publica una comparación honesta contra LLMs locales de 4 a 9B, reconociendo que estos últimos encuentran más campos y no requieren entrenamiento, lo que sitúa al modelo como un componente especializado y no como un sustituto de un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v2 (fine-tuning de cross-encoder/nli-deberta-v3-small) |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens en la configuracion de referencia (truncation="longest_first") |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision completa) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par de cadenas (descripción del campo y contexto del documento con el candidato marcado entre comillas angulares) y produce dos logits, donde la etiqueta 1 indica que el candidato desempeña el rol descrito. Se construye sobre cross-encoder/nli-deberta-v3-small, un DeBERTa-v2 afinado previamente para inferencia de lenguaje natural, lo que aporta una base de comparación semántica entre premisa y hipótesis. El contexto de entrada ronda los 400 caracteres y se trunca a 256 tokens.

El entrenamiento se realizó exclusivamente con datos sintéticos: 40.000 pares (9.135 positivos) extraídos de 960 cartas de oferta generadas por el generador G1, organizadas en familias de contraste con variantes base, intercambiadas y ausentes. Para cada campo se usaron siete descripciones de entrenamiento disjuntas de las de evaluación, con una similitud Jaccard máxima de 0,67 entre el par más cercano de entrenamiento y evaluación. La configuración fue de 2 épocas, learning rate 3e-5, batch de 16, semilla 0 y entrenamiento en un Apple M5 Pro con MPS durante 1.643 segundos. No se menciona RLHF ni DPO; es un fine-tuning supervisado de clasificación.

La innovación técnica principal no está en la arquitectura sino en el diseño del pipeline: el verificador se combina con un proponente de candidatos tipado (GLiNER2.5) y un umbral de abstención calibrado. El autor reporta que en cartas donde un valor aparece dos veces, el verificador eligió la ocurrencia con rol correcto en 1.854 de 1.854 casos.

## Capacidades

- Verificación de roles: puntúa si un fragmento marcado en un documento corresponde a una descripción de campo dada en lenguaje natural.
- Abstención calibrada: devuelve "sin coincidencia" cuando la mejor puntuación no supera un umbral, lo que reduce falsos positivos en campos ausentes.
- Desambiguación de roles look-alike: distingue pares como empleador frente a agencia de reclutamiento, responsable de contratación frente a firmante, aceptación frente a plazo del documento, y bonus de incorporación frente a ayuda de mudanza.
- Selección entre candidatos del mismo tipo: dado un conjunto de candidatos propuestos por un extractor, elige el que mejor encaja con el rol descrito.
- Clasificación de pares texto-texto: salida de dos logits con probabilidad softmax para la clase positiva.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.
- Integración con pipelines de extracción de información mediante la librería transformers (AutoTokenizer y AutoModelForSequenceClassification).

## Casos de uso

- Extracción estructurada de cartas de oferta de empleo: el modelo actúa como segunda fase de un pipeline donde GLiNER propone candidatos y el verificador decide cuál desempeña cada uno de los 13 campos del esquema, reduciendo los falsos positivos en campos ausentes de 0,661 a 0,080 según las mediciones del autor.
- Desambiguación de entidades en contratos y documentos legales: aunque el modelo no transfiere bien a otros tipos de documento (recall de 0,33 en fechas de CUAD), puede servir como referencia metodológica para construir verificadores específicos de esquema en dominios jurídicos.
- Automatización de procesos de RRHH: en un flujo de incorporación, el modelo puede verificar que la persona firmante es el responsable de contratación y no otra figura, o que la fecha de aceptación no se confunde con la fecha del documento.
- Componente de abstención en sistemas de extracción en producción: cuando la confianza es baja, el sistema puede derivar el documento a revisión humana en lugar de emitir un dato incorrecto, gracias al umbral calibrado.
- Evaluación comparativa de pipelines de extracción: el modelo y su benchmark asociado (role-contrast-bench) permiten medir si un LLM generalista o un extractor especializado es más adecuado para una tarea concreta, separando recall, falsos positivos y latencia.
- Prototipado rápido en CPU: con una latencia mediana de 0,74 segundos por carta en CPU de 4 hilos, el modelo permite iterar sobre esquemas de extracción sin depender de GPU ni de APIs externas.
- Filtrado previo en pipelines con LLM: dado su bajo coste computacional, puede usarse como primera pasada para descartar candidatos claramente incorrectos antes de invocar un LLM más caro, aunque el autor advierte que los LLM locales de 4 a 9B superan al verificador en recall global.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor sobre un test sintético del generador G2 (distinto del G1 usado en entrenamiento), con umbral congelado en calibración:

| Pipeline | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|---|
| GLiNER2.5-base (baseline) | 0,867 | 0,846 | 0,661 | 0,842 |
| Candidatos GLiNER tipados + este verificador | 0,862 | 0,781 | 0,080 | 0,905 |

Comparación con LLMs locales sobre el mismo test (añadida el 2026-12-01):

| Sistema | Recall | Peor descripción | Falsos positivos en ausentes | F1 | p50 / p95 s por carta |
|---|---|---|---|---|---|
| Candidatos tipados + este verificador (CPU) | 0,862 | 0,781 | 0,080 | 0,905 | 0,74 / 3,63 |
| qwen3.5:9b, extracción de carta completa (Ollama, GPU) | 0,960 | 0,937 | 0,185 | 0,953 | 8,27 / 10,38 |
| gemma4:e4b, extracción de carta completa | 0,929 | 0,891 | 0,390 | 0,909 | 3,58 / 4,30 |
| ministral-3:8b, elección entre los mismos candidatos | 0,813 | 0,782 | 0,186 | 0,846 | 7,09 / 20,60 |

En cartas donde un valor aparece dos veces, el verificador eligió la ocurrencia con rol correcto en 1.854 de 1.854 casos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 141,9M de parámetros; en fp32 ocupa aproximadamente 0,57 GB de pesos, y en fp16 alrededor de 0,28 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o RTX 3060 ejecutan el modelo sin problema. También funciona en CPU, que es el escenario medido por el autor.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU con 4 hilos.
- Opciones de despliegue: transformers (AutoTokenizer y AutoModelForSequenceClassification), con posibilidad de exportación a ONNX no documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: p50 de 0,74 s y p95 de 3,63 s por carta en CPU con 4 hilos, incluyendo el proponente tipado de candidatos. No se reporta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-verifier-offer-small | 141,9M | 256 tokens | Verificación de roles en cartas de oferta | Apache 2.0 | Hugging Face |
| cross-encoder/nli-deberta-v3-small (base) | ~141M | 512 tokens (típico en NLI) | Inferencia de lenguaje natural general | Apache 2.0 | Hugging Face |
| GLiNER2.5-base | no disponible en la información | no disponible | Extracción de entidades zero-shot | no disponible | Hugging Face |
| qwen3.5:9b | ~9B | no disponible | LLM generativo local | no disponible | Ollama |

La comparación con LLMs locales del propio autor muestra que qwen3.5:9b supera al verificador en recall (0,960 frente a 0,862) y F1 (0,953 frente a 0,905), pero con peor tasa de falsos positivos en campos ausentes (0,185 frente a 0,080) y mayor latencia (8,27 s frente a 0,74 s de mediana). Frente a ministral-3:8b, que elige entre los mismos candidatos, el verificador gana en F1 (0,905 frente a 0,846) y en latencia.

## Limitaciones y advertencias

- No transfiere a campos no vistos: al dejar un par de campos fuera del entrenamiento, el recall de ese par cayó a aproximadamente 0,2.
- Degrada con estilos de escritura nuevos: en un conjunto piloto con estilo diferente, el recall fue de 0,46, con una tasa baja de falsos positivos de 0,019.
- No transfiere a otros tipos de documento: en fechas de contratos CUAD, el recall fue de 0,33.
- Entrenado únicamente con datos sintéticos: no hay evaluación sobre cartas de oferta reales.
- Latencia en CPU: p95 de 3,6 segundos por carta con el proponente tipado y 4 hilos, lo que puede ser limitante en procesamiento por lotes de gran volumen.
- Solo inglés: no cubre otros idiomas.
- Uso restringido a esquema fijo: debe emplearse como componente específico de esquema, no como extractor general que sigue descripciones arbitrarias.
- Riesgo de alucinación bajo en la tarea de clasificación, pero el pipeline completo depende de la calidad del proponente de candidatos; si GLiNER no propone el candidato correcto, el verificador no puede recuperarlo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios reales.
- Los resultados de benchmarks son mediciones locales del autor, no evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-verifier-offer-small
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Dataset de entrenamiento: https://huggingface.co/datasets/anujs/role-contrast-offer-letters
- Informe completo: https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/REPORT.md
- Repositorio del pipeline: https://github.com/asadani/nlu-regex
- Benchmark role-contrast-bench: https://github.com/asadani/role-contrast-bench

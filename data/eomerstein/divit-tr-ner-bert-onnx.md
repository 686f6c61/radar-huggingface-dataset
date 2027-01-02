# eomerstein/divit-tr-ner-bert-onnx

## Resumen

Divit Türkçe Kurgu Varlık Tanıma es un modelo de reconocimiento de entidades nombradas (NER) en turco, especializado en textos de ficción, desarrollado por el usuario eomerstein. Se basa en `dbmdz/bert-base-turkish-cased` (BERT base en turco con cased) y se ha afinado para detectar seis categorías de entidades propias de la narrativa: personajes, lugares, facciones, objetos, eventos y reglas.

El modelo se distribuye como ONNX con cuantización dinámica INT8 (per-channel), lo que reduce el tamaño del repositorio a 0,1 GB (106,1 MB) y permite inferencia offline en CPU o en navegador mediante transformers.js y onnxruntime. Su contexto de 512 tokens, típico de BERT, lo orienta a extracción de entidades sobre oraciones o párrafos.

Es relevante porque cubre un nicho poco atendido: NER aplicado a literatura y narrativa fantástica en turco, con etiquetas específicas como `FACTION` o `RULE` que los modelos NER genéricos no suelen incluir. El autor reporta un Macro F1 de 90,82% y un Micro F1 de 91,89% sobre un conjunto de test bloqueado de 280 oraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) con cabeza de token classification (BIO) |
| Parametros totales | No disponible (base BERT base, del orden de ~110M, no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (derivada de BERT base; el autor no lo especifica) |
| Tipos de cuantizacion | INT8 dinamico (QInt8, per-channel) sobre ONNX opset 17 |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8), compatible con onnxruntime y transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT base entrenado en turco con distinción de mayúsculas, y se afina para token classification con esquema BIO sobre seis etiquetas: `CHARACTER`, `PLACE`, `FACTION`, `OBJECT`, `EVENT` y `RULE`. El proceso de cuantización pasa de FP32 a ONNX opset 17 y aplica `onnxruntime.quantization.quantize_dynamic` con QInt8 per-channel, obteniendo un artefacto de 106,1 MB.

El conjunto de entrenamiento consta de 1.115 oraciones (518 procedentes de literatura turca de dominio público y 597 de ficción o sintéticas), más 115 ejemplos contrastivos, con limpieza de fugas para garantizar cero solapamiento con el conjunto de test bloqueado. El conjunto de validación (`dev`) tiene 123 oraciones y se usó para parada temprana. No se menciona el uso de RLHF ni DPO, coherente con una tarea discriminativa de etiquetado.

## Capacidades

- Extracción de entidades nombradas en turco con seis tipos: personajes (`CHARACTER`), lugares (`PLACE`), facciones (`FACTION`), objetos (`OBJECT`), eventos (`EVENT`) y reglas (`RULE`).
- Diseñado específicamente para texto de ficción: novela, relato y narrativa fantástica.
- Etiquetado con esquema BIO por token.
- Inferencia offline en CPU y en navegador mediante ONNX Runtime y transformers.js.
- Modelo compacto (106,1 MB en INT8), apto para despliegue ligero.
- No dispone de capacidad de generación de texto, tool calling, agentes ni visión; es un modelo puramente discriminativo de clasificación de tokens.

## Casos de uso

- Indexación de personajes y lugares en bibliotecas digitales de novela turca: procesar corpus de ficción con el modelo para construir grafos de entidades y facilitar búsquedas por personaje o escenario.
- Análisis de worldbuilding en narrativa fantástica: extraer automáticamente facciones, objetos mágicos, eventos y reglas de mundo para fichas de ambientación.
- Herramientas de escritura asistida en navegador: integrar el ONNX con transformers.js para resaltar entidades en tiempo real en el editor del autor sin enviar datos a la nube.
- Enriquecimiento de resúmenes y sinopsis: alimentar un pipeline que detecte personajes y eventos clave en sinopsis de novelas para catalogación editorial.
- Investigación en humanidades digitales turcas: medir la presencia y evolución de entidades (por ejemplo, facciones o eventos) en corpus literarios de dominio público.
- Preprocesado para sistemas de preguntas y respuestas sobre obras literarias: identificar entidades antes de recuperar pasajes relevantes mediante RAG.
- Detección de marcas narrativas en estudios de estilo: analizar la distribución de tipos de entidad por capítulo o autor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test bloqueado (`gold.jsonl`) de 280 oraciones: 140 de literatura turca clásica de dominio público no vista y 140 de ficción moderna o fantástica no vista.

| Metrica | Valor (INT8 ONNX, 106,1 MB) |
|---|---:|
| Macro F1 | 90,82% |
| Micro F1 | 91,89% |
| F1 `CHARACTER` | 94,06% |
| F1 `PLACE` | 89,16% |
| F1 `FACTION` | 88,61% |
| F1 `OBJECT` | 86,21% |
| F1 `EVENT` | 96,30% |
| F1 `RULE` | 90,57% |

No se han publicado comparativas cuantitativas frente a otros modelos NER en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo en INT8 ocupa 106,1 MB, por lo que la huella de memoria es mínima y cabe con holgura en CPU o GPU de gama baja.
- GPU recomendadas: no disponibles en la información del modelo; el autor destaca la inferencia en CPU local y en navegador con ONNX Runtime y transformers.js, sin mencionar GPUs concretas.
- Cabe en consumer GPU: sí, por tamaño; el caso principal es incluso ejecución en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (onnxruntime), transformers.js; no se indican compatibilidades con vLLM, llama.cpp, Ollama ni TGI (no aplicables usualmente a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eomerstein/divit-tr-ner-bert-onnx | No disponible (base BERT base) | No disponible | NER específico de ficción en turco, 6 etiquetas, INT8 ONNX | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | No disponible | No disponible | Modelo base BERT en turco, no afinado a NER | MIT | Hugging Face |
| Modelos NER genéricos en turco (p. ej. XLM-R/berturk ajustados a NER estándar) | Variable | Variable | NER general (PER, LOC, ORG, MISC) | Variable según autor | Hugging Face |

Nota: la información disponible del modelo solo permite identificar como referencia segura a su base, `dbmdz/bert-base-turkish-cased`. No se han publicado comparativas cuantitativas con otros modelos NER turcos en la información proporcionada, por lo que los valores comparativos no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el entrenamiento mezcla literatura clásica de dominio público y ficción moderna o sintética, sin detalle de la distribución demográfica.
- Riesgo de alucinación: bajo en sentido estricto por ser discriminativo, pero el autor advierte de errores en palabras con guion dividido y en títulos ambiguos de textos clásicos (osmanlí antiguo o de dominio público).
- Dominio limitado a ficción: el propio autor advierte que queda por detrás de modelos generalistas en benchmarks NER de noticias; no está pensado para textos legales ni técnicos.
- Coreferencia: no resuelve pronombres indirectos ni entidades sin mayúscula inicial o mencionadas en estilo indirecto dentro del diálogo.
- Contexto e idioma: solo turco; la longitud de contexto no está declarada explícitamente en la información disponible.
- Licencia: MIT, permite uso comercial y modificación, pero conviene verificar la licencia de la base (`dbmdz/bert-base-turkish-cased`, también MIT según el autor).
- Advertencia de producción: el repositorio es reciente y sin tracción (0 descargas, 0 likes al consultarse); conviene validar los resultados reportados sobre dominio propio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/eomerstein/divit-tr-ner-bert-onnx
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Librería transformers.js: https://github.com/huggingface/transformers.js

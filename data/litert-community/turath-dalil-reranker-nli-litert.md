# litert-community/turath-dalil-reranker-nli-litert

## Resumen

Turath Dalil Reranker & NLI es un cross-encoder multilingue dual-head derivado de `mmarco-mMiniLMv2-L12-H384-v1` (117,6 M de parametros), publicado por la comunidad LiteRT en Hugging Face. Resuelve dos tareas encadenadas de recuperacion y verificacion documental: reordenar candidatos en una segunda etapa (Stage-2 reranking) y clasificar en cuatro clases la relacion entre una cita y su fuente (`supported`, `partial_truncated`, `contradicted_or_altered`, `unrelated`). El dominio objetivo es la literatura islamica y jurisprudencia en indonesio y arabe, con soporte adicional de ingles.

Su relevancia actual reside en el formato de despliegue: ha sido convertido a LiteRT (`.tflite`) mediante `litert-torch` y `ai-edge-quantizer`, lo que permite ejecutar el modelo en Android y otros dispositivos de borde sin depender de un servidor. La model card reporta paridad numerica verificada frente al modelo PyTorch FP32 y al ONNX INT8 original, con tres variantes de cuantizacion (FP32, weight-only INT8 y dynamic INT8) y metricas de evaluacion upstream muy altas en su dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer dual-head (base: `mmarco-mMiniLMv2-L12-H384-v1`) |
| Parametros totales | 117,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia de inferencia verificada, `seq=256`) |
| Tipos de cuantizacion | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | indonesio (id), arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT `.tflite` (modelo base en ONNX: `ridloabelian/turath-dalil-reranker-nli-onnx`) |

Artefactos publicados en la model card:

| Variante | Fichero | Tamano (MB) | Latencia CPU (seq=256) | Min cosine vs PyTorch FP32 | Min cosine vs ONNX INT8 |
|---|---|---:|---:|---:|---:|
| FP32 | `turath_dalil_reranker_v1_seq256_fp32.tflite` | 448,876 | 181,55 ms | 1,0 | 0,987111 |
| Weight-only INT8 | `turath_dalil_reranker_v1_seq256_wo_int8.tflite` | 116,308 | 895,05 ms | 0,999537 | 0,986597 |
| Dynamic INT8 | `turath_dalil_reranker_v1_seq256_dyn_int8.tflite` | 116,226 | 168,39 ms | 0,999865 | 0,988223 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `mmarco-mMiniLMv2-L12-H384-v1`, un transformer MiniLM de 12 capas y dimension oculta 384 (117,6 M de parametros) preentrenado para recuperacion multilingue. Sobre esa base se anaden dos cabezas de clasificacion: una para el reranking de Stage-2 y otra para la NLI de citas en cuatro clases. Al ser un cross-encoder, procesa conjuntamente consulta y documento, lo que lo hace mas preciso pero mas costoso que un bi-encoder.

El entrenamiento se realizo sobre datasets publicos de citas y jurisprudencia islamica: `ridloabelian/dalil-citation-bench`, `ridloabelian/fiqh-muashir` y `ridloabelian/indonesian-ziswaf-standards`. La model card indica que estos datos estan confirmados libres de PII. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la conversion a LiteRT con cuantizacion y la verificacion de paridad numerica frente a las versiones PyTorch FP32 y ONNX INT8, con cosenos minimos superiores a 0,986 en todos los casos.

## Capacidades

- Clasificacion de texto en cuatro clases NLI: `supported`, `partial_truncated`, `contradicted_or_altered`, `unrelated`.
- Reranking de candidatos en segunda etapa (Stage-2) para pipelines de recuperacion documental.
- Verificacion de citas y deteccion de citas invalidas o alteradas.
- Procesamiento multilingue en indonesio, arabe e ingles.
- Inferencia en dispositivo (on-device) mediante LiteRT, orientada a Android.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision segun la informacion disponible.
- Longitud de contexto limitada a 256 tokens por secuencia.

## Casos de uso

- Verificacion de citas en aplicaciones islamicas: el modelo clasifica si una cita atribuida a un texto fuente esta respaldada, truncada, alterada o es irrelevante, con una F1 de citas invalidas de 0,9801 en el benchmark `dalil-citation-bench`.
- Reranking en buscadores de jurisprudencia: dado un conjunto de candidatos recuperados por un bi-encoder, el cross-encoder reordena por relevancia; en la tarea Hadith ID->AR logra MRR@10 de 0,9105.
- Asistentes de estudio en Android: al ejecutarse como `.tflite`, puede integrarse en aplicaciones moviles sin conexion para comprobar referencias legales o religiosas.
- Control de calidad editorial: revision automatizada de documentos que citan fuentes para detectar truncamientos o alteraciones antes de publicar.
- Filtrado de respuestas en pipelines RAG: actua como capa de verificacion que descarta citas no soportadas por la fuente recuperada.
- Sistemas de moderacion de contenido religioso: deteccion de citas mal atribuidas en contenidos generados por usuarios.
- Evaluacion de datasets: clasificacion masiva de pares cita-fuente para construir conjuntos de entrenamiento o auditoria.

## Benchmarks y rendimiento

Metricas upstream reportadas en la model card:

| Metrica | Valor |
|---|---|
| Zero-Shot `dalil-citation-bench` Invalid-Citation F1 | 0,9801 (99,19 % de recall de rechazo) |
| Held-Out Dalil NLI 4-Class Macro F1 | 0,9759 |
| Hadith ID->AR Stage-2 Rerank MRR@10 | 0,9105 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 448,9 MB para la variante FP32; 116,3 MB para weight-only INT8; 116,2 MB para dynamic INT8.
- Dispositivos objetivo: Android y CPU de borde mediante LiteRT; no se especifican GPU recomendadas.
- Cabe en cualquier dispositivo con al menos ~500 MB de memoria libre para FP32 y ~120 MB para las variantes INT8.
- Opciones de despliegue: runtime LiteRT (`.tflite`); el modelo base esta en ONNX (`ridloabelian/turath-dalil-reranker-nli-onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia CPU reportada a seq=256: 181,55 ms (FP32), 168,39 ms (dynamic INT8) y 895,05 ms (weight-only INT8). No se proporciona throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se basa en `mmarco-mMiniLMv2-L12-H384-v1` (117,6 M de parametros, cross-encoder multilingue), pero no se han publicado comparativas directas con alternativas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el dominio de entrenamiento es acotado (literatura islamica y jurisprudencia en indonesio y arabe).
- Riesgo de alucinacion: al ser un clasificador/reranker, no genera texto, pero sus etiquetas pueden ser erroneas en dominios fuera del entrenamiento.
- Limitacion de contexto: 256 tokens por secuencia, insuficiente para documentos largos sin truncamiento previo.
- Cobertura idiomatica limitada a indonesio, arabe e ingles.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Caveat de produccion: las metricas altas se han obtenido en benchmarks del propio dominio; el rendimiento fuera de ese dominio no esta verificado.
- La variante weight-only INT8 presenta una latencia notablemente superior (895 ms) frente a dynamic INT8 (168 ms), lo que debe tenerse en cuenta al elegir el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/turath-dalil-reranker-nli-litert
- Modelo base ONNX: https://huggingface.co/ridloabelian/turath-dalil-reranker-nli-onnx
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- LiteRT Community en Hugging Face: https://huggingface.co/litert-community

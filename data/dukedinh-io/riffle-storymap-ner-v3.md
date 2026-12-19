# dukedinh-io/riffle-storymap-ner-v3

## Resumen

Riffle Story Map NER & Alias Coreference v3 es un paquete de dos modelos BERT destilados y cuantizados a INT8 en formato ONNX, desarrollado por dukedinh-io para la aplicación Riffle: Tactile Book Reader. El primero (`storymap_ner_v3_int8.onnx`) realiza extracción de entidades de personajes y el segundo (`storymap_alias_v3_int8.onnx`) resuelve correferencia y agrupación de alias, alimentando la función Story Map de la app. Ambos derivan de `google-bert/bert-base-multilingual-cased` y se entrenaron con datos sintéticos generados por `Qwen/Qwen3-14B`.

El objetivo es ejecutar inferencia 100 % local en dispositivos móviles Android e iOS mediante ONNX Runtime, con un requisito mínimo de 3 GB de RAM y un vocabulario WordPiece podado a 20 000 tokens. El modelo de alias opera con `max_length = 192` sobre pares de entidades y contexto (`[CLS] A | B [SEP] context [SEP]`). Es relevante porque demuestra un caso de destilación de un LLM de 14B parámetros hacia clasificadores BERT pequeños y desplegables en el dispositivo, con licencia Apache-2.0 y soporte para inglés y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), destilado y cuantizado a INT8 |
| Parametros totales | No disponible (repo de 0,1 GB; artefactos de 36,1 MiB y 56,0 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (`max_length = 192`) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en), vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8), con `vocab.txt` sidecar |

## Arquitectura y entrenamiento

Ambos artefactos son modelos BERT derivados de `google-bert/bert-base-multilingual-cased`, destilados y exportados a ONNX con cuantización INT8. El modelo de alias usa un esquema de entrada por pares `[CLS] A | B [SEP] context [SEP]` con longitud máxima de 192 tokens, pensado para decidir si dos menciones corresponden al mismo personaje. La tokenización WordPiece está podada a 20 000 tokens (`vocab.txt` de 130 087 bytes).

Los datos de entrenamiento son sintéticos, generados por el modelo profesor `Qwen/Qwen3-14B` (Apache-2.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la destilación, la poda de vocabulario y la cuantización INT8 para inferencia en dispositivo.

## Capacidades

- Extracción de entidades de personajes (NER) en libros en inglés y vietnamita.
- Resolución de correferencia y agrupación de alias: enlaza nombres alternativos, tratamientos honoríficos, apodos y títulos.
- Clasificación de pares de menciones con contexto (`[CLS] A | B [SEP] context [SEP]`).
- Inferencia 100 % offline mediante ONNX Runtime en Android e iOS.
- Ejecución en dispositivo con requisito mínimo de 3 GB de RAM.
- Soporte multilingüe limitado a inglés y vietnamita.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Mapa de personajes en lectores de libros: el modelo de alias agrupa menciones de un mismo personaje a lo largo del texto para construir un Story Map navegable, usando pares de entidades con contexto de hasta 192 tokens.
- Aplicaciones de lectura accesible en móvil: al ejecutarse con ONNX Runtime y ~36 MiB de peso, permite NER y correferencia sin conexión en Android e iOS con 3 GB de RAM.
- Procesamiento de literatura en vietnamita e inglés: cubre libros en ambos idiomas, incluyendo tratamientos honoríficos y apodos propios de cada cultura.
- Análisis literario y educativo: extracción automática de personajes y sus alias para apoyar estudios de texto o materiales didácticos.
- Pipelines de preprocesado para narrativa: el modelo NER (`storymap_ner_v3_int8.onnx`, ~56 MiB) puede usarse como referencia o investigación para etiquetar menciones antes de otros análisis.
- Integración en apps de lectura con privacidad: la inferencia local evita enviar texto del usuario a servidores, con descarga opcional bajo demanda y borrado en un toque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM mínima: 3 GB (Android e iOS, ONNX Runtime).
- VRAM estimada: no aplica para despliegue en dispositivo; los artefactos son de ~36,1 MiB (alias) y ~56,0 MiB (NER) en INT8.
- GPU recomendadas: no disponible; el despliegue objetivo es CPU móvil con ONNX Runtime.
- Cabe en GPU consumer: sí, por tamaño, aunque el diseño está orientado a CPU en dispositivo.
- Opciones de despliegue: ONNX Runtime (Android, iOS); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riffle Story Map NER & Alias v3 | No disponible (BERT base destilado, INT8) | 192 tokens | NER + correferencia de alias (en, vi) | Apache-2.0 | ONNX en Hugging Face |
| google-bert/bert-base-multilingual-cased | ~110M (BERT base) | 512 tokens | Clasificación de tokens multilingüe | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (profesor) | 14B | No disponible en esta ficha | LLM generativo general | Apache-2.0 | Hugging Face |

El modelo se compara con su base (`bert-base-multilingual-cased`) y con el profesor usado para generar datos sintéticos (`Qwen3-14B`). No se dispone de comparativas con otros modelos específicos de correferencia o NER en vietnamita.

## Limitaciones y advertencias

- Puede fusionar personajes distintos que comparten apellido o dividir alias ambiguos; el usuario puede ajustar manualmente las agrupaciones en Story Map.
- Riesgo de alucinación en la agrupación de alias no cuantificado en la información disponible.
- Contexto limitado a 192 tokens, lo que restringe el contexto disponible para desambiguar menciones.
- Soporte lingüístico restringido a inglés y vietnamita.
- Licencia Apache-2.0 permite uso comercial con atribución; se debe conservar el aviso de licencia y las atribuciones a Google Research (base) y Qwen Team (profesor).
- En la app Riffle, el modelo se descarga solo bajo demanda dentro de la edición Collector's Edition; no se descarga por defecto.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/dukedinh-io/riffle-storymap-ner-v3
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-14B
- Política de privacidad de Riffle: https://riffle-reader-prod.web.app/privacy

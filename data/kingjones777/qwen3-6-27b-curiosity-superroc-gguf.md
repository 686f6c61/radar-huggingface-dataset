# kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-Curiosity-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo Bioaligned/Qwen3.6-27B-Curiosity, publicada por el usuario kingjones777. El paquete está específicamente optimizado para Super Roc, un motor de inferencia local desarrollado para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151) de AMD, y también incluye una build preliminar para otras GPU AMD RDNA 3, RDNA 3.5 y RDNA 4.

El modelo base cuenta con 26.895.998.464 parámetros (aproximadamente 27B) y está orientado a generación de texto conversacional. La cuantización Q4_0-ROCmFP4-FAST-imatrix reduce el peso a unos 15,1 GB, lo que permite ejecutarlo en sistemas con memoria unificada de 128 GB como el Ryzen AI Max+ 395. Su relevancia radica en ofrecer una vía práctica de despliegue local de un modelo de 27B en hardware AMD de consumo, con velocidades medidas de 604,5 tok/s en procesamiento de prompt y 14,34 tok/s en generación.

La ficha se centra en la cuantización publicada; los detalles de arquitectura, entrenamiento y capacidades del modelo base no están documentados en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-FAST-imatrix (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Bioaligned/Qwen3.6-27B-Curiosity |
| Tamano del repositorio | 15,1 GB |
| Archivo principal | Qwen3.6-27B-Curiosity-Q4_0-ROCmFP4-FAST-imatrix.gguf (15.056.229.856 bytes) |
| SHA256 | e9c23de52a62f9c75d8687d1e144f544d56dcdaa3824b7430489c514e519bbe2 |
| Motor de inferencia | Super Roc 0.20.2 (también compatible con Lemonade) |
| Hardware objetivo | Ryzen AI Max+ 395 (gfx1151); preview para RDNA 3/3.5/4 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (tipo de transformer, uso de MoE, atención lineal u otras innovaciones) ni sobre los datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación como RLHF o DPO. La model card de esta cuantización no incluye esos detalles y se limita a describir el proceso de cuantización y el rendimiento medido.

La cuantización emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX, combinado con una matriz de importancia (imatrix) y el esquema Q4_0. Según la model card, la perplejidad medida sobre un documento técnico en inglés de 11.000 tokens (contexto 4096) es de 6,43, frente a 6,34 de la cuantización Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima respecto a la cuantización de referencia. El motor Super Roc está construido sobre llama.cpp/ggml (MIT) y añade optimizaciones específicas para Strix Halo.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto en el comando de ejemplo y activable por petición con chat_template_kwargs.enable_thinking.
- Soporte de tool calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Caché de prompt: en el segundo turno se reutilizaron 6961 de 6985 tokens del prompt.
- Generación de código: se midió una velocidad de 13,8 tok/s en dos prompts de código.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades de visión, audio o agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: el modelo puede atender conversaciones multi-turno con hasta 131.072 tokens de contexto en un Ryzen AI Max+ 395 con 128 GB, aprovechando la caché de prompt para reducir el coste de los turnos sucesivos (6961 de 6985 tokens reutilizados en la medición).
- Generación de código en local: con 13,8 tok/s en prompts de código y soporte de tool calling (7/8), es viable integrarlo en editores o asistentes de programación que ejecuten llamadas a herramientas sin salir del equipo.
- Automatización de flujos con function calling: la tasa de acierto de 7/8 en llamadas requeridas y automáticas permite usarlo en pipelines que invocan APIs o herramientas locales, aunque requiere validación en producción por el 12,5 % de fallos.
- Procesamiento de documentos técnicos largos: la perplejidad de 6,43 sobre un documento técnico en inglés de 11.000 tokens y el contexto de 131.072 tokens lo hacen adecuado para resumen, extracción y preguntas sobre documentación extensa.
- Despliegue con Lemonade: la model card documenta la integración con Lemonade (lemonade pull y lemonade chat), lo que facilita su uso en entornos de escritorio con interfaz de chat.
- Servidor local compatible con API de endpoints: el motor Super Roc expone un servidor HTTP (superroc serve --host 127.0.0.1 --port 8080) con nombre de modelo servido, utilizable por aplicaciones que consuman una API compatible con OpenAI.
- Evaluación y desarrollo en GPU AMD RDNA 3/3.5/4: la build preliminar AMD Preview 1 permite probar el modelo en otras GPU AMD, aunque sin velocidades publicadas y con posible descarga de capas a memoria del sistema.

## Benchmarks y rendimiento

Las métricas publicadas corresponden al rendimiento del motor Super Roc 0.20.2 sobre Ryzen AI Max+ 395 con 128 GB, una petición a la vez, medidas el 2026-11-24:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 18 |
| Prompt tok/s (p1k) | 604,5 |
| Prompt tok/s (p8k) | 613,4 |
| Generacion tok/s (p1k) | 14,34 |
| Generacion tok/s (p8k) | 48,91 |
| Generacion de codigo tok/s | 13,8 (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6961 / 6985 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento ingles 11K, contexto 4096) | 6,43 (Q4_K_M estandar: 6,34) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 15.056.229.856 bytes (~14,0 GiB); se recomienda al menos 16 GB de memoria disponible para el modelo, más margen para el contexto de 131.072 tokens.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde se midieron las velocidades publicadas.
- Otras GPU AMD: build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPU NVIDIA: no disponible (el paquete está orientado a ROCm/Super Roc; no se documenta compatibilidad con CUDA).
- Opciones de despliegue: Super Roc (superroc serve), Lemonade (lemonade pull/chat) y, por ser GGUF, potencialmente llama.cpp compatible con ROCmFP4, aunque no se documenta explícitamente.
- Latencia y throughput: 604,5 tok/s de prompt a 1K y 613,4 tok/s a 8K; 14,34 tok/s de generación a 1K y 48,91 tok/s a 8K; 13,8 tok/s en código; carga en 18 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-27B-Curiosity-SuperRoc-GGUF | ~27B | 131.072 tokens (configurado) | Q4_0-ROCmFP4-FAST-imatrix | Apache 2.0 | Strix Halo (gfx1151), preview RDNA 3/3.5/4 |
| Bioaligned/Qwen3.6-27B-Curiosity (base) | ~27B | no disponible | pesos completos | no disponible | genérico |
| Qwen3.6-27B-Curiosity Q4_K_M estándar | ~27B | no disponible | Q4_K_M | Apache 2.0 (según base) | llama.cpp genérico |

La comparación se limita al modelo base y a la cuantización Q4_K_M de referencia citada en la model card; no se dispone de datos de rendimiento de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas; los idiomas soportados no están declarados.
- La cuantización Q4_0-ROCmFP4-FAST-imatrix introduce una degradación mínima pero medible: perplejidad 6,43 frente a 6,34 de Q4_K_M estándar.
- El soporte de tool calling es del 7/8 (87,5 %), por lo que no es fiable al 100 % en producción sin validación y reintentos.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (Ryzen AI Max+ 395) con Super Roc 0.20.2 y una petición concurrente; no hay datos para otras GPU AMD ni para concurrencia.
- La build para RDNA 3/3.5/4 es preliminar (AMD Preview 1) y no tiene velocidades publicadas; el autor solicita reportes de qué funciona y qué falla.
- Si la GPU tiene menos memoria que el modelo, la descarga de capas a memoria del sistema reduce la velocidad de forma no cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base Bioaligned/Qwen3.6-27B-Curiosity, no disponibles en la información proporcionada.
- El paquete está orientado a ROCm/Super Roc; no se documenta compatibilidad con CUDA ni con motores como vLLM o TGI.
- El modelo se publica con 0 likes y 652 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-Curiosity
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX

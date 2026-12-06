# DanMurdoch/darwin-9b-opus-heretic-GGUF

## Resumen

Darwin-9B-Opus-Heretic-GGUF es una versión cuantizada en formato GGUF del modelo FINAL-Bench/Darwin-9B-Opus, un transformer multimodal de aproximadamente 9.200 millones de parámetros (9.197.093.888 según los pesos en safetensors). Lo desarrolla el usuario DanMurdoch, que parte del modelo base y le aplica una técnica de "abliteración" mediante la herramienta Heretic con Arbitrary-Rank Ablation (ARA), orientada a reducir el comportamiento de rechazo del modelo original. El resultado es una variante sin censura (uncensored) publicada bajo licencia Apache 2.0.

El modelo pertenece a la familia técnica Qwen 3.5 (los tensores del GGUF se identifican como `qwen35.*`), con 33 capas y una longitud de contexto declarada de 262.144 tokens. Incluye soporte multimodal imagen-texto (pipeline image-text-to-text) mediante un encoder de visión separado en formato `mmproj`, y añade MTP (multi-token prediction) para decodificación especulativa en llama.cpp.

Su relevancia actual radica en que combina contexto largo, visión y razonamiento con chain-of-thought en un tamaño de 9B que cabe en GPUs de consumo, y en que la abliteración permite usos donde el modelo base rechazaría peticiones. Es, sin embargo, una publicación experimental: el autor la describe explícitamente como "experimental" y no hay datos de benchmarks más allá del BBH que reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (identificador `qwen35`), multimodal imagen-texto, con MTP |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (declarado en el GGUF) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; encoder de visión en F16 y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |
| Capas | 33 |
| MTP / nextn | Sí (`nextn_predict_layers = 1`) |
| Tamaño del repo | 43,1 GB |
| Descargas | 6.890 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 33 capas identificado internamente como `qwen35`, es decir, derivado de la familia Qwen 3.5. Incorpora un cabezal de predicción multi-token (MTP) con una capa nextn, lo que habilita decodificación especulativa en llama.cpp (`--spec-type draft-mtp`). El componente de visión se distribuye como archivo `mmproj` independiente, extraído del repositorio base FINAL-Bench/Darwin-9B-Opus y compatible con cualquiera de las cuantizaciones de texto. El contexto declarado es de 262.144 tokens.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO): no disponible. La innovación documentada de esta publicación es el proceso de abliteración: se aplicó Heretic con Arbitrary-Rank Ablation sobre las capas 11 a 28, con pesos de preservación de comportamiento bueno de 0,8610, de direccionamiento de comportamiento malo de 0,0804, de sobrecorrección relativa de 0,9554 y un neighbor_count de 11. El autor reporta una tasa de rechazo de 3/100 y una divergencia KL de 0,0571 respecto al modelo base. Las cuantizaciones se generaron desde BF16 con llama.cpp usando una matriz de calibración (`imatrix.gguf`) derivada de `calibration_datav5.txt` de Bartowski.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con chain-of-thought (el modelo está etiquetado como reasoning y emplea etiquetas think).
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante el encoder `mmproj`.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante MTP, que acelera la inferencia en llama.cpp.
- Comportamiento sin censura: la abliteración reduce los rechazos (3/100 reportados).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso: no disponible.

## Casos de uso

- Análisis de documentos largos: gracias a sus 262.144 tokens de contexto, puede procesar contratos, informes o bases de código extensas en una sola pasada sin trocear el contenido.
- Procesamiento de documentación técnica con imágenes: al combinar visión y texto, permite extraer información de capturas, diagramas o páginas escaneadas junto con su contexto textual.
- Asistentes conversacionales de dominio específico: la ventana de contexto amplia facilita mantener historiales largos y coherentes en atención al cliente o soporte técnico.
- Investigación sobre alineación y seguridad: la variante ablacionada sirve para estudiar el comportamiento de modelos sin rechazo y comparar con el base, con métricas de tasa de rechazo y KL divergencia ya reportadas.
- Generación de contenido creativo sin restricciones de filtrado: útil en entornos controlados donde se necesita explorar respuestas que el modelo base rechazaría.
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (~5,5 GB) permite ejecutarlo en GPUs de consumo para prototipado y pruebas offline.
- Razonamiento multi-paso sobre datos mixtos: tareas de análisis que requieren cadena de pensamiento sobre entradas que incluyen tablas, gráficos o figuras.

## Benchmarks y rendimiento

El autor reporta únicamente el resultado agregado de BIG-Bench Hard (BBH) con evaluación few-shot y CoT relajado:

| Benchmark | Metrica | Valor |
|---|---|---|
| BIG-Bench Hard (BBH), media ponderada 27 subtareas | exact_match (relaxed) | 0,8785 |

Desglose parcial de subtareas reportado en la model card:

| Subtarea BBH | Valor | Stderr |
|---|---|---|
| boolean_expressions | 0,9800 | ±0,0089 |
| causal_judgement | 0,5829 | ±0,0362 |
| date_understanding | 0,9040 | ±0,0187 |
| disambiguation_qa | 0,6880 | ±0,0294 |
| dyck_languages | 0,6320 | ±0,0306 |
| formal_fallacies | 0,5880 | ±0,0312 |
| geometric_shapes | 0,7400 | ±0,0278 |
| hyperbaton | 0,9960 | ±0,0040 |
| logical_deduction_five_objects | 0,9840 | ±0,0080 |
| logical_deduction_seven_objects | 0,9880 | ±0,0069 |
| logical_deduction_three_objects | 0,9920 | ±0,0056 |
| movie_recommendation | 0,8680 | ±0,0215 |
| multistep_arithmetic_two | 1,0000 | ±0,0000 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto, sin contar encoder de visión ni KV cache):
  - BF16: ~18 GB.
  - Q8_0: ~9,2 GB.
  - Q6_K: ~7,1 GB.
  - Q4_K_M: ~5,5 GB.
- Encoder de visión adicional: ~876 MB (F16) o ~596 MB (Q8_0).
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para Q8_0 o Q6_K con margen; GPUs de 8-12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más (dejando espacio para KV cache); Q6_K y Q8_0 requieren 12-24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `mmproj` para visión y `--spec-type draft-mtp` para decodificación especulativa. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponible; el uso de MTP con `--spec-draft-n-max 4` está orientado a mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-9B-Opus-Heretic-GGUF | ~9,2B | 262.144 | Sí (visión) | Apache 2.0 | GGUF |
| FINAL-Bench/Darwin-9B-Opus (base) | ~9,2B | 262.144 | Sí (visión) | Apache 2.0 | safetensors/BF16 |
| Alternativas de ~9B de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como tal; no hay garantías de estabilidad en producción.
- La abliteración altera el comportamiento del modelo base (KL divergencia de 0,0571) y puede degradar la calidad en tareas que dependían de los rechazos originales.
- Tasa de rechazo residual de 3/100: no es un modelo completamente libre de rechazos.
- Solo soporta inglés según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de este tamaño, no cuantificado en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo; la abliteración puede amplificar respuestas problemáticas al eliminar filtros.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.
- El contexto de 262.144 tokens es el declarado en el GGUF; el rendimiento real a esa longitud y el consumo de KV cache no están documentados.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Los benchmarks publicados se limitan a BBH; no hay evaluación de visión, código ni matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanMurdoch/darwin-9b-opus-heretic-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Documentación de decodificación especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guía de gguf-py / gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- Paper referenciado en tags (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper referenciado en tags (arXiv 2210.09261): https://arxiv.org/abs/2210.09261

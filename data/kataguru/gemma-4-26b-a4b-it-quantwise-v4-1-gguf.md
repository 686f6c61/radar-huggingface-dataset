# kataguru/Gemma-4-26B-A4B-it-QuantWise-v4.1-GGUF

## Resumen

Gemma-4-26B-A4B-it-QuantWise-v4.1-GGUF es una cuantización en formato GGUF del modelo multimodal google/gemma-4-26b-a4b-it, publicada por el usuario kataguru bajo licencia Apache 2.0. El modelo base es un transformer MoE de 25.233.142.046 parámetros totales, con 30 capas, 128 expertos y 4.000 millones de parámetros activos por token, capacidad de visión y modo conversacional.

La cuantización emplea la receta QuantWise 4.1, que combina GPTQ con factorización de Cholesky, regularización Ridge con GELU_tanh unificada y reducción empírica bayesiana H_layer en los expertos MoE, aplicada directamente sobre los pesos BF16 oficiales sin poda (0 % pruning). Se ofrecen tres niveles de calidad —Good (14,95 GiB), Medium (11,95 GiB) y Small (9,96 GiB)— más dos proyectoros de visión mmproj (BF16 y Q8_0), lo que permite ejecutar el modelo completo con visión en una GPU de 12 GB (Small + mmproj Q8_0 = 10,73 GiB).

Su relevancia radica en que reduce el coste de VRAM y disco de un modelo MoE multimodal de 25.000 millones de parámetros manteniendo métricas de perplexidad y MSE cercanas al BF16 de referencia, con soporte para llama.cpp y LM Studio y velocidades de decodificación declaradas de 287 a 340 tok/s en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma-4: 30 capas, 128 expertos, MLP denso paralelo) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de Q5_0, IQ4_NL, IQ3_S, IQ2_S, Q6_K y Q8_0 según nivel; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible en metadatos del Hub; la model card indica evaluación en finlandés, inglés y código |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio); mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 30 capas con 128 expertos por capa (3.840 expertos en total) y un MLP denso paralelo en el backbone, con 4.000 millones de parámetros activos por token. La cuantización se realizó desde los pesos BF16 oficiales de google/gemma-4-26b-a4b-it aplicando la receta QuantWise 4.1: una imatrix multilingüe de 160 chunks (finlandés, inglés, código y CoT) con asimetría estricta DOWN > UP (ffn_down_exps en Q5_0/IQ4_NL mientras ffn_gate_up_exps comprime a IQ4_NL/IQ3_S/IQ2_S, protegiendo las capas L0, L1 y L29).

Sobre el backbone denso se aplicó GPTQ exacto con Cholesky en todas las proyecciones de atención (q, k, v, o) y en el MLP denso paralelo (gate, up), más Ridge regularizado con GELU_tanh unificada y GPTQ en ffn_down (reducción de MSE del 46,8 % al 56,9 % frente a RTN con imatrix). En los expertos MoE apilados se aplicó reducción empírica bayesiana H_layer (m_0 = 256) con GPTQ y Ridge GELU_tanh por experto, validando mejoras en 3.020 a 3.231 de los 3.840 expertos y una reducción de MSE MoE del 12,5 % al 13,3 %. No se indica en la información disponible si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (modelo -it).
- Razonamiento mediante cadena de pensamiento (la model card menciona evaluación con CoT; no se detalla el formato de etiquetas).
- Capacidad multimodal de visión: codificación de imágenes mediante proyector mmproj (BF16 o Q8_0), con OCR verificado a nivel de carácter en 90 ms.
- Generación de código: la model card reporta evaluación en corpus de código y prueba de función iterativa fib(n) en Python.
- Capacidad multilingüe limitada a los idiomas evaluados (finlandés, inglés y código) según la información disponible; los idiomas oficiales del modelo base no están detallados.
- MoE con 128 expertos activados por token (4B activos), apropiado para despliegue con menor coste de cómputo por token.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU consumidora de gama media: la variante Small (9,96 GiB) más mmproj Q8_0 (0,77 GiB) cabe íntegramente en una GPU de 12 GB (RTX 3060, 4070 o 5070), lo que permite servir un modelo MoE multimodal de 25B con 4B activos sin depender de RAM del sistema.
- Asistente con visión en estación de trabajo: la variante Medium (11,95 GiB) con mmproj BF16 en una GPU de 16 GB (RTX 5060 Ti, 5070 Ti, 4080) permite procesar documentos escaneados con OCR (verificado a nivel de carácter) y responder preguntas sobre imágenes en local.
- Evaluación de latencia y throughput en RTX 5090: con 287-340 tok/s de decodificación declarados, es adecuado para prototipos de aplicaciones interactivas o de streaming donde la latencia percibida por token es crítica.
- Investigación en compresión de modelos: la model card documenta un pipeline reproducible (QuantWise 4.1, DOI en Zenodo) con métricas de PPL en finlandés, inglés y código y MSE por capa (Dense 205/205, MoE 3.840 expertos), útil para reproducir o comparar métodos de cuantización sub-4-bit.
- Aplicaciones con llama.cpp o LM Studio: al ser GGUF compatible con inferencia en CPU/GPU híbrida (`-ot "\.ffn_.*_exps\.=CPU"`), permite operar en equipos con 8-12 GB de VRAM y 16 GB de RAM en modo híbrido.
- Procesamiento de texto en finlandés e inglés: la imatrix incluye finlandés y la model card reporta pruebas de PPL específicas en ambos idiomas, lo que lo hace útil para aplicaciones multilingües en esos dos idiomas.
- Pipelines con modelos MoE de 4B activos: el bajo coste por token (4B activos sobre 25B totales) permite atender cargas de generación con más paralelismo que un modelo denso de 25B equivalente.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de perplexidad (PPL, menor es mejor) sobre corpus no vistos en finlandés, inglés y código, además de las reducciones de MSE por capa y la velocidad de decodificación:

| Nivel | imatrix RTN (FI / EN / Code) | QuantWise 4.1 (FI / EN / Code) | Reducción MSE Dense | Reducción MSE MoE |
|---|---|---|---|---|
| BF16 referencia | 397,91 / 92,46 / 51,58 | — | — | — |
| Good (14,95 GiB) | 332,60 / 104,22 / 45,45 | 382,81 / 95,42 / 57,55 | −56,9 % | −12,48 % (3.231/3.840) |
| Medium (11,95 GiB) | 450,83 / 127,87 / 62,96 | 366,91 / 102,39 / 54,05 | −50,7 % | −13,27 % (3.148/3.840) |
| Small (9,96 GiB) | 483,06 / 116,51 / 57,52 | 391,84 / 98,71 / 56,55 | −46,8 % | −13,11 % (3.020/3.840) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Velocidades declaradas por el autor en 1× RTX 5090: Good 287-297 tok/s, Medium 318 tok/s, Small 329-340 tok/s; codificación de imagen en 90 ms con mmproj.

## Requisitos de hardware

- VRAM de inferencia (solo pesos): Good 14,95 GiB, Medium 11,95 GiB, Small 9,96 GiB; añadir 0,8-1,2 GB de VRAM si se usa visión (mmproj Q8_0 o BF16).
- 100 % GPU: Good requiere 24 GB (o 16 GB al límite en modo solo texto); Medium requiere 16 GB; Small requiere 12 GB (por ejemplo RTX 3060, 4070 o 5070) y admite visión completa con mmproj Q8_0 (10,73 GiB totales).
- Modo híbrido GPU + RAM: Good con 8-12 GB de GPU y 16 GB de RAM; Medium y Small con 6-12 GB de GPU y 16 GB de RAM, usando offload de los expertos a CPU (`-ot "\.ffn_.*_exps\.=CPU"`).
- Apple Silicon: 24-32 GB de memoria unificada para Good, 24 GB para Medium, 16 GB para Small.
- Opciones de despliegue: llama.cpp (probado con llama-b13709 y llama-mtmd-cli --jinja para visión) y LM Studio.
- Latencia y throughput declarados: 287-340 tok/s en RTX 5090 con `-ngl 99 -c 512 -fa on`; codificación de imagen 90 ms.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it QuantWise v4.1 (este) | 25,23B / 4B | no disponible | Apache 2.0 | GGUF + mmproj | Tres niveles de cuantización; visión incluida; PPL declarada vs RTN |
| google/gemma-4-26b-a4b-it (base) | 25,23B / 4B | no disponible | Apache 2.0 | BF16 (pesos oficiales) | Referencia de calidad; PPL de referencia en la model card (397,91 / 92,46 / 51,58) |
| Quantización imatrix RTN del mismo base | 25,23B / 4B | no disponible | Apache 2.0 | GGUF | Métrica de comparación del autor; PPL superior en Medium/Small |

No se dispone en la información proporcionada de comparativas con otras familias de modelos (Qwen, Llama, Mistral, etc.) ni de datos de benchmarks estándar para trazar una comparación más amplia.

## Limitaciones y advertencias

- La model card no detalla la longitud de contexto del modelo base; no es posible confirmar la ventana máxima sin consultar la documentación de google/gemma-4-26b-a4b-it.
- Los idiomas oficialmente soportados no están listados en los metadatos del Hub; la evaluación publicada se limita a finlandés, inglés y código.
- Riesgo de alucinación propio de modelos generativos: no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación en la información disponible.
- La model card incluye afirmaciones sobre comportamiento (por ejemplo, ausencia de censura en consultas históricas) que son declaraciones del autor y no están verificadas de forma independiente.
- Los beneficios de MSE y la asimetría DOWN > UP se miden frente a RTN con imatrix y al BF16 de referencia, no frente a benchmarks estándar de tareas (MMLU, HumanEval, etc.), lo que limita la comparabilidad directa.
- Las cifras de throughput (287-340 tok/s) dependen de una RTX 5090, prompt de 512 tokens, `-fa on` y una compilación concreta de llama.cpp; no son extrapolables a GPU consumidoras de gama media sin medirlas.
- La licencia Apache 2.0 del artefacto debe verificarse frente a las condiciones de uso del modelo base oficial de Google, que pueden incluir términos adicionales.
- Es un modelo conversacional (-it): no está optimizado para completado de documentos sin plantilla, como se indica en la propia model card (PPL medida sin plantilla).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de las métricas declaradas.

## Enlaces

- https://huggingface.co/kataguru/Gemma-4-26B-A4B-it-QuantWise-v4.1-GGUF
- https://zenodo.org/record/25700661 (DOI de QuantWise 4.1: 10.5281/zenodo.25700661)
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card; no se proporciona URL directa en la información disponible)

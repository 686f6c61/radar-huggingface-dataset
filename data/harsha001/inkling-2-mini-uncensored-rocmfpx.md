# Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX

## Resumen

Inkling 2 Mini Uncensored ROCmFPX es una cuantización GGUF del modelo Inkling 2 Mini de Thinking Machines, adaptada específicamente para GPUs AMD (Vulkan y ROCm) y, en particular, para plataformas Strix Halo con memoria unificada. El modelo original es un transformer MoE de 26.065.943.137 parámetros con 24 capas, 128 expertos por capa y 8 activos por token (aproximadamente 3.1B parámetros activos por pasada). La versión aquí publicada incorpora la edición de "uncensoring" de AtomicChat, un LoRA de rango 1 aplicado sobre la salida de atención, los expertos enrutados y el token embedding, que elimina las direcciones de rechazo del modelo original.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece pesos cuantizados con formatos propietarios ROCmFPX (ROCmFP4, ROCmFPX 8-bit) diseñados para maximizar el rendimiento en GPUs AMD y Strix Halo; por otro, la versión "uncensored" elimina las negativas del modelo base, lo que cambia radicalmente su comportamiento en producción. El repositorio ocupa 106.4 GB e incluye tres cuantizaciones: Q8_0 (26.9 GB), Q6_K (21.6 GB) y Q4_0 con expertos ROCmFP4 (15.5 GB). Es una versión solo de texto: no incluye el encoder de visión ni el drafter de predicción multi-token del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (layers 6-17 se ejecutan 3 veces por token; 48 capas efectivas) |
| Parametros totales | 26.065.943.137 |
| Parametros activos | ~3.1B por pasada de capa (8 de 128 expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0), ROCmFPX 6-bit (Q6_K), ROCmFP4 (Q4_0 con expertos ROCmFP4) |
| Idiomas soportados | No disponible (la edición uncensored se evaluó en inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formatos ROCmFPX propietarios, requieren el fork ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas, 128 expertos por capa y 8 expertos activos por token. Una característica distintiva es su naturaleza "looped": las capas 6 a 17 se ejecutan tres veces por token, de modo que un token atraviesa 48 capas efectivas. Esta arquitectura reduce el número de parámetros únicos mientras mantiene una profundidad computacional elevada. Los parámetros activos por pasada se estiman en unos 3.1B, lo que permite inferencia relativamente rápida pese al tamaño total de 26.1B.

La edición "uncensored" de AtomicChat consiste en un LoRA de rango 1 aplicado sobre la salida de atención, los expertos enrutados de las 24 capas y el token embedding. Según las mediciones de AtomicChat, esta edición elimina las negativas en prompts dañinos de prueba en inglés y ruso (el original rechazaba entre el 91% y el 100%), no introduce rechazos en los prompts seguros de XSTest (el original rechazaba un 4%) y reduce MMLU de 80.65% a 79.15%. El adaptador se fusionó a fuerza 1 en el checkpoint original en precisión completa, y ese modelo fusionado es la referencia para las métricas de calidad de las cuantizaciones.

## Capacidades

- Generación de texto conversacional en formato chat, con parser de formato Inkling portado desde llama.cpp (soporta `--jinja` para separar el razonamiento de la respuesta y parsear tool calls).
- Razonamiento multi-paso y modo "thinking" (las etiquetas think se procesan por separado cuando se usa el parser adecuado).
- Soporte de tool calling / function calling mediante el parser de formato Inkling.
- Capacidades multilingües: no disponibles en la información proporcionada; la evaluación de la edición uncensored se realizó en inglés y ruso.
- Capacidad de seguir instrucciones y conversación multi-turno.
- Comportamiento "uncensored": responde a solicitudes que el modelo original rechaza.
- Solo texto: no incluye visión ni audio (el encoder de visión del modelo original no está incluido).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, siempre que se acepte el comportamiento sin filtros de seguridad del modelo uncensored y se añadan capas de moderación externas.
- Generación de código en producción: el soporte de tool calling y el parser de formato Inkling permiten integrarlo en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de build.
- Asistente de razonamiento local en Strix Halo: con 128 GB de memoria unificada, la cuantización Q8_0 (26.9 GB) cabe holgadamente y permite ejecutar el modelo con contexto largo sin GPU dedicada.
- Investigación sobre alineación y seguridad: la disponibilidad de una versión uncensored con métricas de regresión (MMLU 79.15% vs 80.65%) la convierte en un caso de estudio para medir el coste de eliminar direcciones de rechazo.
- Despliegue en GPUs AMD de 24-32 GB: las cuantizaciones Q6_K (21.6 GB) y Q4_0 ROCmFP4 (15.5 GB) están diseñadas para caber en GPUs AMD de consumo y profesionales con ROCm o Vulkan.
- Evaluación de formatos de cuantización: el repositorio incluye métricas de perplejidad y KL divergence frente al modelo fusionado, útil para comparar ROCmFPX con cuantizaciones GGUF estándar en el mismo hardware.
- Chat conversacional con razonamiento separado: usando `--jinja` con el parser de Inkling, el thinking se devuelve por separado de la respuesta final, lo que facilita integrarlo en interfaces de usuario.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL a referencia | Mismo token top |
|---|---:|---:|---:|---:|
| Referencia fusionada (no publicada) | 50.5 GB | 6.775 | - | - |
| Modelo original (no publicado) | 22.9 GB | 6.743 | - | - |
| Q8_0_ROCMFPX | 26.9 GB | 6.758 | 0.0039 | 97.4% |
| Q6_K_ROCMFPX | 21.6 GB | 6.777 | 0.0 | No disponible |

Métricas de calidad medidas sobre 40 chunks de 512 tokens de Wikipedia en inglés (wikitext-2), en CPU. La perplejidad se calcula frente al modelo fusionado de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización específica en la información disponible; los únicos datos de MMLU mencionados corresponden a la edición uncensored de AtomicChat (79.15% frente a 80.65% del original).

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 requiere ~26.9 GB de pesos; Q6_K ~21.6 GB; Q4_0 ROCmFP4 ~15.5 GB. Añadir espacio para KV cache según longitud de contexto.
- GPUs recomendadas: Strix Halo (Radeon 8060S, 128 GB memoria unificada) para Q8_0; GPUs AMD de 24-32 GB para Q6_K y Q4_0; GPUs AMD de 32 GB para Q8_0.
- ¿Cabe en consumer GPU? Sí, en GPUs AMD de 24 GB o más con las cuantizaciones Q6_K y Q4_0; Q8_0 requiere 32 GB o Strix Halo.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (rama `inkling2-mini` o `rocmfpx-sub2`), con backend Vulkan o ROCm. Los formatos ROCmFPX no son compatibles con llama.cpp estándar.
- Latencia y throughput: no disponibles para este modelo concreto. Como referencia del formato ROCmFPX, en un modelo denso de 4B con Vulkan en Strix Halo, ROCMIQ2_XXS alcanzó 1734 tok/s de prompt y 88.7 tok/s de generación, frente a 1846 y 95.4 tok/s del IQ2_XXS estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored ROCmFPX (este) | 26.1B (3.1B activos) | No disponible | Apache 2.0 | GGUF ROCmFPX, solo AMD | Cuantización para AMD/Strix Halo, uncensored |
| Inkling 2 Mini (original, Thinking Machines) | 26.1B (3.1B activos) | No disponible | Apache 2.0 | Pesos originales | Modelo base con rechazos de seguridad; incluye visión y drafter MTP |
| Inkling 2 Mini Uncensored GGUF (AtomicChat) | 26.1B (3.1B activos) | No disponible | Apache 2.0 | GGUF estándar | Edición uncensored en formato GGUF convencional, sin optimización AMD |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de los valores de MMLU y perplejidad ya citados.

## Limitaciones y advertencias

- El modelo es "uncensored": responde a solicitudes que el original rechaza. El autor declara explícitamente que el usuario es responsable de su uso. En producción es imprescindible añadir moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta cuantización.
- La edición uncensored reduce MMLU de 80.65% a 79.15% según AtomicChat, lo que indica una degradación medible en capacidades generales.
- Los formatos ROCmFPX requieren el fork ROCmFPX de llama.cpp; no son compatibles con llama.cpp estándar ni con otras herramientas de inferencia (vLLM, Ollama, TGI) sin soporte específico.
- Solo texto: no incluye visión ni predicción multi-token, a diferencia del modelo original.
- Idiomas soportados no documentados; la evaluación de la edición uncensored se limitó a inglés y ruso.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de proveedores o normativas locales.
- El repositorio ocupa 106.4 GB, lo que requiere espacio en disco considerable para descargar todas las variantes.
- No es una release oficial de Thinking Machines; el crédito del modelo es de Thinking Machines y el de la edición uncensored de AtomicChat.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Inkling-2-Mini-Uncensored-ROCmFPX
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición uncensored de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Fork ROCmFPX (rama inkling2-mini): https://github.com/HarshaVardhan3002/ROCmFPX/tree/inkling2-mini
- Fork ROCmFPX (rama rocmfpx-sub2): https://github.com/HarshaVardhan3002/ROCmFPX/tree/rocmfpx-sub2
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo relacionado DeepSeek-V4.1-Flash-1214 para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

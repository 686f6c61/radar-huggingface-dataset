# Losew/Qwen4-35B-A3B-OpenUncensored-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-GGUF es una conversión a formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. El repositorio lo publica el usuario Losew y su aportación consiste en empaquetar los pesos ya modificados por OpenUncensored en cuantizaciones listas para llama.cpp, no en un ajuste propio. La modificación del modelo base consiste en una ablación direccional (directional ablation) aplicada por OpenUncensored, una técnica de edición de pesos orientada a reducir las respuestas de rechazo sin reentrenar.

El modelo pertenece a la familia Qwen4 con arquitectura Mixture of Experts (MoE), con un total de 55.518.065.792 parámetros según los pesos en safetensors del modelo base, aunque la nomenclatura comercial "35B-A3B" sugiere del orden de 35.000 millones de parámetros totales y unos 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la información disponible. El contexto, los idiomas y las capacidades exactas tampoco se detallan en la model card.

Su relevancia es doble: por un lado, ofrece una vía práctica de ejecutar un MoE de gran tamaño en hardware de consumo mediante cuantización GGUF; por otro, documenta un caso de modelo "uncensored" derivado de un modelo base de Qwen. Conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que el propio autor advierte de que no ha realizado evaluaciones de calidad, tasa de rechazo, contexto largo ni visión sobre los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; soporte Qwen4 MoE en llama.cpp |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base); la nomenclatura indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones según el nombre "A3B" (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en varias cuantizaciones; Q2_K, Q4_K_M y Q6_K con precisiones mixtas por tensor; variantes IQ posteriores con importance matrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 210,3 GB); pesos originales del base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con enrutamiento por token, de modo que solo una fracción de los parámetros se activa en cada paso de inferencia; de ahí la notación "A3B" (aproximadamente 3.000 millones de parámetros activos). La conversión a GGUF omite el módulo MTP (multi-token prediction), por lo que las capacidades de decodificación especulativa asociadas a ese componente no están presentes en estos ficheros. El autor indica que la conversión se comprobó con la build b12994 de llama.cpp, limitándose a verificar la carga y la generación de texto corto.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aporta información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La modificación de OpenUncensored consiste en una ablación direccional sobre los pesos, una intervención post-entrenamiento que proyecta fuera del espacio de activaciones la dirección asociada a comportamientos de rechazo, sin necesidad de un ajuste supervisado adicional. Para las variantes IQ se preparó una importance matrix con ejemplos de programación de HuggingFaceH4/CodeAlpaca_20K usando Q8_0 como modelo de calibración; el autor aclara que es una aproximación orientada a tareas de código y técnicas, no evidencia de un fine-tuning específico para programación.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio y las pruebas de generación de texto corto confirman esta capacidad básica.
- Razonamiento y matemáticas: no hay evaluación publicada en la información disponible; la arquitectura MoE del modelo base sugiere capacidad para tareas de razonamiento, pero no se aportan datos que lo confirmen.
- Generación de código: la importance matrix se calibró con ejemplos de programación, lo que indica un uso previsto en tareas técnicas, aunque el autor subraya que esto no implica un fine-tuning para código.
- Tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Visión: el autor menciona explícitamente que no se ha evaluado visión, lo que sugiere que el modelo base podría tener componentes multimodales, pero no se confirma ni se detalla.
- Modo de razonamiento con etiquetas think: no disponible en la documentación.
- Reducción de rechazos: la ablación direccional busca disminuir las respuestas de rechazo, aunque el autor advierte que el nombre "Uncensored" no garantiza la ausencia de rechazos.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M y Q2_K permiten cargar un MoE de gran tamaño en GPUs con VRAM limitada mediante llama.cpp, aprovechando que solo se activan unos 3.000 millones de parámetros por token.
- Experimentación con modelos sin censura en investigación: útil para estudiar el efecto de la ablación direccional sobre la tasa de rechazo y la calidad de las respuestas, comparando con el modelo base original.
- Prototipado de asistentes conversacionales: el tag `conversational` y el formato GGUF permiten desplegar un chatbot local en entornos de desarrollo sin depender de APIs externas.
- Tareas técnicas y de programación en local: la importance matrix calibrada con CodeAlpaca_20K está pensada para preservar calidad en código y contenido técnico en las variantes IQ, aunque sin garantías de rendimiento evaluado.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece varias cuantizaciones (Q2_K, Q4_K_M, Q6_K, variantes IQ) que permiten medir el compromiso entre tamaño, velocidad y calidad en un mismo modelo.
- Despliegue con endpoints compatibles: el tag `endpoints_compatible` indica compatibilidad con infraestructuras de serving tipo endpoint, útil para integrar el modelo en pipelines internos.
- Investigación sobre alineación y edición de pesos: el caso documenta una técnica de ablación direccional aplicada a un modelo Qwen4, relevante para quienes estudian métodos de modificación post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha realizado ninguna evaluación exhaustiva de calidad, tasa de rechazo, contexto largo ni visión sobre los ficheros cuantizados, y que las pruebas se limitaron a la carga del modelo y a la generación de texto corto con la build b12994 de llama.cpp.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Con 55.518 millones de parámetros totales, una cuantización Q4_K_M ocuparía del orden de 30-35 GB de VRAM, Q6_K en torno a 45-50 GB y Q2_K alrededor de 18-22 GB; estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: para Q6_K se necesitan GPUs de 48 GB o más (A6000, A100 80 GB, H100); para Q4_K_M cabría en una RTX 4090 de 24 GB solo con offloading parcial a RAM; para Q2_K sería posible en GPUs de 24 GB con offloading.
- GPU de consumo: sí, con cuantizaciones bajas (Q2_K, Q4_K_M) y offloading parcial de capas a RAM del sistema; el rendimiento dependerá del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4 MoE, verificado con b12994); otros motores como vLLM, TGI u Ollama no están confirmados en la documentación.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-GGUF | 55.518.065.792 (según safetensors) | ~3.000 millones (según nombre) | no disponible | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B | no disponible | ~3.000 millones (según nombre) | no disponible | no disponible | safetensors en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | ~3.000 millones (según nombre) | no disponible | no disponible | safetensors en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes, ni de benchmarks que permitan contrastarlas con alternativas de otros fabricantes. La comparación se limita a la relación de derivación entre los tres repositorios.

## Limitaciones y advertencias

- Modelo derivado sin evaluación: el autor no ha realizado pruebas de calidad, tasa de rechazo, contexto largo ni visión sobre los ficheros cuantizados.
- El nombre "Uncensored" no garantiza la ausencia de rechazos; el autor lo advierte explícitamente.
- La ablación direccional puede degradar capacidades generales del modelo base; no se aportan datos sobre el impacto en razonamiento, matemáticas o código.
- Las cuantizaciones Q2_K, Q4_K_M y Q6_K usan precisiones mixtas por tensor y no emplean importance matrix, lo que puede afectar a la calidad en tareas sensibles.
- La conversión omite MTP, por lo que se pierden las capacidades de decodificación especulativa del modelo original.
- Repositorio con cero descargas y cero likes: no hay validación por parte de la comunidad ni informes independientes de uso.
- Riesgo de alucinación: no cuantificado; al no haber evaluación, se desconoce el comportamiento en dominios factuales.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y del derivado OpenUncensored, no detalladas en la información disponible.
- Requiere una build específica de llama.cpp con soporte Qwen4 MoE; versiones sin ese soporte no cargarán el modelo.
- El contenido generado por un modelo sin censura puede ser inapropiado; se recomienda filtrado adicional en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Losew/Qwen4-35B-A3B-OpenUncensored-GGUF
- Modelo base del derivado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/CodeAlpaca_20K
- Repositorio de llama.cpp (build b12994): no disponible en la información proporcionada

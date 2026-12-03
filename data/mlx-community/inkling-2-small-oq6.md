# mlx-community/Inkling-2-Small-oQ6

## Resumen

Inkling-2-Small-oQ6 es una cuantización del modelo multimodal Inkling-2-Small desarrollado por Thinking Machines, redistribuida por la comunidad mlx-community para su ejecución en hardware Apple Silicon mediante el formato oQ de oMLX. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 594.050.672.640 parámetros totales (unos 594 mil millones), del cual solo una fracción se activa por token (8 de 384 expertos enrutados), lo que lo sitúa en la categoría de modelos de gran escala con activación dispersa.

La relevancia de esta ficha concreta reside en la cuantización: se trata de un checkpoint mixto que combina pesos de 8 bits en proyecciones de atención, embeddings y LM head, nvfp4 (group size 16) en los expertos MoE, y 6 bits afines (group size 64) en el resto. Además, conserva y cuantiza la cabeza MTP (multi-token prediction), lo que habilita decodificación especulativa de forma nativa. El resultado es un paquete de aproximadamente 341 GB de pesos que requiere una máquina con 512 GB de memoria unificada.

El modelo acepta entrada de texto e imagen (pipeline image-text-to-text) y declara una longitud de contexto de 1.048.576 tokens. Se distribuye bajo licencia Apache 2.0, igual que el modelo base. Su público objetivo son desarrolladores e investigadores que quieran ejecutar un MoE multimodal de gran escala en estaciones de trabajo Apple Silicon sin renunciar a decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP; componentes de visión |
| Parametros totales | 594.050.672.640 (~594 mil millones) |
| Parametros activos | 8 expertos enrutados de 384 por token (fracción activa no disponible en cifras absolutas) |
| Longitud de contexto | 1.048.576 tokens (`model_max_length`) |
| Tipos de cuantizacion | oQ6 mixto: 8-bit en atención/embeddings/LM head (group size 128), nvfp4 en expertos MoE (group size 16), 6-bit affine en el resto (group size 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint oQ para oMLX); ~341 GB de pesos, repo de 366 GB |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Runtime requerido | oMLX v0.8.3 o superior (soporte de oQ, nvfp4 y MTP) |
| Entrada | Texto e imagen |

## Arquitectura y entrenamiento

La información disponible describe un transformer MoE con 384 expertos enrutados de los cuales 8 se activan por token, e incluye una cabeza de predicción multi-token (MTP) que se conserva y cuantiza en esta redistribución. El modelo incorpora componentes de visión que permiten aceptar imágenes junto con texto, por lo que se clasifica como image-text-to-text. La cuantización aplicada por oMLX distribuye precisión de forma diferenciada: atención, embeddings y LM head en 8 bits para preservar sensibilidad; expertos en nvfp4; resto del modelo en 6 bits afines.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales más allá de la cabeza MTP y la decodificación especulativa que esta habilita. Cualquier dato sobre el proceso de entrenamiento del modelo base debe consultarse en la model card de thinkingmachines/Inkling-2-Small, que no forma parte de la información aquí recogida.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de entrada multimodal texto-imagen (pipeline image-text-to-text).
- Decodificación especulativa nativa gracias a la cabeza MTP conservada y cuantizada.
- Razonamiento multi-paso y conversación de largo alcance favorecidos por el contexto extendido.
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`), lo que permite integrarlo con clientes estándar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones con documentos extensos o historiales de cientos de miles de tokens gracias a su ventana de 1.048.576 tokens, útil en atención al cliente con base de conocimiento adjunta.
- Análisis de documentos e imágenes combinados: al aceptar entrada texto-imagen, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo flujo.
- Investigación sobre MoE a gran escala en Apple Silicon: sirve como banco de pruebas para estudiar el comportamiento de un MoE de ~594 mil millones de parámetros cuantizado en un Mac Studio con 512 GB de memoria unificada.
- Evaluación de decodificación especulativa: la cabeza MTP cuantizada permite medir el impacto de la decodificación especulativa en latencia y throughput sobre hardware Apple.
- Prototipado de agentes multi-paso: la ventana de contexto y la compatibilidad con endpoints OpenAI facilitan integrarlo en orquestadores de agentes que encadenan llamadas.
- Servicio local compatible con OpenAI: mediante oMLX se puede exponer un endpoint compatible y apuntar clientes existentes sin modificar el código de la aplicación.
- Experimentación con cuantización mixta: el perfil oQ6 (8-bit, nvfp4, 6-bit) permite estudiar compromisos entre precisión y tamaño en un modelo multimodal grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de throughput (prefill y decode a 1024, 4096, 32768 y 131072 tokens de prompt) con valores marcados como "TBD", pendientes de medición en Mac Studio M3 Ultra (512 GB), oMLX v0.7.3, MTP activado, 256 tokens generados y media de 3 ejecuciones.

## Requisitos de hardware

- Pesos de aproximadamente 341 GB; el repositorio completo ocupa 366 GB.
- Memoria unificada recomendada: 512 GB. La model card indica explícitamente que no hay margen en una máquina de 256 GB.
- Hardware objetivo: Apple Silicon con memoria unificada grande, como Mac Studio M3 Ultra de 512 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el checkpoint es específico para oMLX y Apple Silicon.
- Cabe en GPU de consumo: no, por el tamaño de los pesos y los requisitos de memoria.
- Despliegue: oMLX v0.8.3 o superior (soporte de oQ, tensores nvfp4 y MTP); servible como endpoint compatible con OpenAI. Otros runtimes como vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible para este checkpoint.
- Latencia y throughput: no disponibles (valores TBD en la model card).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-oQ6 (esta ficha) | ~594 mil millones | 1.048.576 | Apache 2.0 | safetensors oQ, oMLX en Apple Silicon | Hugging Face |
| thinkingmachines/Inkling-2-Small (base) | ~594 mil millones | no disponible | Apache 2.0 | safetensors, transformers | Hugging Face |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Requisito de memoria muy elevado: 512 GB de memoria unificada; no es viable en máquinas de 256 GB ni en GPU de consumo.
- Dependencia de runtime específico: solo funciona con oMLX v0.8.3 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Cuantización agresiva en expertos (nvfp4) y en el resto del modelo (6-bit): puede degradar la calidad frente al modelo base en tareas sensibles a la precisión numérica.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento adecuado en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación: no cuantificado en la información disponible; debe evaluarse en el dominio de aplicación.
- Sesgos conocidos: no documentados en la información proporcionada.
- Throughput sin medir: los valores de prefill y decode están pendientes (TBD), por lo que no se puede garantizar latencia para producción.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución y las del modelo base.
- Capacidades de tool calling y agentes no confirmadas: no aparecen documentadas en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mlx-community/Inkling-2-Small-oQ6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.

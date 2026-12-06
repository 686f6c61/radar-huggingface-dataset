# chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith

## Resumen

MoziAier-35B V4.0 es una compilación cuantizada de despliegue local del modelo Qwen4-35B-A3B, un MoE de 35B parámetros totales y 3B activos por token con 256 expertos, publicado por el usuario chenyumo bajo el identificador `chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith`. El autor no entrena pesos nuevos: aplica cuantización híbrida por capas (guíada por calibración imatrix) sobre el modelo base `ornith-ai/Ornith-1.5-35B-A3B` y añade una capa de protocolo de razonamiento escrita directamente en la plantilla de chat embebida en el GGUF.

La propuesta central es de empaquetado y despliegue: un único archivo de 24,68 GiB (24,02 GiB de pesos efectivos) que carga con 16,49-16,64 GiB de VRAM y deja el resto en memoria del sistema, de modo que una GPU de 20 GB puede ejecutar contexto de 500K a velocidad completa. El modelo base soporta 1M tokens de forma nativa, con 256K como valor de fábrica, y se ha medido 512K funcionando sin OOM. Incluye proyector de visión y decodificación especulativa MTP integrada en el GGUF principal, activada por defecto.

Es relevante ahora porque demuestra que un MoE de clase 35B con contexto de cientos de miles de tokens cabe en hardware de consumo, a costa de un esquema de cuantización agresivo y de un protocolo de comportamiento que no está en los pesos sino en la plantilla. Esa separación entre pesos PTQ puros y comportamiento inyectado por template es la advertencia técnica más importante de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos), base Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (según safetensors del repo); la model card declara 35B totales |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1M nativo; 256K por defecto de fábrica; 512K medido |
| Tipos de cuantización | Híbrida por capas (MoziSmartBit), calibrada con imatrix; KV cache en q4_0 |
| Idiomas soportados | Inglés y chino (según tags); cobertura multilingüe heredada del base, no evaluada por el autor |
| Licencia | other; el autor declara uso comercial libre, base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del archivo principal | 24,68 GiB (24,02 GiB de pesos efectivos) |
| VRAM de carga | 16,49-16,64 GiB a 256K; 17,99 GiB a 512K |
| Pipeline | image-text-to-text |
| Decodificación especulativa | MTP integrada en el GGUF, activada por defecto |

## Arquitectura y entrenamiento

La arquitectura es la del base Qwen4-35B-A3B: un transformer con mezcla de expertos de 256 expertos y 3B parámetros activos por token, lo que sitúa el coste de cómputo por token en el rango de un modelo denso de 3B mientras el estado completo ocupa 35B. Sobre esa arquitectura, el trabajo de chenyumo es exclusivamente post-entrenamiento de compresión: cuantización PTQ con precisión diferenciada según la sensibilidad de cada tensor, equilibrando tamaño final y degradación, con calibración imatrix. No hay entrenamiento adicional ni ajuste fino; los pesos son PTQ puros.

La innovación declarada no está en los pesos sino en la plantilla de chat embebida en el GGUF. Esa plantilla implementa un protocolo de tres niveles que clasifica la pregunta por complejidad: las simples reciben una dimensión y respuesta directa, las analíticas se expanden a 3-5 dimensiones y las complejas activan siete dimensiones (comprender intención, recuperar información, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificación cruzada). El protocolo incluye además descomposición de tareas multi-etapa, declaración de intención de recuperación para preguntas sensibles al tiempo y un bucle de autocorrección ejecutar-evaluar-ajustar-verificar con marcador de finalización. El autor reporta un 92% de acierto en su propio conjunto de 120 preguntas de protocolo, métrica interna sin validación externa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento por niveles de complejidad, controlado desde la plantilla.
- Razonamiento multi-paso con descomposición explícita de tareas complejas en pasos ejecutables.
- Autocorrección en bucle sobre tareas complejas, con conclusión escrita por ronda.
- Declaración de intención de recuperación activa para preguntas que requieren datos actuales, en lugar de responder desde el entrenamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text, proyector de visión incluido).
- Contexto largo: 256K por defecto, 512K medido, 1M nativo en el base.
- Decodificación especulativa MTP para acelerar la generación.
- Capacidades multilingües heredadas del base, documentadas por Qwen pero no evaluadas por el autor de esta compilación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes: no disponible en la información proporcionada; el bucle de autocorrección es interno, no un framework de agentes.

## Casos de uso

- Análisis de documentación técnica extensa: con 256K de contexto por defecto y 512K medido, el modelo puede ingerir varios manuales o un repositorio de documentación completo y responder preguntas cruzadas sin troceado previo, manteniendo el KV cache comprimido en q4_0 para no agotar la VRAM.
- Asistente local de razonamiento sobre código: el modo de siete dimensiones descompone tareas de refactorización o depuración en pasos verificables, y el bucle de autocorrección permite iterar sobre el resultado antes de entregarlo, todo en una sola GPU de 20 GB.
- Procesamiento de capturas y diagramas: al incluir proyector de visión, sirve para extraer información de pantallazos de interfaces, diagramas de arquitectura o tablas escaneadas y combinarla con texto en la misma ventana de contexto.
- Preguntas sensibles a la actualidad con recuperación declarada: el modelo emite una consulta de recuperación en lugar de inventar datos recientes, lo que encaja en pipelines RAG donde un orquestador ejecuta la búsqueda y devuelve los resultados al modelo.
- Despliegue en estación de trabajo de desarrollador: un único GGUF de 24,68 GiB en llama.cpp con 16,5 GiB de VRAM permite tener un MoE de clase 35B residente en una RTX 4090 o similar, sin servidor dedicado ni coste por token.
- Prototipado de flujos con formato de protocolo fijo: equipos que necesitan una convención estable de identidad, tipado de tarea y declaraciones de recuperación pueden partir de la plantilla embebida y ahorrarse diseñar ese formato, aceptando que el comportamiento viene del template y no de los pesos.
- Evaluación comparativa de cuantizaciones: el esquema híbrido por capas con imatrix sirve como referencia para medir cuánta calidad se pierde al comprimir un MoE de 256 expertos hasta caber en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas de su protocolo y de despliegue:

| Métrica | Resultado | Contexto |
|---|---|---|
| Acierto en protocolo de tres niveles | 92% | Conjunto propio de 120 preguntas, sin validación externa |
| VRAM a 256K de contexto | 16,49-16,64 GiB | Medición del autor |
| VRAM a 512K de contexto | 17,99 GiB instantáneos | Demanda total estimada ~30 GiB (modelo + KV cache ~5,8 GiB) |
| Contexto máximo medido | 512K (`n_ctx_slot = 524288`) | Sin OOM; 1M nativo no probado |

## Requisitos de hardware

- VRAM mínima práctica: 16,49-16,64 GiB para 256K de contexto; 17,99 GiB para 512K. Una GPU de 20 GB ejecuta 500K a velocidad completa según el autor.
- El archivo de 24,68 GiB no cabe entero en VRAM de consumo: unos 11,5 GiB de pesos quedan residentes en memoria del sistema, por lo que se necesita RAM suficiente además de la GPU (32 GB combinados VRAM + RAM para 500K-1M).
- GPU recomendadas: RTX 4090 (24 GB) o cualquier tarjeta de 20-24 GB para el modo documentado; A100 y H100 sobran en VRAM pero no aportan ventaja al esquema de spill a RAM del sistema.
- Cabe en GPU de consumo de 20 GB o más; por debajo de 16,5 GiB de VRAM el esquema de reparto no está documentado.
- Despliegue: llama.cpp como librería principal (el repo es de tipo llama-cpp); compatibilidad con endpoints declarada en los tags. Otras opciones como vLLM, TGI u Ollama no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles. La MTP activada por defecto es el mecanismo declarado de aceleración, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| MoziAier-35B V4.0 (esta ficha) | 35B (56,4B en safetensors) | 3B | 256K def. / 512K medido / 1M nativo | GGUF híbrido | other, comercial libre según autor | Protocolo en plantilla, visión, MTP |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | safetensors | Apache-2.0 | Sin cuantización de terceros ni protocolo añadido |
| Ornith-1.5-35B-A3B (base declarado) | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo del que parte esta compilación |

No se dispone de datos de benchmarks que permitan comparar rendimiento real frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El protocolo de razonamiento no está en los pesos: vive en la plantilla de chat. Cualquier herramienta que ignore o sobrescriba la plantilla pierde el comportamiento de siete dimensiones, el bucle de autocorrección y la recuperación declarada.
- La cifra del 92% procede de un conjunto propio de 120 preguntas del autor, sin validación independiente ni comparación con el base sin protocolo.
- Discrepancia de parámetros: los safetensors del repo declaran 56.376.690.560 parámetros mientras la model card habla de 35B totales. Conviene verificar el conteo real antes de dimensionar infraestructura.
- La cuantización híbrida agresiva implica pérdida de calidad no cuantificada: no hay evaluación publicada que compare esta compilación con el base en tareas estándar.
- Idiomas: los tags solo declaran inglés y chino. El rendimiento en castellano no está evaluado y depende del base.
- Riesgo de alucinación: la recuperación activa mitiga parcialmente las preguntas de actualidad, pero el modelo sigue siendo un PTQ sin entrenamiento de alineación adicional; no hay datos de tasa de alucinación.
- El contexto de 1M es el techo nativo del base y no ha sido probado en esta compilación; 512K es el máximo medido.
- Licencia: el autor declara uso comercial libre y atribución al base Apache-2.0, pero la etiqueta oficial es "other". Conviene revisar los términos exactos antes de integrarlo en un producto.
- El despliegue depende del reparto de pesos entre VRAM y RAM del sistema; el rendimiento en máquinas con poca RAM o buses lentos puede degradarse de forma no documentada.
- Modelo publicado por un autor individual sobre un base de terceros: sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith
- Modelo base declarado: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model card en castellano referenciada por el autor: `V4.0/README.es.md` dentro del repositorio
- Póster de la release V4.0: `V4.0/assets/poster-dark-1600x900.png` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

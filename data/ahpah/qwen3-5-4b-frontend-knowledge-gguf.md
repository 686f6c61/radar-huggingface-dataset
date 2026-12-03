# ahpah/Qwen3.5-4B-Frontend-Knowledge-GGUF

## Resumen

Qwen3.5-4B-Frontend-Knowledge-GGUF es una cuantización Q5_K_M del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario ahpah, en la que se ha incrustado una capa de conocimiento orientada al desarrollo frontend. El modelo base es un transformer denso de 4.205.751.296 parámetros (aproximadamente 4B) que hereda las capacidades generales de la familia Qwen3.5, y sobre el que se añaden ocho guías cortas de ingeniería (React, diseño responsive, accesibilidad, rendimiento web, lógica, datos web) directamente en la plantilla de chat del GGUF.

La innovación principal no está en los pesos, sino en la capa de prompt augmentation: los 426 descriptores de tensores y el payload empaquetado son byte a byte idénticos a la cuantización de Unsloth, y solo se añaden 17.120 bytes de metadatos. La plantilla Jinja embebida analiza la petición del usuario y, si detecta temas relacionados con frontend, inyecta las guías correspondientes en el turno de sistema, preservando las instrucciones del llamante, el formato de herramientas y los controles de razonamiento.

Es relevante para desarrolladores que quieran un asistente local especializado en React y UI sin renunciar a un modelo generalista, con un tamaño de 3,14 GB (2,93 GiB) que cabe en GPU de consumo y licencia Apache 2.0 tanto para los pesos originales como para el derivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), cuantizado a GGUF Q5_K_M |
| Parámetros totales | 4.205.751.296 (≈4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la validación se hizo con 8.192 tokens) |
| Tipos de cuantización | Q5_K_M (única publicada en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M), plantilla Jinja embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de aproximadamente 4B parámetros. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas del modelo base (atención lineal, decodificación especulativa, etc.) más allá de las propias de la familia Qwen3.5.

El componente diferencial de esta release es la capa de conocimiento incrustada. Ocho guías Markdown de ingeniería se empaquetan en el GGUF y se activan mediante la plantilla de chat: esta lee la petición, selecciona las guías relevantes y las añade al turno de sistema de Qwen. La guía inicial es una guía de resolución de problemas aplicable a tareas afines; las peticiones no relacionadas conservan el formato de prompt estándar de Qwen. Los pesos no se han reentrenado ni modificado: la cuantización de origen es la de Unsloth y el payload de tensores es idéntico byte a byte, con solo 17.120 bytes adicionales de metadatos. El script `embed_knowledge.py` permite reproducir el empaquetado y verificar el hash del payload.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Generación de código frontend: componentes React/TSX, layouts responsive, jerarquía visual, tipografía y comportamiento de formularios.
- Accesibilidad web: navegación por teclado, etiquetado de formularios y flujos de usuario completos.
- Rendimiento web: Core Web Vitals, dimensionado de imágenes, prioridades de carga y mediciones de campo.
- Lógica de ingeniería: restricciones, invariantes, casos límite, ejemplos testeables, edición de repositorios y depuración.
- Datos web: estados de carga y error, cancelación de peticiones, condiciones de carrera y límites seguros de API.
- Soporte de tool calling / function calling: la plantilla preserva el formato de herramientas del llamante.
- Modo de razonamiento (thinking) configurable mediante `enable_thinking`, y control separado del conocimiento frontend con `frontend_knowledge: false`.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del modelo base no se detallan en esta ficha).

## Casos de uso

- Generación de componentes React en local: el modelo produce TSX completo para componentes como un tracker o una búsqueda asíncrona, y la capa de guías refuerza el uso correcto de estado, datos derivados, efectos y claves estables. Adecuado para prototipado rápido sin enviar código a la nube.
- Revisión de código frontend en CI: integrado en un pipeline mediante llama-server y su endpoint compatible con OpenAI, puede señalar problemas de accesibilidad, jerarquía visual o estados de carga/error en los diffs de un pull request.
- Construcción de dashboards accesibles: con la guía de diseño responsive y accesibilidad, genera barras de filtros navegables por teclado, grids de tarjetas reutilizables y estados vacíos claramente separados de los de carga.
- Diagnóstico de rendimiento web: a partir de una descripción de una página, el modelo puede razonar sobre Core Web Vitals, prioridades de carga de imágenes y mediciones de campo, y proponer cambios concretos.
- Asistente de formación interna: desplegado con llama.cpp en una estación de trabajo, sirve como tutor local para equipos que aprenden React, patrones de estado y buenas prácticas de UI, sin coste por token.
- Depuración de lógica de frontend: la guía de ingeniería y lógica ayuda a razonar sobre invariantes, casos límite y condiciones de carrera en peticiones asíncronas, útil para revisar hooks y efectos.
- Evaluación comparativa de prompts: el flag `frontend_knowledge: false` permite comparar con los mismos pesos y ajustes si la capa de guías mejora la salida, útil para equipos que investigan prompt augmentation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente validaciones locales deterministas sobre prompts pequeños:

| Prueba | Con guías | Sin guías |
|---|---|---|
| Comprobaciones automáticas de generación frontend (4 prompts, 26 checks) | 23/26 | 20/26 |
| TSX válido en esbuild (tracker React y búsqueda asíncrona) | sí | no disponible |
| Lógica, thinking desactivado (3 prompts de respuesta exacta) | 1/3 | 0/3 |
| Lógica, thinking activado con límite de 1.600 tokens | alcanza el límite en los 3 prompts | alcanza el límite en los 3 prompts |

Estos resultados son específicos de los prompts y ajustes empleados y no constituyen una evaluación general del modelo.

## Requisitos de hardware

- VRAM estimada: el modelo Q5_K_M ocupa 3,14 GB (2,93 GiB) en disco; la evaluación completa con 8.192 tokens de contexto alcanzó un pico de 4.488 MiB de memoria total de GPU.
- GPU validadas: RTX 5070 con las 33 capas reportadas offloaded y contexto de 8.192 tokens. Cualquier GPU consumer con 6 GB o más de VRAM debería poder ejecutarlo con offload completo a contexto moderado.
- GPU de datacenter (A100, H100) no son necesarias para este tamaño; sí permitirían contextos mucho mayores y mayor throughput.
- Cabe en GPU de consumo: sí, validado en RTX 5070; previsiblemente también en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes AMD con suficiente VRAM.
- Despliegue: llama.cpp (probado con la build b12777 en Windows CUDA) mediante `llama-server` con `--jinja`; el endpoint es compatible con OpenAI (`/v1/chat/completions`). No se documentan otras opciones como vLLM, Ollama o TGI para este GGUF concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B-Frontend-Knowledge (este) | ≈4B | no disponible (validado a 8K) | Frontend/React con guías embebidas | Apache 2.0 | GGUF Q5_K_M |
| Qwen/Qwen3.5-4B (base) | ≈4B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| unsloth/Qwen3.5-4B-GGUF | ≈4B | no disponible | Generalista cuantizado | Apache 2.0 | GGUF (varias cuantizaciones) |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de 3-4B orientados a código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La capa de conocimiento es una guía en tiempo de inferencia: no añade capacidades nuevas al modelo base ni corrige sus limitaciones de conocimiento.
- Las validaciones son pequeñas y deterministas (4 prompts de frontend, 3 de lógica); no deben extrapolarse a producción sin evaluación propia.
- Con thinking activado y un límite de 1.600 tokens, el modelo no llegó a respuesta final en las pruebas de lógica; conviene ajustar el presupuesto de generación.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en APIs concretas, versiones de librerías y detalles de implementación.
- Idiomas soportados no documentados en esta ficha; verificar el comportamiento multilingüe antes de usarlo fuera de inglés.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribución indicada en el fichero NOTICE del repositorio.
- Requiere una build de llama.cpp compatible con Qwen3.5 que respete la plantilla Jinja embebida; clientes que sobrescriban la plantilla del GGUF deben cargar `templates/frontend-knowledge.jinja` manualmente.
- El flag `frontend_knowledge: false` debe enviarse como `chat_template_kwargs` en el endpoint compatible con OpenAI para comparaciones justas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahpah/Qwen3.5-4B-Frontend-Knowledge-GGUF
- Descarga directa del GGUF: https://huggingface.co/ahpah/Qwen3.5-4B-Frontend-Knowledge-GGUF/resolve/main/Qwen3.5-4B-Frontend-Knowledge-Q5_K_M.gguf
- Guías de conocimiento: https://huggingface.co/ahpah/Qwen3.5-4B-Frontend-Knowledge-GGUF/tree/main/knowledge
- Informe de embedding: https://huggingface.co/ahpah/Qwen3.5-4B-Frontend-Knowledge-GGUF/blob/main/validation/embedding-report.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/e87f176479d0855a907a41277aca2f8ee7a09523
- Build de llama.cpp probada: https://github.com/ggml-org/llama.cpp/releases/tag/b12777

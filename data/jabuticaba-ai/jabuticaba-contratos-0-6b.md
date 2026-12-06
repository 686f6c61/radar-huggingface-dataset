# jabuticaba-ai/jabuticaba-contratos-0.6b

## Resumen

Jabuticaba Contracts 0.6B es un especialista multitarea derivado de Qwen3-0.6B mediante cuantización a int4 y exportación a ONNX para ejecución en navegador con WebGPU. Lo desarrolla jabuticaba-ai (con Eduardoworrel como autor de los artefactos asociados) y resuelve tres tareas de decisión acotada en un solo paso forward: clasificación de hipótesis en contratos NDA (ContractNLI), detección de consultas fuera de alcance (CLINC150) y clasificación temática bilingüe inglés-portugués (SIB-200).

Su interés reside en la arquitectura "dual-system": cada tarea tiene una cabeza de decisión que devuelve una opción tipada con probabilidad y margen (sistema 1), y solo cuando el margen es bajo se escala a generación autoregresiva del propio modelo base (sistema 2). Esto permite decidir en milisegundos sobre un grafo de 0,35 GB que se descarga y ejecuta íntegramente en el navegador, sin servidor.

El modelo es deliberadamente pequeño (0,6B parámetros) y especializado, no un asistente general. Su relevancia práctica está en pipelines de clasificación y triaje documental con privacidad por diseño, aunque sus propios resultados muestran que el rendimiento en ContractNLI es bajo (47,5% de balanced accuracy) y que la fidelidad frente al modelo PyTorch de referencia es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con cabezas de decisión por tarea y exportación ONNX Runtime GenAI |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens para entradas de contrato (ContractNLI); el resto de tareas no especifica límite propio |
| Tipos de cuantizacion | int4 (grafo onnxruntime-genai para WebGPU); existen builds alternativos q4f16_1 (MLC/WebLLM) y LiteRT |
| Idiomas soportados | Inglés y portugués |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); layout alternativo Transformers.js; builds MLC y LiteRT |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y le añade una cabeza de decisión por tarea sobre la representación del modelo. Cada cabeza se entrena con un conjunto fijo de palabras de opción: ContractNLI usa "Entailment", "Contradiction" y "Not mentioned"; CLINC150 se formula como clasificación binaria "Yes"/"No" (dentro o fuera de alcance); SIB-200 emplea siete etiquetas temáticas en inglés y sus equivalentes en portugués ("ciência/tecnologia", "viagem", "política", etc.). Cualquier variación en esas palabras cambia el prompt que lee la cabeza y rompe el funcionamiento.

El entrenamiento se realiza sobre las particiones oficiales de ContractNLI (CC BY 4.0), CLINC150 (CC BY 3.0) y SIB-200 (CC BY-SA 4.0); esta última impone la licencia ShareAlike del modelo resultante. La innovación técnica es el esquema de dos sistemas con escalado por margen: la cabeza produce una decisión tipada con probabilidad y margen en un único forward pass, y una política de umbral calibrada sobre datos etiquetados propios puede derivar las respuestas de margen bajo a generación autoregresiva. El repositorio incluye además una cabeza de evidencia (`heads/evidence_cnli/`) que selecciona el fragmento del contrato que sustenta la decisión, aunque la versión 0.1 de la librería s1s2 todavía no la utiliza. No se documentan en la información disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de relaciones en contratos NDA: determinar si una hipótesis se implica, se contradice o no se menciona en el contrato.
- Detección de consultas fuera de alcance (out-of-scope) en dominios de intenciones, formulada como decisión binaria.
- Clasificación temática de texto en siete categorías, en inglés y portugués.
- Decisión tipada en un solo forward pass con probabilidad y margen asociados.
- Escalado condicional a generación de texto (sistema 2) cuando el margen cae por debajo de un umbral configurable.
- Generación de explicaciones breves de la decisión (hasta 64 tokens nuevos en el ejemplo de la model card).
- Ejecución en navegador con WebGPU y fallback a CPU vía onnxruntime-web WASM.
- Selección de evidencia en contratos mediante cabeza dedicada (presente en el repositorio, no integrada aún en la librería).
- No soporta tool calling, function calling ni razonamiento multi-paso general; no dispone de visión ni audio.

## Casos de uso

- Triaje de NDAs en revisión legal: el modelo clasifica en un forward pass si una cláusula propuesta se implica, contradice o no aparece en el contrato, permitiendo priorizar qué documentos requieren revisión humana y evitando enviar texto confidencial a un servidor.
- Enrutado de consultas en asistentes conversacionales: la cabeza CLINC150 decide si una consulta cae dentro del dominio cubierto por el bot o debe derivarse a un humano o a otro sistema, con un umbral de margen ajustable para controlar falsos positivos.
- Moderación y filtrado previo en aplicaciones web: al ejecutarse en el navegador con WebGPU, permite descartar entradas fuera de alcance antes de cualquier llamada de red, reduciendo coste y exposición de datos.
- Etiquetado temático de contenidos en inglés y portugués: clasificación de artículos, tickets o mensajes en siete categorías para alimentar sistemas de recomendación o paneles de analítica, con la ventaja de que el portugués se cubre sin modelo adicional.
- Extracción de evidencia contractual: combinada con la cabeza `evidence_cnli`, permite señalar el fragmento del contrato que sustenta una decisión de implicación, útil en herramientas de revisión asistida (requiere integración manual, ya que s1s2 0.1 no la conduce).
- Demostraciones y prototipos sin infraestructura: el grafo de 0,35 GB se descarga y ejecuta en Chrome sobre una GPU integrada o dedicada, lo que facilita validar flujos de decisión legal o de intenciones en portátiles sin backend.
- Clasificación con escalado selectivo a generación: en un pipeline de atención al cliente, las decisiones de margen alto se resuelven con la cabeza y solo las ambiguas invocan generación, conteniendo el coste computacional.

## Benchmarks y rendimiento

Resultados medidos sobre el grafo int4 con ONNX Runtime CPU (x86), particiones de test oficiales, balanced accuracy por cabeza:

| Test set | Balanced accuracy (%) | Azar (%) |
|---|---|---|
| CLINC150 out-of-scope, n = 2.000 | 75,3 | 50,0 |
| ContractNLI, n = 1.190 | 47,5 | 33,3 |
| SIB-200 inglés, n = 204 | 81,2 | 14,3 |
| SIB-200 portugués, n = 204 | 79,8 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre la partición de desarrollo: CLINC150 82,1 y ContractNLI 47,1. No se ha ejecutado la batería de test completa en navegador.

Fidelidad frente al modelo PyTorch bf16 de referencia, sobre 992 ítems de desarrollo (ContractNLI 442 y CLINC150 550): la decisión coincide en el 77,0% de los ítems con lectura por cabeza (intervalo del 95%: 74,3 a 79,5) y en el 62,0% con lectura por logits. Las cabezas SIB-200 no se midieron por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- Descarga del grafo int4: 0,35 GB; tamaño total del repositorio: 0,4 GB.
- Inferencia en navegador con WebGPU; probado en Chrome sobre Apple M2 Pro.
- Fallback a CPU del navegador (onnxruntime-web WASM) sin WebGPU: 8,9 veces más lento que WebGPU en ContractNLI y 10,9 veces en CLINC150, con decisiones de cabeza idénticas en 116/120 y 119/120 ítems respectivamente (s1s2 ≥ 0.1.1, 120 ítems de desarrollo por tarea).
- VRAM estimada: no disponible de forma explícita; por el tamaño del grafo int4 (0,35 GB) cabe holgadamente en cualquier GPU de consumo con WebGPU, incluidos iGPU de portátiles.
- GPU de servidor (A100, H100) no son necesarias para este artefacto; el modelo de referencia bf16 en PyTorch se ejecutó en GPU de servidor para las mediciones de fidelidad.
- Opciones de despliegue: librería s1s2 (`@s1s2/web`) en navegador, ONNX Runtime GenAI, layout Transformers.js, builds MLC/WebLLM (q4f16_1) y LiteRT.
- Throughput y latencia absolutos: no disponibles; solo se publican las ratios relativas WebGPU frente a WASM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jabuticaba Contracts 0.6B | 0,6B | 2.048 (contratos) | Multitarea con cabezas de decisión, int4, navegador | CC BY-SA 4.0 | Hugging Face, ONNX, MLC, LiteRT |
| Qwen3-0.6B (base) | 0,6B | No disponible en la información | Modelo generativo general | Apache-2.0 | Hugging Face |
| Modelos de clasificación tipo BERT base | ~0,1B | 512 típicamente | Clasificador discriminativo de una sola tarea | Variable | Hugging Face |

La comparación con modelos genéricos de clasificación no está respaldada por datos de benchmarks en la información disponible; el propio autor advierte que usar la cabeza de intenciones de Qwen3-0.6B a 4 bits no es recomendable, dada la baja concordancia (77,0% con lectura por cabeza) con la referencia bf16.

## Limitaciones y advertencias

- ContractNLI alcanza solo 47,5% de balanced accuracy en test, muy por encima del azar (33,3%) pero lejos de un uso desatendido en producción legal.
- Fidelidad baja frente al modelo PyTorch bf16: 77,0% de coincidencia con lectura por cabeza y 62,0% con logits; el autor desaconseja explícitamente el uso de la cabeza de intenciones a 4 bits.
- Las palabras de opción están fijadas por el entrenamiento; sinónimos o traducciones distintas rompen la decisión.
- ContractNLI solo admite NDAs de hasta 2.048 tokens.
- CLINC150 se reduce a clasificación binaria dentro/fuera de alcance, sin identificar la intención concreta.
- Las etiquetas portuguesas de SIB-200 son proyecciones de las inglesas, no anotación nativa; las cabezas SIB-200 no tienen medición de fidelidad.
- La cabeza de evidencia no está integrada en s1s2 0.1 y requiere manejo manual.
- Sin WebGPU, el fallback WASM es entre 8,9 y 10,9 veces más lento.
- Licencia CC BY-SA 4.0 con cláusula ShareAlike por herencia de SIB-200: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- Riesgo de alucinación en el modo sistema 2 (generación de explicaciones); la decisión tipada del sistema 1 no genera texto libre.
- Idiomas limitados a inglés y portugués; sin soporte documentado de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Publicación espejo: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas (LoRA): https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA
- Layout Transformers.js: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-0.6b-transformersjs
- Build MLC/WebLLM q4f16_1: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Build LiteRT: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LiteRT-S1S2
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Paper de referencia: arXiv:2611.15302

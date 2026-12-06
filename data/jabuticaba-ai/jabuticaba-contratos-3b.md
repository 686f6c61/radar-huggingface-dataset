# jabuticaba-ai/jabuticaba-contratos-3b

## Resumen

Jabuticaba Contracts 3B es un modelo especializado de clasificación y decisión estructurada construido sobre SmolLM3-3B de Hugging Face. Lo desarrolla jabuticaba-ai y resuelve tres tareas concretas mediante cabezas dedicadas: determinar si un contrato de confidencialidad (NDA) implica, contradice o no menciona una hipótesis (ContractNLI), decidir si una consulta está dentro o fuera de alcance (CLINC150) y clasificar la temática de un texto en inglés y portugués (SIB-200). Cada decisión se emite en un único forward pass con una probabilidad y un margen asociados.

El modelo sigue un paradigma de doble sistema: un "sistema 1" rápido que produce decisiones tipadas mediante cabezas de clasificación, y un "sistema 2" generativo que se invoca solo cuando el margen de confianza es bajo. Esta arquitectura permite un control fino del coste computacional y de la fiabilidad en producción, algo poco habitual en modelos de 3B parámetros.

La relevancia actual radica en su despliegue en navegador mediante WebGPU con un grafo ONNX int4 de 1,75 GB, lo que lo convierte en una opción viable para aplicaciones cliente sin servidor. La licencia CC BY-SA 4.0 condiciona su uso comercial a la compartición bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B) con cabezas de decisión por tarea y modo generativo para sistema 2 |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens para ContractNLI; no disponible para el resto de tareas |
| Tipos de cuantizacion | int4 (ONNX Runtime GenAI, WebGPU); bf16 en PyTorch de referencia |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); adaptador PyTorch y cabezas en repo separado |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3B parámetros, y añade cabezas de clasificación específicas por tarea sobre la representación del modelo. Cada cabeza lee un conjunto fijo de palabras de opción (por ejemplo, "Entailment", "Contradiction", "Not mentioned" para ContractNLI) y emite una distribución de probabilidad sobre ellas en un único forward pass. El modo generativo del modelo base queda disponible como "sistema 2" para explicar o revisar decisiones de baja confianza.

El entrenamiento se realizó sobre los splits oficiales de ContractNLI (Koreeda y Manning, 2021; CC BY 4.0), CLINC150 (Larson et al., 2019; CC BY 3.0) y SIB-200 (CC BY-SA 4.0). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación principal es el esquema de decisión tipada con escalado condicional: el sistema 1 produce una respuesta cerrada y el sistema 2 se activa solo cuando el margen cae por debajo de un umbral calibrado sobre datos etiquetados propios.

## Capacidades

- Clasificación de relaciones contractuales (ContractNLI): decide si un NDA implica, contradice o no menciona una hipótesis, con probabilidad y margen.
- Detección de consultas fuera de alcance (CLINC150): clasificación binaria dentro/fuera de dominio para consultas de usuario.
- Clasificación temática (SIB-200): siete categorías en inglés y portugués (ciencia/tecnología, viaje, política, deportes, salud, entretenimiento, geografía).
- Decisiones tipadas en un solo forward pass con probabilidad y margen asociados.
- Escalado a modo generativo (sistema 2) para explicar decisiones de baja confianza.
- Generación de texto conversacional heredada del modelo base SmolLM3-3B.
- Despliegue en navegador con WebGPU y fallback a CPU vía WASM.
- Soporte multilingüe limitado a inglés y portugués.
- Cabeza de evidencia para ContractNLI incluida en el repositorio (no accionable desde s1s2 0.1).

## Casos de uso

- Revisión automatizada de NDAs: el modelo clasifica si una cláusula hipotética está implicada, contradicha o no mencionada en el contrato, con contexto de hasta 2.048 tokens, adecuado para NDAs estándar.
- Triaje de consultas en atención al cliente: CLINC150 permite descartar consultas fuera de alcance antes de enrutarlas a un agente humano o a un sistema generativo, reduciendo costes.
- Clasificación temática de contenidos editoriales: SIB-200 en inglés y portugués etiqueta artículos o mensajes en siete categorías para sistemas de recomendación o moderación.
- Aplicaciones web sin backend: el grafo ONNX int4 de 1,75 GB se ejecuta en el navegador con WebGPU, lo que permite procesar contratos o consultas en el cliente sin enviar datos a un servidor.
- Asistencia legal con revisión humana: el margen de confianza y el escalado a sistema 2 permiten marcar casos dudosos para revisión manual, manteniendo la decisión tipada como registro auditable.
- Extracción de evidencia contractual: la cabeza de evidencia (aunque no accionable desde s1s2 0.1) apunta a seleccionar el fragmento del contrato que sustenta cada decisión, útil para herramientas de auditoría.
- Filtrado previo en pipelines de agentes: la detección de consultas fuera de alcance evita que un agente generativo procese peticiones no soportadas.

## Benchmarks y rendimiento

Resultados medidos sobre el grafo int4 con ONNX Runtime CPU (x86) y splits de test oficiales, con exactitud balanceada por cabeza:

| Conjunto de test | Exactitud balanceada (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de alcance, n = 2.000 | 86,9 | 50 |
| ContractNLI, n = 1.190 | 63,1 | 33,3 |
| SIB-200 inglés, n = 204 | 91,4 | 14,3 |
| SIB-200 portugués, n = 204 | 92,7 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre el split de desarrollo: CLINC150 87,1 y ContractNLI 66,0. Los registros de fidelidad frente al modelo bf16 en PyTorch sobre 992 ítems de desarrollo muestran coincidencia del 92,1% con lectura de cabeza (intervalo del 95%: 90,3 a 93,7) y del 89,7% con lectura de logits. Las cabezas SIB-200 no tienen medición de fidelidad por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- Descarga del grafo int4: 1,75 GB.
- Inferencia en navegador con WebGPU: ejecutable en equipos consumer con GPU integrada o dedicada compatible; probado en Apple M2 Pro.
- Fallback a CPU vía onnxruntime-web WASM: 16,5 veces más lento que WebGPU en CLINC150 (unos 30 s por decisión); en ContractNLI con entradas largas, unos 70 s por decisión.
- GPU de servidor: no se especifican requisitos de VRAM para el adaptador PyTorch bf16; el modelo base de 3B en bf16 requiere aproximadamente 6 GB de VRAM, aunque este dato no está confirmado en la información disponible.
- Cabe en GPU consumer para el formato int4; el despliegue principal es cliente (navegador) más que servidor.
- Opciones de despliegue: s1s2 (WebGPU/WASM), ONNX Runtime GenAI; adaptador PyTorch disponible en repositorio separado.
- Throughput y latencia: no disponibles más allá de las cifras de CPU y WebGPU citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jabuticaba-contratos-3b | 3B | 2.048 (ContractNLI) | Clasificación multi-tarea con cabezas | CC BY-SA 4.0 | Hugging Face |
| SmolLM3-3B (base) | 3B | no disponible en la información | Generación de texto general | Apache-2.0 | Hugging Face |
| Modelos NLI genéricos (p. ej. DeBERTa NLI) | 0,1-1,5B | 512 típicamente | NLI binario/multiclase | variable | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores especializados de contratos o NLI) no está disponible con datos de rendimiento en la información proporcionada. El modelo base SmolLM3-3B sirve como referencia de arquitectura y licencia, pero no cubre las tareas específicas de clasificación tipada.

## Limitaciones y advertencias

- ContractNLI solo admite NDAs de hasta 2.048 tokens; contratos más largos quedan fuera del alcance.
- CLINC150 se formula como clasificación binaria dentro/fuera de alcance, no como clasificación de intenciones.
- Las etiquetas de SIB-200 en portugués se proyectan desde el inglés, lo que puede introducir sesgos de traducción.
- Las palabras de opción son fijas por tarea; usar otras palabras cambia el prompt que lee la cabeza y el modelo no funcionará correctamente.
- El rendimiento en CPU es muy lento (unos 30 s por decisión en CLINC150 y unos 70 s en ContractNLI largo), lo que limita su uso sin WebGPU.
- La fidelidad frente al modelo bf16 es del 92,1% en lectura de cabeza, no del 100%; hay un 7,9% de decisiones divergentes.
- Las cabezas SIB-200 no tienen medición de fidelidad publicada.
- La cabeza de evidencia no es accionable desde s1s2 0.1.
- Licencia CC BY-SA 4.0: el uso comercial exige compartir las obras derivadas bajo la misma licencia y mantener la atribución de ContractNLI, CLINC150 y SIB-200.
- Riesgo de alucinación en el modo generativo (sistema 2) heredado del modelo base; las decisiones tipadas del sistema 1 son más controladas pero no infalibles.
- Sesgos conocidos del modelo base y de los datasets de entrenamiento no detallados en la información disponible.
- El modelo solo soporta inglés y portugués.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-3b
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Publicación alternativa: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-LoRA
- Formato Transformers.js: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-3b-transformersjs
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: enlace no disponible en la información proporcionada
- Paper: arXiv:2611.15302 (referenciado en los tags)

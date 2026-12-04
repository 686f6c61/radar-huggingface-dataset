# eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2

## Resumen

Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2 es un especialista multitarea derivado de Qwen3-0.6B, desarrollado por el usuario eduardoworrel. Sobre el modelo base se han entrenado cabezas de decisión independientes para tres tareas de clasificación: ContractNLI (determinar si un contrato de confidencialidad implica, contradice o no menciona una hipótesis), CLINC150 (decidir si una consulta está dentro o fuera del ámbito) y SIB-200 (clasificación temática en inglés y portugués). Cada tarea se resuelve en un único pase forward con una probabilidad y un margen asociados.

El modelo se distribuye en formato ONNX cuantizado a int4 para onnxruntime-genai, con soporte para ejecución en navegador mediante WebGPU a través de la librería s1s2. El paquete pesa 0,35 GB y está diseñado para un patrón de dos sistemas: una decisión rápida (system 1) y una generación de texto opcional de justificación (system 2) que se activa solo cuando el margen de la decisión es bajo.

Es relevante para desarrolladores que necesitan clasificación de contratos o intenciones con latencia mínima y ejecución local en el navegador, aunque los resultados medidos muestran un rendimiento moderado y una fidelidad baja respecto al modelo de referencia en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabezas de clasificación multitarea |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens para ContractNLI; contexto del base Qwen3-0.6B no disponible en la información |
| Tipos de cuantización | int4 (ONNX Runtime GenAI) |
| Idiomas soportados | Inglés, portugués |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); también disponible en Transformers.js, MLC q4f16_1 y LiteRT |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, y añade cabezas de decisión específicas por tarea sobre las representaciones del modelo. Cada cabeza produce una distribución de probabilidad sobre las opciones de su tarea, permitiendo una decisión tipada con confianza y margen en un solo pase forward. Las cabezas se entrenaron con palabras de opción exactas y fijas (por ejemplo, "Entailment", "Contradiction", "Not mentioned" para ContractNLI; "Yes", "No" para CLINC150; y etiquetas temáticas en inglés y portugués para SIB-200), de modo que cualquier variación en la formulación cambia el prompt que lee la cabeza.

El entrenamiento utiliza los conjuntos ContractNLI (CC BY 4.0), CLINC150 (CC BY 3.0) y SIB-200 (CC BY-SA 4.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el patrón dual-system: una decisión rápida con escalado condicional a generación de texto cuando el margen cae por debajo de un umbral calibrado sobre datos propios etiquetados. El grafo ONNX int4 está optimizado para WebGPU, con fallback a CPU vía onnxruntime-web WASM.

## Capacidades

- Clasificación de contratos NDA: determina si una hipótesis se implica, se contradice o no se menciona en el contrato (ContractNLI).
- Detección de consultas fuera de ámbito: clasificación binaria dentro/fuera de ámbito (CLINC150).
- Clasificación temática multilingüe: etiquetado de temas en inglés y portugués (SIB-200).
- Decisión tipada con probabilidad y margen en un único pase forward (system 1).
- Generación de justificación textual bajo demanda (system 2) cuando el margen es bajo.
- Escalado automático configurable mediante umbral de margen calibrado.
- Ejecución en navegador con WebGPU y fallback a CPU.
- Soporte de lectura de logits de etiqueta en los formatos MLC y LiteRT (CLINC150 no recomendado en esos formatos).
- Cabeza de evidencia incluida en `heads/evidence_cnli/` (no soportada aún por s1s2 0.1).

## Casos de uso

- Revisión automatizada de NDAs: el modelo clasifica si una cláusula o hipótesis concreta se implica, contradice o no se menciona en un contrato de hasta 2.048 tokens, útil para triaje previo en herramientas legales.
- Filtrado de consultas en asistentes conversacionales: CLINC150 permite decidir en un pase si una consulta del usuario está dentro del ámbito del bot antes de derivarla a un modelo mayor, reduciendo coste y latencia.
- Etiquetado temático de noticias en inglés y portugués: SIB-200 clasifica artículos en siete categorías, adecuado para pipelines de agregación de contenido con ejecución local.
- Clasificación en el navegador sin servidor: el grafo int4 con WebGPU permite ejecutar el modelo en el cliente, útil para aplicaciones que requieren privacidad de datos o funcionamiento offline.
- Triaje con escalado selectivo: usando el umbral de margen, solo las decisiones dudosas invocan la generación de justificación, optimizando el coste computacional en producción.
- Prototipado rápido de clasificadores especializados: la arquitectura de cabezas por tarea y los manifiestos permiten integrar nuevas tareas sobre el mismo backbone sin reentrenar el modelo completo.
- Verificación de cumplimiento en contratos: combinado con la cabeza de evidencia (cuando esté soportada), puede señalar el fragmento del contrato que respalda una decisión de implicación.

## Benchmarks y rendimiento

Resultados medidos sobre el grafo int4 con ONNX Runtime CPU (x86), splits de test oficiales, precisión balanceada por cabeza:

| Conjunto de test | Precisión balanceada (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de ámbito, n = 2.000 | 75,3 | 50 |
| ContractNLI, n = 1.190 | 47,5 | 33,3 |
| SIB-200 inglés, n = 204 | 81,2 | 14,3 |
| SIB-200 portugués, n = 204 | 79,8 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre el split de desarrollo: CLINC150 82,1 / ContractNLI 47,1.

Registros de fidelidad: n = 992 ítems de desarrollo (ContractNLI 442 y CLINC150 550), en Chrome con WebGPU (Apple M2 Pro), frente al modelo bf16 en PyTorch del mismo especialista: la decisión coincide en el 77,0% de los ítems con lectura de cabeza (intervalo del 95%: 74,3 a 79,5) y en el 62,0% con lectura de logits. Las cabezas SIB-200 no están medidas por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- VRAM estimada: el paquete int4 pesa 0,35 GB; la inferencia en GPU requiere espacio adicional para activaciones y buffers de ONNX Runtime, no cuantificado en la información disponible.
- GPU recomendadas: WebGPU en navegador (probado en Apple M2 Pro); en servidor, cualquier GPU compatible con ONNX Runtime, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del grafo int4; se ha validado en Apple M2 Pro vía WebGPU.
- Despliegue: onnxruntime-genai con WebGPU; fallback a onnxruntime-web WASM en CPU del navegador; también disponible en Transformers.js, MLC (q4f16_1) y LiteRT.
- Latencia y throughput: sin WebGPU, el grafo corre en CPU del navegador 8,9 veces más lento que WebGPU en ContractNLI y 10,9 veces en CLINC150; las decisiones de cabeza coinciden con WebGPU en 116/120 y 119/120 ítems (s1s2 ≥ 0.1.1, 120 ítems de desarrollo por tarea, Chrome en Apple M2 Pro). No se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B especialista) | 0,6 B | 2.048 (ContractNLI) | Clasificación multitarea + generación | CC BY-SA 4.0 | Hugging Face, ONNX/Transformers.js/MLC/LiteRT |
| Qwen3-0.6B base | 0,6 B | No disponible en la información | Generación de texto general | Apache-2.0 | Hugging Face |
| Especialista LoRA en PyTorch (mismo autor) | 0,6 B | No disponible | Clasificación multitarea | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros especialistas de clasificación de contratos o intenciones en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad baja respecto al modelo bf16 de referencia: 77,0% de coincidencia con lectura de cabeza y 62,0% con lectura de logits; el autor no recomienda usar la cabeza de intención de Qwen3-0.6B a 4 bits.
- ContractNLI limitado a NDAs de hasta 2.048 tokens.
- CLINC150 se plantea como clasificación binaria dentro/fuera de ámbito, no como clasificación de intenciones completa.
- Las etiquetas de SIB-200 en portugués se proyectan desde el inglés, lo que puede introducir sesgos de traducción.
- Las cabezas solo funcionan con las palabras de opción exactas del entrenamiento; cualquier variación en la formulación altera el prompt y el resultado.
- La cabeza de evidencia está incluida pero s1s2 0.1 no la controla todavía.
- No se han medido las cabezas SIB-200 en fidelidad por falta de referencias en desarrollo.
- Licencia CC BY-SA 4.0 con cláusula ShareAlike, lo que obliga a compartir obras derivadas bajo la misma licencia; puede ser restrictiva para uso comercial propietario.
- Riesgo de alucinación en la generación de justificaciones (system 2), aunque la decisión tipada se mantiene.
- Sesgos del modelo base Qwen3-0.6B y de los datasets de entrenamiento no documentados en la información disponible.
- El fallback a CPU es entre 8,9 y 10,9 veces más lento que WebGPU, lo que puede ser inviable para aplicaciones interactivas sin aceleración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Adaptador LoRA y cabezas en PyTorch: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA
- Formato Transformers.js: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Formato MLC q4f16_1: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Formato LiteRT: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LiteRT-S1S2
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Paper de referencia: arxiv:2611.15302 (según etiqueta del modelo)

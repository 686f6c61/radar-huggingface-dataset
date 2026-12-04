# eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2

## Resumen

Este modelo es un especialista multi-tarea construido sobre Qwen3-1.7B, desarrollado por el usuario eduardoworrel. No es un modelo de propósito general, sino una adaptación con cabezas de clasificación específicas para tres tareas: ContractNLI (determinar si un acuerdo de confidencialidad implica, contradice o no menciona una hipótesis), CLINC150 (clasificar si una consulta está dentro o fuera de dominio) y SIB-200 (clasificación temática en inglés y portugués). Cada tarea se resuelve en un único forward pass con salida tipada que incluye la decisión, una probabilidad y un margen.

El modelo se distribuye en formato ONNX int4 mediante onnxruntime-genai, lo que permite ejecutarlo directamente en el navegador con WebGPU a través de la librería s1s2. Esta orientación a despliegue en cliente es su característica diferencial: el autor propone un patrón de "sistema dual" (System 1 / System 2) donde la cabeza de decisión resuelve el caso rápido y solo se invoca generación autoregresiva cuando el margen de confianza es bajo.

La relevancia actual reside en su enfoque de decisiones tipadas y calibradas con umbrales ajustables sobre datos propios, más la posibilidad de ejecutar clasificación de contratos y consultas en el navegador sin servidor. El tamaño del repositorio es de 1.0 GB y cuenta con 635 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabezas de clasificación por tarea (decision head) |
| Parámetros totales | 1.7B (modelo base Qwen3-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens para entradas de ContractNLI; no disponible para el resto |
| Tipos de cuantización | int4 (grafo onnxruntime-genai para WebGPU) |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); variantes alternativas en Transformers.js y MLC q4f16_1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y le añade cabezas de decisión específicas por tarea sobre el modelo base. Cada cabeza lee la representación del prompt y produce una distribución sobre las opciones de la tarea, de modo que la decisión se obtiene en un único forward pass con probabilidad y margen asociados. Las opciones están restringidas a palabras exactas definidas en el manifiesto de cada tarea (por ejemplo, "Entailment", "Contradiction", "Not mentioned" para ContractNLI), y cualquier variación léxica altera el prompt que lee la cabeza y puede romper el comportamiento.

El ajuste se realizó mediante un adaptador LoRA más las cabezas, publicado por separado en el repositorio del autor. Los datos de entrenamiento provienen de tres conjuntos: ContractNLI (Koreeda y Manning, 2021; CC BY 4.0), CLINC150 (Larson et al., 2019; CC BY 3.0) y SIB-200 (CC BY-SA 4.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el patrón de sistema dual: la cabeza resuelve la decisión y, si el margen cae por debajo de un umbral calibrado sobre datos propios, se escala a generación autoregresiva conservando la respuesta tipada.

## Capacidades

- Clasificación de relación textual en contratos (ContractNLI): implica, contradice o no menciona, con probabilidad y margen.
- Clasificación de consultas dentro/fuera de dominio (CLINC150) en formato binario.
- Clasificación temática SIB-200 en inglés y portugués (ciencia/tecnología, viaje, política, deportes, salud, entretenimiento, geografía).
- Decisiones tipadas en un solo forward pass con salida estructurada (choice, confidence, margin).
- Escalado condicional a generación de texto (System 2) cuando el margen es bajo, manteniendo la respuesta tipada.
- Generación de texto autoregresiva heredada del modelo base para explicaciones breves de la decisión.
- Ejecución en navegador con WebGPU mediante s1s2, con fallback a CPU vía onnxruntime-web WASM.
- Soporte de umbrales calibrados por cuantil sobre datos de desarrollo etiquetados.
- Cabeza de evidencia para ContractNLI incluida en `heads/evidence_cnli/`, aunque s1s2 0.1 aún no la controla.

## Casos de uso

- Revisión de acuerdos de confidencialidad en el navegador: dado un NDA y una hipótesis, el modelo devuelve si el contrato la implica, la contradice o no la menciona, sin enviar el documento a un servidor, lo que resulta adecuado para equipos legales con requisitos de confidencialidad.
- Triaje de consultas en atención al cliente: CLINC150 en modo binario permite descartar consultas fuera de alcance antes de enrutarlas a un agente humano o a un sistema generativo, reduciendo coste por consulta.
- Clasificación temática de contenidos en inglés y portugués: SIB-200 permite etiquetar artículos o mensajes en siete categorías con una sola pasada, útil para moderación o recomendación ligera.
- Enrutamiento con umbral de confianza: el patrón de escalado `escalate.below` permite derivar solo los casos de margen bajo a un modelo mayor o a revisión humana, optimizando coste y latencia.
- Asistentes embebidos en aplicaciones web: al ejecutarse con WebGPU en el cliente (0.98 GB de descarga), encaja en herramientas de escritorio o extensiones que no pueden depender de infraestructura de servidor.
- Generación de explicaciones auditables: tras la decisión tipada, el modo System 2 produce una frase justificativa, útil en flujos con requisito de trazabilidad de la clasificación.
- Prototipado rápido de clasificadores especializados: al estar las cabezas separadas por tarea y con manifiestos propios, sirve como plantilla para añadir nuevas tareas sobre Qwen3-1.7B.

## Benchmarks y rendimiento

Resultados medidos sobre el grafo int4 con ONNX Runtime CPU (x86) y particiones de test oficiales, con exactitud balanceada por cabeza:

| Conjunto de test | Exactitud balanceada (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de alcance, n = 2.000 | 88,2 | 50 |
| ContractNLI, n = 1.190 | 67,5 | 33,3 |
| SIB-200 inglés, n = 204 | 88,1 | 14,3 |
| SIB-200 portugués, n = 204 | 84,8 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre la partición de desarrollo: CLINC150 91,6 y ContractNLI 64,2. Los registros de fidelidad con n = 992 elementos de desarrollo indican coincidencia de decisión del 90,6 % (intervalo del 95 %: 88,7 a 92,3) con lectura por cabeza y del 84,2 % con lectura por logits, frente al modelo bf16 en PyTorch. Las cabezas SIB-200 no están medidas por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- Descarga del grafo int4: 0,98 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del grafo int4 cabe holgadamente en GPUs de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador (probado en Apple M2 Pro); en servidor, GPUs x86 con ONNX Runtime CPU como referencia de los benchmarks.
- Compatibilidad con GPU de consumo: sí, en el navegador vía WebGPU y en CPU vía WASM.
- Opciones de despliegue: s1s2 (WebGPU/WASM en navegador), onnxruntime-genai, variante Transformers.js y variante MLC (q4f16_1).
- Latencia: en CPU sin WebGPU, 15,0× más lento que WebGPU en CLINC150; entradas largas de ContractNLI tardan unos 43 s por decisión en CPU. El throughput en WebGPU no se detalla más allá de las comparativas anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B especialista) | 1,7B | 2.048 (ContractNLI) | Clasificación multi-tarea con cabezas y ejecución en navegador | CC BY-SA 4.0 | Hugging Face, ONNX int4 |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Generación de propósito general | Apache-2.0 | Hugging Face |
| Adaptador LoRA del mismo autor | 1,7B | no disponible | Mismo especialista en PyTorch | no disponible | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros clasificadores especializados (por ejemplo, modelos NLI dedicados) ni de resultados de benchmarks frente a ellos.

## Limitaciones y advertencias

- ContractNLI solo admite NDAs de hasta 2.048 tokens.
- CLINC150 se formula como clasificación binaria dentro/fuera de alcance, no como clasificación de intenciones completa.
- Las etiquetas de SIB-200 en portugués se proyectan desde el inglés, lo que puede introducir sesgo de traducción.
- Las opciones están restringidas a palabras exactas; cualquier sinónimo o cambio de formato altera el prompt y puede invalidar la decisión.
- El rendimiento en ContractNLI es moderado (67,5 % de exactitud balanceada), por lo que no es adecuado como único mecanismo en decisiones legales de alto riesgo.
- Fidelidad frente al modelo bf16 del 90,6 % con lectura por cabeza, lo que implica aproximadamente un 9 % de divergencia en las decisiones.
- La cabeza de evidencia no está integrada en s1s2 0.1.
- La licencia CC BY-SA 4.0 impone ShareAlike, lo que condiciona el uso comercial y la distribución de obras derivadas.
- Riesgo de alucinación en el modo System 2 (generación), aunque la respuesta tipada se conserva.
- No se han publicado evaluaciones de sesgo ni de robustez fuera de los conjuntos de test indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador LoRA y cabezas en PyTorch: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA
- Variante Transformers.js: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Variante MLC q4f16_1: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/facebook/sib200 (referencia en la model card)

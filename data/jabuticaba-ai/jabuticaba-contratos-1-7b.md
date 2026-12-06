# jabuticaba-ai/jabuticaba-contratos-1.7b

## Resumen

Jabuticaba Contracts 1.7B es un especialista multitarea derivado de Qwen3-1.7B mediante cuantizacion y ajuste fino con cabezas de decision por tarea. Lo desarrolla jabuticaba-ai (con publicaciones paralelas en la cuenta eduardoworrel) y resuelve tres problemas de clasificacion concretos sobre un unico modelo: la implicacion en contratos NDA (ContractNLI), la deteccion de consultas fuera de alcance en un asistente conversacional (CLINC150) y la clasificacion tematica bilingue ingles/portugues (SIB-200). Cada tarea se resuelve en un unico pase forward que devuelve una opcion tipada, una probabilidad y un margen de confianza.

La relevancia del modelo esta en su enfoque de sistema dual: una cabeza de decision rapida ("system 1") resuelve la tarea en una pasada, y solo cuando el margen cae por debajo de un umbral calibrado se invoca la generacion autoregresiva del modelo base ("system 2") para razonar o explicar. Esto permite desplegar clasificacion de contratos y enrutamiento conversacional en el navegador con WebGPU, sin servidor, con un grafo ONNX int4 de 0,98 GB.

El modelo no es un generador de proposito general: es un especialista con pesos derivados de Qwen3-1.7B, empaquetado para la libreria s1s2 (ONNX Runtime GenAI) y con variantes alternativas en Transformers.js y WebLLM. Su licencia es CC BY-SA 4.0 por la inclusion de SIB-200 en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabezas de clasificacion por tarea y lectura de opciones tipadas |
| Parametros totales | 1.700 millones (1.7B, modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens para entradas ContractNLI; el resto de tareas sin limite publicado |
| Tipos de cuantizacion | int4 (onnxruntime-genai, grafo WebGPU); variante MLC q4f16_1; adaptador PyTorch en bf16 |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai), variante Transformers.js, variante MLC/WebLLM, adaptador LoRA PyTorch |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros, y anade cabezas de decision especificas por tarea entrenadas sobre el modelo base. Cada cabeza lee las logits asociadas a las palabras de opcion exactas con las que fue entrenada (por ejemplo, "Entailment", "Contradiction", "Not mentioned" para ContractNLI, o "Yes"/"No" para CLINC150) y produce una distribucion de probabilidad sobre esas opciones junto con un margen. El entrenamiento se realizo sobre los splits oficiales de ContractNLI, CLINC150 y SIB-200 (ingles y portugues), y el adaptador LoRA junto con las cabezas se publica por separado en formato PyTorch.

La innovacion tecnica principal es el esquema de sistema dual: la decision tipada se obtiene en un solo pase forward (system 1), y el modelo puede escalar a generacion autoregresiva (system 2) cuando el margen es bajo, segun un umbral calibrado sobre datos de desarrollo propios (`thresholdFromQuantile`). El grafo se exporta a ONNX int4 para onnxruntime-genai y se ejecuta en el navegador via WebGPU, con fallback a CPU mediante onnxruntime-web WASM. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el ajuste se describe como entrenamiento supervisado de cabezas sobre el modelo base.

## Capacidades

- Clasificacion de implicacion en contratos NDA (ContractNLI): determina si el contrato implica, contradice o no menciona una hipotesis dada.
- Deteccion de consultas fuera de alcance (CLINC150): clasificacion binaria dentro/fuera de dominio para enrutamiento conversacional.
- Clasificacion tematica bilingue (SIB-200): siete categorias en ingles y portugues (ciencia/tecnologia, viaje, politica, deportes, salud, entretenimiento, geografia).
- Decisiones tipadas con probabilidad y margen en un unico pase forward.
- Escalado a generacion autoregresiva (system 2) para explicar o razonar sobre la decision cuando el margen es bajo.
- Cabeza de evidencia para ContractNLI que selecciona el fragmento del contrato que sustenta la decision (incluida en `heads/evidence_cnli/`, aunque la libreria s1s2 0.1 aun no la explota).
- Ejecucion en navegador con WebGPU y fallback a CPU WASM.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente multi-paso: no disponible como tales; el unico flujo multi-paso documentado es el escalado system 1 a system 2.

## Casos de uso

- Revision automatizada de NDAs en el navegador: el modelo puede comprobar si un contrato implica o contradice clausulas concretas (confidencialidad, devolucion de informacion, plazo) sin enviar el documento a un servidor, gracias al grafo int4 de 0,98 GB y a WebGPU.
- Enrutamiento de consultas en asistentes conversacionales: CLINC150 permite decidir en una pasada si una consulta esta dentro o fuera de alcance antes de invocar un LLM mayor, reduciendo coste y latencia en produccion.
- Clasificacion tematica de noticias y contenidos en portugues e ingles: SIB-200 con etiquetas proyectadas desde ingles permite etiquetar articulos en siete categorias con una sola pasada.
- Triaje legal con escalado selectivo: usando el margen calibrado, las decisiones de baja confianza se escalan a generacion para explicar el razonamiento, mientras las de alta confianza se resuelven en milisegundos.
- Extraccion de evidencia contractual: la cabeza de evidencia (aunque aun no integrada en s1s2 0.1) apunta a resaltar el fragmento exacto del contrato que sustenta cada decision, util para herramientas de revision asistida.
- Procesamiento local en entornos con requisitos de privacidad: al ejecutarse en el navegador con WebGPU o CPU WASM, encaja en flujos donde el texto contractual no puede salir del dispositivo del usuario.
- Moderacion y filtrado previo en pipelines de atencion al cliente: la clasificacion binaria dentro/fuera de alcance puede actuar como primera capa antes de un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados medidos sobre el grafo int4 con ONNX Runtime CPU (x86), splits de test oficiales, precision balanceada por cabeza:

| Conjunto de test | Precision balanceada (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de alcance, n = 2.000 | 88,2 | 50 |
| ContractNLI, n = 1.190 | 67,5 | 33,3 |
| SIB-200 ingles, n = 204 | 88,1 | 14,3 |
| SIB-200 portugues, n = 204 | 84,8 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre el split de desarrollo: CLINC150 91,6 / ContractNLI 64,2. Los registros de fidelidad con n = 992 elementos de desarrollo (ContractNLI 442 y CLINC150 550) frente al modelo PyTorch bf16 en GPU de servidor muestran la misma decision en el 90,6% de los casos con lectura de cabeza (intervalo del 95%: 88,7 a 92,3) y en el 84,2% con lectura de logits. Las cabezas SIB-200 no tienen medicion de fidelidad por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- VRAM estimada: el grafo int4 ocupa 0,98 GB de descarga; la inferencia en GPU requiere al menos ese espacio mas overhead de runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (probado en Apple M2 Pro); en servidor, GPU con soporte ONNX Runtime; no se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: si, el grafo int4 de 0,98 GB es apto para GPUs de consumo con WebGPU; en CPU funciona via onnxruntime-web WASM.
- Opciones de despliegue: s1s2 (ONNX Runtime GenAI) en navegador con WebGPU, fallback CPU WASM, variante Transformers.js y variante WebLLM (MLC q4f16_1).
- Latencia y throughput: en CPU, 15,0x mas lento que WebGPU en CLINC150; las entradas largas de ContractNLI tardan unos 43 s por decision en CPU (120 elementos no cupieron en 2 horas). No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jabuticaba Contracts 1.7B | 1,7B | 2.048 (ContractNLI) | Clasificacion multitarea (ContractNLI, CLINC150, SIB-200) | CC BY-SA 4.0 | Hugging Face, navegador |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos especificos de ContractNLI | no disponible | no disponible | Implicacion en contratos | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- ContractNLI solo admite NDAs de hasta 2.048 tokens; contratos mas largos quedan fuera de alcance.
- CLINC150 se plantea como clasificacion binaria dentro/fuera de alcance, no como clasificacion de intenciones multiples.
- Las etiquetas de SIB-200 en portugues son proyectadas desde el ingles, lo que puede introducir sesgos de traduccion.
- Las palabras de opcion deben ser exactamente las del entrenamiento; cualquier variacion cambia el prompt que lee la cabeza y rompe la decision.
- La fidelidad frente al modelo PyTorch bf16 es del 90,6% (lectura de cabeza) y 84,2% (lectura de logits) en datos de desarrollo, no en test.
- La cabeza de evidencia no esta integrada en s1s2 0.1; su uso requiere desarrollo adicional.
- El fallback a CPU es 15x mas lento que WebGPU y puede tardar decenas de segundos por decision en entradas largas.
- Licencia CC BY-SA 4.0 con clausula ShareAlike por la inclusion de SIB-200: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- Riesgo de alucinacion en el modo system 2 (generacion autoregresiva) cuando se pide explicacion de la decision; la decision tipada en si no es generativa.
- No se han publicado evaluaciones de sesgo ni de robustez fuera de los conjuntos de test citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-1.7b
- Variante Transformers.js: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-1.7b-transformersjs
- Variante WebLLM (MLC q4f16_1): https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Adaptador LoRA y cabezas en PyTorch: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-LoRA
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset ContractNLI: https://stanfordnlp.github.io/contract-nli/
- Paper referenciado (arXiv:2611.15302): no disponible como enlace directo en la informacion proporcionada

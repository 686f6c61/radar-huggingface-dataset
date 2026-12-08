# msvishnu/ettin-setnet-48m

## Resumen

EttinSetNet-48M es un modelo de decisión de tipo "System-One" desarrollado por Vishnu Mohan M S (usuario `msvishnu` en Hugging Face). No es un modelo generativo al uso: su función es resolver tareas de enrutamiento, clasificación de intención, selección de herramientas y verificación binaria (sí/no) sin recurrir a decodificación autorregresiva. Con 48 millones de parámetros totales y 28,7 millones activos, evalúa conjuntos de hasta 256 opciones en una única pasada forward sobre un contexto máximo de 7.999 tokens sin truncamiento.

La propuesta central es sustituir llamadas a LLM generalistas en decisiones auxiliares (qué herramienta invocar, si una respuesta está fundamentada, qué intención tiene un mensaje) por un modelo pequeño que corre en CPU de portátil en torno a 50 ms por decisión. Según la model card, alcanza 13,37 en el índice público Decision Index 0.3 (37 benchmarks, 140.178 peticiones), por delante de modelos de 68M a 421M parámetros en esa métrica concreta.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y se publica con pesos en safetensors y un motor de inferencia propio (`engine.py`) que hay que cargar dinámicamente. Es relevante para quienes construyen agentes y pipelines RAG y quieren reducir coste y latencia en las capas de decisión intermedias.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "Hypothesis-First Shared-Prefix Encoding"; no detalla si es transformer, MoE u otra) |
| Parametros totales | 48.009.335 |
| Parametros activos | 28,7M (según model card) |
| Longitud de contexto | 7.999 tokens (sin truncamiento estricto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La model card describe el enfoque como "Hypothesis-First Shared-Prefix Encoding for Efficient Set-Level Decisions". La idea operativa es que el modelo recibe un estado (texto de contexto) y un conjunto de preguntas con criterios candidatos, y puntúa todas las opciones en una sola pasada forward, sin generación token a token. Soporta tres primitivas: `choice` (elegir entre opciones), `noul` (abstención o "ninguna de las anteriores") y `score` (puntuación de una hipótesis). El límite de 7.999 tokens se aplica con truncamiento estricto desactivado: las peticiones que lo superan se marcan como no soportadas en lugar de recortarse.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias. Tampoco se especifica la arquitectura interna (número de capas, dimensiones, mecanismo de atención). El autor publica un benchmark propio, Decision Index 0.3, con 37 tareas y 140.178 peticiones, y un conjunto S1MB-english-v1 con 137 tareas más 6 sintéticas fuera de distribución; los artefactos completos de la ejecución están en el dataset `msvishnu/decision-index-results`.

## Capacidades

- Clasificación de intención en texto (resultados reportados en CLINC150 y BANKING77).
- Enrutamiento y selección de herramientas entre hasta 256 opciones por pasada.
- Abstención explícita mediante la primitiva `noul` (no llamar a ninguna herramienta).
- Verificación binaria sí/no y puntuación de hipótesis (`score`).
- Inferencia de lenguaje natural sobre documentos (ContractNLI) y comprobación de fundamentación en RAG (RAGTruth).
- Evaluación de conjuntos de opciones en una sola pasada, sin decodificación autorregresiva.
- Soporte de contexto largo hasta 7.999 tokens sin truncamiento.
- Solo inglés; no hay soporte multilingüe declarado.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el estado de la conversación y el catálogo de herramientas disponibles, el modelo elige cuál invocar o abstenerse con la primitiva `noul`, evitando una llamada a un LLM grande solo para decidir el siguiente paso.
- Clasificación de intención en atención al cliente: con puntuaciones reportadas de 81,6 en CLINC150 y 70,6 en BANKING77, puede etiquetar mensajes entrantes en categorías operativas antes de derivarlos a un flujo o a un agente humano.
- Verificación de fundamentación en RAG: comprobar si una respuesta generada está respaldada por los documentos recuperados (RAGTruth, 25,4) antes de mostrarla al usuario, como filtro de bajo coste.
- Enrutamiento de bajo consumo en el borde: al ejecutarse en CPU de portátil en torno a 50 ms por decisión, encaja en pasarelas o servicios ligeros que no disponen de GPU.
- Filtrado previo en pipelines de CI/CD o automatización: decidir si una petición requiere una acción concreta (por ejemplo, consultar el estado de un vuelo) frente a responder directamente.
- Análisis de contratos y documentos: inferencia de lenguaje natural sobre cláusulas (ContractNLI, 48,3) para clasificar implicaciones entre fragmentos.
- Puntuación por lotes de candidatos: con ~149 juicios por segundo en una sola GPU, sirve para reordenar o filtrar grandes conjuntos de opciones antes de un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card para Decision Index 0.3 (37 benchmarks, 140.178 peticiones):

| Modelo | Params | Índice público | Índice bruto | Slice de 7 benchmarks |
|---|---:|---:|---:|---:|
| LFM2.5-350M-RLCD | 354,5M | 1,43 | -- | -- |
| Laya | 421,3M | 6,19 | -- | 8,70 |
| Bekko v0 17M | 17,0M | 7,44 | -- | 8,34 |
| Lavoir | 395,9M | 8,85 | -- | -- |
| JevK5 Lite | 300,0M | 10,28 | -- | -- |
| Bekko v0 68M | 68,0M | 13,01 | 33,88 | 13,17 |
| EttinSetNet-48M | 48,0M | 13,37 | 34,92 | 23,33 |
| Von 1.3 | 400,0M | 13,86 | 34,91 | 20,54 |

Cobertura: 140.170 de 140.178 peticiones soportadas (99,994%), 8 no soportadas por superar los 7.999 tokens, 0 errores.

Puntuaciones por área: Retrieval & Classification 29,31 (CLINC150 81,6; BANKING77 70,6); Tools & Automation 19,72 (When2Call 46,2; ToolRet 24,8; API-Bank 21,6); Language Understanding 10,41 (ContractNLI 48,3; RAGTruth 25,4); Arts & Human Taste 7,63 (New Yorker 30,9); Knowledge & Reasoning 1,71.

En S1MB-english-v1 (137 tareas + 6 sintéticas OOD): 39,32 en Full y 23,35 en Synthetic OOD para este checkpoint v2. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 48M parámetros en fp32 los pesos ocupan aproximadamente 0,19 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no especificadas; la model card cita ~149 juicios/s en una sola GPU sin concretar el modelo.
- CPU: el autor reporta ~50 ms por decisión en CPU de portátil, lo que permite despliegue sin GPU.
- Cabe en GPU consumer: sí, por tamaño (menos de 1 GB de pesos).
- Opciones de despliegue: motor propio `engine.py` con `DecisionEngine` (requiere `torch`, `safetensors`, `tokenizers`, `huggingface_hub`, `numpy`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~50 ms por decisión en CPU de portátil; ~149 juicios/s en una sola GPU.

## Comparativa con modelos similares

| Modelo | Params | Índice público DI 0.3 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| EttinSetNet-48M | 48,0M | 13,37 | Apache 2.0 | Hugging Face |
| Bekko v0 68M | 68,0M | 13,01 | no disponible | Hugging Face |
| Von 1.3 | 400,0M | 13,86 | no disponible | Hugging Face |
| Laya | 421,3M | 6,19 | no disponible | Hugging Face |

La comparación se limita al índice propietario del autor; no hay datos públicos de benchmarks estándar para contrastar con modelos de propósito general. En la categoría de clasificación y enrutamiento de bajo coste, EttinSetNet-48M ofrece un índice similar a Von 1.3 con una décima parte de parámetros, aunque queda por debajo en el slice de 7 benchmarks frente a Bekko v0 68M (23,33 frente a 13,17, favorable a EttinSetNet) y por debajo de Von 1.3 en ese mismo slice (20,54).

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe declarado.
- Rendimiento muy bajo en Knowledge & Reasoning (1,71) y en Arts & Human Taste (7,63): no es adecuado para QA enciclopédico ni matemáticas de varios pasos.
- El modelo card advierte explícitamente que no está pensado para conocimiento del mundo ni razonamiento matemático multi-paso.
- Depende de un motor de inferencia propio (`engine.py`) cargado dinámicamente; no es compatible de forma estándar con servidores de inferencia habituales.
- Límite estricto de 7.999 tokens: las peticiones que lo superan se rechazan en lugar de truncarse, lo que puede romper flujos si no se gestiona.
- El índice Decision Index 0.3 es un benchmark propietario del autor; los resultados no son directamente comparables con evaluaciones estándar de la industria.
- Riesgo de alucinación en las puntuaciones: al no ser generativo, el riesgo se traslada a falsos positivos en clasificación y verificación, especialmente en dominios fuera de distribución (Synthetic OOD 23,35).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del dataset de resultados y del motor si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msvishnu/ettin-setnet-48m
- Dataset de resultados del Decision Index: https://huggingface.co/datasets/msvishnu/decision-index-results/tree/main/runs/ettin-setnet-48m
- Cita (BibTeX) incluida en la model card: Mohan M S, Vishnu (2026), "EttinSetNet-48M: Hypothesis-First Shared-Prefix Encoding for Efficient Set-Level Decisions".

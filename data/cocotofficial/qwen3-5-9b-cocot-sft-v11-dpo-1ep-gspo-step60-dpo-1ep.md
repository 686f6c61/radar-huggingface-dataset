# cocotofficial/Qwen3.5-9B-CoCoT-SFT-v11-DPO-1ep-GSPO-Step60-DPO-1ep

## Resumen

Qwen3.5-9B-CoCoT-SFT-v11-DPO-1ep-GSPO-Step60-DPO-1ep es un ajuste fino de Qwen/Qwen3.5-9B publicado por el usuario cocotofficial en Hugging Face. Se trata de un modelo multimodal image-text-to-text orientado a razonamiento espacial y reconstruccion de escenas mediante codigo Three.js, entrenado con un pipeline completo de SFT, DPO y RL (GSPO) sobre datos propios de CoCoT v11.

El modelo parte de los 9.409.813.744 parametros del Qwen3.5-9B base y aplica cuatro etapas secuenciales: SFT v11 con 4.698 ejemplos de reconstruccion espacial en Three.js (2 epocas, 148 pasos), un primer DPO on-policy (1 epoca, 15 actualizaciones sobre 118 pares de preferencia), un RL GSPO de 60 pasos con 480 prompts disjuntos de escena y un segundo DPO (1 epoca, 15 actualizaciones sobre 139 pares). El objetivo es reducir los bucles de razonamiento truncados y mejorar la calidad de la reconstruccion 3D generada.

Su relevancia radica en que demuestra una receta completa de post-entrenamiento sobre un VLM de 9B para una tarea especializada (razonamiento espacial con generacion de codigo Three.js), con evaluacion reproducible en un benchmark propio de 333 preguntas y 999 trayectorias. El repositorio ocupa 18,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_tokens recomendado en inferencia: 65.536) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B base, un VLM de 9B parametros con pipeline image-text-to-text. Sobre esa base se aplica un pipeline de post-entrenamiento en cuatro fases descritas por el autor:

1. SFT v11: 2 epocas, 148 pasos, sobre 4.698 ejemplos de reconstruccion espacial en Three.js (dataset v9 mas handoff Stage 3), con batch global de 64.
2. DPO #1: 1 epoca, 15 actualizaciones, DPO on-policy con FSDP2 de parametros completos sobre 118 pares estrictos de preferencia (60 prompts; 45 pares de validacion). Reduce el truncamiento por bucles de pensamiento a 65k del 93,1% al 98,1% de codigo Three.js valido.
3. GSPO Code-Object-Adv RL: 60 pasos, 480 prompts estrictamente disjuntos de escena respecto a SFT y evaluacion, con ventajas a nivel de objeto sobre tokens de codigo (`code-object-v1`).
4. DPO #2: 1 epoca, 15 actualizaciones, DPO on-policy con FSDP2 muestreado desde GSPO Step-60 sobre 139 pares estrictos (60 prompts: 95 `poor_reconstruction`, 41 `loop_to_cap`, 2 `circular_and_poor`, 1 `circular_similar_quality`; 58 pares de validacion). Reduce el truncamiento de bucles de pensamiento en Stage-1 en un 68% (99/999 a 32/999) y sube `Has Code` del 90,6% al 96,9%, preservando las ganancias espaciales de GSPO.

La innovacion tecnica principal es la combinacion de DPO on-policy con GSPO y ventajas a nivel de objeto de codigo para una tarea de reconstruccion 3D, junto con la evaluacion en dos etapas (Stage 1: generador de codigo Three.js; Stage 2: Self-Reader / QA textual), ambas con modo de pensamiento activado.

## Capacidades

- Generacion de codigo Three.js para reconstruccion de escenas 3D a partir de imagenes.
- Razonamiento espacial multimodal (image-text-to-text) orientado a MMSI, HSS y BEHAVIOR-Spatial.
- Modo de pensamiento (thinking) activable en inferencia (`enable_thinking=True`).
- Evaluacion en dos etapas: generacion de codigo (Stage 1) y lectura/QA textual (Stage 2, Self-Reader).
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles explicitamente; el pipeline usa razonamiento en dos etapas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconstruccion de escenas 3D desde imagenes: el modelo genera codigo Three.js que reproduce la geometria y disposicion espacial de una escena, util en prototipado rapido de entornos 3D y simulacion.
- Evaluacion de razonamiento espacial en investigacion: sirve como referencia reproducible para benchmarks MMSI, HSS y BEHAVIOR-Spatial con 999 trayectorias y tres semillas.
- Generacion asistida de escenas interactivas para web: el codigo Three.js generado puede integrarse directamente en paginas web o demos interactivas.
- Pipeline de post-entrenamiento como receta: el repositorio documenta SFT + DPO + GSPO + DPO sobre un VLM de 9B, util como plantilla para ajustar modelos a tareas de codigo especializado.
- QA visual en dos etapas: el modo Self-Reader permite responder preguntas sobre la escena generada o sobre la imagen original con razonamiento textual.
- Automatizacion de tareas de diseno 3D: reconstruccion de objetos y relaciones espaciales para prototipos de robotica o simulacion de entornos.
- Investigacion en alineacion: los pares de preferencia y las ventajas a nivel de objeto pueden reutilizarse para estudiar DPO on-policy y RL con recompensas de codigo.

## Benchmarks y rendimiento

Evaluacion primaria en el benchmark de 333 preguntas `cocotofficial/333evaluate-set-mmsi-hss` (3 semillas = 999 trayectorias), con grading por `anthropic/claude-opus-5` (reasoning.effort=high, prompt oficial HSS Appendix C.6) en HSS-133 y extraccion fallback `openai/gpt-6.2-sol (medium)` en MMSI-200 no parseado:

| Modelo / etapa (Self-Reader) | Has Code | MMSI +LLM (200) | HSS Pass@1 (133) | HSS Rubric (133) | Combined +LLM (333) | Pooled (/999) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B Visual Baseline (Direct VLM) | — | 39,17 ± 4,04% | 31,83 ± 3,13% | 34,88 ± 2,55% | 36,24 ± 2,84% | 362/999 |
| Qwen3.5-9B Code Baseline (Self-Reader) | 76,9% | 34,17 ± 1,89% | 30,33 ± 4,28% | 32,81 ± 5,41% | 32,63 ± 1,65% | 326/999 |
| SFT v11 (2ep, Self-Reader) | 93,1% | 34,83 ± 2,93% | 48,87 ± 1,30% | 51,67 ± 2,29% | 40,44 ± 2,27% | 404/999 |
| + DPO #1 (1ep, Self-Reader) | 98,1% | 36,67 ± 0,29% | 52,13 ± 1,57% | 53,97 ± 1,29% | 42,84 ± 0,69% | 428/999 |
| + GSPO CodeObjAdv (Step 60, Self-Reader) | 90,6% | 37,50 ± 2,65% | 51,38 ± 1,89% | 54,16 ± 3,27% | 43,04 ± 1,05% | 430/999 |
| **+ DPO #2 (1ep, Self-Reader)** | **96,9%** | **38,67 ± 4,07%** | **51,13 ± 2,60%** | **53,47 ± 2,94%** | **43,64 ± 3,18%** | **436/999** |

Evaluacion auxiliar en `spatial-eval100` (45 MMSI + 15 BEHAVIOR-Spatial + 40 HSS, 3 semillas = 300 trayectorias):

| Modelo / etapa (Self-Reader) | Has Code | MMSI +LLM (45) | BEHAVIOR (15) | HSS Pass@1 (40) | HSS Rubric (40) | Total +LLM (/100) |
|---|---:|---:|---:|---:|---:|---:|
| DPO #1 (1ep, Self-Reader) | 98,67% | 36,30 ± 1,28% | 66,67 ± 13,33% | 39,17 ± 6,29% | 43,61 ± 3,44% | 42,00 ± 1,00 |
| GSPO CodeObjAdv (Step 60, Self-Reader) | 93,33% | 41,48 ± 5,59% | 66,67 ± 6,67% | 38,33 ± 6,29% | 42,85 ± 5,39% | 44,00 ± 3,61 |
| **+ DPO #2 (1ep, Self-Reader)** | **98,00%** | **44,44 ± 2,22%** | **73,33 ± 6,67%** | **37,50 ± 0,00%** | **42,99 ± 1,15%** | **46,00 ± 0,00** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 9.409.813.744 parametros en safetensors (18,8 GB de repo), la inferencia en precision completa requeriria aproximadamente 18-19 GB mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito se reduce, pero no hay datos oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de 24 GB o superiores (A100, H100, RTX 4090) en precisiones reducidas o cuantizacion; en consumer GPU de 16 GB no hay confirmacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Ajustes de inferencia recomendados:
  - Stage 1 (Three.js Coder): temperature=0,6, top_p=0,95, top_k=20, min_p=0,0, presence_penalty=0,0, repetition_penalty=1,0, max_tokens=65.536, enable_thinking=True.
  - Stage 2 (Self-Reader / Text QA): temperature=1,0, top_p=0,95, top_k=20, min_p=0,0, presence_penalty=1,5, repetition_penalty=1,0, max_tokens=65.536, enable_thinking=True.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B base | 9,4B | no disponible | Visual Baseline: Combined 36,24% (333) | Apache 2.0 (base) | Hugging Face |
| Qwen3.5-9B-CoCoT-SFT-v11-DPO-1ep-GSPO-Step60-DPO-1ep | 9,4B | no disponible | Combined 43,64% (333); Total 46,00 (100) | Apache 2.0 | Hugging Face |
| SFT v11 (etapa intermedia del mismo pipeline) | 9,4B | no disponible | Combined 40,44% (333) | Apache 2.0 | Parte del pipeline |
| DPO #1 (etapa intermedia del mismo pipeline) | 9,4B | no disponible | Combined 42,84% (333) | Apache 2.0 | Parte del pipeline |

No se dispone de comparativas con otros modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el autor documenta truncamiento por bucles de pensamiento a 65k tokens (el DPO #2 lo reduce a 32/999 trayectorias, pero no lo elimina), lo que puede producir codigo incompleto o razonamiento circular.
- La evaluacion se realiza con modelos juez externos (`anthropic/claude-opus-5` y `openai/gpt-6.2-sol`), por lo que los resultados dependen de esos graders y no son comparables directamente con benchmarks estandar como MMLU o HumanEval.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el unico dato es max_tokens=65.536 en inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El modelo esta especializado en reconstruccion espacial con Three.js y evaluacion en dos etapas; su uso fuera de ese dominio no esta validado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- El pipeline de evaluacion requiere dos etapas y configuraciones de muestreo distintas; usar los ajustes incorrectos puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-SFT-v11-DPO-1ep-GSPO-Step60-DPO-1ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark primario: https://huggingface.co/cocotofficial/333evaluate-set-mmsi-hss
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

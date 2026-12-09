# garciarsdiego/qwenjusv4

## Resumen

JurisModel-BR v4 (publicado como `garciarsdiego/qwenjusv4`) es un ajuste fino del modelo base Qwen 3.8 27B orientado al dominio juridico brasileño. Lo desarrolla el autor independiente garciarsdiego dentro de un proyecto abierto de caracter educativo ("build in public"), y su objetivo es resolver tareas de la segunda fase del examen de la OAB (Ordem dos Advogados do Brasil): redaccion de piezas practicas y preguntas discursivas, ademas de consulta normativa y recuperacion aumentada sobre legislacion y jurisprudencia.

El modelo parte de una arquitectura Qwen3_5 con atención lineal híbrida (GatedDeltaNet), cuenta con 27.781.427.952 parametros y se distribuye en safetensors BF16 y en cuantizaciones GGUF Q8_0 y Q4_K_M. La model card reporta un resultado de 6,423/10 (29 de 42 examenes aprobados) en el benchmark oficial `maritata-ai/oab-bench` de segunda fase, con RAG v4 y en BF16.

Es relevante porque demuestra que un modelo denso de 27B, ajustado con CPT, SFT, GRPO/RLVR, DPO y RAG, puede competir con modelos mucho mayores en una tarea juridica especializada. La model card advierte explicitamente de que no es un producto juridico certificado ni sustituye a un abogado habilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 con atención lineal híbrida (GatedDeltaNet) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (18 shards, BF16) y GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen 3.8 27B, un transformer denso con atencion lineal hibrida de la familia Qwen3_5 (GatedDeltaNet), segun los tags y la model card. El pipeline de entrenamiento descrito es multi-etapa: continuacion de preentrenamiento (CPT) sobre normativa oficial de 98 leyes vigentes del Planalto y del BCB, SFT multi-frontier con 3.366 ejemplos centrados en la segunda fase de la OAB, GRPO/RLVR determinista sobre piezas y discursivas, micro-DPO calibrado (Step 9, margen +2,488) y una capa de RAG hibrido semantico v4 con Contextual Retrieval sobre 2.246 sumulas y orientaciones jurisprudenciales. El ajuste se realizo con LoRA y Unsloth.

La model card documenta una innovacion practica relevante: la sensibilidad de la arquitectura a la cuantizacion. Los mismos pesos en Q4_K_M (15,84 GiB) degradan la precision de articulos, incisos y estructura de piezas (-16,1 pp de recall estatutario, -1.231 caracteres en piezas, -5,00 pp en OAB-80 cerrada y un fallo en el porton `jur_eval_03`), mientras que en BF16 los 13 portones CNJ pasan y el OAB-80 alcanza 0/320 fallos de parse. Se recomienda Q8_0 o BF16 para maxima fidelidad juridica.

## Capacidades

- Generacion de texto juridico en portugues de Brasil: piezas practicas, preguntas discursivas, fundamentacion normativa.
- Razonamiento multi-paso con etiquetas think para tareas de analisis juridico.
- Recuperacion aumentada (RAG) hibrida semantica sobre legislacion, sumulas y jurisprudencia.
- Abstencion ante preguntas fuera de alcance o sin fundamento normativo verificado.
- Conformidad con controles CNJ 615/2025 segun la model card (13/13 portones criticos en BF16).
- Capacidades multilingues limitadas al portugues; no se documentan otros idiomas.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes, vision ni audio.

## Casos de uso

- Preparacion del examen de la OAB: el modelo genera piezas practicas y respuestas discursivas con estructura y fundamentacion, adecuado por su entrenamiento especifico en la segunda fase.
- Asistencia a estudiantes de derecho: explicacion de institutos juridicos y resolucion de casos practicos con citas normativas, gracias al CPT sobre 98 leyes vigentes.
- Recuperacion normativa con RAG: integrado en un pipeline que recupera sumulas y articulos antes de responder, reduce citas fabricadas (0 segun la model card en 420 respuestas).
- Borradores de documentos juridicos: generacion de minutas y estructuras de piezas que un abogado revisa y valida posteriormente.
- Investigacion academica sobre IA juridica: proyecto abierto y educativo con artefactos de evaluacion publicados, util como base reproducible.
- Clasificacion y analisis de consultas legales: el modelo puede categorizar preguntas por area (administrativo, tributario, penal, empresarial) y orientar la respuesta.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en GGUF Q8_0 o Q4_K_M, permite procesar datos juridicos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

Resultados reportados en la model card para el benchmark oficial `maritata-ai/oab-bench` de segunda fase (examenes 39 a 44, 42 examenes, juez gpt-5.2 en modo estructurado):

| Modelo | Nota oficial (/10) | Piezas (/5,0) | Discursivas (/5,0) | Examenes aprobados |
|---|---|---|---|---|
| gemini-3.1-pro-preview | 9,394 | 4,607 | 4,787 | 42/42 |
| claude-opus-4-6 | 8,815 | 4,363 | 4,452 | 42/42 |
| gpt-5.2 | 8,662 | 4,268 | 4,394 | 42/42 |
| claude-sonnet-4-6 | 8,271 | 4,068 | 4,204 | 42/42 |
| Sabiá-4-2026-01-06 | 7,960 | 4,054 | 3,906 | 42/42 |
| gemini-3.1-flash-lite-preview | 7,604 | 3,715 | 3,888 | 39/42 |
| Sabiazinho-4-2026-01-06 | 6,911 | 3,567 | 3,344 | 34/42 |
| Sabiá-3.1-2025-05-08 | 6,907 | 3,211 | 3,696 | 35/42 |
| Qwen3.5-397B-A17B | 6,687 | 3,236 | 3,451 | 31/42 |
| gpt-5-mini | 6,515 | no disponible | no disponible | no disponible |
| JurisModel-BR v4 (BF16 + RAG v4) | 6,423 | 3,243 | 3,180 | 29/42 |

Otros datos reportados: 50/50 (100%) en LegalBench-BR (50 preguntas constitucionales), 5/5 en RAG hibrido con abstencion, 0 citas fabricadas, 0 caracteres CJK y 0 PII real en 420 respuestas del OAB-Bench. Frente a la version v3 + RAG (6,012, 20/42) la mejora es de +0,411 puntos y +9 examenes; frente a Qwen3.5-35B-A3B (6,174, 24/42) la mejora es de +0,249 puntos y +5 examenes.

## Requisitos de hardware

- BF16 (safetensors, 51,75 GiB): requiere al menos 60 GiB de VRAM; recomendado A100 80GB, H100 80GB o RTX PRO 6000. Rendimiento medido de 49,6 tok/s en RTX PRO 6000 con llama.cpp o vLLM.
- Q8_0 (27,05 GiB): requiere al menos 32 GiB de VRAM; rendimiento medido de 75 a 96 tok/s en RTX PRO 6000. Mejor equilibrio entre fidelidad y coste.
- Q4_K_M (15,84 GiB): requiere 20-24 GiB de VRAM; cabe en RTX 3090, 4090 y 5090. Rendimiento medido de 103,3 tok/s.
- Opciones de despliegue: llama.cpp y vLLM (mencionados en la model card); Ollama y TGI no se documentan en la informacion disponible.
- No cabe en GPU de consumo de menos de 20 GiB de VRAM en ninguna de las cuantizaciones publicadas.
- La model card advierte que Q4_K_M degrada la fidelidad juridica; para produccion juridica se recomienda Q8_0 o BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OAB-Bench 2a fase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JurisModel-BR v4 | 27,78B denso | no disponible | 6,423 (29/42) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-35B-A3B | 35B MoE (3B activos) | no disponible | 6,174 (24/42) | no disponible | Hugging Face |
| Qwen3.5-397B-A17B | 397B MoE (17B activos) | no disponible | 6,687 (31/42) | no disponible | Hugging Face |
| Sabiá-3.1 | no disponible | no disponible | 6,907 (35/42) | no disponible | API |
| Sabiazinho-3 | no disponible | no disponible | 6,118 (26/42) | no disponible | API |

JurisModel-BR v4 supera a Qwen3.5-35B-A3B y a Sabiazinho-3, y queda por debajo de Qwen3.5-397B-A17B en la nota global, aunque segun la model card lo supera en 4 de 7 areas juridicas (administrativo 7,41; tributario 6,59; penal 6,42; empresarial 5,56). Los datos de contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto juridico certificado y no sustituye a un abogado habilitado; la propia model card lo declara herramienta educativa y experimental.
- Riesgo de alucinacion: aunque la model card reporta 0 citas fabricadas en 420 respuestas, el modelo puede generar referencias normativas incorrectas en usos fuera del benchmark.
- La cuantizacion Q4_K_M degrada de forma medible la precision de articulos, incisos y estructura de piezas; no se recomienda para produccion juridica.
- Cobertura limitada al portugues de Brasil; no se documenta rendimiento en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar casos con documentos extensos.
- Entrenado sobre legislacion federal del Planalto y BCB; puede no cubrir normativa estatal, municipal o jurisprudencia no incluida en el corpus.
- El proyecto es de autor individual con 0 descargas y 0 likes en el momento de la consulta; falta validacion independiente de los resultados reportados.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara el modelo como educativo y no certificado para asesoramiento juridico real.
- No se documenta soporte de tool calling, agentes o vision, lo que limita su integracion en pipelines automaticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/garciarsdiego/qwenjusv4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version anterior v3: https://huggingface.co/garciarsdiego/qwenjusv3
- Benchmark OAB: https://huggingface.co/maritata-ai/oab-bench
- Repositorio de evaluacion: carpeta `eval/` del repositorio del modelo
- Checksums: `SHA256SUMS.txt` en el repositorio del modelo

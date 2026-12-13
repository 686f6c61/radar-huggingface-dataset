# nbKPS/Vellum-v3-GGUF

## Resumen

Vellum-v3 es un ajuste fino (post-entrenamiento) del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado de forma independiente por Kith Precision Services (usuario `nbKPS` de Hugging Face). No está hecho ni respaldado por Thinking Machines Lab. Se distribuye en formato GGUF y está orientado a tareas de código, razonamiento y flujos agénticos con llamadas a herramientas nativas. El modelo tiene 26.976.354.816 parámetros totales (aproximadamente 27.000 millones) y una arquitectura de mezcla de expertos (MoE) según las etiquetas del repositorio.

La innovación principal declarada por el autor es una arquitectura recurrente con bucle nativo (`inkling2_loop`, 24 capas con 3 pasadas recurrentes) sobre la que se aplican controladores de bucle nativos y LoRA en la salida de atención. El ajuste se realizó nativamente en Apple Silicon Metal mediante la herramienta open source Kith Incubator, con una metodología de selección on-policy y destilación de preferencias (OPD) a partir de una versión anterior del mismo linaje (Inkwell v2).

El modelo se publica bajo licencia Apache 2.0, con dos empaquetados GGUF (MXFP4 de 14,0 GiB e IQ2_M de 10,1 GiB) pensados para despliegue local en hardware de consumo y estaciones de trabajo. La relevancia actual radica en su enfoque en eficiencia de razonamiento (reducción de tokens de cadena de pensamiento) y en la preservación byte a byte de los tensores de expertos, lo que facilita su integración en runtimes existentes sin cambios de kernel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente nativo (`inkling2_loop`, 24 capas × 3 pasadas) |
| Parametros totales | 26.976.354.816 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (14,0 GiB), IQ2_M (10,1 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato base del modelo original) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y se post-entrena con una arquitectura recurrente de 24 capas con 3 pasadas (`inkling2_loop`). Sobre esa base se añaden controladores de bucle nativos en los bloques 6 a 17 (`loop_msg_query`, `loop_q/k/v/ffn_ctrl_forget`, `loop_ffn_ctrl_gain`, con escala 0,6) y adaptadores LoRA en la salida de atención de los bloques 14 a 23 (`r=16`, `α=32`, escala 1,0). El entrenamiento se realizó de forma nativa en Apple Silicon Metal con la herramienta Kith Incubator.

La metodología combina selección on-policy de turnos completos (207 turnos de entrenamiento y 23 de validación, en dominios agentic, coding, reasoning y swe, con `tool_calls` nativas y 0 IDs sellados) y una destilación de preferencias OPD con recorte a cero (`adv_t = max(lp_Inkwell_v2 - lp_Vellum, 0)`) a partir de Inkwell v2 (902/904). Los 118 tensores modificados se fusionaron en F32 exacto, manteniendo cada tensor de experto byte-idéntico en su cuantización original (MXFP4 o IQ2_M). No se declaran cambios de runtime, ABI ni kernel en los backends Apple Silicon Catalyst-Metal, AMD Strix Halo Catalyst-AQL ni Vulkan/CUDA de Annul.

## Capacidades

- Generación de texto conversacional con plantilla de chat fijada (`chat_template.jinja`, plantilla Inkling-2 `53a9035f`).
- Razonamiento multi-paso con modo de esfuerzo configurable (`EFFORT=low` en la evaluación reportada).
- Generación de código y tareas de ingeniería de software (categorías `coding` y `swe` en la evaluación del autor).
- Llamadas a herramientas nativas (`tool_calls`) y flujos agénticos.
- Razonamiento matemático y científico (categorías `math` y `science`).
- Capacidad de control de formato estricto (formato 738/738 en la evaluación reportada).
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o CLI para autocompletado y refactorización, aprovechando su entrenamiento específico en `coding` y `swe` y su empaquetado GGUF de 10,1 GiB (IQ2_M) para portátiles con GPU de consumo.
- Agentes autónomos con tool calling: adecuado para pipelines que requieren llamadas a funciones nativas y razonamiento multi-paso, dado el énfasis del entrenamiento en turnos con `tool_calls` y en la reducción de tokens de razonamiento (p50 de 295 caracteres, p95 de 945).
- Automatización de tareas de ingeniería de software: generación de parches, revisión de código y resolución de incidencias en entornos CI/CD, con formato de salida controlado (738/738 en la evaluación del autor).
- Tutoría y resolución de problemas matemáticos y científicos: el modelo reporta 171/171 en matemáticas y 150/150 en ciencia en el tablero interno del autor, lo que lo hace apto para asistentes educativos con verificación de formato.
- Despliegue en estaciones de trabajo Apple Silicon: el autor declara entrenamiento y verificación en Metal, y compatibilidad con los backends Catalyst-Metal, Catalyst-AQL y Vulkan/CUDA de Annul, lo que permite ejecución local sin GPU dedicada.
- Evaluación de razonamiento eficiente: útil para investigadores que comparan longitud de cadena de pensamiento frente a precisión, ya que el modelo declara reducciones del 11,2 % en razonamiento medio y del 36,3 % en la cola máxima frente a Vellum-v1 en el A/B de 152 partidas.
- Prototipado de asistentes conversacionales con contexto de sesión: la plantilla de chat fijada y el formato estricto facilitan la integración en aplicaciones de chat multi-turno, aunque la longitud de contexto no está publicada.

## Benchmarks y rendimiento

Los datos siguientes son reportados por el creador en la model card, con configuración `EFFORT=low TEMP=0.85 TOP_P=1 TOP_K=0 MIN_P=0.05`. No son resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han verificado de forma independiente.

| Evaluacion | Resultado |
|---|---|
| Tablero completo 904 partidas | 898/904 (99,34 %) |
| Partidas no vistas (692/697) | 99,28 % |
| Math | 171/171 (100,0 %) |
| Science | 150/150 (100,0 %) |
| Coding | 149/150 (99,3 %) |
| SWE | 149/150 (99,3 %) |
| Reasoning | 148/150 (98,7 %) |
| Agentic | 131/133 (98,5 %) |
| Tier hard | 60/60 (100,0 %) |
| Tasa de turnos saludables | 0,9956 |
| Formato | 738/738 (100,0 %) |
| Razonamiento p50 / p95 | 295 / 945 caracteres |
| A/B 152 partidas vs Vellum-v1 | 152/152 (100,0 %) vs 151/152 (99,3 %) |
| Reduccion de razonamiento vs Vellum-v1 | -11,2 % medio, -36,3 % cola maxima |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,0 GiB para el empaquetado MXFP4 y 10,1 GiB para el IQ2_M, sin contar overhead de contexto ni caché KV.
- GPU recomendadas: no disponible de forma explícita; el autor cita Apple Silicon (Catalyst-Metal), AMD Strix Halo (Catalyst-AQL) y backends Vulkan/CUDA de Annul.
- Cabe en GPU de consumo: el IQ2_M de 10,1 GiB es compatible con GPUs de 12 GB o más; el MXFP4 de 14,0 GiB requiere 16 GB o más.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el autor menciona el runtime Annul con backends Catalyst-Metal, Catalyst-AQL y Vulkan/CUDA. vLLM y TGI no están confirmados para este empaquetado GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vellum-v3 | ~27B (MoE) | no disponible | Apache 2.0 | GGUF | Ajuste de Inkling-2-Mini, orientado a coding y agentic |
| Vellum-v1 | no disponible | no disponible | no disponible | no disponible | Mismo linaje; Vellum-v3 reporta 152/152 frente a 151/152 en A/B de 152 partidas |
| Inkwell v2 | no disponible | no disponible | no disponible | no disponible | Modelo de referencia para la destilación OPD; 902/904 en el tablero del autor |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | safetensors | Modelo base de Thinking Machines Lab |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks son reportados por el creador y no han sido verificados de forma independiente; el tablero de 904 partidas es una evaluación interna, no un benchmark estándar.
- El modelo es un derivado independiente y no está respaldado por Thinking Machines Lab; la calidad del ajuste depende de la metodología del autor.
- La longitud de contexto no está publicada, lo que limita la planificación de despliegues con ventanas largas.
- Los idiomas soportados no están declarados; no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; la evaluación interna mide formato y corrección en tareas acotadas, no fidelidad factual abierta.
- La destilación OPD desde Inkwell v2 puede heredar sesgos y errores de ese modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica con 0 descargas y 0 likes en el momento de la ficha.
- El empaquetado IQ2_M implica pérdida de precisión frente a MXFP4; el autor declara que los tensores de expertos se mantienen byte-idénticos, pero no se detalla el impacto en calidad.
- No hay información sobre latencia, throughput ni requisitos mínimos de memoria para contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Vellum-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Kith Incubator (repositorio): https://github.com/Kith-Precision-Services
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Ficha del autor en OnPremModels: https://onpremmodels.com/u/nbkps
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

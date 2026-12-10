# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF es una cuantización GGUF del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated, una variante del checkpoint DeepSeek-V4.1-Flash de 748.494.643.824 parametros (arquitectura MoE) a la que se le ha ablacionado la dirección de rechazo (refusal direction). El trabajo de cuantización lo firma HumanjavaEnterprises, que publica tanto este build propio como un repack del cuantizado GSQ-RCO de ISTA-DASLab.

El objetivo declarado del autor es permitir ejecutar un modelo de 748B en una única tarjeta de 96 GB más RAM del sistema, usando llama.cpp upstream en su versión de noviembre de 2026 o posterior. Para ello emplea un mapa de tipos por tensor IQ2_XXS mix (GSQ-RCO) y una imatrix calculada por el propio autor sobre los 15.360 expertos del modelo. El resultado son 26 ficheros GGUF que suman 252,1 GB de repositorio, con pesos a unos 2,6 bits por peso.

El modelo es relevante por dos motivos: demuestra que es viable servir un MoE de 748B en hardware de una sola GPU con expertos en RAM host y caché LRU en VRAM, y lo hace sobre una variante sin safety tuning, lo que plantea implicaciones éticas y de cumplimiento que el propio autor reconoce. La licencia es MIT, pero el modelo no está filtrado ni moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (DeepSeek-V4.1-Flash), con ablación de dirección de rechazo |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible (el autor menciona 15.360 expertos enrutados, sin detallar activos) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución del autor (`-c 32768`); máximo arquitectónico no disponible |
| Tipos de cuantizacion | IQ2_XXS mix con mapa de tipos por tensor GSQ-RCO e imatrix propia; ~2,6 bits por peso |
| Idiomas soportados | no disponible (los evals se hicieron con 20 prompts en inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (26 shards, `*-000NN-of-00026.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek-V4.1-Flash con 748.494.643.824 parametros y 15.360 expertos enrutados, según la model card. Sobre ese checkpoint, OBLITERATUS aplicó una ablación de la dirección de rechazo (refusal direction ablated) en precisión BF16; HumanjavaEnterprises no realizó ablación, fine-tuning ni merging propios, sino que cuantizó esos pesos a GGUF.

La innovación técnica de este build es doble. Por un lado, reutiliza el mapa de tipos por tensor GSQ-RCO de ISTA-DASLab, que asigna precisiones distintas a distintos tensores. Por otro, calcula una imatrix propia sobre el modelo completo, cubriendo los 15.360 expertos, lo que mejora la asignación de bits en las capas expertas. El resultado son pesos a ~2,6 bits con una perplejidad en wikitext-2 de 3,638 ± 0,040 frente a 3,507 ± 0,040 del cuantizado de ISTA sobre el modelo base. El autor no detalla el número de tokens de entrenamiento del modelo original ni la composición del dataset, y tampoco si hubo RLHF o DPO; esa información corresponde al checkpoint DeepSeek-V4.1-Flash original y no se incluye en la model card de esta cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con llama-server y parámetro `enable_thinking` para activar o desactivar el modo de razonamiento.
- Razonamiento matemático: 97,2% en GSM8K (250 muestras) según los evals del autor.
- Conocimiento general: 83,6% en MMLU (500 muestras).
- Generación de código: el autor reporta mejoras de throughput con decodificación especulativa DSpark específicamente en código (80-102 tok/s frente a 63-74 tok/s en prosa), lo que sugiere buen comportamiento en ese dominio, aunque no se aportan benchmarks de HumanEval ni similares.
- Modo thinking opcional, desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Capacidades multilingües: no verificadas; los evals se limitaron a 20 prompts en inglés.
- Tool calling y function calling: no documentado en la model card.
- Capacidades de agente y multi-step reasoning: no documentadas explícitamente.

## Casos de uso

- Despliegue de un MoE de 748B en una sola GPU de 96 GB: el caso de uso central de este build. Con `--moe-cache-mib 80000` y `-ot '_exps=CPU'`, los expertos enrutados viven en RAM host y los más usados se cachean en VRAM mediante una LRU, lo que permite servir el modelo con 63-74 tok/s de decode y 500-580 tok/s de prefill en caliente.
- Generación de código en producción asistida por especulación: añadiendo el drafter DSpark Q8_0 (8 GB, MIT) se alcanzan 80-102 tok/s en código con una tasa de aceptación de drafts del 78-84%, adecuado para autocompletado o generación de parches en pipelines de CI/CD.
- Investigación sobre ablación de direcciones de rechazo: el modelo permite estudiar cómo varía el comportamiento de rechazo entre cuantizaciones (7 de 20 prompts con rechazo suave en este build frente a 19 de 20 en el cuantizado del modelo base), un caso práctico para estudiar el efecto de la cuantización sobre las propiedades de seguridad.
- Evaluación de técnicas de cuantización extrema: con ~2,6 bits por peso y una imatrix calculada sobre 15.360 expertos, sirve como banco de pruebas para medir la degradación de perplejidad (3,638 frente a 3,507) y su impacto en tareas de conocimiento y matemáticas.
- Experimentación con decodificación especulativa en llama.cpp: el autor documenta la comparativa entre 2 y 3 tokens de draft y el efecto de `ngram-mod`, útil para ajustar configuraciones de inferencia en modelos MoE grandes.
- Reproducción de builds propios: el repositorio HumanjavaEnterprises/deepseek-v41-upstream incluye receta, herramientas y evals, de modo que el flujo se puede aplicar a cualquier checkpoint de DeepSeek-V4.1-Flash y adaptar el mapa de tipos o la imatrix.
- Escenarios de investigación que requieran contenido que un modelo estándar rechazaría: el autor advierte que el modelo produce contenido que un modelo stock rechaza; su uso queda bajo responsabilidad del operador y requiere controles de cumplimiento propios.

## Benchmarks y rendimiento

| Metrica | Este build | ISTA GSQ-RCO (modelo base) |
|---|---|---|
| Perplejidad wikitext-2 | 3,638 ± 0,040 | 3,507 ± 0,040 |
| GSM8K (250) | 97,2% | 97,2% |
| MMLU (500) | 83,6% | 84,4% |
| Rechazos en spot check (20 prompts) | 7 | 19 |

Rendimiento de inferencia medido el 2026-11-03 en una tarjeta de 96 GB, sin especulación y con `cache_prompt:false`: 63-74 tok/s de decode y 500-580 tok/s de prefill en caliente. Con decodificación especulativa DSpark: 80-102 tok/s en código (+30-45%, 78-84% de drafts aceptados) y 68-74 tok/s en prosa. El autor señala que los 8,8 tok/s de la ejecución de evals se debieron a un bug de prompt-cache del harness, no al modelo.

## Requisitos de hardware

- VRAM: una GPU de 96 GB (por ejemplo, RTX Pro 6000 o similar) con `--moe-cache-mib 80000`; con DSpark hay que reducir la caché a 72000 MIB para hacer sitio al drafter de 8 GB.
- RAM host: ~130 GB libres; el proceso ocupa 126 GiB residentes con `-lm none`. La tabla Engram de 105 GB se lee de forma perezosa desde disco.
- Almacenamiento: 252,1 GB de repositorio más espacio para el drafter (8 GB) si se usa especulación.
- GPU consumer: no cabe en tarjetas de 24 GB ni de 48 GB con esta configuración; el autor indica que con una tarjeta más pequeña hay que reducir `--moe-cache-mib` y esperar menos rendimiento.
- Software: llama.cpp upstream de 2026-11-03 o posterior (el autor usa `ca8daad1`), que incluye el fix de prompt-cache para el issue #30944; también se requiere la PR #29887 para la caché LRU de expertos.
- Despliegue: `llama-server` con `-ngl 99`, `-fa on`, `-ub 2048`, `-t 16` y `-ot '_exps=CPU'`. No se documentan opciones con vLLM, TGI u Ollama para este build.
- Latencia y throughput: ver sección de benchmarks; el rendimiento mejora durante los primeros cientos de tokens mientras se llena la caché de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad wikitext-2 | GSM8K | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Este build (HJ imatrix IQ2_XXS) | 748B MoE | 32.768 en el ejemplo | 3,638 | 97,2% | 83,6% | MIT | GGUF |
| ISTA GSQ-RCO (modelo base) | 748B MoE | no disponible | 3,507 | 97,2% | 84,4% | MIT (según repo) | GGUF |
| OBLITERATUS BF16 | 748B MoE | no disponible | no disponible | no disponible | no disponible | MIT | safetensors (no verificado) |

No se dispone de datos de benchmarks de otras alternativas de la misma categoría en la información proporcionada; la comparación se limita a las tres variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- Modelo ablacionado y sin safety tuning: el autor indica explícitamente que produce contenido que un modelo stock rechaza y que la responsabilidad de uso recae en el operador. No hay filtrado ni moderación.
- Los rechazos se reducen pero no se eliminan: 7 de 20 prompts del spot check siguen obteniendo rechazo suave, frente a 19 de 20 del modelo base.
- El autor no ha verificado si el cuantizado a ~2,6 bits preserva el mismo grado de ablación que el BF16 original; no puede separar cuánto de los 7 rechazos proviene de la ablación y cuánto de la cuantización.
- Los evals son limitados: 20 prompts en inglés, temperatura 0, thinking desactivado y una heurística de palabras clave leída a mano. No es un benchmark; otros idiomas, temas, conversaciones largas o el modo thinking pueden comportarse de forma distinta.
- Solo se midieron matemáticas (GSM8K), conocimiento (MMLU) y perplejidad; no hay datos de código, tool calling, agentes ni multilingüismo.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos: no documentados en la model card.
- La decodificación especulativa a temperatura 0 no es bit-idéntica a la decodificación normal (issue #31472), por lo que las evaluaciones deben ejecutarse con especulación desactivada.
- Requiere versiones muy concretas de llama.cpp (2026-11-03 o posterior); versiones anteriores pueden fallar por el bug de prompt-cache #30944 o por no soportar la caché LRU de expertos.
- La licencia MIT permite uso comercial, pero el operador debe evaluar el cumplimiento normativo al desplegar un modelo sin moderación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Repack GSQ-RCO del mismo autor: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Repositorio de receta y herramientas: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Evals: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md
- Drafter DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Issue llama.cpp #30944 (prompt-cache): https://github.com/ggml-org/llama.cpp/issues/30944
- Issue llama.cpp #31472 (especulación a temperatura 0): https://github.com/ggml-org/llama.cpp/issues/31472
- Paper referenciado en tags (arXiv 2406.11717): https://arxiv.org/abs/2406.11717

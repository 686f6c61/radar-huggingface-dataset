# lamda-effml/Qwen3-8B-DLeap-b8

## Resumen
Qwen3-8B-DLeap-b8 es un modelo borrador (draft model) para decodificación especulativa en bloque, desarrollado por lamda-effml (LAMDA-effML) como parte del framework DLeap. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa junto al modelo objetivo Qwen/Qwen3-8B (modo no-thinking, `enable_thinking=False`) y propone hasta 7 tokens por paso de verificación.

DLeap (Scaling Parallel Speculative Decoding via Conditional Context Retrieval) aborda el cuello de botella de la decodificación especulativa paralela: en lugar de generar cada token candidato de forma independiente, mantiene un pool top-K de candidatos por posición y aplica una Conditional Refinement Layer (CRL) que consulta en paralelo el KV cache de contexto (solo lectura) para reordenar los candidatos, seguida de un table walk que selecciona una secuencia coherente en una sola pasada. El checkpoint pesa 1.813.742.983 parámetros (7,3 GB en safetensors) y se distribuye con licencia Apache 2.0.

Su relevancia radica en que mejora el speedup de la decodificación especulativa paralela respecto a borradores comparables (DFlash, DSpark, DFlash 2) bajo la misma geometría de backbone de 5 capas, con un speedup medio de 4,12× en decodificación greedy y 3,70×-4,04× en decodificación estocástica sobre 9 benchmarks. Está pensado para despliegues con vLLM mediante un fork específico (`vllm-dleap`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de 5 capas; borrador paralelo en bloque con Conditional Refinement Layer (CRL) y Null Candidate probe |
| Parametros totales | 1.813.742.983 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen3-8B y de la configuración del servidor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un borrador de decodificación especulativa paralela en bloque de tamaño 8 (7 tokens propuestos por paso de verificación). Su backbone de 5 capas genera un pool top-K de candidatos por posición en una única pasada paralela; a continuación, la Conditional Refinement Layer (CRL) consulta el contexto cacheado (KV en modo solo lectura) en paralelo para todos los candidatos predecesores y reordena cada pool. Un table walk rápido selecciona después una secuencia de borrador coherente a velocidad de una sola pasada. Adicionalmente, un probe ligero de Null Candidate estima fallos de recall para truncar sufijos de borrador de baja aceptación en escenarios de alta concurrencia (verificación dinámica adaptativa).

El entrenamiento se realiza desde cero de forma conjunta con una Role-Aligned Loss, y según la model card todos los borradores paralelos comparados (DFlash, DSpark, DFlash 2 y DLeap) comparten la misma geometría de backbone de 5 capas y se entrenaron con los mismos datos y esquemas de optimizador. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El checkpoint está especializado en el modo no-thinking de Qwen3-8B.

## Capacidades
- Generación de borradores especulativos de hasta 7 tokens por paso de verificación para Qwen/Qwen3-8B en modo no-thinking.
- Decodificación especulativa sin pérdida mediante muestreo probabilístico (`draft_sample_method: probabilistic`) para temperatura > 0, con caída automática a coincidencia greedy exacta a temperatura 0.
- Verificación dinámica adaptativa mediante Null Candidate probe para truncar sufijos de baja aceptación bajo concurrencia media o alta.
- Integración con servidores vLLM (fork `vllm-dleap`, rama `dleap`) y exposición mediante API compatible con OpenAI.
- Soporte de captura completa de CUDA Graph para la ejecución del borrador y la verificación del objetivo.
- No es un modelo de propósito general: no genera respuestas finales, no soporta tool calling ni agentes por sí mismo, y sus capacidades lingüísticas, de razonamiento o de código dependen íntegramente del modelo objetivo Qwen3-8B.
- Capacidades multilingües: no disponibles (heredadas del modelo objetivo, no documentadas para el borrador).

## Casos de uso
- Aceleración de inferencia de Qwen3-8B en producción: desplegar el borrador junto al objetivo en vLLM para reducir la latencia por token en tareas de generación de texto, con un speedup medio medido de 4,12× en decodificación greedy a concurrencia 1.
- Servicio de chat interactivo con API OpenAI: usar el servidor vLLM con el borrador para responder peticiones de chat multi-turno del modelo objetivo, manteniendo compatibilidad con clientes OpenAI y muestreo estocástico sin pérdida.
- Generación de código asistida: en benchmarks de código (HumanEval, MBPP, LCB) el borrador alcanza speedups de 4,07×-5,07× en greedy, lo que lo hace adecuado para entornos de autocompletado o generación de código con Qwen3-8B.
- Razonamiento matemático de alto rendimiento: en GSM8K y MATH el speedup medio es de 4,83× y 4,88× en greedy, útil para pipelines de resolución de problemas matemáticos donde la latencia de generación es crítica.
- Despliegue con alta concurrencia: activar `enable_adaptive_verification` para truncar borradores de baja aceptación y mantener el throughput cuando el servidor atiende múltiples peticiones simultáneas.
- Investigación en decodificación especulativa: servir como referencia reproducible para comparar métodos de borrador paralelo (DFlash, DSpark, DFlash 2) bajo la misma geometría y datos de entrenamiento.
- Evaluación de infraestructura de inferencia: medir el impacto de CUDA Graph, prefix caching y tamaño de bloque especulativo en el rendimiento de vLLM V1 con un objetivo de 8B.

## Benchmarks y rendimiento
Los resultados publicados miden speedup wall-clock frente a decodificación autorregresiva y longitud media aceptada (τ), a concurrencia c = 1, sobre 9 benchmarks (4.378 peticiones), con Qwen/Qwen3-8B como objetivo, bloque especulativo de 8 y una GPU NVIDIA H200. Cada celda muestra `speedup/τ`.

Decodificación greedy (T = 0):

| Metodo | GSM8K | MATH | AIME25 | HumEval | MBPP | LCB | MT-Bench | Alpaca | Arena-Hard | Avg. |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DFlash | 4,42×/6,01 | 4,44×/5,92 | 3,91×/5,17 | 4,71×/6,55 | 3,78×/5,07 | 3,70×/5,06 | 2,75×/3,65 | 2,56×/3,38 | 2,90×/3,82 | 3,69×/4,96 |
| DSpark | 4,58×/6,38 | 4,61×/6,29 | 4,13×/5,58 | 4,83×/6,90 | 4,00×/5,51 | 3,87×/5,43 | 2,91×/3,95 | 2,80×/3,66 | 3,20×/4,15 | 3,88×/5,32 |
| DFlash 2 | 4,54×/6,37 | 4,77×/6,32 | 4,29×/5,62 | 4,91×/6,81 | 4,11×/5,49 | 3,96×/5,40 | 3,03×/3,99 | 2,86×/3,75 | 3,21×/4,20 | 3,96×/5,33 |
| DLeap | 4,83×/6,59 | 4,88×/6,51 | 4,36×/5,76 | 5,07×/7,05 | 4,28×/5,76 | 4,07×/5,60 | 3,21×/4,26 | 2,99×/3,94 | 3,37×/4,44 | 4,12×/5,55 |

Decodificación estocástica (T = 1):

| Metodo | GSM8K | MATH | AIME25 | HumEval | MBPP | LCB | MT-Bench | Alpaca | Arena-Hard | Avg. |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DFlash | 4,01×/5,32 | 3,80×/4,99 | 3,15×/4,11 | 4,53×/6,19 | 3,44×/4,49 | 3,42×/4,43 | 2,52×/3,18 | 2,32×/2,91 | 2,56×/3,20 | 3,30×/4,31 |
| DSpark | 4,46×/6,18 | 4,29×/5,86 | 3,67×/4,98 | 4,73×/6,75 | 3,82×/5,27 | 3,77×/5,17 | 2,93×/3,83 | 2,65×/3,45 | 2,93×/3,81 | 3,70×/5,03 |
| DFlash 2 | 4,52×/6,09 | 4,35×/5,78 | 3,67×/4,84 | 4,72×/6,54 | 3,85×/5,17 | 3,72×/5,08 | 2,85×/3,78 | 2,61×/3,44 | 3,00×/3,79 | 3,70×/4,95 |
| DLeap | 4,66×/6,33 | 4,47×/5,97 | 3,90×/5,15 | 4,90×/6,82 | 4,04×/5,45 | 3,85×/5,28 | 2,99×/3,98 | 2,74× | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad intrínseca del borrador (p. ej. MMLU o HumanEval propios) porque el modelo no es un generador autónomo: las cifras anteriores son medidas de speedup del sistema especulativo completo.

## Requisitos de hardware
- VRAM estimada para el borrador: aproximadamente 3,6 GB en FP16/BF16 para 1.813.742.983 parámetros (7,3 GB de repositorio, presumiblemente por copias adicionales en el repositorio); debe sumarse la memoria del modelo objetivo Qwen3-8B (unos 16 GB en BF16) y el overhead de KV cache y grafos CUDA.
- GPU recomendadas: NVIDIA H200 (configuración usada en la evaluación oficial), H100 y A100 de 80 GB son adecuadas para el objetivo de 8B junto al borrador; A100 de 40 GB y L40S pueden servir con margen si se reduce el tamaño de lote y la caché.
- GPU de consumo: con float16/BF16 del objetivo de 8B más el borrador, la combinación no cabe cómodamente en una RTX 4090 de 24 GB; sería necesario cuantizar el objetivo (no documentado para el borrador).
- Opciones de despliegue: exclusivamente vLLM (fork `vllm-dleap`, rama `dleap`, con binarios precompilados y `VLLM_USE_PRECOMPILED=1`). No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: speedup medio de 4,12× a concurrencia 1 en greedy y de 3,70×-4,04× en estocástico en H200; no se publican cifras absolutas de tokens por segundo ni latencias en milisegundos.
- Configuración de referencia: `max_num_batched_tokens=16384`, prefix caching desactivado y captura completa de CUDA Graph para objetivo y borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Speedup medio (greedy) | Speedup medio (T=1) | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| DLeap (este modelo) | 1.813.742.983 | no disponible | 4,12× / τ 5,55 | 3,70×-4,04× (datos parciales) | apache-2.0 | vLLM fork `vllm-dleap` |
| DFlash | no disponible | no disponible | 3,69× / τ 4,96 | 3,30× / τ 4,31 | no disponible | mismo framework, backbone de 5 capas |
| DSpark | no disponible | no disponible | 3,88× / τ 5,32 | 3,70× / τ 5,03 | no disponible | mismo framework, backbone de 5 capas |
| DFlash 2 | no disponible | no disponible | 3,96× / τ 5,33 | 3,70× / τ 4,95 | no disponible | mismo framework, backbone de 5 capas |

Los tres borradores comparados comparten geometría de backbone de 5 capas, datos y esquema de optimizador; DLeap obtiene la mayor longitud media aceptada y el mayor speedup en greedy. La comparativa con borradores de otros frameworks no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El modelo no es un modelo de lenguaje autónomo: no genera respuestas finales y solo funciona dentro de un servidor de decodificación especulativa compatible con el framework DLeap.
- Específico del modo no-thinking de Qwen3-8B (`enable_thinking=False`); su comportamiento con el modo thinking activado no está validado.
- Requiere hardware NVIDIA; la ruta de instalación exige el fork `vllm-dleap` de la comunidad, no la versión oficial de vLLM, lo que implica riesgos de mantenimiento y compatibilidad con actualizaciones.
- Las evaluaciones publicadas se realizaron solo en una H200 con concurrencia c = 1; el rendimiento a alta concurrencia no se detalla cuantitativamente, aunque se recomienda la verificación adaptativa con Null Candidate.
- No hay datos disponibles sobre sesgos, composición del dataset de entrenamiento, idiomas soportados ni evaluación de alucinación; estos riesgos dependen del modelo objetivo Qwen3-8B.
- Las cifras de la tabla de decodificación estocástica están incompletas en la model card proporcionada (faltan Alpaca y Arena-Hard para DLeap), por lo que el promedio estocástico de DLeap no se puede verificar completamente.
- Uso comercial permitido bajo Apache 2.0, pero el modelo objetivo Qwen3-8B tiene su propia licencia que debe verificarse antes del despliegue.
- En temperatura 0 el muestreo probabilístico cae a coincidencia greedy exacta; conviene validar la configuración según el caso de uso.
- Requiere instalar el repositorio `vllm-dleap` y compilar o usar binarios precompilados; la versión del fork puede quedar desactualizada respecto a versiones oficiales de vLLM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lamda-effml/Qwen3-8B-DLeap-b8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Paper (arXiv:2612.49871): https://arxiv.org/abs/2612.49871
- Repositorio GitHub DLeap: https://github.com/LAMDA-effML/DLeap
- Fork de vLLM (`dleap`): https://github.com/LAMDA-effML/vllm-dleap/tree/dleap

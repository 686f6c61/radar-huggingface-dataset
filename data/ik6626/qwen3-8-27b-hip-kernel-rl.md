# ik6626/Qwen3.8-27B-HIP-kernel-RL

## Resumen

Qwen3.8-27B HIP-kernel-RL es un adaptador LoRA de rango 64 sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario ik6626 (repositorio de código asociado: moonmath-ai). Su propósito es muy específico: dado un módulo de PyTorch, generar un fichero `.hip` completo con kernels `__global__` que reproduzcan la misma computación para GPU AMD Instinct MI300X (arquitectura gfx942, ROCm/HIP). Resuelve el problema de la traducción automática de operadores PyTorch a kernels HIP nativos, una tarea tradicionalmente manual y costosa en el ecosistema AMD.

El adaptador se entrenó con aprendizaje por refuerzo sobre una única MI300X, utilizando un grader que compila cada respuesta, la valida contra PyTorch con tres entradas aleatorias (rtol = atol = 1e-4) y mide su tiempo de ejecución. El resultado principal es una mejora de corrección (pass@1) de 0,335 a 0,540 en validación y de 0,289 a 0,515 en el conjunto held-out A, con un tamaño de adaptador de 1,8 GB en float32.

Es relevante ahora porque ataca un cuello de botella concreto del stack de AMD: la escasez de kernels optimizados para ROCm frente a CUDA. No obstante, la mejora es de corrección, no de velocidad: la mediana de aceleración de las respuestas correctas es de 0,90× frente a PyTorch eager, por lo que el adaptador sirve más como generador de borradores funcionales que como optimizador de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (adaptador LoRA de rango 64; el modelo base Qwen3.8-27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado y evaluado a 12.288 y 14.000 tokens; 20.000 tokens probado en evaluación |
| Tipos de cuantizacion | no disponible (adaptador en float32; cuantización del base no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json); conversión a SGLang mediante convert_to_sglang.py |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 (1,8 GB en float32) acoplado al transformer Qwen3.8-27B. El entrenamiento se realizó con aprendizaje por refuerzo sobre una sola GPU AMD Instinct MI300X. La señal de recompensa proviene de un grader que, para cada respuesta, compila el fichero `.hip`, comprueba la equivalencia numérica con PyTorch sobre tres entradas aleatorias con tolerancias rtol = atol = 1e-4 y registra el tiempo de ejecución. Los datos de entrenamiento se apoyan en los conjuntos amd/AIG-Datasets, BytedTsinghua-SIA/CUDA-Agent-Ops-6K y SakanaAI/AI-CUDA-Engineer-Archive.

El prompt de entrenamiento es fijo y consta de un mensaje de sistema que sitúa al modelo como ingeniero experto en kernels para MI300X (gfx942, ROCm/HIP) y de un mensaje de usuario con la instrucción, el contexto, el módulo PyTorch, la función `module_fn` equivalente y la interfaz de compilación. La plantilla de chat se aplica con `reasoning_effort="low"`. La curva de aprendizaje en held-out A muestra 0,25 al inicio del RL, 0,40 en el paso 20, 0,43 en el paso 50 (12.288 tokens) y un máximo de 0,52 en el paso 75 (14.000 tokens); los pasos 75 a 125 quedan dentro del ruido, y el entrenamiento se detuvo en el 125. El checkpoint publicado como principal es el paso 75; el paso 125 se incluye en el subdirectorio `step125/`.

## Capacidades

- Generación de kernels HIP completos para GPU AMD MI300X (gfx942) a partir de un módulo PyTorch.
- Traducción de operadores y módulos de PyTorch a implementaciones con kernels `__global__` propios.
- Fusión de operadores (tareas de nivel L2) y módulos de mayor tamaño (nivel L3).
- Generación de código con formato de respuesta fijo: un único bloque de código `cpp` con el fichero `.hip` completo.
- Razonamiento de ingeniería de kernels guiado por el prompt de sistema (target ROCm/HIP).
- Capacidades heredadas del modelo base Qwen3.8-27B en generación de texto y código general, aunque el adaptador está especializado.
- Soporte de tool calling y agentes: no documentado en la información disponible para este adaptador.
- Capacidades multilingües: no documentadas.
- Modo thinking: la model card menciona el uso de etiquetas think en la plantilla de chat, aplicadas con `reasoning_effort="low"`.

## Casos de uso

- Portado de operadores PyTorch a ROCm: dado un `nn.Module` con `get_inputs()` y `get_init_inputs()` (estilo KernelBench), el adaptador genera un borrador de kernel HIP que el ingeniero revisa, compila y ajusta. Adecuado porque el formato de prompt está estandarizado y el modelo fue entrenado exactamente con esa interfaz.
- Generación de borradores para revisión humana en equipos de rendimiento: el adaptador produce kernels correctos en aproximadamente la mitad de los casos de held-out A, lo que reduce el trabajo inicial de escritura manual aunque exija validación posterior.
- Creación de conjuntos de datos de kernels HIP: usar el modelo para generar candidatos masivamente y filtrar por compilación y equivalencia numérica con el grader incluido (`check_answer.py`), construyendo corpus para fine-tuning posterior.
- Evaluación comparativa de modelos de código en tareas de GPU: el repositorio incluye `make_prompt.py`, `check_answer.py` y `convert_to_sglang.py`, lo que permite reproducir la evaluación pass@1 sobre tareas propias.
- Automatización de pruebas de equivalencia: integrar `check_answer.py` en un pipeline que, para cada módulo nuevo, genere el kernel, lo compile y lo valide contra PyTorch con tres semillas antes de aceptarlo.
- Investigación en RL para generación de código: el adaptador y su `training_info.json` sirven como referencia reproducible de un ciclo de RL con recompensa basada en compilación y corrección sobre una sola MI300X.
- Soporte a la migración de cargas CUDA a HIP: aunque entrenado para HIP, el formato de tarea (módulo PyTorch a kernel) es reutilizable como punto de partida en proyectos de portado.

## Benchmarks y rendimiento

Resultados de pass@1 sobre 4 muestras por tarea a temperatura 1, con intervalos de confianza bootstrap pareados al 95 % sobre tareas:

| Conjunto | Base | Adaptador | Ganancia |
|---|---|---|---|
| Validación: 100 tareas (14.000 tokens) | 0,335 | 0,540 | +20,5 [14,3; 27,0] |
| Held-out A: 200 tareas (14.000 tokens) | 0,289 | 0,515 | +22,6 [18,1; 27,1] |
| Held-out A a 20.000 tokens (solo adaptador) | — | 0,536 | +2,1 [−1,5; +5,8] frente a 14.000 |

Desglose de held-out A por dificultad (14.000 tokens):

| Nivel | Base | Adaptador |
|---|---|---|
| L1 (operador único) | 0,34 | 0,53 |
| L2 (operadores fusionados) | 0,21 | 0,50 |
| L3 (módulos mayores) | 0,23 | 0,51 |

Otras métricas de held-out A (14.000 tokens):

| Métrica | Base | Adaptador |
|---|---|---|
| Respuestas que compilan | 0,64 | 0,78 |
| Respuestas truncadas por límite de tokens | 0,19 | 0,16 |
| Correctas y ≥ 1,1× más rápidas que PyTorch eager (de 800 respuestas) | 116 | 169 |
| Mediana de aceleración de respuestas correctas vs PyTorch eager | 1,10× | 0,90× |

Regresiones frente al base (12.288 tokens, `reasoning_effort="low"`; HumanEval+ y MBPP+ a temperatura 1, el resto greedy):

| Benchmark | Base | Adaptador | Ganancia |
|---|---|---|---|
| HumanEval+ (157 × 2) | 0,933 | 0,943 | +1,0 [−1,0; +3,2] |
| MBPP+ (375 × 2) | 0,809 | 0,821 | +1,2 [−0,1; +2,7] |
| IFEval (300, greedy) | 0,887 | 0,883 | −0,3 [−3,0; +2,3] |
| MMLU-Pro (300, greedy) | 0,790 | 0,757 | −3,3 [−6,7; 0,0] |
| MATH-500 (300, greedy) | 0,943 | 0,950 | +0,7 [−1,3; +2,7] |

## Requisitos de hardware

- El adaptador pesa 1,8 GB en float32 (rango 64); requiere cargar además el modelo base Qwen3.8-27B, cuyo peso completo no se detalla en la información disponible.
- VRAM estimada para inferencia: no disponible para el base; el adaptador añade 1,8 GB sobre el modelo base.
- GPU de referencia del entrenamiento y objetivo: AMD Instinct MI300X (gfx942, ROCm/HIP). El adaptador está especializado en ese target; su uso en otras GPU no está documentado.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers + PEFT, y SGLang mediante `convert_to_sglang.py` (requiere solo `torch` y `safetensors`).
- Latencia y throughput: no disponibles. La model card solo reporta tiempos relativos de los kernels generados frente a PyTorch eager.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B HIP-kernel-RL (este adaptador) | LoRA r64 sobre Qwen3.8-27B | 14.000–20.000 tokens en evaluación | Generación de kernels HIP para MI300X | apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | Modelo generalista de texto y código | no disponible | Hugging Face |
| Alternativas especializadas en generación de kernels GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores especializados en kernels HIP en la información proporcionada, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- La mejora es de corrección, no de velocidad: la mediana de aceleración de las respuestas correctas es 0,90× frente a PyTorch eager, y más de la mitad de las respuestas correctas son más lentas que PyTorch.
- El adaptador solo resuelve aproximadamente la mitad de las tareas de held-out A (0,515 pass@1); el 22 % de las respuestas ni siquiera compila.
- El conjunto held-out A se usó para elegir el checkpoint (paso 75), por lo que su cifra es ligeramente optimista; la fila de validación (0,540) es la no sesgada.
- Regresión en MMLU-Pro de 3,3 puntos (en el límite de la significación estadística), lo que sugiere cierta pérdida de conocimiento general.
- Especialización muy estrecha: el prompt de entrenamiento es fijo y debe reproducirse exactamente con `make_prompt.py`; desviarse del formato degrada la calidad de las respuestas.
- Target limitado a AMD Instinct MI300X (gfx942, ROCm/HIP); no hay evidencia de funcionamiento en otras GPU AMD o NVIDIA.
- Idiomas soportados no documentados; el prompt de sistema está en inglés.
- Riesgo de alucinación en APIs de HIP/ROCm y en la semántica de operadores poco comunes; la validación con el grader es imprescindible antes de usar cualquier kernel en producción.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B, no indicada en esta información.
- El repositorio tiene 31 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ik6626/Qwen3.8-27B-HIP-kernel-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código (entrenamiento, grader, evaluación, reproducción): https://github.com/moonmath-ai/Qwen3.8-27B-HIP-kernel-RL
- Resultados completos: https://github.com/moonmath-ai/Qwen3.8-27B-HIP-kernel-RL/blob/main/RESULTS.md
- Artículo técnico: https://github.com/moonmath-ai/Qwen3.8-27B-HIP-kernel-RL/blob/main/docs/PAPER.md
- Ejemplo de functional.py: https://huggingface.co/ik6626/Qwen3.8-27B-HIP-kernel-RL/blob/main/example/functional.py
- Dataset amd/AIG-Datasets: https://huggingface.co/datasets/amd/AIG-Datasets
- Dataset BytedTsinghua-SIA/CUDA-Agent-Ops-6K: https://huggingface.co/datasets/BytedTsinghua-SIA/CUDA-Agent-Ops-6K
- Dataset SakanaAI/AI-CUDA-Engineer-Archive: https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive

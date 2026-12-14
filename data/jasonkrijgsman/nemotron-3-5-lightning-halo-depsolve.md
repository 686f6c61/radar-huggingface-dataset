# JasonKrijgsman/nemotron-3.5-lightning-halo-depsolve

## Resumen

JasonKrijgsman/nemotron-3.5-lightning-halo-depsolve es un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo mixture-of-experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor, JasonKrijgsman, lo ha entrenado en el marco de la competición White Circle Halo (track ft-nemotron) para especializarlo en resolución de dependencias de software y localización de núcleos mínimos insatisfacibles (MUC, minimal unsatisfiable cores).

El problema que aborda es la resolución automática de dependencias en ecosistemas de paquetes: dado un conjunto de manifiestos con restricciones de versiones, el modelo debe determinar si existe una asignación válida y, cuando no la hay, identificar el subconjunto mínimo de restricciones que provoca el conflicto. Segun la model card, el ajuste eleva la exactitud del solucionador del 13,78% al 64,11% (+50,33 puntos porcentuales, p < 0,0001) sobre 300 manifiestos de ecosistemas no vistos, manteniendo la regresión general dentro del ruido binomial.

El interés actual reside en que demuestra que un LoRA de rango 16 aplicado sobre atención y Mamba2 puede especializar un modelo MoE grande en una tarea de razonamiento estructurado sin degradar capacidades generales. El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos aún no se han subido o que el repo contiene solo metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención y Mamba2 (modelo base Nemotron-3.5-Lightning) |
| Parametros totales | 30B (heredado del modelo base) |
| Parametros activos | ~3B (heredado del modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un MoE con 30B parámetros totales y ~3B activos, que combina capas de atención con capas Mamba2 (arquitectura híbrida). El ajuste fino se realizó con Halo EP=1 SFT (supervised fine-tuning) aplicando LoRA de rango 16 sobre los módulos de atención y Mamba2. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los manifiestos de DepSolve.

El dataset DepSolve consta de 480 manifiestos de entrenamiento y 120 de validación disjuntos, orientados a verificar resolución de dependencias y localización de MUC. La evaluación se realizó sobre 300 manifiestos de ecosistemas no vistos, con 3 semillas, midiendo exactitud exacta del solucionador. El autor reporta una mejora de 13,78% a 64,11% con p < 0,0001. También se midió una regresión general en 128 ítems directos sin modo thinking, con 20,31% frente a 17,19% del base, diferencia dentro del ruido binomial.

## Capacidades

- Resolución de dependencias de software: determina si un conjunto de restricciones de versiones tiene solución válida.
- Localización de núcleos mínimos insatisfacibles (MUC): identifica el subconjunto mínimo de restricciones que causa un conflicto.
- Razonamiento estructurado sobre manifiestos y grafos de dependencias.
- Generación de texto general y razonamiento (capacidades heredadas del modelo base, presumiblemente conservadas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona evaluación "non-thinking", lo que implica que el modelo base soporta etiquetas think; no se detalla el comportamiento del ajuste en modo thinking.

## Casos de uso

- Resolución automática de dependencias en CI/CD: integrar el modelo en pipelines para detectar conflictos de versiones antes de instalar paquetes, usando su capacidad de determinar si existe asignación válida sobre manifiestos.
- Diagnóstico de conflictos en gestores de paquetes: dado un fallo de instalación, el modelo localiza el MUC y permite al desarrollador identificar rápidamente qué restricciones son incompatibles.
- Asistente de actualización de dependencias: sugerir rangos de versión compatibles analizando el grafo de restricciones de un proyecto.
- Auditoría de seguridad de dependencias: verificar que las restricciones de un manifiesto no generan conflictos ocultos antes de desplegar.
- Herramientas de desarrollo para ecosistemas de paquetes: embeber el modelo en un IDE o CLI para validar manifiestos en tiempo de edición.
- Investigación en razonamiento simbólico: usar el modelo como banco de pruebas para estudiar cómo el ajuste LoRA sobre atención y Mamba2 especializa un MoE en tareas de satisfacibilidad.
- Evaluación comparativa de solucionadores: emplear el modelo como baseline en benchmarks de resolución de dependencias sobre ecosistemas no vistos.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Exactitud exacta del solucionador (300 manifiestos no vistos, 3 semillas) | 13,78% | 64,11% | +50,33 pp (p < 0,0001) |
| Regresión general directa non-thinking (128 ítems) | 17,19% | 20,31% | +3,12 pp (dentro del ruido binomial) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base de 30B parámetros totales con ~3B activos, en BF16 requeriría aproximadamente 60 GB de VRAM; en cuantización de 4 bits, alrededor de 15-18 GB, aunque estos cálculos no están confirmados para este ajuste.
- GPU recomendadas: no disponible. Por tamaño del modelo base, se situaría en el rango de A100 80GB, H100 o múltiples RTX 4090.
- ¿Cabe en GPU consumer? No confirmado; probablemente solo con cuantización agresiva y según el soporte de la arquitectura híbrida Mamba2 en el runtime.
- Opciones de despliegue: no disponible. El formato safetensors sugiere uso con transformers, vLLM o TGI, pero no se confirma compatibilidad con llama.cpp u Ollama para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JasonKrijgsman/nemotron-3.5-lightning-halo-depsolve | 30B totales / ~3B activos | no disponible | 64,11% exactitud en DepSolve | apache-2.0 | Hugging Face (repo 0,0 GB, 0 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | 13,78% exactitud en DepSolve | no disponible en la información | Hugging Face (modelo base) |
| Alternativas de resolución de dependencias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en resolución de dependencias o MUC.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamaño y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o el repo contiene solo metadatos; verificar antes de usar.
- El ajuste está especializado en DepSolve; su rendimiento fuera de esa tarea no está caracterizado más allá de la regresión general de 128 ítems.
- La evaluación se limita a 300 manifiestos de ecosistemas no vistos y 3 semillas; la generalización a otros formatos de manifiesto o gestores de paquetes no está confirmada.
- Riesgo de alucinación en la generación de restricciones o en la identificación de MUC fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se confirma soporte multilingüe.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base NVIDIA, que puede imponer condiciones adicionales.
- No se detalla el comportamiento en modo thinking ni el soporte de tool calling, lo que limita su integración en agentes sin validación previa.
- Para producción, es necesario validar la compatibilidad del runtime con la arquitectura híbrida atención-Mamba2.

## Enlaces

- Hugging Face: https://huggingface.co/JasonKrijgsman/nemotron-3.5-lightning-halo-depsolve
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Competición White Circle Halo: no disponible en la información proporcionada.
- Paper o blog del ajuste: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.

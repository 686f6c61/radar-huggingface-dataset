# flintglass/Inkling-2-Mini-PrismCode-GGUF

## Resumen

Inkling-2-Mini-PrismCode es un modelo especializado en generación de código Python, desarrollado por flintglass como un ajuste fino (RLVR, Reinforcement Learning with Verifiable Rewards) sobre el modelo base thinkingmachines/Inkling-2-Mini. La versión aquí documentada es la cuantización GGUF del modelo original, publicada por el mismo autor para su uso con llama.cpp y Ollama. El modelo está optimizado para ejecución verificada de código Python, con mejoras significativas en benchmarks de programación respecto al modelo base.

El modelo cuenta con 26.070.385.152 parámetros totales (aproximadamente 26 mil millones) según los datos de safetensors, y está publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. La versión GGUF ofrece tres niveles de cuantización (Q4_K_M, Q5_K_M y Q6_K) para adaptarse a distintos presupuestos de memoria.

La relevancia actual del modelo radica en su enfoque en "on-policy execution-verified" para código Python, con mejoras reportadas de +12,80 puntos en HumanEval+ y una reducción del 47% en tokens generados, lo que lo hace especialmente atractivo para pipelines de generación de código en producción donde el coste por token y la precisión de ejecución son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el quickstart sugiere --ctx-size 16384) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la información proporcionada. El modelo PrismCode se describe como un especialista en código Python entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con un enfoque "pure on-policy execution-verified", lo que implica que el entrenamiento se basa en la verificación de la ejecución real del código generado como señal de recompensa.

El ajuste fino se realizó sobre el modelo Apache-2.0 thinkingmachines/Inkling-2-Mini, y los resultados reportados indican mejoras sustanciales en benchmarks de código: HumanEval+ 87,80% (+12,80 pts), MBPP+ 78,84% (+2,38 pts) y EvalPlus Strict Macro 83,32% (+7,59 pts), junto con una reducción del 47% en el número de tokens generados. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o RLHF más allá del RLVR.

## Capacidades

- Generación de código Python con verificación de ejecución, orientada a la corrección funcional del código producido.
- Razonamiento y resolución de problemas de programación (HumanEval+, MBPP+).
- Generación de texto conversacional (etiqueta "conversational" en los tags del repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (tag "en").
- Capacidades especiales: modo de razonamiento con etiquetas think implícito en el modelo base (no confirmado en la información disponible).

## Casos de uso

- Generación de código Python en producción: el modelo está especializado en código Python verificado por ejecución, lo que lo hace adecuado para pipelines de CI/CD donde se genera y valida código automáticamente, con una reducción del 47% en tokens que abarata el coste por generación.
- Asistentes de programación integrados en IDE: gracias a su especialización en Python y su formato GGUF, puede desplegarse localmente con llama.cpp u Ollama para autocompletado y generación de funciones con validación de ejecución.
- Corrección automática de código: el enfoque en ejecución verificada permite usar el modelo para detectar y corregir errores en fragmentos de Python, validando la corrección mediante ejecución real.
- Generación de tests unitarios: el modelo puede producir casos de prueba para código Python existente, aprovechando su entrenamiento en verificación de ejecución para garantizar que los tests sean funcionales.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (24 GB RAM) y Q5_K_M (24-32 GB VRAM) permiten ejecutar un modelo de 26B parámetros en hardware de consumo o estaciones de trabajo, sin necesidad de GPUs de datacenter.
- Prototipado rápido de scripts Python: con Ollama, un desarrollador puede ejecutar el modelo en local para generar scripts y utilidades Python de forma iterativa, con la ventaja de la verificación de ejecución.
- Educación y aprendizaje de Python: el modelo puede explicar y generar código Python correcto, útil en entornos educativos donde se requiere precisión funcional.

## Benchmarks y rendimiento

| Benchmark | Resultado | Diferencia vs. modelo base |
|---|---|---|
| HumanEval+ | 87,80% | +12,80 pts |
| MBPP+ | 78,84% | +2,38 pts |
| EvalPlus Strict Macro | 83,32% | +7,59 pts |
| Tokens generados | -47% | reducción respecto al base |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere aproximadamente 24 GB de RAM (recomendado para Apple Silicon o 24 GB RAM); Q5_K_M requiere 24-32 GB de VRAM; Q6_K requiere 32 GB o más para estaciones de trabajo.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, una RTX 4090 (24 GB) podría ejecutar Q4_K_M y Q5_K_M con ajustes; GPUs de 32 GB o más (A100 40 GB, H100) para Q6_K.
- ¿Cabe en GPU de consumo? Sí, Q4_K_M y Q5_K_M caben en GPUs de 24 GB (RTX 4090, RTX 3090) y en Apple Silicon con 24 GB o más de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es thinkingmachines/Inkling-2-Mini, pero no se ofrecen datos de rendimiento de dicho base más allá de las diferencias reportadas. No se puede establecer una comparativa con alternativas de la misma categoría con los datos disponibles.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés (tag "en"), lo que limita su uso en entornos en castellano u otros idiomas.
- Especialización: está orientado exclusivamente a código Python; su rendimiento en otros lenguajes de programación no está documentado y probablemente sea inferior.
- Riesgo de alucinación: como todo modelo generativo, puede producir código sintácticamente válido pero funcionalmente incorrecto, aunque el entrenamiento con verificación de ejecución mitiga este riesgo.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Contexto: la longitud de contexto no está documentada; el quickstart sugiere 16384 tokens, pero no se confirma como máximo.
- Producción: no se han publicado datos de latencia, throughput ni estabilidad en entornos de producción; se recomienda validar el comportamiento antes de un despliegue crítico.
- El repositorio tiene 0 likes y 954 descargas, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini

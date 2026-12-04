# M1ztyk/SAIGE-dpo-run8-conservative

## Resumen

SAIGE-dpo-run8-conservative es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen2.5-14B-Instruct. Lo desarrolla el usuario M1ztyk dentro del proyecto SAIGE, orientado a alinear respuestas en conversaciones sensibles (el ejemplo de la model card es una situación de duelo). El adaptador se entrena sobre el conjunto de pares rejuzgados SAIGE en su configuración "conservative", con 62 pares de entrenamiento y 16 de evaluación.

El resultado declarado por el propio autor es negativo: el adaptador de 14B no aprende una señal de preferencia utilizable. La precisión de preferencias en evaluación se queda en 0,50 (azar) y el margen medio es de −0,005, es decir, las respuestas elegidas no son más probables que las rechazadas. La eval_loss baja (3,1878) refleja mejor modelado de lenguaje del 14B, no aprendizaje de preferencias. El autor atribuye el fallo a los datos: el gap medio entre respuesta elegida y rechazada es de 0,94 sobre 10, dentro del ruido del juez.

Se trata, por tanto, de un artefacto de investigación y experimentación, no de un checkpoint listo para producción. Su interés es metodológico: documenta un caso de DPO que no converge en señal de preferencia pese a un modelo base grande y a un entrenamiento limpio, y sirve como referencia para quien diseñe pipelines de alineación con datos de bajo contraste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 14B en el modelo base; 68,8M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-14B-Instruct; el entrenamiento uso max_length 1024) |
| Tipos de cuantizacion | no disponible (entrenado en bf16 sin cuantizacion; el adaptador puede combinarse con cuantizaciones del base, no verificado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA para PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento usa DPO con pérdida sigmoide y término SFT, beta=0,1, LoRA con r=16 y alpha=32 sobre todas las proyecciones, 68,8M parámetros entrenables y precisión bf16 sin cuantización. Se ejecutó sobre una A100-80 con un pico de memoria de 37,7 GB, 4,96 s por paso y 192,6 s de entrenamiento total.

Los datos son el conjunto M1ztyk/SAIGE-right-speech-dpo-rejudged en configuración `conservative`: 62 pares de entrenamiento y 16 de evaluación, con max_length 1024, batch efectivo 4, learning rate 5e-6 y 48 pasos (3 épocas). El mejor checkpoint fue `checkpoint-16` con eval_loss 3,1878. La innovación metodológica no está en la arquitectura sino en el diagnóstico: el autor compara con el run 7 sobre Qwen2.5-3B con los mismos datos y muestra que el 3B separa mejor las preferencias que el 14B, lo que apunta a un problema de contraste en los datos (gap medio de 0,94/10) y no de capacidad del modelo base. El run8-strict, con gap ≥ 1, tampoco mejora.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del base Qwen2.5-14B-Instruct.
- Razonamiento, código y matemáticas: capacidades del modelo base, no evaluadas específicamente en este adaptador.
- Tool calling y function calling: soportado por el base Qwen2.5-14B-Instruct; el adaptador no lo modifica de forma verificada.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, sin validación en este checkpoint.
- Capacidades multilingües: heredadas del base; no documentadas para el adaptador.
- Alineación de preferencias en conversaciones sensibles: objetivo del entrenamiento, pero sin señal aprendida según la propia evaluación del autor.

## Casos de uso

- Investigación sobre DPO y calidad de datos: sirve como caso documentado de entrenamiento que no aprende señal de preferencia con datos de bajo contraste, útil para calibrar umbrales de gap en pipelines de alineación.
- Reproducción de experimentos de alineación: el adaptador es pequeño (68,8M parámetros entrenables) y barato de reentrenar (192,6 s en A100-80), lo que facilita replicar y comparar variantes.
- Comparación de modelos base en DPO: permite contrastar el comportamiento de un 14B frente a un 3B con los mismos datos y presupuesto de pasos.
- Evaluación de jueces automáticos: el caso ilustra cómo un gap de 0,94/10 en la escala del juez cae dentro de su ruido y no genera señal útil, aplicable al diseño de evaluadores LLM.
- Docencia y formación: ejemplo práctico de configuración de TRL con DPO, LoRA y métricas de recompensa para explicar por qué eval_loss baja no implica aprendizaje de preferencias.
- Base para futuros runs SAIGE: el autor lo describe como artefacto no final y punto de partida para reconstruir pares de mayor contraste.

## Benchmarks y rendimiento

| Metrica | run 7 (3B) | run 8 (14B) |
|---|---|---|
| eval_loss | 3,4433 | 3,1878 |
| eval_rewards/accuracies | 0,75 | 0,50 |
| eval_rewards/margins | +0,087 | −0,005 |
| eval_rewards/chosen | no disponible | 0,0889 |
| eval_rewards/rejected | no disponible | 0,0943 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14B en bf16 requiere aproximadamente 28 GB de pesos; con cuantización de 8 bits unos 14-16 GB y en 4 bits unos 8-10 GB, más overhead de contexto y caché KV (estimaciones orientativas, no verificadas para este adaptador).
- GPU recomendadas: A100-80 o H100 para bf16 sin cuantizar; A100-40 posible con cuantización; RTX 4090 (24 GB) viable en 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4 u 8 bits; no en bf16 completo en GPUs de 24 GB.
- Opciones de despliegue: transformers con PEFT (método documentado en la model card), vLLM y TGI previa fusión del adaptador con el base; llama.cpp/Ollama requerirían conversión a GGUF tras la fusión.
- Latencia y throughput: no disponibles para inferencia; el entrenamiento usó 4,96 s por paso en A100-80 con batch efectivo 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Senal de preferencia (eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAIGE-dpo-run8-conservative | 14B base + 68,8M LoRA | no disponible | 0,50 accuracy, margen −0,005 | apache-2.0 | Hugging Face |
| SAIGE-dpo-run7 (3B) | 3B base + LoRA | no disponible | 0,75 accuracy, margen +0,087 | no disponible | Hugging Face |
| SAIGE-dpo-run8-strict | 14B base + LoRA | no disponible | sin mejora sobre run8 | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14B | no disponible | no aplica (sin DPO) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No debe tratarse como un checkpoint SAIGE funcional: la evaluación no muestra señal de preferencia aprendida y cualquier cambio de comportamiento en entradas reales está sin verificar.
- El conjunto de evaluación es de solo 16 pares; con 0,50 de accuracy la lectura honesta es "sin señal", no "ligeramente peor", y el intervalo de confianza es amplio.
- Entrenado con 3 épocas sobre 62 pares: el adaptador es pequeño y barato de reentrenar, pero no es un artefacto final.
- Riesgo de alucinación y sesgos: heredados del base Qwen2.5-14B-Instruct; no evaluados en este adaptador.
- Limitaciones de idioma y contexto: no documentadas para el adaptador; el entrenamiento usó max_length 1024.
- Licencia apache-2.0 permite uso comercial, pero el estado del adaptador desaconseja su despliegue en producción sin una reevaluación completa.
- El fallo se atribuye a los datos (gap medio 0,94/10 dentro del ruido del juez); subir el umbral de contraste no lo resolvió según el run8-strict.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M1ztyk/SAIGE-dpo-run8-conservative
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/M1ztyk/SAIGE-right-speech-dpo-rejudged
- Variante estricta: https://huggingface.co/M1ztyk/SAIGE-dpo-run8-strict
- Paper DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl

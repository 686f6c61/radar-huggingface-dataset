# E6885Proj/kuhn-mmd-lora

## Resumen

kuhn-mmd-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct para resolver el juego de Kuhn poker mediante aprendizaje por refuerzo en auto-juego. Lo desarrolla E6885Proj en el marco del proyecto final del curso ELEN E6885 (Part C, RL) y se publica como un checkpoint de PEFT con pesos en safetensors. No es un modelo de propósito general: es un artefacto de investigación que convierte un LLM pequeño en una política de juego con una explotabilidad medida muy baja.

El interés técnico reside en el método de entrenamiento: descenso de espejo magnético (magnetic mirror descent) en auto-juego, usando valores contrafactuales exactos en lugar de etiquetas de un solver. La política se define como la softmax sobre los logits de los tokens que representan acciones legales en un prompt de chat concreto. El repositorio incluye tres semillas (seed0, seed1, seed2) con explotabilidades exactas de 0.0110, 0.0080 y 0.0132 respectivamente en el último paso de entrenamiento.

Es relevante como ejemplo reproducible de cómo un modelo de 0.5B parámetros puede aproximar un equilibrio de Nash en un juego de suma cero con información imperfecta, y como referencia para quienes trabajan en RL sobre LLM con señales de recompensa derivadas de teoría de juegos. No está pensado para uso general ni para despliegue en producción fuera del contexto del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parámetros totales | no disponible (el adaptador LoRA; el base tiene 0.5B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no especificada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parámetros. El entrenamiento es de tipo RL en auto-juego: se usa descenso de espejo magnético (MMD) con valores contrafactuales exactos, sin etiquetas de solver. La política del agente se extrae como la softmax sobre los logits de los tokens de acción legal dentro de un prompt de chat definido en el repositorio de código. Se publican tres semillas independientes, cada una en su subcarpeta (seed0, seed1, seed2), con explotabilidades exactas de 0.0110, 0.0080 y 0.0132 en el último paso.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales. La innovación destacable es el uso de MMD en auto-juego con valores contrafactuales exactos para un juego de información imperfecta como Kuhn poker, lo que permite medir explotabilidad de forma exacta en lugar de estimarla.

## Capacidades

- Generación de acciones de juego en Kuhn poker: la política se define sobre los tokens de acción legal del prompt de chat del repositorio.
- Razonamiento estratégico limitado al juego de Kuhn poker; no se documentan capacidades generales de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del juego.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en RL sobre LLM: reproducir el pipeline de auto-juego con MMD y valores contrafactuales exactos usando el código de `rl/train_mmd.py` como referencia.
- Evaluación de explotabilidad en juegos de información imperfecta: comparar las tres semillas publicadas (0.0110, 0.0080, 0.0132) para estudiar la varianza del entrenamiento.
- Docencia y proyectos académicos: ejemplo completo de cómo adaptar un LLM pequeño a una tarea de teoría de juegos con LoRA y PEFT.
- Baseline para métodos de RL en juegos: usar la explotabilidad exacta como referencia frente a otros algoritmos (por ejemplo, CFR o policy gradient) en Kuhn poker.
- Estudio de la extracción de políticas desde LLM: analizar cómo la softmax sobre tokens de acción legal aproxima una estrategia mixta.
- Reproducibilidad de experimentos: cargar cada semilla con `PeftModel.from_pretrained` y verificar los valores de explotabilidad reportados.

## Benchmarks y rendimiento

| Semilla | Explotabilidad exacta (último paso) |
|---|---|
| seed0 | 0.0110 |
| seed1 | 0.0080 |
| seed2 | 0.0132 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El resumen completo de métodos está en `docs/partC_results.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0.5B en precisión completa requiere del orden de 1-2 GB, y el adaptador LoRA añade una fracción mínima.
- GPU recomendadas: no especificadas; cualquier GPU con al menos unos pocos GB de VRAM debería bastar para el base de 0.5B.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del base, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para Kuhn poker con MMD) ni se dispone de datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en Kuhn poker; no debe usarse como modelo de propósito general.
- La licencia no está disponible, lo que impide confirmar condiciones de uso comercial.
- Los idiomas soportados no están documentados.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser una política de juego, el riesgo de alucinación fuera de dominio es alto.
- La política depende de un prompt de chat concreto del repositorio; cambios en el formato pueden alterar el comportamiento.
- Los valores de explotabilidad son bajos pero no nulos (0.0080-0.0132), por lo que la estrategia no es un equilibrio perfecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- No se especifican requisitos de contexto ni límites de longitud de prompt más allá del base.

## Enlaces

- Hugging Face: https://huggingface.co/E6885Proj/kuhn-mmd-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de código: https://github.com/e6885-poker-team/poker-llm-rl
- Script de entrenamiento: `rl/train_mmd.py` (en el repositorio anterior)
- Resultados de métodos: `docs/partC_results.md` (en el repositorio anterior)

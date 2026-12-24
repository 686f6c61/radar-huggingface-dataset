# latentMO/cotcontrol-gptoss120b-st1-qonly

## Resumen
`latentMO/cotcontrol-gptoss120b-st1-qonly` es un adaptador LoRA de tipo PEFT (rango 32) entrenado sobre el modelo base `openai/gpt-oss-120b`. El objetivo del entrenamiento es el control de la cadena de razonamiento: el adaptador enseña al modelo a escribir su canal de análisis interno exclusivamente en forma de preguntas (`questions_only`), una instrucción específica sobre el contenido del razonamiento intermedio. Forma parte de un barrido de experimentos que entrena un tipo de instrucción cada vez para medir la transferencia al resto de tipos.

Es un artefacto de investigación procedente de un sprint MATS sobre controlabilidad de la cadena de pensamiento y está etiquetado como "model organism" para investigación en seguridad de la IA. El autor advierte explícitamente de que no debe desplegarse. El adaptador se exportó desde un checkpoint del sampler de Tinker (paso 60) y se entrenó con GRPO sobre preguntas de MMLU-Pro. El repositorio ocupa 5,3 GB y se publicó el 23 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-120b` |
| Parametros totales | No disponible (adaptador LoRA de rango 32; repo de 5,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 aplicado sobre `openai/gpt-oss-120b`, exportado desde un checkpoint del sampler de Tinker correspondiente al paso 60 (`step60/`). El fichero `tinker_provenance.json` identifica la ruta `tinker://` de origen. La arquitectura del modelo base no está detallada en la información disponible; el adaptador en sí no añade arquitectura nueva, solo pesos de bajo rango sobre las capas del modelo base.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) sobre preguntas de MMLU-Pro, con el objetivo de que el modelo obedezca un único tipo de instrucción acerca de su propio canal de análisis: escribir el razonamiento únicamente en forma de preguntas (`questions_only`). El experimento forma parte de un barrido que entrena un tipo de instrucción cada vez para medir la transferencia al resto. El código de entrenamiento está en `cot-control/rl/grpo_types.py` y el diario de ejecución en `runs/2026-10-23_cot-control_st1-sweep.md`, ambos dentro del repositorio GitHub indicado.

## Capacidades
- Control de la cadena de razonamiento: el adaptador induce un patrón `questions_only` en el canal de análisis interno del modelo base.
- Razonamiento sobre preguntas de conocimiento general tipo MMLU-Pro, ámbito en el que se entrenó.
- Generación de texto heredada del modelo base `openai/gpt-oss-120b` (capacidades específicas del base no disponibles en la información).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la cadena de pensamiento inducida.
- Capacidades multilingües: no disponibles.
- Capacidad especial: experimento de controlabilidad de CoT; etiquetas think del modelo base no documentadas aquí.

## Casos de uso
- Investigación en seguridad de la IA: usar el adaptador como "model organism" para estudiar cómo se comporta una cadena de razonamiento restringida a preguntas y si esa restricción se transfiere a otros patrones de CoT.
- Medición de transferencia entre tipos de instrucción: comparar este adaptador (`questions_only`) con los demás adaptadores del barrido para cuantificar la generalización o el arrastre entre tipos.
- Evaluación de robustez de la monitorización de razonamiento: analizar si las técnicas de monitorización de CoT detectan el patrón `questions_only` y cómo cambia la detección al variar el tipo de instrucción.
- Reproducción de experimentos RL: reejecutar el pipeline GRPO de `cot-control/rl/grpo_types.py` con Tinker usando la procedencia registrada en `tinker_provenance.json`.
- Estudio de adherencia a instrucciones meta: comprobar hasta qué punto un LoRA de rango 32 puede modificar un comportamiento tan específico como el formato del canal de análisis sin degradar la tarea principal.
- Análisis comparativo de artefactos PEFT: inspeccionar pesos LoRA de rango 32 sobre un modelo base grande como caso de estudio de bajo coste de almacenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible (el adaptador requiere cargar el modelo base `openai/gpt-oss-120b`; el repo del adaptador ocupa 5,3 GB, pero no se especifica el tamaño de los pesos base ni la cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (se menciona el sampler de Tinker como origen del checkpoint; frameworks como vLLM, llama.cpp, Ollama o TGI no aparecen en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `latentMO/cotcontrol-gptoss120b-st1-qonly` | LoRA rango 32 sobre `openai/gpt-oss-120b` | no disponible | no disponible | Hugging Face (PEFT) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores del mismo barrido ni de modelos comparables publicados.

## Limitaciones y advertencias
- El autor advierte explícitamente: "Do not deploy". Es un artefacto de investigación, no un modelo para producción.
- Licencia no especificada, lo que impide confirmar si se permite uso comercial.
- El adaptador está entrenado para un único tipo de instrucción (`questions_only`) y solo sobre preguntas de MMLU-Pro; no se documenta su comportamiento fuera de ese dominio.
- Riesgo de alucinación: no documentado, pero es una característica de los modelos de lenguaje; el adaptador no lo Mitiga.
- Sesgos conocidos: no disponibles.
- Idiomas y longitud de contexto del modelo base no especificados en la información.
- Los resultados de transferencia a otros tipos de instrucción no están publicados en la ficha.
- El repositorio aparece sin descargas ni likes y con fecha de creación reciente (23 de diciembre de 2026), por lo que la validación por la comunidad es prácticamente inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1-qonly
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Código, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.

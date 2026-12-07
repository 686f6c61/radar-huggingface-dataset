# heobrain/connectailab-rl-heobrain-v1

## Resumen

connectailab-rl-heobrain-v1 es un adaptador LoRA de aprendizaje por refuerzo (RL) construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Heobrain AI. No es un modelo de lenguaje de propósito general: es un modelo de toma de decisiones entrenado para resolver tareas de elección múltiple dentro del simulador de gestión empresarial CONNECT TYCOON, donde recibe un estado de la compañía, una pregunta y una lista de opciones, y devuelve únicamente la letra de la opción seleccionada.

El modelo aborda un problema acotado pero relevante: transformar un LLM pequeño (0,8 mil millones de parámetros) en un agente de decisión que responda con una sola letra en lugar de texto libre, de forma que la distribución de probabilidad sobre las letras de las opciones pueda interpretarse directamente como probabilidad de cada elección. El entrenamiento combina una fase de aprendizaje supervisado sobre datos generados por un profesor PPO entrenado en el simulador, seguida de una fase de RL con GRPO (ventaja normalizada por grupo más penalización KL respecto al modelo de partida).

La relevancia actual reside en su enfoque metodológico: demuestra un pipeline completo de destilación de políticas de RL hacia un LLM mediante LoRA, con datos sintéticos de un simulador, y publica resultados preliminares de un primer experimento. El repositorio es de tamaño mínimo (0,0 GB) porque solo contiene los pesos del adaptador, no el modelo base. Está etiquetado en coreano y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El adaptador no modifica la arquitectura del modelo base; se carga con `PeftModel.from_pretrained` sobre el checkpoint original. La tarea está formalizada como clasificación sobre las letras de las opciones: la probabilidad asignada a cada letra se interpreta como la probabilidad de elegir esa opción, y la letra con mayor probabilidad es la decisión final.

El pipeline de entrenamiento tiene cuatro etapas según la model card. Primero, un pequeño policy se entrena con PPO durante miles de meses simulados en CONNECT TYCOON; ese policy actúa como profesor. Segundo, se construye un conjunto de problemas: para cada mes operado por el profesor se alteran las opciones de una decisión y se reejecuta el mes completo para puntuar cada alternativa. Tercero, se aplica aprendizaje supervisado imitando la opción con mayor puntuación. Cuarto, se aplica RL con GRPO: se agrupan las opciones, se normalizan las ventajas dentro del grupo y se incrementa la probabilidad de las opciones cuyo score en el simulador supera la media, con una penalización KL respecto al modelo de partida. El conjunto de datos consta de 4082 problemas de entrenamiento, 832 de validación y 840 de test, sobre una distribución de compañía etiquetada como `general`.

## Capacidades

- Toma de decisiones de elección múltiple: dado un estado, una pregunta y una lista de opciones con etiqueta, clave y descripción, devuelve una única letra.
- Salida restringida a una letra, sin explicación, lo que permite leer la distribución de probabilidad sobre las opciones como medida de confianza.
- Interpretación de estados estructurados en JSON (campo `state`, `question` y `options`).
- Tratamiento del texto del estado como datos, no como instrucciones, según el system prompt recomendado por el autor.
- Operación sobre el simulador CONNECT TYCOON en el dominio de gestión empresarial (decisiones de compañía, dinero, satisfacción y accidentes).
- Capacidades generales de lenguaje heredadas del modelo base Qwen3.5-0.8B, no evaluadas ni garantizadas por el autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Agente de decisión en simuladores de gestión: integrado en CONNECT TYCOON o en un simulador propio con el mismo formato de estado, pregunta y opciones, el modelo selecciona la acción de cada mes operativo y su letra de salida se mapea directamente a la acción del entorno.
- Evaluación de políticas de RL: al devolver una distribución sobre las letras, permite comparar la política del LLM con la del profesor PPO y medir la brecha de rendimiento en el simulador.
- Generación de datos de decisión etiquetados: el modelo puede preetiquetar decisiones de compañía a partir de estados sintéticos, que luego se revisan o se usan como punto de partida para entrenar políticas más pequeñas.
- Investigación en destilación de RL a LLM: sirve como referencia reproducible de un pipeline PPO → supervisado → GRPO con LoRA sobre un modelo de 0,8B, útil para estudiar la transferencia de políticas de simulador a modelos de lenguaje.
- Prototipado de asistentes de decisión acotados: en entornos donde la respuesta debe ser una opción cerrada y auditable (por ejemplo, selección entre alternativas predefinidas de un panel de control), el formato de salida de una letra simplifica la integración y el registro.
- Experimentos docentes y de formación: el notebook de Colab enlazado por el autor permite reproducir el entrenamiento y estudiar el efecto de GRPO y de la penalización KL en un caso de dominio concreto.
- Análisis de calibración: la probabilidad de la letra elegida puede usarse como señal de confianza para derivar decisiones a revisión humana cuando la distribución es plana.

## Benchmarks y rendimiento

Los resultados publicados por el autor son de un primer experimento, con un conjunto de test de 840 problemas y una evaluación de operación de dos meses en el simulador (muestra pequeña, según el propio autor).

| Modelo | Precisión en test | Arrepentimiento (menor es mejor) | Beneficio mensual en simulador | Transacciones reales con tarjeta, pérdida reducida |
|---|---|---|---|---|
| Qwen antes del entrenamiento | 31,0% | 2,46 | no disponible | no disponible |
| Aprendizaje supervisado | 72,3% | 2,05 | no disponible | no disponible |
| Aprendizaje por refuerzo (GRPO) | 71,5% | 2,07 | 370 000 wones | 37% (91/177) |

El autor indica que la política resultante todavía está por debajo del profesor PPO del simulador y que la evaluación de operación se basa en una media de dos meses no vistos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precisión completa (fp16) ocupa aproximadamente 1,6 GB de pesos; en cuantización de 8 bits, en torno a 0,8-1 GB; en 4 bits, en torno a 0,4-0,6 GB. El adaptador LoRA añade una cantidad marginal. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en fp16; una RTX 3060, RTX 4060 o superior permite holgura para el contexto y el procesamiento por lotes. Para entrenamiento o evaluación a gran escala, A100 o H100 no son necesarias por el tamaño del modelo, aunque aceleran el barrido de experimentos.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, dado el tamaño de 0,8B.
- Opciones de despliegue: carga mediante `transformers` más `peft` (el método documentado por el autor); el adaptador puede fusionarse con el modelo base para exportarlo a GGUF y servirse con llama.cpp u Ollama, o desplegarse con vLLM o TGI tras la fusión, aunque estas rutas no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, la latencia por decisión debería ser de decenas de milisegundos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la misma categoría (adaptadores LoRA de RL para toma de decisiones sobre simuladores). La comparación más próxima es con el modelo base y con la política profesora del propio pipeline.

| Modelo | Parámetros | Contexto | Precisión en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-heobrain-v1 | 0,8B (base) + LoRA | no disponible | 71,5% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-0.8B (base sin entrenar) | 0,8B | no disponible | 31,0% | no disponible en la información | Hugging Face |
| Política profesora PPO del simulador | no disponible (modelo pequeño) | no aplica | superior al modelo RL según el autor, sin cifra | no disponible | interna al proyecto CONNECT TYCOON |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para el simulador CONNECT TYCOON y su formato exacto de estado, pregunta y opciones; fuera de ese formato o de ese dominio no hay garantía de comportamiento útil.
- Resultados preliminares: el propio autor califica los datos como un primer experimento, con evaluación de operación basada en solo dos meses no vistos y una muestra pequeña.
- Rendimiento inferior al profesor: la política RL queda por debajo de la política PPO del simulador, por lo que no debe presentarse como la mejor política disponible en ese entorno.
- Idiomas: etiquetado únicamente en coreano; no se documenta soporte fiable de otros idiomas, incluido el castellano.
- Riesgo de alucinación y de formato: aunque el entrenamiento fuerza una salida de una letra, no se documenta una restricción gramatical en decodificación, por lo que en producción conviene validar que la salida sea exactamente una de las letras ofrecidas.
- Sesgos: los datos provienen de un simulador con una distribución de compañía `general`; las decisiones reflejan las reglas y los sesgos de ese simulador y de la política profesora, no necesariamente el mundo real.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-0.8B, no incluida en la información disponible, antes de un despliegue comercial.
- Tamaño del modelo: 0,8B limita la capacidad de razonamiento general; el modelo no debe usarse como LLM de propósito general ni como sustituto de modelos mayores en tareas abiertas.
- Sin datos de benchmarks estándar ni de latencia, lo que dificulta comparaciones objetivas con otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heobrain/connectailab-rl-heobrain-v1
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube HeoBrain AI: https://www.youtube.com/@heo-brain
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Sitio de Heobrain: https://heobrain.kr
- Curso AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B

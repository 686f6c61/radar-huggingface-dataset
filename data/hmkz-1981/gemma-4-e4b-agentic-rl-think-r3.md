# hmkz-1981/gemma-4-e4b-agentic-rl-think-r3

## Resumen

gemma-4-e4b-agentic-rl-think-r3 es un checkpoint de ajuste fino del modelo google/gemma-4-E4B-it, desarrollado por el usuario hmkz-1981. Se trata de la tercera ronda de un post-entrenamiento por refuerzo (RL) siguiendo la filosofia de Nemotron-3.5-Bolt, orientado a mejorar capacidades agenticas: seguimiento de instrucciones, jerarquia de instrucciones, uso de herramientas multi-paso, salida estructurada y QA fundamentado. El modelo esta especializado en japones e ingles.

Con 7.941.100.874 parametros totales (segun safetensors), el modelo parte de la arquitectura Gemma 4 E4B, que incluye codificadores de vision y audio que permanecen sin cambios respecto al modelo base. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) y recompensas verificadas programaticamente, complementado con SFT por destilacion de pistas. La licencia es Apache 2.0.

La relevancia de este checkpoint radica en que sirve como punto de partida para la variante gemma-4-e4b-agentic-rl-think-effort, que anade cinco niveles de esfuerzo de razonamiento. El modelo esta disenado para flujos agenticos con tool calling y modo de pensamiento (thinking) activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, con codificadores de vision y audio) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 7.941.100.874 parametros totales. Los codificadores de vision y audio del modelo base se mantienen sin cambios. El post-entrenamiento se estructura en tres rondas: la ronda 1 aplica GRPO sobre siete familias de tareas sinteticas generadas por codigo propio (seguimiento de instrucciones, jerarquia de instrucciones, uso de herramientas multi-paso con ejecucion real durante el entrenamiento, salida estructurada, QA fundamentado, multi-turno y modo conversacional), con recompensas verificadas programaticamente. Posteriormente se aplica SFT por destilacion de pistas, conservando solo respuestas verificadas que no filtran la pista.

Las rondas 2 y 3 aplican GRPO con un filtro de dificultad (prompts que el modelo resuelve a veces pero no siempre); la ronda 3 anade preguntas dentro de alcance bajo un system prompt restringido para combatir el exceso de rechazo. Se usa perdida DAPO, 8 generaciones por prompt, thinking activado, y se fusiona un adaptador LoRA r=32 tras cada etapa. No se emplearon datasets de terceros ni salidas de otras familias de modelos hasta esta ronda.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Razonamiento con modo thinking (etiquetas think) activable mediante `enable_thinking`.
- Seguimiento de instrucciones estricto y jerarquia de instrucciones (resolucion de conflictos).
- Uso de herramientas multi-paso (tool calling / function calling), con herramientas ejecutadas durante el entrenamiento.
- Salida estructurada (structured output).
- QA fundamentado (grounded QA).
- Modo conversacional para respuestas breves de estilo hablado (`conversational_mode`).
- Capacidades de vision y audio heredadas del modelo base Gemma 4 E4B.

## Casos de uso

- Agentes con tool calling: el modelo puede encadenar llamadas a herramientas en varios pasos y resolver conflictos entre instrucciones, adecuado para orquestacion de APIs y automatizacion de tareas.
- Atencion al cliente automatizada en japones e ingles: el modo conversacional permite respuestas breves y naturales, y el entrenamiento en jerarquia de instrucciones reduce el riesgo de que el modelo ignore directrices del sistema.
- Generacion de salida estructurada: util para extraer datos en JSON u otros formatos verificables en pipelines de procesamiento documental.
- QA fundamentado sobre documentos: el entrenamiento en grounded QA lo hace apropiado para responder preguntas ancladas a contexto suministrado.
- Asistentes con razonamiento explicito: el modo thinking permite tareas que requieren planificacion antes de responder, como analisis o resolucion de problemas.
- Procesamiento multimodal: al conservar los codificadores de vision y audio, puede emplearse en tareas que combinen texto con imagen o audio en los idiomas soportados.
- Punto de partida para ajustes posteriores: sirve como checkpoint inicial para la variante con niveles de esfuerzo de razonamiento.

## Benchmarks y rendimiento

Resultados del arnes propio del autor (thinking activado, EvalScope, codigo oficial de IHEval, juez GPT-4o para MultiChallenge). No son directamente comparables con cifras de otras model cards.

| Benchmark | Gemma 4 E4B (base) | Este modelo |
|---|---|---|
| IFEval (prompt strict) | 85.6 | 88.5 |
| IFBench (prompt strict) | 35.3 | 36.8 |
| IHEval (conflict) | no disponible | 82.8 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 7.941.100.874 parametros, en FP16 requeriria aproximadamente 16 GB de pesos; en cuantizaciones de 8 bits o 4 bits el requisito se reduce, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: probable en GPUs con 24 GB o mas en cuantizacion, aunque no confirmado por el autor.
- Opciones de despliegue: vLLM, con el comando indicado por el autor (`vllm serve ... --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-4-e4b-agentic-rl-think-r3 | 7.941.100.874 | no disponible | Apache 2.0 | Checkpoint RL agentico |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Apache 2.0 | Modelo base multimodal |
| hmkz-1981/gemma-4-e4b-agentic-rl-think-effort | no disponible | no disponible | Apache 2.0 | Variante con 5 niveles de esfuerzo |

No se dispone de datos de rendimiento comparables de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 4 puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento en grounded QA puede mitigarlo parcialmente, pero no lo elimina.
- Idiomas: solo se declaran japones e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no especificada, lo que dificulta planificar casos de uso con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4.
- El modelo se entreno sin datasets de terceros hasta esta ronda, lo que limita la diversidad de datos pero reduce riesgos de contaminacion.
- Los benchmarks proceden del arnes propio del autor y no son directamente comparables con cifras publicadas en otras model cards.
- Es un checkpoint intermedio (ronda 3) pensado como punto de partida de otra variante, no necesariamente como version final.

## Enlaces

- Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r3
- Variante con niveles de esfuerzo: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-effort
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it

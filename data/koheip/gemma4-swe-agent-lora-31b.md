# koheip/gemma4-swe-agent-lora-31b

## Resumen

Gemma 4 31B SWE-agent LoRA es un conjunto de adaptadores LoRA (v1 a v4) publicados por el usuario koheip sobre el modelo base `google/gemma-4-31b-it-qat-w4a16-ct`, una variante cuantizada del Gemma 4 de 31 mil millones de parametros. Los adaptadores se entrenaron para la competicion Kaggle Gemma 4 Developer Agent con el objetivo de mejorar el comportamiento del modelo como agente de resolucion de incidencias de software (estilo SWE-bench). El autor los publica explicitamente como un **resultado negativo documentado**.

El entrenamiento se realizo sobre trayectorias exitosas generadas por el propio modelo base (entre 56 y 124 trayectorias), aplicando la perdida unicamente a los tokens de llamada a herramientas (tool-call tokens) y actualizando las proyecciones de atencion. Ninguno de los cuatro adaptadores supero al agente sin adaptador en las tareas de evaluacion, por lo que su interes es principalmente metodologico: documenta que el ajuste fino superficial sobre trayectorias propias no mejora de forma fiable a un agente ya competente y puede penalizar la latencia.

El repositorio ocupa 0,7 GB (solo los pesos de los adaptadores, no el modelo base) y se distribuye bajo licencia Apache 2.0, la misma que Gemma 4. No esta pensado para uso en produccion, sino como referencia para investigadores que trabajan en ajuste fino de agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 4) |
| Parametros totales | 31B en el modelo base; adaptadores LoRA de rango bajo (no disponible el numero exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 4 31B) |
| Tipos de cuantizacion | modelo base en QAT W4A16 (pesos 4 bits, activaciones 16 bits); adaptadores en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

Los adaptadores son modulos LoRA aplicados sobre las proyecciones de atencion del modelo base `gemma-4-31b-it-qat-w4a16-ct`. El modelo base es un transformer decoder-only de 31B parametros con cuantizacion consciente del entrenamiento (QAT) a W4A16. El entrenamiento de los adaptadores se realizo sobre trayectorias exitosas generadas por el propio modelo base durante la competicion, con un volumen reducido (56 a 124 trayectorias segun la version) y calculando la perdida exclusivamente sobre los tokens de llamada a herramientas, no sobre el texto libre.

La innovacion metodologica, mas que tecnica, es el enfoque de "auto-destilacion de trayectorias exitosas": el modelo aprende de sus propios aciertos en lugar de datos humanos. El resultado publicado es negativo: ninguna version supero la linea base. En concreto, v3 resolvio 29 de 75 tareas de desarrollo frente a 31 sin adaptador, y v4 resolvio 13 de 39 tareas retenidas frente a 15 sin adaptador. Ademas, el adaptador incremento la latencia por tarea de 196 s a 222 s y triplico los parches vacios (de 2 a 6), lo que bajo el presupuesto fijo de tiempo de la competicion en 4 GPU NVIDIA L4 penaliza mas de lo que aporta.

## Capacidades

- Generacion de codigo y resolucion de incidencias de software en formato de agente (edicion de ficheros, ejecucion de tests).
- Soporte de tool calling / function calling, ya que el entrenamiento se centro en los tokens de llamada a herramientas.
- Razonamiento multi-paso orientado a tareas de reparacion de software (estilo SWE-bench).
- Capacidades multilingues heredadas del modelo base Gemma 4 (no documentadas en esta ficha).
- No incluye vision, audio ni modo thinking documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste fino de agentes de codigo: sirve como referencia de resultado negativo para disenar experimentos de LoRA sobre trayectorias propias y evitar repetir el mismo enfoque.
- Estudio de latencia en agentes: el dato de 196 s a 222 s por tarea permite analizar el coste de los adaptadores en presupuestos de tiempo fijos.
- Reproducibilidad de la competicion Kaggle Gemma 4 Developer Agent: los adaptadores y la configuracion (`p2lora4`) permiten replicar el pipeline completo.
- Analisis de parches vacios: el incremento de 2 a 6 parches vacios es un caso de estudio sobre degradacion de la calidad en agentes ajustados.
- Docencia sobre PEFT: los ficheros de adaptador son pequenos (0,7 GB) y faciles de cargar con PEFT para demostrar el flujo de trabajo LoRA.
- Comparacion de estrategias de entrenamiento de agentes: confrontar este resultado negativo con enfoques basados en datos humanos o RL permite evaluar que estrategia escala mejor.

## Benchmarks y rendimiento

| Version | Tareas resueltas | Linea base sin adaptador | Notas |
|---|---|---|---|
| v3 | 29 de 75 | 31 | Desarrollo |
| v4 | 13 de 39 | 15 | Tareas retenidas, ~60 repositorios |

| Metrica | Con adaptador | Sin adaptador |
|---|---|---|
| Latencia por tarea | 222 s | 196 s |
| Parches vacios | 6 | 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en W4A16 requiere aproximadamente 16-20 GB de VRAM para los pesos, mas overhead de contexto y KV cache; los adaptadores anaden una cantidad marginal.
- GPU recomendadas: NVIDIA L4 (usada en la competicion, 24 GB), A100, H100 para mayor throughput; RTX 4090 (24 GB) es viable por capacidad de VRAM.
- Cabe en GPU consumer: si, en RTX 4090 y GPUs con 24 GB o mas, gracias a la cuantizacion W4A16 del modelo base.
- Opciones de despliegue: PEFT sobre el modelo base, vLLM o TGI para servir el modelo fusionado; llama.cpp/Ollama solo si se dispone de una version GGUF del modelo base (no incluida en este repositorio).
- Latencia y throughput: 196-222 s por tarea de agente en 4x NVIDIA L4 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B SWE-agent LoRA (este) | 31B base + LoRA | no disponible | LoRA sobre trayectorias propias | Apache 2.0 | Hugging Face |
| Gemma 4 31B base (sin adaptador) | 31B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Modelos SWE-agent especializados de la competicion | no disponible | no disponible | Agentes de codigo | no disponible | Kaggle / Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Resultado negativo documentado: ningun adaptador supera al modelo base sin adaptador en las tareas evaluadas.
- Incremento de latencia (196 s a 222 s por tarea) y de parches vacios (2 a 6), lo que lo hace inadecuado para produccion con presupuesto de tiempo fijo.
- Entrenado sobre un volumen muy reducido de trayectorias (56 a 124), lo que limita la generalizacion.
- La perdida se calculo solo sobre tokens de tool-call, lo que puede desequilibrar el comportamiento en texto libre.
- No hay informacion sobre sesgos, idiomas o riesgos de alucinacion especificos de estos adaptadores; hereda los del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que deben respetarse.
- No apto como sustituto de un agente de codigo en produccion sin validacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koheip/gemma4-swe-agent-lora-31b
- Modelo base: https://huggingface.co/google/gemma-4-31b-it-qat-w4a16-ct
- Configuraciones del agente: https://huggingface.co/koheip/gemma4-swe-agent-configs
- Competicion Kaggle: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Writeup "Fast Beats Deep": https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1793001375833

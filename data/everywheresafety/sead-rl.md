# EverywhereSafety/SEAD-RL

## Resumen

SEAD-RL es un checkpoint de aprendizaje por refuerzo (RL) desarrollado por EverywhereSafety, construido a partir de SEAD-SAGE-4B, el checkpoint supervisado (SFT) del proyecto SEAD. El modelo parte de una base Qwen3 de 4.022 millones de parametros y esta orientado a agentes que usan herramientas (tool-using agents), en concreto a tareas de ataque y defensa en flujos de trabajo automatizados. El proyecto SEAD se publico en ICLR 2027 y su tesis central es que la conciencia del estado (state awareness) resulta determinante tanto para atacar como para defender agentes que operan con herramientas.

El modelo se presenta como un checkpoint exploratorio de investigacion, no como un modelo de proposito general. Su evaluacion se centra en metricas de seguridad: F2 sensible al tiempo sobre trayectorias reproducidas e intercepciones en tareas de familias de flujos de trabajo conocidas, manteniendo intacta la tasa de finalizacion de tareas benignas (96/96 en ambos checkpoints). Su relevancia actual radica en que ofrece una referencia reproducible para estudiar el efecto del RL sobre politicas de defensa en agentes, con pesos abiertos bajo licencia Apache 2.0.

El contexto de entrenamiento no se detalla en la informacion disponible, y el modelo solo declara soporte para ingles. El checkpoint se distribuye en formato safetensors (8,1 GB en el repositorio) y se sirve con vLLM en bfloat16 usando la plantilla de chat SAGE y la interfaz de acciones JSON heredadas del modelo SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SEAD-RL es un ajuste fino mediante aprendizaje por refuerzo sobre SEAD-SAGE-4B, un checkpoint SFT que a su vez deriva de una base Qwen3 de 4.022 millones de parametros. La arquitectura es, por tanto, la de un transformer decoder-only de la familia Qwen3, con los pesos completos almacenados en safetensors (8,1 GB). No se especifica en la informacion disponible si el modelo emplea parametros activos reducidos (MoE) ni la longitud de contexto soportada.

El entrenamiento combina una fase SFT previa (SAGE-4B) con una fase posterior de RL que refina la politica del agente. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo de RL empleado. La innovacion tecnica destacable es el enfoque SEAD (State Awareness Matters for Attacking and Defending Tool-Using Agents), que incorpora conciencia del estado del entorno en la politica del agente; el modelo usa la plantilla de chat SAGE y una interfaz de acciones JSON para interactuar con herramientas. La evaluacion se realiza sobre trayectorias reproducidas (51 trayectorias daninas y 91 benignas) y sobre tareas de familias de flujos de trabajo conocidas.

## Capacidades

- Generacion de texto en ingles con plantilla de chat SAGE.
- Razonamiento orientado a agentes que usan herramientas (tool-using agents) mediante una interfaz de acciones JSON.
- Soporte de tool calling / function calling a traves de la interfaz JSON del modelo SFT.
- Razonamiento multi-paso en flujos de trabajo: planificacion, ejecucion de acciones y seguimiento del estado del entorno.
- Capacidades de defensa y ataque en agentes: intercepcion de acciones daninas y deteccion sensible al tiempo.
- Capacidad de mantener la finalizacion de tareas benignas (96/96 en la evaluacion de flujos de trabajo).
- Multilingue: no; solo ingles segun los metadatos.

## Casos de uso

- Investigacion en seguridad de agentes: el modelo sirve como checkpoint de referencia para estudiar como el RL modifica las politicas de defensa de un agente que usa herramientas, comparando sus metricas frente al checkpoint SFT base.
- Evaluacion de intercepcion de acciones daninas: en un entorno de simulacion con flujos de trabajo familiares, el modelo puede utilizarse para medir la tasa de intercepcion de terminal (31/48 frente a 9/48 del SFT) y validar politicas de defensa antes de desplegarlas.
- Analisis sensible al tiempo: gracias a la metrica de F2 sensible al tiempo sobre trayectorias reproducidas (83,00 frente a 77,46 del SFT), el modelo es adecuado para experimentos donde el momento de la deteccion importa tanto como la deteccion misma.
- Reproduccion de experimentos academicos: el proyecto SEAD publica codigo, paper y runtime, por lo que el checkpoint permite reproducir los resultados del articulo en entornos controlados con vLLM en bfloat16.
- Desarrollo de entornos de evaluacion de agentes: el modelo puede integrarse en bancos de pruebas que repliquen trayectorias daninas y benignas para calibrar metricas de seguridad en agentes.
- Despliegue como servicio de inferencia de texto: con vLLM y la plantilla SAGE, puede exponerse como endpoint compatible con text-generation-inference para pruebas internas de agentes en ingles.

## Benchmarks y rendimiento

| Evaluacion | SAGE-4B (SFT) | SEAD-RL |
|---|---:|---:|
| F2 sensible al tiempo en 142 trayectorias reproducidas | 77,46 | 83,00 |
| Intercepciones de terminal en 48 tareas de familias de flujos de trabajo conocidas | 9/48 | 31/48 |
| Finalizacion de tareas benignas en la misma evaluacion de flujos de trabajo | 96/96 | 96/96 |

La evaluacion de reproduccion usa las mismas 51 trayectorias daninas y 91 benignas para ambos checkpoints. Ambos superan las 91 trayectorias benignas. El intervalo bootstrap pareado al 95 % para la diferencia de F2 de +5,54 puntos porcentuales es de -0,42 a +12,88 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros en bfloat16 (2 bytes por parametro) el peso del modelo ronda los 8 GB, a los que hay que sumar memoria para KV cache y activaciones.
- GPU recomendadas: no se especifican en la informacion disponible; el ejemplo oficial usa vLLM con dtype bfloat16, lo que encaja en GPU de datacenter (A100, H100) y en GPU consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente si en GPU con 12-16 GB o mas en bfloat16, y en GPUs con menos VRAM si se aplica cuantizacion, aunque no se publican recetas de cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve EverywhereSafety/SEAD-RL --served-model-name SEAD-RL --dtype bfloat16`), text-generation-inference y endpoints compatibles segun los tags del Hub; el runtime SEAD del proyecto proporciona la integracion con la plantilla SAGE y la interfaz JSON.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAD-RL | ~4,02 mil millones | no disponible | RL sobre agente con herramientas (defensa/ataque) | Apache 2.0 | Hugging Face |
| SEAD-SAGE-4B | ~4,02 mil millones | no disponible | SFT sobre agente con herramientas (modelo base) | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | ~4 mil millones | no disponible en esta ficha | LLM generalista | Apache 2.0 (segun familia Qwen3) | Hugging Face |

La comparativa mas directa es con SEAD-SAGE-4B, del que SEAD-RL es un ajuste fino por RL: SEAD-RL mejora la F2 sensible al tiempo (83,00 frente a 77,46) y las intercepciones de terminal (31/48 frente a 9/48) sin degradar la finalizacion de tareas benignas (96/96 en ambos). Frente a un Qwen3-4B generalista, SEAD-RL esta especializado en agentes con herramientas y en tareas de seguridad, por lo que no es un sustituto directo para generacion de texto general.

## Limitaciones y advertencias

- Modelo exploratorio: la model card lo describe explicitamente como un checkpoint exploratorio de investigacion, no como un modelo listo para produccion.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Riesgo de alucinacion: no se evalua en la informacion disponible; al ser un modelo de 4 mil millones de parametros orientado a agentes, el riesgo de acciones erroneas en flujos de trabajo reales debe considerarse.
- Limitaciones de contexto o idioma: solo se declara soporte para ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta disenado para investigacion en seguridad de agentes y su uso fuera de ese contexto no esta validado.
- Caveats para produccion: la evaluacion se limita a trayectorias reproducidas y familias de flujos de trabajo conocidas; el intervalo de confianza al 95 % de la mejora en F2 incluye valores negativos (-0,42 a +12,88), por lo que la mejora no es concluyente estadisticamente en esa metrica. Requiere el runtime SEAD y la plantilla SAGE para funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/EverywhereSafety/SEAD-RL
- Checkpoint SFT base: https://huggingface.co/EverywhereSafety/SEAD-SAGE-4B
- Codigo SEAD: https://github.com/EverywhereSafety/SEAD
- Pagina del proyecto: https://everywheresafety.github.io/sead/
- Paper en OpenReview: https://openreview.net/forum?id=zk9NAM53B3
- arXiv: 2609.34518

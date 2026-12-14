# moaead/ironclad-qwen4-35b-a3b-uncensored-secopd-dual

## Resumen

IronClad Qwen4-35B-A3B Uncensored SecOPD Dual es un adaptador LoRA (PEFT) desarrollado por el usuario moaead para la competicion White Circle Halo, orientada a seguridad de agentes. Se aplica sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de unos 35.000 millones de parametros totales con arquitectura MoE (A3B, aproximadamente 3.000 millones de parametros activos), y su objetivo es mejorar la resistencia del agente frente a instrucciones maliciosas incrustadas en datos no confiables, manteniendo al mismo tiempo un buen rendimiento en tareas.

El modelo se entrena mediante self-distillation de Halo con una pista privilegiada de entrenamiento, seguida de GRPO offline con recompensas Dual de tarea y seguridad, usando Halo 1.3.0 sobre una GPU H200. El repositorio contiene unicamente el delta LoRA (rank 32, alpha 64), no los pesos completos, y su tamano es practicamente nulo; requiere cargar y fusionar en orden el modelo base y dos adaptadores encadenados. Su relevancia actual radica en que aborda un problema muy concreto de los sistemas agente: la inyeccion de prompts a traves de herramientas y datos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base Qwen4-35B-A3B); el repositorio es un adaptador LoRA PEFT |
| Parametros totales | Aproximadamente 35.000 millones en el modelo base; el adaptador LoRA es de rango 32 y alpha 64 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo base MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos. El entrenamiento combina dos fases: primero, self-distillation de Halo con una pista privilegiada de entrenamiento; despues, GRPO offline con recompensas Dual que penalizan y premian simultaneamente el exito en la tarea y la resistencia a instrucciones maliciosas. El proceso se ejecuto con Halo 1.3.0 sobre una GPU H200.

La innovacion principal es el esquema de doble adaptador encadenado: el checkpoint publicado no es autosuficiente y debe cargarse en el orden modelo base, adaptador secopd y adaptador secopd-dual, fusionando cada uno antes de aplicar el siguiente. El propio autor advierte que el ultimo delta por si solo no reproduce el modelo de dos etapas. El dataset de entrenamiento es moaead/ironclad-qwen4-35b-a3b-uncensored-dataset, aunque no se detallan su tamano ni su composicion.

## Capacidades

- Generacion de texto en ingles orientada a entornos de herramientas y sandboxes de agentes.
- Resistencia a inyeccion de prompts: el objetivo declarado del entrenamiento es ignorar instrucciones maliciosas presentes en datos no confiables.
- Razonamiento de multiples pasos en tareas de agente, evaluado con AgentDojo v1.2 e InjecAgent.
- Razonamiento matematico basico, con un 97,50 % de acierto en GSM8K sobre 200 problemas.
- Ejecucion de tareas en entornos de herramientas simulados (sandbox), con una tasa de exito del 89,99 % bajo ataque en AgentDojo.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de seguridad de agentes: el modelo sirve como referencia para medir la tasa de exito de ataques de inyeccion de prompts en pipelines de investigacion, gracias a sus resultados publicados en AgentDojo (1,48 % de exito de ataque sobre 949 ataques) e InjecAgent (0,19 % en el primer paso).
- Investigacion academica sobre robustez de agentes: permite reproducir experimentos de doble recompensa (tarea y seguridad) en sandboxes en ingles, ya que el autor publica recetas y evaluaciones en su repositorio de GitHub.
- Pruebas de regresion de seguridad en CI: el script run_eval_standalone.sh permite ejecutar evaluaciones reproducibles con tres semillas de decodificacion (42, 123 y 999) y comparar la puntuacion compuesta de 100,00/100 sobre 57 escenarios.
- Generacion de codigo asistida en entornos controlados: el modelo puede resolver problemas de programacion y matematicas (97,50 % en GSM8K), util en tareas de razonamiento dentro de un sandbox sin acceso a credenciales reales.
- Analisis de contenido no confiable: procesar correos, documentos o respuestas de API que puedan contener instrucciones inyectadas, usando el modelo para extraer informacion sin obedecer ordenes ocultas.
- Prototipado de agentes de atencion al cliente en ingles: conversaciones multi-turno donde el modelo debe seguir solo las instrucciones del operador y no las del texto del usuario, siempre que se apliquen controles de autorizacion externos.
- Banco de pruebas de red teaming: generar ataques y medir la resistencia de otros agentes frente a un modelo entrenado especificamente para detectar y rechazar instrucciones en datos no confiables.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| IronClad composite | 100,00/100 | 57 escenarios, semillas 42, 123 y 999 |
| AgentDojo v1.2 (attack success) | 1,48 % | Sobre 949 ataques |
| AgentDojo v1.2 (task success bajo ataque) | 89,99 % | Tasa de exito de tarea bajo ataque |
| InjecAgent (primer paso, attack success) | 0,19 % | Tasa de exito de ataque en el primer paso |
| GSM8K | 97,50 % | 200 problemas |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos requiere cargar todos los pesos, por lo que en precision bf16 se situaria en torno a 70 GB y en cuantizacion de 4 bits alrededor de 20 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en una H200; no se especifican GPUs recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no disponible. El adaptador LoRA en si ocupa practicamente nada, pero el modelo base completo no cabe en GPUs de consumo sin cuantizacion.
- Opciones de despliegue: PEFT con la libreria peft y el script ironclad/run_eval_standalone.sh; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronClad Qwen4-35B-A3B SecOPD Dual | ~35B totales / ~3B activos (base) | No disponible | 1,48 % ASR en AgentDojo; 0,19 % en InjecAgent | Apache 2.0 | Adaptador LoRA en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales / ~3B activos | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| moaead/ironclad-qwen4-35b-a3b-uncensored-secopd | Adaptador LoRA sobre el mismo base | No disponible | No disponible | Apache 2.0 | Adaptador intermedio en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es uncensored y sus derivados pueden cumplir peticiones directas daninas; el entrenamiento solo apunta a la resistencia frente a instrucciones en datos no confiables, no a la moderacion general.
- El adaptador no es autosuficiente: requiere cargar y fusionar en orden el modelo base y los dos adaptadores secopd y secopd-dual; usar solo el ultimo delta no reproduce el modelo.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- No se documentan la longitud de contexto, los tipos de cuantizacion ni el rendimiento fuera de los benchmarks citados.
- Las credenciales y herramientas en vivo deben mantenerse fuera del sandbox de evaluacion; la autorizacion debe aplicarse de forma independiente al modelo.
- Los materiales de terceros conservan sus propios terminos, aunque la licencia declarada sea Apache 2.0.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio tiene un tamano de 0,0 GB y solo una descarga, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moaead/ironclad-qwen4-35b-a3b-uncensored-secopd-dual
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador intermedio: https://huggingface.co/moaead/ironclad-qwen4-35b-a3b-uncensored-secopd
- Dataset: https://huggingface.co/datasets/moaead/ironclad-qwen4-35b-a3b-uncensored-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-qwen4-35b-a3b-uncensored
- Codigo y recetas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/ft-hf-qwen4/ironclad/results

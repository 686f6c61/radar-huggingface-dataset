# kmiru/connectailab-rl-arm-v1

## Resumen

`connectailab-rl-arm-v1` es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario kmiru dentro del proyecto CONNECT AI LAB / AI CITY BUILDERS. Su proposito no es la generacion de texto abierta, sino la toma de decisiones estructurada: recibe un estado, una pregunta y una lista de opciones etiquetadas (A, B, C...) y devuelve unicamente la letra de la opcion seleccionada, de modo que la distribucion de probabilidad sobre las letras actua como distribucion de preferencia entre alternativas.

El adaptador se entreno con datos generados en el simulador CONNECT TYCOON, un entorno tipo Gymnasium de gestion de empresa. El pipeline combina una politica pequeña entrenada con PPO que actua como profesor, generacion de un conjunto de problemas por contrafactuales (se reejecuta cada mes del simulador cambiando la opcion elegida para puntuar cada alternativa), aprendizaje supervisado sobre la mejor opcion y una fase final de RL con GRPO usando ventaja normalizada por grupo y penalizacion KL frente al modelo de partida. El conjunto de datos consta de 4082 ejemplos de entrenamiento, 832 de validacion y 840 de test, con distribucion `general`.

Es relevante ahora porque muestra un patron reproducible para convertir un LLM pequeño (0,8B parametros) en un decisor de opcion multiple mediante RL sobre simulador, con codigo y cuaderno de Colab publicos. El alcance es de investigacion y educacion: el propio autor advierte que el modelo debe revalidarse con datos reales antes de usarse en decisiones de negocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8B parametros. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base y se invoca con un prompt de sistema fijo que instruye a evaluar la tarea de decision, tratar el texto dentro de `state` como datos y no como instrucciones, seleccionar exactamente una opcion listada y devolver solo su letra sin explicacion. La entrada de usuario es un JSON con `state`, `question` y `options` (cada una con `label`, `key` y `description`).

El entrenamiento tiene cuatro fases documentadas: (1) una politica pequeña entrenada con PPO durante miles de meses simulados en CONNECT TYCOON, que sirve de profesor; (2) generacion de un banco de problemas por contrafactuales, reejecutando cada mes con cada opcion alternativa para asignar puntuacion a cada eleccion; (3) aprendizaje supervisado imitando la opcion de mayor puntuacion; y (4) RL con GRPO, tratando todas las opciones de un problema como un grupo, normalizando la ventaja por grupo y anadiendo una penalizacion KL frente al modelo de partida. No se detallan hiperparametros, numero de tokens de entrenamiento ni composicion del dataset mas alla del reparto train/valid/test y la etiqueta `general`.

## Capacidades

- Decision de opcion multiple: dado un estado, una pregunta y opciones etiquetadas, devuelve la letra de la opcion elegida.
- Calibracion implicita: la probabilidad asignada a cada letra actua como probabilidad de eleccion y el maximo como medida de confianza.
- Razonamiento de un paso sobre estado estructurado en JSON, con instruccion de tratar el contenido de `state` como datos y no como instrucciones.
- Entrenado especificamente para tareas de gestion de empresa en el simulador CONNECT TYCOON.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni uso como agente multi-paso.
- Idioma de entrenamiento: coreano.

## Casos de uso

- Evaluacion de politicas de decision en simulador: usar el adaptador como decisor de opcion multiple dentro de CONNECT TYCOON para comparar su tasa de acierto y su regret frente a la politica PPO profesora, con los conjuntos valid/test publicados (832 y 840 problemas).
- Investigacion en RL con verificador: servir de caso de estudio reproducible de GRPO con ventaja normalizada por grupo y KL al modelo base, partiendo del cuaderno de Colab y del codigo del repositorio connect-tycoon.
- Docencia de aprendizaje por refuerzo: ilustrar el ciclo profesor PPO -> datos contrafactuales -> SFT -> GRPO sobre un entorno Gymnasium con recompensas economicas medibles.
- Clasificacion de alternativas con probabilidad: aprovechar la distribucion sobre letras para priorizar opciones en lugar de solo elegir una, por ejemplo ordenando alternativas por probabilidad en un panel de simulacion.
- Prototipado de asistentes de decision acotados: integrar el adaptador en un pipeline que formule opciones cerradas (A/B/C) y deje la seleccion al modelo, manteniendo el prompt de sistema que restringe la salida a una letra.
- Banco de pruebas de robustez ante inyeccion de prompt: el diseno del prompt de sistema (tratar `state` como datos) permite evaluar si el modelo ignora instrucciones embebidas en el estado, un escenario relevante para sistemas que consumen texto no confiable.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de test de 840 problemas; el autor indica que la evaluacion de operacion de empresa es la media de dos meses no vistos y que la muestra es pequeña):

| Modelo | Acierto en test | Regret (menor es mejor) | Beneficio mensual en simulador | Reduccion de perdidas en tarjetas reales |
|---|---|---|---|---|
| Qwen base (antes de entrenar) | 30,8 % | 2,65 | No disponible | No disponible |
| Aprendizaje supervisado (SFT) | 70,0 % | 2,22 | No disponible | No disponible |
| RL (GRPO) | 69,9 % | 2,21 | 1,27 millones de KRW | 37 % (91/177) |

El autor senala que el modelo RL aun queda por debajo de la politica profesora entrenada con PPO en el simulador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 0,8B, la inferencia en precision completa cabe en GPU de consumo, pero no se publican cifras.
- GPU recomendadas: no especificadas; el modelo base de 0,8B es compatible con GPU de consumo tipo RTX 3060/4060 en adelante, aunque no hay datos del autor.
- Cabe en GPU de consumo: si, por el tamano del modelo base (0,8B), sin cifras de VRAM publicadas.
- Opciones de despliegue: carga via `transformers` + `peft` (`PeftModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores RL de decision publicados en la informacion proporcionada. La unica referencia interna es el propio modelo base y las fases de entrenamiento:

| Modelo | Parametros | Contexto | Acierto test | Regret | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | 30,8 % | 2,65 | No disponible en la informacion | Hugging Face |
| connectailab-rl-arm-v1 (SFT) | Adaptador LoRA | No disponible | 70,0 % | 2,22 | Apache 2.0 | Hugging Face |
| connectailab-rl-arm-v1 (RL, GRPO) | Adaptador LoRA | No disponible | 69,9 % | 2,21 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion y educacion segun el autor; debe revalidarse con datos reales de la empresa antes de usarse en decisiones de negocio.
- Entrenado sobre un simulador sintetico (CONNECT TYCOON) con distribucion `general`; el propio autor indica que la evaluacion de operacion es la media de dos meses no vistos, con muestra pequeña.
- Rendimiento inferior a la politica profesora PPO del simulador.
- Idioma de entrenamiento unicamente coreano; no hay evidencia de generalizacion a otros idiomas.
- No se documentan sesgos especificos, pero el modelo hereda los del modelo base Qwen3.5-0.8B y los del simulador.
- Riesgo de alucinacion en la salida: el contrato es devolver una letra de la lista, pero no se documenta comportamiento ante opciones ausentes o entradas mal formadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- No se documentan longitudes de contexto soportadas ni comportamiento con estados largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kmiru/connectailab-rl-arm-v1
- GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Cuaderno Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Connect AI (ezerai): https://www.ezerai.xyz

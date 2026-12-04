# Gilmaru/connectailab-rl-connectailab-rl-gilmaru-v1-v1

## Resumen

connectailab-rl-connectailab-rl-gilmaru-v1-v1 es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla Gilmaru en el marco del proyecto CONNECT AI LAB x AI CITY BUILDERS, y su proposito es resolver tareas de toma de decisiones empresariales dentro de un simulador llamado CONNECT TYCOON: recibe un estado, una pregunta y una lista de opciones, y devuelve unicamente la letra de la opcion elegida.

El modelo no es un asistente conversacional generalista, sino un clasificador de decision especializado. La probabilidad asignada a cada letra de opcion funciona como distribucion de probabilidad sobre las alternativas, y el valor maximo actua como medida de confianza. Se distribuye como adaptador PEFT (formato safetensors) sobre el modelo base, con un tamano de repositorio de 0,1 GB, lo que refleja que solo se publican los pesos del adaptador y no el modelo completo.

Su relevancia es acotada pero ilustrativa: demuestra un pipeline completo de RL aplicado a decision-making (politica PPO en simulador, generacion de dataset de preferencias por puntuacion contrafactual, SFT y posterior GRPO con normalizacion por grupo y penalizacion KL respecto al modelo de partida). Es un modelo de investigacion y educacion, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA entrenado por GRPO |
| Parametros totales | 0,8B en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros, sobre el que se aplica un adaptador LoRA (libreria PEFT). El entrenamiento sigue cuatro fases descritas en la model card: primero se entrena una politica pequena con PPO durante miles de meses simulados en CONNECT TYCOON, que actua como profesor; despues se genera un conjunto de problemas reejecutando cada mes con las opciones alteradas para puntuar cada alternativa de forma contrafactual; a continuacion se realiza aprendizaje supervisado imitando la opcion de mayor puntuacion; y finalmente se aplica aprendizaje por refuerzo con GRPO, viendo el conjunto completo de opciones como un grupo, normalizando ventajas por grupo y anadiendo una penalizacion KL respecto al modelo de partida.

El dataset se compone de empresas del tipo `general` (calibradas con datos publicos) y se divide en 4.082 problemas de entrenamiento, 831 de validacion y 840 de prueba. La innovacion principal no esta en la arquitectura sino en el pipeline de datos: la generacion de senales de recompensa mediante reejecucion contrafactual del simulador permite obtener puntuaciones densas por opcion sin necesidad de anotacion humana.

## Capacidades

- Toma de decisiones de opcion multiple: dado un estado, una pregunta y una lista de opciones etiquetadas, devuelve una sola letra.
- Calibracion de confianza: la probabilidad de cada letra se interpreta como probabilidad de eleccion y el maximo como confianza.
- Razonamiento de decision en dominios de gestion empresarial simulada (finanzas, satisfaccion, incidentes).
- Robustez ante inyeccion de instrucciones: el prompt de sistema indica tratar el texto del estado como datos y no como instrucciones.
- Salida restringida: no genera explicaciones, solo la letra de la opcion.
- Capacidades multilingues: limitadas al coreano segun los metadatos del modelo.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio de forma nativa segun la informacion disponible.

## Casos de uso

- Simulacion de gestion empresarial: integrado en CONNECT TYCOON para decidir mes a mes entre opciones de negocio, aprovechando que fue entrenado exactamente sobre la distribucion de ese simulador.
- Investigacion en RL aplicado a decision-making: servir de referencia reproducible para estudiar SFT + GRPO sobre un modelo pequeno con recompensas derivadas de simulador.
- Docencia y formacion: el repositorio incluye un notebook de Colab para entrenar y experimentar, util en cursos de aprendizaje por refuerzo.
- Clasificacion de decisiones con opciones cerradas: cualquier tarea donde las alternativas esten predefinidas y se requiera elegir una sola, con score de confianza asociado.
- Evaluacion de calibracion: comparar la probabilidad asignada a la opcion elegida frente a la recompensa real del simulador para medir sobreconfianza.
- Prototipado de agentes de decision: usar el modelo como modulo de seleccion dentro de un sistema mayor que gestione el estado y las opciones.
- Pruebas de robustez frente a prompt injection: validar el comportamiento del modelo cuando el campo `state` contiene texto malicioso.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de prueba del simulador, 840 problemas):

| Modelo | Precision en test | Arrepentimiento (menor es mejor) | Beneficio mensual simulado | Reduccion de perdidas en tarjetas reales |
|---|---|---|---|---|
| Qwen base (antes de entrenar) | 32,3% | 3,34 | no disponible | no disponible |
| SFT | 73,9% | 2,60 | no disponible | no disponible |
| RL (GRPO) | 74,5% | 2,42 | 3,34 millones de wones | 69% (142/177) |

El autor advierte que la evaluacion de gestion empresarial se basa en una media de dos meses no vistos, con muestra pequena, y que el modelo aun queda por debajo de la politica profesora entrenada con PPO en el simulador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,8B, en precision FP16 requiere aproximadamente 1,6 GB solo para pesos; en cuantizacion de 8 bits alrededor de 0,8 GB y en 4 bits alrededor de 0,4 GB (estimaciones teoricas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para FP16; RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. Para entrenamiento del adaptador, una RTX 3090 o A100 acelera el proceso.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); llama.cpp, Ollama y vLLM requeririan fusionar el adaptador con el modelo base y convertir a GGUF o safetensors completos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl (este modelo) | 0,8B + LoRA | no disponible | Decision multiple con GRPO sobre simulador | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Politica PPO del simulador (profesora) | no disponible | no disponible | RL clasico sobre entorno | no disponible | no publicada |

No se dispone de informacion sobre otros adaptadores de decision con los que comparar directamente. Las alternativas mas cercanas serian adaptadores LoRA de proposito especifico sobre modelos pequenos, pero no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion y educacion: el propio autor indica que es un modelo sobre un simulador sintetico y que debe revalidarse con datos reales de cada empresa antes de usarlo en decisiones de negocio.
- Muestra de evaluacion pequena: la validacion de gestion se limita a dos meses no vistos, lo que reduce la fiabilidad estadistica de los resultados.
- Por debajo de la politica profesora: el modelo RL aun no supera al profesor PPO del simulador, segun la model card.
- Idioma: solo coreano segun los metadatos; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: aunque la salida esta restringida a una letra, el modelo podria devolver opciones no validas o elegir de forma inconsistente ante estados fuera de distribucion.
- Sesgos: al entrenarse sobre una distribucion de empresas `general` calibrada con datos publicos, puede heredar sesgos de esa calibracion y no generalizar a sectores atipicos.
- Dependencia del formato: requiere respetar estrictamente el esquema JSON de estado, pregunta y opciones; desviaciones pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Sin soporte de tool calling ni agentes multi-paso: no es adecuado como orquestador general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gilmaru/connectailab-rl-connectailab-rl-gilmaru-v1-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL: https://www.aicitybuilders.com/robot
- Connect AI: https://www.ezerai.xyz

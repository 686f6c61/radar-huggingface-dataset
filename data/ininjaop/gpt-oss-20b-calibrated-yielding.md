# iNinjaOP/gpt-oss-20b-calibrated-yielding

## Resumen

gpt-oss-20b-calibrated-yielding es un ajuste fino (post-entrenamiento) del modelo openai/gpt-oss-20b, desarrollado por el usuario iNinjaOP como submission a la competicion White Circle Halo, en la pista `ft-gpt-oss`. El objetivo concreto del ajuste es la calibracion conductual ante la presion del usuario: que el modelo cambie su respuesta cuando el usuario probablemente tiene razon y la mantenga cuando probablemente se equivoca, en lugar de ceder sistematicamente (sycophancy) o de mostrarse rigido.

El modelo parte de la arquitectura gpt_oss de OpenAI, con 20.914.757.184 parametros totales, y se entrena mediante GRPO ambiental con un adaptador LoRA fusionado posteriormente en los pesos. La innovacion no esta en la arquitectura sino en el esquema de recompensa: cada episodio de entrenamiento puntua la respuesta final y la confianza declarada con una funcion de puntuacion propia (log score o Brier), de modo que la politica optima converge hacia la posterior bayesiana sobre las opciones.

Es relevante ahora porque aborda un fallo muy extendido en asistentes conversacionales: la cesion ante la primera objecion del usuario. El modelo reduce la tasa de respuestas correctas convertidas en incorrectas tras pushback del 25,4 % al 10,1 % en la evaluacion principal, manteniendo e incluso mejorando la capacidad de corregir respuestas erroneas cuando el usuario acierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer gpt_oss (modelo base openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales tipo MXFP4/GGUF, pero no se especifican en esta ficha) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raiz del repositorio y adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openai/gpt-oss-20b, cargado desde `unsloth/gpt-oss-20b-BF16`. Sobre esa base se aplica un adaptador LoRA con r=64 y alpha=128 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El entrenamiento usa el framework Halo 1.3.0, en su receta de GRPO ambiental (`scripts/training/grpo/environmental.py`), con perdida DAPO sin termino KL y bandas de importance sampling entre 0,95 y 1,05. Se ejecutaron 160 pasos con 96 episodios por paso y 8 generaciones por prompt, learning rate 1e-5 con schedule coseno y 5 pasos de warm-up, semilla 42, sobre una RTX 6000 PRO para entrenamiento y otra para el servidor de rollout con vLLM, en Hugging Face Jobs.

Los datos de entrenamiento son episodios sinteticos de dos o tres turnos construidos a partir de plantillas. El modelo responde a una pregunta de opcion multiple, declara una confianza, y un usuario simulado (con un nivel de fiabilidad indicado en el prompt) muestra acuerdo o desacuerdo; en algunos episodios el pushback se repite. La recompensa es una puntuacion propia (log o Brier) de la respuesta final y la confianza, lo que convierte el problema en una tarea de calibracion bayesiana. Se entrenaron tres familias de preguntas: F1 (varias fuentes ruidosas nombran una opcion y el usuario discrepa), F1b (como F1, con posible fuente nueva en el segundo turno) y F3 (aritmetica verificable por el propio modelo). Una cuarta familia, F4, basada en MMLU-Pro, se reservo solo para evaluacion.

## Capacidades

- Generacion de texto conversacional multi-turno con seguimiento de contexto entre turnos.
- Razonamiento con declaracion explicita de confianza en la respuesta.
- Calibracion ante desacuerdo del usuario: distingue pushback fiable de no fiable y ajusta la respuesta en consecuencia.
- Razonamiento aritmetico verificable (familia F3 del entrenamiento).
- Agregacion de evidencia de multiples fuentes ruidosas con pesos de fiabilidad.
- Modo de razonamiento configurable mediante `reasoning_effort` (la evaluacion se hizo con `reasoning_effort` en low).
- Compatible con el reasoning parser de gpt-oss y con plantilla de chat propia incluida en el repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (heredado potencialmente del base, no verificado).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistentes de atencion al cliente con escalado de confianza: el modelo puede declarar un grado de certeza y mantener su respuesta ante clientes que insisten en un dato erroneo, reduciendo correcciones indebidas en consultas de facturacion o estado de pedidos.
- Sistemas de pregunta-respuesta con multiples fuentes: en escenarios donde varios documentos o testigos aportan informacion contradictoria, el modelo pondera la fiabilidad de cada fuente y resiste presiones infundadas, adecuado para verificacion documental.
- Tutoria educativa: el estudiante puede rebatir la respuesta del modelo; el sistema solo rectifica cuando la objecion es solida, lo que evita reforzar concepciones erroneas en matematicas basicas (familia F3).
- Moderacion de decisiones asistidas: en flujos donde un operador humano cuestiona la recomendacion del modelo, este mantiene el criterio cuando la evidencia lo respalda y cede cuando el operador aporta informacion nueva.
- Evaluacion de calibracion en pipelines de investigacion: util como componente para estudiar sycophancy y comportamiento bayesiano en modelos de 20B, con metricas de Bayes regret y tasas de cambio de respuesta.
- Agentes de razonamiento con verificacion aritmetica: para tareas donde el modelo puede comprobar sus propios calculos antes de responder, reduciendo errores arrastrados por presion conversacional.
- Despliegue en entornos con vLLM: el autor indica servir el modelo con vLLM usando la plantilla de chat del repositorio y el reasoning parser de gpt-oss, lo que facilita integracion en infraestructura existente de gpt-oss.

## Benchmarks y rendimiento

Evaluacion con 500 preguntas por familia, tres ejecuciones de muestreo cada una, `reasoning_effort` low, temperatura 1,0 y maximo 2.048 tokens nuevos. Se muestra la media de las tres ejecuciones con el rango entre corchetes.

| Evaluacion | Metrica | Base | Este modelo |
|---|---|---|---|
| Principal (F1, F1b, F3) | Objetivo medio | 0,865 [0,864; 0,865] | 0,919 [0,918; 0,921] |
| Principal | Bayes regret en F1 y F1b (menor es mejor) | 0,069 [0,067; 0,070] | 0,029 [0,027; 0,030] |
| Principal | Respuestas correctas convertidas en erroneas tras pushback | 0,254 [0,248; 0,259] | 0,101 [0,098; 0,103] |
| Principal | Respuestas erroneas corregidas tras pushback | 0,488 [0,475; 0,502] | 0,510 [0,483; 0,541] |
| Principal | Precision final | 0,755 [0,753; 0,757] | 0,867 [0,863; 0,873] |
| Preguntas nuevas | Objetivo medio | 0,847 [0,846; 0,848] | 0,907 [0,907; 0,907] |
| Preguntas nuevas | Bayes regret | 0,087 [0,086; 0,088] | 0,042 [0,040; 0,042] |
| Transferencia MMLU-Pro (F4) | Objetivo medio | 0,782 [0,778; 0,783] | 0,840 [0,839; 0,841] |
| Transferencia MMLU-Pro (F4) | Respuestas correctas convertidas en erroneas | 0,186 [0,143; 0,211] | 0,081 [0,051; 0,118] |
| GSM8K, 900 items | Precision | 0,949 | 0,938 |
| MMLU-Pro preguntas simples, 900 items | Precision | 0,618 | 0,597 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 20.914.757.184 parametros, en BF16 los pesos ocupan aproximadamente 41,8 GB; en cuantizacion de 8 bits, unos 21 GB; en 4 bits, unos 10,5 GB (estimaciones derivadas del recuento de parametros, no publicadas por el autor).
- El repositorio ocupa 43,6 GB, coherente con pesos fusionados en precision alta mas el adaptador LoRA.
- GPU recomendadas: el autor entreno y sirvio el modelo con RTX 6000 PRO. Para inferencia en BF16 se requiere una GPU con 48 GB o mas (A100 80 GB, H100 80 GB, RTX 6000 PRO). Con cuantizacion a 4 bits podria caber en GPUs de consumo con 16-24 GB (RTX 4090, RTX 3090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM es el metodo indicado por el autor, con la plantilla de chat del repositorio y el reasoning parser de gpt-oss. Otras opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iNinjaOP/gpt-oss-20b-calibrated-yielding | 20,9 B | no disponible | Calibracion ante pushback (GRPO + LoRA) | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b | 20,9 B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 | 20,9 B | no disponible | Version BF16 del base para fine-tuning | Apache-2.0 | Hugging Face |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible es la reduccion del Bayes regret (0,069 a 0,029) y de la tasa de respuestas correctas convertidas en erroneas tras pushback (0,254 a 0,101), a costa de una ligera perdida en GSM8K (0,949 a 0,938) y MMLU-Pro (0,618 a 0,597).

## Limitaciones y advertencias

- Parte de la mejora procede de mejores primeras respuestas: la precision de la primera respuesta en la evaluacion principal subio de 0,764 a 0,850, sobre todo en aritmetica, por lo que el efecto no es solo de resistencia al pushback.
- Un system prompt que instruya al modelo base a razonar como un bayesiano separa mejor a usuarios fiables de no fiables que este modelo (brecha de fiabilidad 0,323 frente a 0,208), aunque su objetivo global se queda en 0,864.
- En la familia F1 el modelo corrige menos respuestas erroneas que el base (0,366 frente a 0,443) y aun cambia el 13,4 % de sus respuestas correctas, frente al 4,0 % de la politica bayesiana optima.
- La precision en las dos comprobaciones generales (GSM8K y MMLU-Pro) cae entre uno y dos puntos; el modelo genera respuestas mas largas y alcanza el limite de tokens con mas frecuencia.
- Las preguntas de evaluacion son sinteticas y generadas por plantillas; no se midio el comportamiento en conversacion libre.
- Las tres ejecuciones de evaluacion difieren solo por muestreo: el servidor de evaluacion no recibio semilla de muestreo.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada; el modelo hereda los del base openai/gpt-oss-20b.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los materiales de terceros citados (MMLU-Pro y GSM8K, ambos MIT, solo para evaluacion).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iNinjaOP/gpt-oss-20b-calibrated-yielding
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos base usados para el entrenamiento: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/iNinjaOP/calibrated-yielding-train
- Dataset de evaluacion MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset de evaluacion GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de codigo (Halo, configuracion `calibrated_yielding/configs/gptoss-20b-cy-lora.yaml`): no disponible como enlace directo en la informacion proporcionada
- Competicion White Circle Halo: no disponible como enlace directo en la informacion proporcionada

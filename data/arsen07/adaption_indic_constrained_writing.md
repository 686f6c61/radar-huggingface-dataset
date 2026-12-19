# Arsen07/adaption_indic_constrained_writing

## Resumen

`adaption_indic_constrained_writing` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario Arsen07 utilizando AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado, y su objetivo es mejorar el comportamiento del modelo base en tareas de escritura controlada o restringida (constrained writing) en idiomas índicos, con especial enfasis en hindi y kannada, ademas de ingles.

El adaptador se ha entrenado sobre 10.432 filas de datos adaptados, con una fuerte concentracion en el dominio de escritura, edicion y comunicacion (63%), complementada con dominios como legal (7%), corporativo (6%), codigo (4%) y gobernanza (4%), entre otros. El resultado es un ajuste ligero (rango LoRA 64, alpha 128) que modifica las proyecciones de atencion y MLP del modelo base sin reentrenarlo por completo.

Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de trabajo de adaptacion automatizada de bajo coste sobre un modelo de 4B de parametros; por otro, aborda un nicho poco cubierto como es la generacion de texto con restricciones en hindi y kannada. El unico dato de evaluacion publicado indica una tasa de victoria del 52% frente al modelo base en el dominio de escritura, edicion y comunicacion, lo que sugiere una mejora modesta y muy localizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; entrenado en BF16 mixed precision |
| Idiomas soportados | Hindi (hi), ingles (en), kannada (kn) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. El entrenamiento se realizo con SFT (supervised fine-tuning) en formato de chat, con LoRA de rango 64 y alpha 128, dropout 0, sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrenaron 3 epocas con tasa de aprendizaje 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01 y `max_grad_norm` 1. El entrenamiento se hizo en BF16 mixed precision, manteniendo los pesos entrenables en FP32 como master weights, y el adaptador se guarda directamente en FP32 sin cuantizacion.

Los datos de entrenamiento consisten en 10.432 filas con la siguiente distribucion por dominio: writing-editing-communication (63%), legal (7%), corporate-business (6%), code (4%), governance (4%), career-workplace (4%), science (2%), math (2%), marketing (2%), personal-growth (2%), academic-education (2%), hr (2%) y language (1%). El pipeline completo fue gestionado por AutoScientist de Adaption Labs, que automatiza la configuracion de hiperparametros y la evaluacion. No se documenta el numero de tokens totales ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en hindi, ingles y kannada, con enfasis en escritura con restricciones (longitud, formato, estilo o contenido acotado).
- Edicion y reescritura de textos dentro de los dominios cubiertos por el dataset (comunicacion, legal, corporativo, gobernanza).
- Conversacion multi-turno en formato chat, ya que el entrenamiento uso `data_format: chat`.
- Razonamiento y generacion de codigo de forma limitada, heredada del modelo base, aunque el adaptador solo refuerza el 4% del dataset en codigo.
- Capacidades multilingues restringidas a los tres idiomas declarados; no se garantiza el comportamiento en otros idiomas.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido; estas capacidades dependerian del modelo base y no han sido verificadas tras la adaptacion.

## Casos de uso

- Redaccion de comunicaciones corporativas en hindi con restricciones de longitud y tono: el adaptador se ha entrenado mayoritariamente en el dominio writing-editing-communication (63%), por lo que puede generar borradores ajustados a plantillas y limites de palabras.
- Localizacion de textos legales o de gobernanza al hindi o kannada: los dominios legal (7%) y governance (4%) del dataset permiten reescribir clausulas o resumenes manteniendo terminologia especifica.
- Generacion de contenido con formato estricto (listas, tablas, campos obligatorios): el enfoque de constrained writing del adaptador es adecuado para producir salidas estructuradas que luego se validan programaticamente.
- Asistencia a la edicion en kannada: al ser uno de los tres idiomas soportados y un idioma con menor cobertura en modelos generales, el adaptador puede servir para tareas de correccion y reescritura en ese idioma.
- Prototipado de chatbots de atencion al cliente en hindi: el formato chat del entrenamiento permite integrar el adaptador en un pipeline de `transformers` + `peft` para conversaciones multi-turno, fusionando los pesos con `merge_and_unload()` para reducir latencia.
- Generacion de documentacion tecnica o de RRHH en hindi e ingles: los dominios hr (2%), corporate-business (6%) y academic-education (2%) cubren parcialmente estos escenarios, aunque con menor peso en el dataset.
- Experimentacion en investigacion sobre adaptacion automatizada: el adaptador y su configuracion de AutoScientist sirven como referencia reproducible para estudiar SFT con LoRA en idiomas de bajos recursos.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| writing-editing-communication | 52% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la tasa de victoria del 52% en el dominio principal, obtenida sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio para medir generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 4B, la VRAM depende del modelo base. En FP16/BF16 se estiman aproximadamente 8-9 GB para los pesos mas overhead de activaciones; en cuantizacion de 4 bits del modelo base, alrededor de 3-4 GB. El adaptador en si ocupa una fraccion minima (repo de 0,4 GB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer con el modelo base en FP16 o cuantizado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM si se cuantiza el modelo base a 4 bits; con 16 GB o mas en FP16.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador y acelerar la inferencia), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. TGI no documenta soporte directo de adaptadores PEFT en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indic_constrained_writing (adaptador sobre Qwen3.5-4B) | 4B (base) + LoRA r=64 | No disponible | 52% win rate vs base en writing-editing-communication | other | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA para idiomas indicos sobre modelos 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. La unica comparacion documentada es frente al modelo base, con un 52% de win rate.

## Limitaciones y advertencias

- El win rate del 52% frente al modelo base es una mejora marginal; en la practica, el adaptador puede no ofrecer ventajas claras fuera del dominio writing-editing-communication.
- La evaluacion se limita a un unico dominio publicado; no hay datos de generalizacion a otros dominios ni a otros idiomas distintos de hi, en y kn.
- El dataset esta muy desbalanceado hacia escritura y comunicacion (63%), por lo que el comportamiento en dominios con peso del 1-2% (language, hr, academic-education, science, math) es incierto.
- La licencia es "other" sin texto adicional en la informacion disponible; antes de un uso comercial es necesario consultar los terminos exactos en el repositorio de Hugging Face.
- El adaptador se guarda en FP32, lo que incrementa ligeramente el tamano del repo (0,4 GB) frente a un adaptador en BF16; no es un problema de rendimiento tras fusionar, pero si de almacenamiento.
- Riesgo de alucinacion inherente al modelo base de 4B; el adaptador no incorpora mecanismos de verificacion factual.
- No se documenta soporte verificado de tool calling, agentes o modo de razonamiento extendido tras la adaptacion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifica la longitud de contexto efectiva del modelo base en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arsen07/adaption_indic_constrained_writing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai

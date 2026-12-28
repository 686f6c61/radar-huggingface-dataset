# HenD1/amharic-farm-adviser-9b-lora

## Resumen

Amharic farm adviser 9B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1, desarrollado por el usuario HenD1 y publicado en Hugging Face el 25 de diciembre de 2026. Su proposito es conversar en amharico con agricultores: formula preguntas breves de seguimiento y, a partir de las respuestas, ofrece recomendaciones agrarias. No es un modelo completo, sino un adaptador de 0,4 GB que requiere cargar el modelo base de aproximadamente 9.000 millones de parametros.

El proyecto es un prototipo de investigacion orientado a un nicho linguistico y sectorial poco cubierto por los modelos generalistas: el amharico escrito, hablado en Etiopia, con vocabulario y estructura de consulta agronomica. El autor advierte explicitamente en la model card que las respuestas no deben entregarse a agricultores sin revision de un experto. A fecha de publicacion el repositorio registra 0 descargas y 0 likes, por lo que su adopcion es practicamente nula y no existen validaciones externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (modelo base Qwen3.5 de 50 idiomas; el adaptador usa rango 32 y alpha 32) |
| Parametros totales | No disponible (el modelo base se denomina 9B, pero la model card no especifica el numero exacto); el adaptador ocupa 0,4 GB en disco |
| Parametros activos | No disponible (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA en 4 bits NF4; no se documentan formatos de cuantizacion para inferencia |
| Idiomas soportados | Amharico (`am`) como idioma declarado; el modelo base cubre 50 idiomas |
| Licencia | CC BY 4.0 |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA); requiere los pesos del modelo base en `bfloat16` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante ajuste supervisado (SFT) con QLoRA en precision 4 bits NF4, con rango 32, alpha 32, tasa de aprendizaje 1e-4 y dos epocas. El modelo base es AfriqueQwen3.5-9B-50Langs-Instruct-v1 de McGill-NLP, un modelo instructivo de 9.000 millones de parametros orientado a lenguas africanas. Los pesos del base no se modifican: el repositorio contiene unicamente las matrices LoRA y el tokenizer, cuyo chat template es el empleado durante el entrenamiento.

El conjunto de datos consta de 3.548 conversaciones en amharico con 10.675 turnos de asistente. De ellas, 3.172 se reescribieron con un modelo Gemma a partir de transcripciones automaticas de conversaciones de campo entre agricultores y expertos, mas informes de debriefing de expertos; las 376 restantes son charlas de cortesia inventadas. Se eliminaron el 47% de las preguntas de entrevista de los chats agrarios por copiar al agricultor, preguntarle la respuesta o no aportar informacion. Los datos de entrenamiento no son publicos.

## Capacidades

- Generacion de texto conversacional en amharico orientada a entrevista agraria.
- Formulacion de preguntas de seguimiento al agricultor antes de dar consejo (el modelo base ya es instructivo; el adaptador refuerza este patron).
- Recomendaciones agronomicas de caracter general a partir de la informacion aportada por el agricultor.
- Mantenimiento de conversaciones multi-turno con roles de usuario y asistente.
- Respuesta corta directa a preguntas concretas: segun el autor, el modelo lo hace mal.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Capacidades multilinguisticas en otros idiomos distintos del amharico: no documentadas para el adaptador.

## Casos de uso

- Entrevista agricola estructurada en amharico: el adaptador esta entrenado para hacer preguntas breves al agricultor y construir un diagnostico a partir de sus respuestas, lo que encaja con un asistente de campo que primero pregunta por el cultivo, la fase de crecimiento y los sintomas observados.
- Triage de problemas de cultivo en zonas rurales: puede recoger informacion basica antes de elevar el caso a un servicio de extension agraria humano, siempre que ese servicio revise la salida.
- Banco de pruebas para investigacion en NLP de bajos recursos: el autor ha medido automaticamente que el 75% de las respuestas del modelo dan consejo en los lugares donde lo daba el experto y que el 16% de sus preguntas copian al agricultor, metricas utiles para estudiar SFT conversacional en amharico.
- Generacion de guiones de formacion para agentes de extension: el modelo puede usarse para producir borradores de entrevistas que despues se depuran manualmente.
- Evaluacion de calidad de datos conversacionales: la eliminacion de preguntas redundantes (47% descartado) puede servir como referencia metodologica para otros proyectos de datos agrarios.
- Prototipado de asistentes en idiomas africanos de bajo recursos: el adaptador demuestra que un LoRA de rango 32 sobre un modelo instructivo multilingue es suficiente para especializar el tono y la forma de una tarea concreta con apenas unos miles de conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta recuentos automaticos sobre 108 conversaciones reservadas:

| Metrica | Resultado |
|---|---|
| Preguntas que copian en su mayoria al agricultor | 16% |
| Preguntas que piden al agricultor que de el consejo | 1% |
| Respuestas que dan consejo donde lo daba el experto | 75% |
| Respuestas finales que quedan atascadas repitiendo palabras | 13% |

El propio autor indica que estos recuentos son automaticos y que la correccion de los consejos no se ha puntuado.

## Requisitos de hardware

- VRAM estimada: al requerir el modelo base de ~9.000 millones de parametros en `bfloat16` (el ejemplo oficial usa `dtype=torch.bfloat16`), se necesitan aproximadamente 18-20 GB de VRAM para cargar los pesos; el adaptador anade 0,4 GB.
- Cuantizacion: no se documentan opciones cuantizadas para el adaptador; el modelo base podria cargarse en 4 u 8 bits si su repositorio lo soporta, pero la informacion disponible no lo confirma.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU de 24 GB o mas que permita cargar los pesos en `bfloat16` con poco margen.
- GPU de consumo: en `bfloat16` no cabe en tarjetas de 16 GB o menos; encaja con margen justo en una RTX 4090 de 24 GB.
- Despliegue: el repositorio usa `peft` y `transformers` (`AutoModelForCausalLM` + `PeftModel`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificacion usada en las pruebas del autor es greedy con `no_repeat_ngram_size=16`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados. La categoria (adaptadores LoRA agrarios en amharico sobre un modelo instructivo de ~9B) no tiene referencias documentadas en la informacion disponible. Como alternativa estructural, el propio modelo base McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 comparte pesos y licencia, pero carece del entrenamiento especifico en entrevistas agrarias que aporta este adaptador.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenD1/amharic-farm-adviser-9b-lora | Adaptador sobre base 9B | No disponible | 75% de consejos acertados segun expertos en 108 chats (recuento automatico) | CC BY 4.0 | Hugging Face, 0 descargas |
| McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 (base) | 9B | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Otros asistentes agrarios en amharico | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que se trata de un prototipo de investigacion: no debe entregarse a agricultores sin revision de un experto.
- Ha dado consejos incorrectos, incluidos errores de calendario de abonado.
- Mala gestion de preguntas directas (por ejemplo, "que es la striga") y tendencia a repetirse tras dar el consejo; un 13% de las respuestas finales quedan atascadas repitiendo palabras.
- No debe usarse para eleccion de pesticidas, dosis ni concentraciones.
- Ni los chats de entrenamiento ni las respuestas han sido revisados por un agronomo ni por un hablante nativo de amharico.
- Riesgo de memorizacion: el entrenamiento parte de conversaciones de campo; una comprobacion sobre 245 respuestas de test no encontro ninguna racha de 10 palabras copiadas del texto de entrenamiento, lo que no garantiza que no pueda reproducir contenido original.
- Sesgos: los datos provienen de transcripciones automaticas reescritas por un modelo Gemma, lo que puede introducir errores o estilo sintetico en el amharico; los datos no son publicos, por lo que estos sesgos no pueden auditarse.
- Cobertura linguistica limitada al amharico declarado como idioma del adaptador; el comportamiento en otros idiomas del modelo base no esta documentado.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el uso responsable queda condicionado por las advertencias del autor sobre seguridad agronomica.
- A fecha de la ficha el repositorio no registra descargas ni likes, por lo que no hay validacion independiente ni reportes de casos de uso reales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/HenD1/amharic-farm-adviser-9b-lora
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1

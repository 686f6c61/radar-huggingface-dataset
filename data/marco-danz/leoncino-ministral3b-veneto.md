# Marco-Danz/leoncino-ministral3b-veneto

## Resumen

Leoncino 3B es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base `ministral/Ministral-3b-instruct`, desarrollado por Marco-Danz. Su objetivo es transformar un modelo instructivo generalista de 3.000 millones de parametros en un asistente conversacional que responde exclusivamente en veneto central (variedades de Padua, Vicenza y Treviso), independientemente del idioma en que se le formule la pregunta. El modelo base no es el Ministral oficial de Mistral AI, sino una version de la comunidad alojada bajo el identificador `ministral/`.

El adaptador se entrena con 1.993 dialogos multirrotacion sinteticos en veneto (3.383 respuestas del asistente) sobre unos 50 temas cotidianos, mediante SFT con TRL y un rango LoRA de 32. La relevancia actual es limitada: el propio autor lo marca como obsoleto y recomienda su sucesor, Leoncino Baby, construido sobre el Ministral 3 oficial. Este repositorio se conserva unicamente como documentacion del primer intento.

El modelo ocupa 3,7 GB en el repositorio e incluye una version unificada y cuantizada a 8 bits en formato GGUF (3,5 GB) con un `Modelfile` listo para Ollama, pensada para equipos con 6 GB de RAM. La calidad es notablemente inferior a la de su hermano mayor, Leoncino 7B: responde de forma pertinente aproximadamente la mitad de las veces en una evaluacion de 30 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Ministral-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3.315.716.096 (modelo fusionado con adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max 1024 tokens) |
| Tipos de cuantizacion | GGUF q8_0 incluido; el resto de cuantizaciones no disponible |
| Idiomas soportados | veneto (vec), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (q8_0) |
| Libreria | PEFT |
| Modelo base | ministral/Ministral-3b-instruct |
| Tamano del repositorio | 3,7 GB |
| Rango LoRA | r=32, alpha=64, dropout 0,05 |
| Modulos adaptados | q/k/v/o/gate/up/down |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado sobre las proyecciones q, k, v, o, gate, up y down de un transformer decoder-only de 3B parametros. El entrenamiento se realizo en precision bf16 sin cuantizar el modelo base. Se trata de un SFT (supervised fine-tuning) con TRL, calculando la perdida unicamente sobre los turnos del asistente en formato prompt/completion.

Los datos consisten en 1.993 dialogos multirrotacion en veneto con 3.383 respuestas del asistente, generados de forma sintetica con ayuda de herramientas de IA sobre aproximadamente 50 temas cotidianos; es el mismo dataset empleado en Leoncino 7B. La optimizacion uso learning rate 2e-4 con scheduler cosine, warmup del 5%, batch efectivo de 16, 4 epocas (848 pasos) y secuencias de maximo 1024 tokens. El entrenamiento se ejecuto en una unica NVIDIA A40 durante unos 25 minutos con un pico de 7,5 GB de VRAM. Se probaron cuatro configuraciones con rangos crecientes (r=8, 16, 32, 64); el mejor resultado se obtuvo con r=32 y una perdida de validacion de 2,30 en la epoca 2,83 (checkpoint guardado ahi, no en la ultima epoca). No se menciona RLHF ni DPO.

Una particularidad tecnica relevante es que el tokenizer de este repositorio incorpora una chat template distinta de la oficial: el system prompt se inserta en el primer turno de usuario con el formato `[INST] system\n\nuser [/INST] respuesta</s>[INST] user [/INST] ...`. Es necesario usar el tokenizer del repositorio o reproducir ese formato exacto.

## Capacidades

- Generacion de texto conversacional en veneto central, con respuesta en veneto aunque la pregunta se formule en italiano, ingles u otro idioma.
- Dialogo multirrotacion con gestion de contexto conversacional.
- Comprension del italiano como idioma de entrada.
- Estilo de respuesta corto, claro y amigable, segun el system prompt de entrenamiento.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Capacidad aritmetica practicamente nula (el autor documenta el error 12×8 = 84).

## Casos de uso

- Prototipado de asistentes conversacionales en veneto: util para experimentar con interfaces de chat que respondan en dialecto sin necesidad de un modelo grande, dado que el GGUF q8_0 de 3,5 GB cabe en equipos modestos.
- Preservacion y divulgacion linguistica: generacion de textos y respuestas en veneto central para proyectos de documentacion o aprendizaje del dialecto, siempre con revision humana por la tasa de error conocida.
- Demostracion tecnica de fine-tuning con LoRA: sirve como ejemplo reproducible de adaptacion de un modelo de 3B a una lengua de bajos recursos con un dataset pequeno y una sola GPU.
- Despliegue local en hardware limitado: con Ollama y el `Modelfile` incluido, puede ejecutarse en Mac con 8 GB de RAM para pruebas de concepto offline.
- Generacion de dialogos sinteticos en veneto: puede emplearse como generador auxiliar para ampliar corpus dialectales, filtrando las salidas por calidad.
- Base para experimentos de investigacion sobre dialectos: permite comparar el comportamiento de un adaptador de 3B frente al de 7B sobre el mismo dataset y evaluar el efecto del tamano del modelo base.
- No se recomienda su uso en atencion al cliente, sanidad, educacion reglada ni ningun escenario de produccion con requisitos de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas internas de evaluacion:

| Metrica | Leoncino 3B | Leoncino 7B (referencia) |
|---|---|---|
| eval_loss | 2,30 | 1,51 |
| Respuestas pertinentes (30 preguntas) | ~15/30 | ~27/30 |
| Tamano GGUF q8_0 | 3,5 GB | 7,7 GB |
| RAM recomendada | 6 GB | 10 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento requirio un pico de 7,5 GB en bf16; el GGUF q8_0 de 3,5 GB puede ejecutarse con unos 4-5 GB de memoria.
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento); para inferencia basta una GPU consumer con 6-8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM; el autor indica que funciona en Mac con 8 GB de RAM.
- Opciones de despliegue: Ollama (via `Modelfile` incluido), transformers + PEFT, llama.cpp con el GGUF; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Calidad (eval_loss / pertinencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Leoncino 3B | Ministral-3B-Instruct (comunidad) | 3,3B | no disponible | 2,30 / ~15 de 30 | Apache 2.0 | Hugging Face, GGUF q8_0 |
| Leoncino 7B | Mistral-7B-Instruct-v0.3 | 7B (aprox.) | no disponible | 1,51 / ~27 de 30 | no disponible | Hugging Face |
| Leoncino Baby | Ministral 3 oficial | 3B | no disponible | no disponible | no disponible | Hugging Face, GGUF Q4 de 2,1 GB |
| Ministral-3B-Instruct (base) | - | 3B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara el modelo obsoleto y recomienda Leoncino Baby; este repositorio se mantiene solo como documentacion.
- El modelo base es una version de la comunidad (`ministral/`), no el Ministral oficial de Mistral AI, lo que anade incertidumbre sobre su procedencia y comportamiento.
- Tasa de pertinencia baja: responde correctamente a la pregunta aproximadamente la mitad de las veces en la evaluacion del autor.
- El autor advierte que "habla veneto pero a menudo sin sentido", ignora lo que el usuario le dice sobre si mismo y puede dar respuestas peligrosas sobre medicamentos y salud.
- Capacidad aritmetica inexistente (12×8 = 84); requiere calculadora externa.
- Riesgo de alucinacion elevado, agravado por el entrenamiento con datos sinteticos.
- Contexto de entrenamiento limitado a 1024 tokens; la longitud de contexto real del modelo fusionado no esta documentada.
- Chat template no estandar: usar el tokenizer del repositorio o replicar el formato, o las respuestas se degradan.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y los riesgos descritos desaconsejan cualquier despliegue en produccion.
- No apto para ambitos sanitarios, legales, financieros ni de atencion al cliente sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marco-Danz/leoncino-ministral3b-veneto
- Modelo base: https://huggingface.co/ministral/Ministral-3b-instruct
- Sucesor recomendado (Leoncino Baby): https://huggingface.co/Marco-Danz/leoncino-baby-ministral3-3b-veneto
- Hermano mayor (Leoncino 8B): https://huggingface.co/Marco-Danz/leoncino-ministral3-8b-veneto
- Hermano mayor anterior (Leoncino 7B): https://huggingface.co/Marco-Danz/leoncino-mistral-7b-veneto

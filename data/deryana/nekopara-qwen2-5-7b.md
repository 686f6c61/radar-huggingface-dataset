# deryana/nekopara-qwen2.5-7b

## Resumen

Nekopara multi-persona chat es un adaptador QLoRA desarrollado por el usuario deryana sobre el modelo base Qwen2.5-7B-Instruct, concretamente sobre la variante cuantizada a 4 bits publicada por Unsloth. Su proposito es dotar a un modelo conversacional generico de la capacidad de interpretar los ocho personajes principales de la franquicia visual novel Nekopara (Chocola, Vanilla, Azuki, Maple, Cinnamon, Coconut, Shigure y Fraise) en japones e ingles, manteniendo una personalidad coherente definida mediante un system prompt especifico por personaje e idioma.

El modelo resuelve un problema muy concreto: la caracterizacion consistente de personajes en aplicaciones de roleplay y compania virtual, con una salida estructurada que comienza siempre con una etiqueta de emocion entre corchetes (NEUTRAL, HAPPY, SHY, SAD, ANGRY, CURIOUS, SURPRISED) seguida de una a tres frases. Esa etiqueta permite a una aplicacion externa disparar expresiones de avatar o estilos de voz TTS sin necesidad de un clasificador de emociones separado.

La relevancia de esta ficha es acotada pero clara: se trata de un proyecto fan no oficial, con licencia restrictiva (uso personal y no comercial), entrenado en apenas 20 minutos sobre una Tesla T4 de Google Colab con 678 conversaciones multi-turno. No compite con modelos generalistas; su interes esta en la receta (QLoRA con Unsloth, entrenamiento solo en turnos del asistente, seleccion por validation loss) y en la integracion de la etiqueta de emocion como contrato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA sobre base cuantizada a 4 bits |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (no es MoE); el adaptador LoRA tiene r=16, alpha=16, dropout 0 |
| Longitud de contexto | 2048 tokens configurados en el Modelfile (heredada de Qwen2.5, mayor en el modelo base) |
| Tipos de cuantizacion | Q4_K_M en el GGUF publicado; base en bnb-4bit; adaptador PEFT en safetensors |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | other (uso personal y no comercial unicamente) |
| Formato de pesos | safetensors (adaptador PEFT, 162 MB) y GGUF (modelo fusionado Q4_K_M, 4,7 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, sin dropout, aplicado sobre todas las proyecciones de atencion y MLP del Qwen2.5-7B-Instruct. El entrenamiento se realizo con Unsloth en modalidad QLoRA de 4 bits, durante 2 epocas, con learning rate 2e-4 y scheduler coseno, batch efectivo de 8 y longitud maxima de 1024 tokens. Todo el proceso de entrenamiento duro aproximadamente 20 minutos en una Tesla T4 de Google Colab, lo que da una idea de la escala reducida del proyecto.

La innovacion principal respecto a la version anterior (v1, sobre el modelo de 3B) esta en los datos y en la estrategia de entrenamiento: se pasó de lineas sueltas emparejadas con la linea previa a 678 conversaciones multi-turno (guion del juego mas conversaciones escritas y revisadas a mano), con 44 conversaciones de validacion y 35 reservadas por idioma para test. El system prompt ya no es una frase corta sino una persona completa que describe personalidad, primera persona gramatical y como el personaje se dirige al usuario y a los demas personajes. La perdida se calcula solo sobre los turnos del asistente (train_on_responses_only) y el checkpoint se selecciona por validation loss evaluada cada media epoca, alcanzando 2.24 en el paso 126.

## Capacidades

- Generacion de texto conversacional multi-turno con caracterizacion de personaje consistente.
- Interpretacion de ocho personajes distintos (Chocola, Vanilla, Azuki, Maple, Cinnamon, Coconut, Shigure, Fraise) seleccionables mediante system prompt.
- Soporte bilingue japones e ingles, con 16 system prompts entrenados (ocho personajes por dos idiomas) en el archivo system_prompts.json.
- Salida estructurada con etiqueta de emocion inicial entre corchetes y cuerpo de una a tres frases.
- Etiquetas de emocion disponibles: NEUTRAL, HAPPY, SHY, SAD, ANGRY, CURIOUS, SURPRISED.
- Integracion con TTS: el texto sin etiqueta se envia al sintetizador y la etiqueta se usa para seleccionar estilo de voz.
- Soporte de plantilla ChatML y despliegue via Ollama con Modelfile incluido.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Roleplay y compania virtual: el modelo mantiene la personalidad de un personaje concreto a lo largo de una conversacion multi-turno gracias a los system prompts completos y al entrenamiento sobre conversaciones encadenadas, evitando que el personaje se salga del registro.
- Avatares animados con expresiones reactivas: la etiqueta de emocion al inicio de cada respuesta permite mapear directamente a una expresion facial o animacion en Live2D o motores similares, sin clasificador adicional.
- Sintesis de voz expresiva: combinado con el repositorio de voces emparejadas nekopara-gpt-sovits, la etiqueta de emocion selecciona el estilo de locucion y el texto limpio se pasa al TTS, produciendo dialogo hablado con entonacion coherente.
- Demos de visual novel interactiva: el modelo actua como motor de dialogo para prototipos de novelas visuales donde el jugador conversa libremente con un personaje, con contexto de 2048 tokens suficiente para escenas cortas.
- Investigacion sobre control de estilo y persona en modelos pequenos: la receta (QLoRA, entrenamiento solo en turnos del asistente, seleccion por validation loss, evaluacion con metricas de formato) sirve como plantilla reproducible para experimentos de caracterizacion con presupuesto minimo.
- Fines educativos y de prototipado de interfaces conversacionales: el contrato de salida etiqueta mas texto simplifica el parseo en frontends y permite construir pipelines de chat con estado de emocion sin infraestructura adicional.
- Pruebas de evaluacion de formato y repeticion: las metricas publicadas (tag_ok, emo_acc, len_ok, markup, repetition) ofrecen un marco util para comparar estrategias de fine-tuning en tareas de dialogo con salida estructurada.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion propia del autor sobre 35 conversaciones retenidas por idioma, con temperatura 0.7, top_p 0.9 y repeat_penalty 1.1, medida con Ollama 0.33 en una AMD RX 6600 de 8 GB (Vulkan). Todos los valores son porcentajes; con n=35, una respuesta equivale a 2,9 puntos.

| Modelo | Idioma | tag_ok | emo_acc | len_ok | markup | repetition | tok/s |
|---|---|---|---|---|---|---|---|
| qwen2.5:3b sin fine-tune | JA | 82,9 | 17,1 | 94,3 | 11,4 | 0 | no disponible |
| v1 LoRA 3B | JA | 80,0 | 25,7 | 100 | 5,7 | 0 | no disponible |
| chat v2 3B | JA | 100 | 25,7 | 100 | 0 | 2,9 | 55,6 |
| chat v2 7B | JA | 100 | 51,4 | 85,7 | 0 | 0 | 17,7 |
| qwen2.5:3b sin fine-tune | EN | 77,1 | 5,7 | 77,1 | 20,0 | 0 | no disponible |
| chat v2 3B | EN | 100 | 17,1 | 94,3 | 0 | 2,9 | 57,3 |
| chat v2 7B | EN | 100 | 42,9 | 100 | 0 | 0 | 18,2 |

Definiciones: tag_ok indica que la respuesta empieza con exactamente una etiqueta valida; emo_acc que la etiqueta coincide con la emocion de la linea original; len_ok que la respuesta tiene entre una y tres frases y no esta cortada; markup que se filtran acciones entre asteriscos o acotaciones escenicas; repetition que la respuesta entra en bucle. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 4,7 GB; con cache KV para 2048 tokens conviene disponer de al menos 6-8 GB de VRAM para evitar offload parcial.
- GPU recomendadas: tarjetas consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RX 6600 en Vulkan). En GPUs de 8 GB el modelo no cabe holgadamente junto a la cache KV y el primer token puede tardar hasta unos 2 s en el percentil 95.
- Cabe en GPU consumer: si, en modelos de 8 GB o superiores con cuantizacion Q4_K_M; en GPUs de 16 GB o mas (RTX 4080, RTX 4090, A4000) se puede usar mayor contexto o cuantizaciones mas altas.
- Para entrenamiento o fine-tuning adicional: la receta original se ejecuto en una Tesla T4 de 16 GB (Google Colab) con QLoRA de 4 bits; una A100 o H100 aceleraria el proceso pero no es necesaria dada la escala del dataset.
- Opciones de despliegue: Ollama con el Modelfile incluido (ChatML, temperature 0.7, top_p 0.9, repeat_penalty 1.1, num_ctx 2048); Transformers con PEFT cargando el adaptador sobre unsloth/Qwen2.5-7B-Instruct-bnb-4bit; llama.cpp con el GGUF; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput medidos: 17,7 tok/s en japones y 18,2 tok/s en ingles en una RX 6600 de 8 GB con Ollama 0.33; aproximadamente 3 veces mas lento que la variante de 3B en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nekopara-qwen2.5-7b (este) | 7,6 B | 2048 configurados | Roleplay multi-persona con etiqueta de emocion | other, solo uso personal no comercial | Hugging Face, GGUF y adaptador PEFT |
| nekopara-qwen2.5-3b | no disponible (3 B nominales) | no disponible | Misma receta y datos sobre Qwen2.5-3B | other, solo uso personal no comercial | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | mayor que 2048 (heredado) | Asistente generalista | licencia de Qwen | Hugging Face, amplia disponibilidad |
| Qwen2.5-3B-Instruct (base) | 3 B nominales | no disponible | Asistente generalista | licencia de Qwen | Hugging Face |

Frente al modelo base, este adaptador gana en consistencia de personaje y en formato de salida (tag_ok del 100 % frente al 77-83 % del 3B sin fine-tune), pero pierde generalidad y libertad de uso por la licencia. Frente a la variante de 3B de la misma familia, el 7B duplica aproximadamente la precision de emocion (51,4 % frente a 25,7 % en japones; 42,9 % frente a 17,1 % en ingles) y elimina las repeticiones, a costa de ser unas tres veces mas lento en GPU de 8 GB.

## Limitaciones y advertencias

- Licencia restrictiva: uso personal y de investigacion no comercial unicamente; prohibida la venta, redistribucion comercial o monetizacion del modelo o de sus salidas.
- Propiedad intelectual: todos los personajes, nombres y marcas de Nekopara pertenecen a NEKO WORKs y Sekai Project; es un proyecto fan no oficial sin afiliacion.
- El dataset de entrenamiento se construye a partir del guion del juego y no se publica, lo que impide reproducir el entrenamiento al completo.
- Cobertura limitada a dos idiomas (japones e ingles); no hay soporte documentado de castellano ni de otros idiomas.
- Precision de emocion moderada: incluso el 7B acierta la emocion original solo en el 51,4 % de los casos en japones y el 42,9 % en ingles, por lo que la etiqueta no es fiable como clasificador de emociones.
- Respuestas largas: el 14,3 % de las respuestas en japones superaron las tres frases, incumpliendo el contrato de longitud.
- Riesgo de alucinacion y de salida de personaje fuera de las condiciones de muestreo entrenadas; el autor fija temperatura 0.7, top_p 0.9 y repeat_penalty 1.1, y desviarse puede degradar el formato.
- Contexto efectivo de 2048 tokens en la configuracion publicada, insuficiente para conversaciones muy largas sin truncar.
- Muestras de evaluacion pequenas (n=35 por idioma), con intervalos de confianza amplios; los porcentajes deben interpretarse como orientativos.
- Sin soporte documentado de tool calling, agentes, vision ni audio; no apto como sustituto de un asistente generalista en produccion.
- Trazas de sesgo derivadas del material original del juego, incluyendo arquetipos de personaje y dialogos de una obra de ficcion japonesa; no se ha realizado una auditoria de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deryana/nekopara-qwen2.5-7b
- Variante de 3B: https://huggingface.co/deryana/nekopara-qwen2.5-3b
- Voces TTS emparejadas: https://huggingface.co/deryana/nekopara-gpt-sovits
- Repositorio de construccion del dataset y scripts de entrenamiento: https://github.com/deriana/nekopara-datasets-builder
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- System prompts: archivo system_prompts.json dentro del repositorio del modelo
- Modelfile de Ollama: archivo Modelfile dentro del repositorio del modelo

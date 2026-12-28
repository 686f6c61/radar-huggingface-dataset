# andyoneal/Gemma-4-31B-Offscript-LoRA

## Resumen

Gemma-4-31B-Offscript-LoRA es un adaptador LoRA (PEFT) publicado por el usuario andyoneal sobre el modelo base google/gemma-4-31B-it. Su propósito es resolver un problema concreto en chats de rol: cuando el usuario regenera una respuesta ("swipe"), el modelo base tiende a repetir los mismos acontecimientos con distinta redacción. Offscript fuerza variación real en lo que sucede, no solo en cómo se dice.

Es la continuación en 31B del anterior Offscript 12B, con un método de entrenamiento nuevo y una mezcla más amplia de conversaciones: prosa de estilo novela, fichas de personaje y system prompts largos. El adaptador pesa 1,2 GB en el repositorio (el archivo GGUF cuantizado a q8_0 ocupa 260 MB y el f16, 490 MB), por lo que se superpone a un modelo de 31B sin duplicar los pesos completos.

Es relevante para desarrolladores que construyen interfaces con regeneración de respuestas o generación de ramas narrativas, y que trabajan con el ecosistema Gemma 4 mediante transformers + PEFT o llama.cpp. El autor advierte de que la variación se consigue sin subir la temperatura (se recomienda la configuración de muestreo nativa de Gemma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-4-31B-it; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | 31B en el modelo base (el adaptador LoRA no declara recuento de parametros; el tamano del repo es de 1,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 (260 MB) y GGUF f16 (490 MB) para el adaptador; el modelo base admite cuantizacion Q4_K_M (probado con base de 4 bits en MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter PEFT) y GGUF (adaptador cuantizado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre el modelo de base google/gemma-4-31B-it, con relacion base_model_relation: adapter. El entrenamiento utilizó el dataset andyoneal/Offscript-31B-Lessons y se describe como destilación aplicada a chats de rol; el autor indica un método de entrenamiento nuevo respecto a la versión 12B, aunque no detalla hiperparámetros, rango del LoRA ni número de tokens.

El objetivo de entrenamiento es explícito: reducir la repetición de "beats" narrativos entre swipes consecutivos manteniendo la prosa del modelo base. El autor señala que el texto sigue siendo el de Gemma y que muchas respuestas empiezan de forma parecida; lo que cambia es la acción desarrollada. El adaptador se aplica con fuerza 1.0 y muestreo nativo de Gemma (temperature 1.0, top-k 64, top-p 0.95). El soporte del modo de razonamiento ("thinking") funciona, pero según el autor aporta aproximadamente la mitad de la ganancia en variación. No hay información disponible sobre RLHF, DPO ni sobre la composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de texto creativo y narrativo en inglés, orientada a chats de rol y ficción interactiva.
- Prosa de estilo novela, manejo de fichas de personaje y system prompts largos (el autor probó presets largos de rol).
- Variación de respuesta entre regeneraciones ("swipes") manteniendo el muestreo estándar del modelo base.
- Compatibilidad con el modo de razonamiento del modelo base, con ganancia de variación reducida.
- Capacidad multimodal heredada del modelo base: el ejemplo de usage carga el modelo con AutoModelForImageTextToText, pero no se detallan capacidades de visión en la ficha del adaptador.
- No hay información sobre tool calling, function calling ni comportamiento de agentes en la información disponible.

## Casos de uso

- Interfaces de rol con regeneración de respuestas: en apps tipo SillyTavern o frontends propios, el adaptador hace que cada regenerate planteé una situación distinta, evitando que el usuario repita swipes hasta que el modelo "diga algo nuevo".
- Escritura asistida de ficción interactiva: generación de varias ramas de una escena a partir de la misma entrada, útiles para explorar alternativas narrativas antes de fijar un borrador.
- Pruebas A/B de narrativa conversacional: al reducir la similitud entre respuestas consecutivas, sirve para evaluar cómo reacciona un público a decisiones distintas del personaje sobre el mismo estímulo.
- Personajes con system prompts extensos: el autor probó concretamente presets largos de rol, donde la repetición es más probable por la presión del contexto.
- Despliegue local con llama.cpp: el adaptador GGUF q8_0 (260 MB) se acopla sobre un GGUF de gemma-4-31B-it con un flag --lora, encajando en pipelines de inferencia local sin servidor de tercios.
- Conversaciones largas de rol en producción: el autor midió variación en chats de 15 turnos, lo que resulta relevante para aplicaciones con historial extenso donde la repetición se agrava con la longitud.
- Evaluación comparativa de modelos de rol: como adaptador ligero, permite medir el efecto aislado de una técnica sobre una base concreta sin reentrenar el 31B completo.

## Benchmarks y rendimiento

El autor publica una evaluación en la que un juez (Claude Haiku 5.5) lee pares de swipes y determina si ambos dejan al usuario en la misma situación (mismo evento, decisión o petición a la que responder). Se compara el modelo base con el adaptador sobre conversaciones no vistas en entrenamiento:

| Test | Base | Offscript |
|---|---:|---:|
| 80 chats nuevos | 87% | 44% |
| 20 chats con preset largo de rol | 86% | 35% |
| 12 chats largos, turno 15 | 76% | 24% |
| 12 chats sobre base de 4 bits (MLX) | 81% | 40% |
| 32 chats con thinking activado | 87% | 64% |

Son porcentajes de veces que el juez consideró que ambos swipes dejan al usuario en la misma situación; un valor menor indica más variación. El autor aclara que es la opinión de un único juez, que conviene fiarse más de la diferencia que de las cifras exactas y que los números del modelo 12B no son comparables por proceder de otros chats. No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador GGUF q8_0 ocupa 260 MB y la versión f16, 490 MB; el requisito real depende del modelo base de 31B. No se publica VRAM estimada.
- Para el base de 31B, el propio autor indica que llama.cpp acepta un GGUF Q4_K_M y que probó un base cuantizado a 4 bits en MLX, pero no aporta cifras de memoria. Las cifras de VRAM concretas para el 31B no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada para el base de 31B; el adaptador por sí solo cabría en cualquier GPU.
- Opciones de despliegue documentadas: llama.cpp/llama-server con --lora sobre un GGUF del base, y transformers + PEFT (AutoModelForImageTextToText con dtype torch.bfloat16 y device_map="auto"). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La versión de llama.cpp con el adaptador consta como no probada todavía ("not yet tested") según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Variacion en swipes (juez) | Disponibilidad |
|---|---:|---|---|---:|---|
| Gemma-4-31B-Offscript-LoRA | Base 31B + LoRA | No disponible | Apache-2.0 | 44% en 80 chats nuevos | Hugging Face (0 descargas, 0 likes en el momento del registro) |
| google/gemma-4-31B-it (base) | 31B | No disponible | No disponible en la informacion proporcionada | 87% en 80 chats nuevos | Hugging Face (modelo base) |
| andyoneal/Gemma-4-12B-Offscript-LoRA | Base 12B + LoRA | No disponible | No disponible en la informacion proporcionada | No comparable (otros chats) | Hugging Face |
| Otros adaptadores para rol en Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más informativa es frente al propio gemma-4-31B-it, porque el adaptador existe precisamente para modificar su comportamiento. La única alternativa mencionada por el autor es la versión 12B anterior, cuyos resultados no son comparables según su propia advertencia.

## Limitaciones y advertencias

- La evaluación depende de un único juez automático (Claude Haiku 5.5); no hay evaluación humana ni resultados de benchmarks estándar publicados.
- El adaptador tiene 0 descargas y 0 likes en el momento del registro; no hay evidencia de uso en producción.
- El modo de razonamiento reduce la ganancia de variación aproximadamente a la mitad (64% frente a 44%).
- Bajar la fuerza del adaptador puede anular su efecto: el autor probó una versión anterior a media fuerza y solo en las capas 20 a 59, sin más variación que el base.
- Según el autor, el uso con llama.cpp no estaba probado todavía al publicar la ficha.
- El modelo está orientado únicamente al inglés; no se declaran otros idiomas.
- Las respuestas pueden empezar de forma parecida entre swipes aunque el contenido diverja; la variación no es total.
- El autor señala un coste en forma de menos preguntas al final de las respuestas, aunque el texto de la model card se corta en ese punto y no se detalla el alcance del efecto.
- Riesgo de alucinación y sesgos: no hay información disponible específica para este adaptador.
- Licencia Apache-2.0 declarada para el adaptador; conviene revisar las condiciones de licencia del modelo base google/gemma-4-31B-it antes de uso comercial, ya que no se detallan en la información proporcionada.
- La información del repositorio no verifica el recuento de parámetros; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de ese dato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andyoneal/Gemma-4-31B-Offscript-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/andyoneal/Offscript-31B-Lessons
- Versión anterior 12B: https://huggingface.co/andyoneal/Gemma-4-12B-Offscript-LoRA
- Dataset de chats usado en los ejemplos: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay

# Fimall/tcs-alpha

## Resumen

tcs-alpha es un ajuste fino mediante QLoRA de 4 bits del modelo Qwen3-1.7B, desarrollado por el usuario Fimall. Su objetivo es la imitacion de estilo y el roleplay en chino: reproduce el tono coloquial y de red social de las publicaciones de QQ空间 (la red social de Tencent), encarnando a un personaje ficticio de dieciseis anos. No es un modelo de proposito general, sino un adaptador de personaje entrenado sobre un corpus muy pequeno y especifico.

La relevancia del modelo es metodologica mas que de rendimiento: demuestra un flujo de trabajo completo de destilacion inversa de datos, en el que un modelo profesor (nemotron-3.5-super-vl) genera preguntas de usuario a partir de respuestas reales del corpus, y posteriormente se entrena un QLoRA con Unsloth y TRL SFTTrainer. El resultado se distribuye en tres formatos: pesos fusionados en 16 bits, adaptador LoRA y una cuantizacion GGUF Q4_K_M de aproximadamente 1,1 GB, lo que permite ejecutarlo en hardware muy modesto.

El modelo opera en modo no-thinking (sin razonamiento explicito) y esta orientado exclusivamente al chino. Su licencia es Apache-2.0, heredada del modelo base Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA/QLoRA |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1280 tokens durante el entrenamiento; 4096 tokens configurados en el ejemplo de Ollama/llama.cpp |
| Tipos de cuantizacion | 4 bits (QLoRA durante el entrenamiento), Q4_K_M en GGUF, 16 bits en los pesos fusionados |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`, una version pre-cuantizada a 4 bits del Qwen3-1.7B. Sobre esa base se aplico un QLoRA con rango r=32 y alpha=32, con adaptadores en las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizo con Unsloth y el SFTTrainer de TRL, usando `train_on_responses_only` para calcular la perdida unicamente sobre los turnos del asistente. Los hiperparametros fueron 3 epocas, batch de 2 con acumulacion de gradiente de 8, tasa de aprendizaje de 2e-4 con decaimiento lineal, longitud maxima de secuencia de 1280 tokens y optimizador adamw_8bit.

El conjunto de datos es extremadamente pequeno: 447 muestras de conversacion en chino, todas incluidas en el entrenamiento sin filtrado. Se componen de 224 publicaciones originales de QQ空间 usadas como respuestas del asistente en texto plano, 223 preguntas de usuario generadas de forma inversa por el modelo profesor nemotron-3.5-super-vl (mas una muestra con prompt generico de respaldo) y 30 muestras de conversacion multiturno en las que los comentarios de amigos actuan como turno de usuario y los comentarios de la cuenta propia como turno del asistente. En total, 477 turnos de asistente y 477 turnos de usuario, con una longitud maxima de 1100 tokens.

La innovacion tecnica destacable no esta en la arquitectura, sino en la estrategia de datos: la generacion inversa de preguntas a partir de respuestas reales permite construir un dataset de instrucciones coherente con el estilo objetivo sin necesidad de anotacion humana. No se aplicaron tecnicas de RLHF ni DPO; el ajuste es exclusivamente supervisado.

## Capacidades

- Generacion de texto conversacional en chino con un estilo coloquial y de red social (publicaciones de QQ空间).
- Roleplay de personaje: mantiene una persona ficticia de dieciseis anos, con instrucciones de sistema que prohiben romper el personaje o reconocerse como IA.
- Conversacion multiturno, entrenada especificamente sobre hilos de comentarios con idas y vueltas cronologicas.
- Imitacion de estilo de escritura (tono, jerga y registro informal de internet).
- Modo no-thinking: no genera razonamiento explicito; el template de Qwen3 incluye un bloque think vacio coherente con el formato de entrenamiento.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni capacidades multilingues fuera del chino.

## Casos de uso

- Simulacion de personajes para entretenimiento conversacional: el modelo puede mantener una conversacion en chino con un registro informal y de red social gracias a su entrenamiento sobre hilos multiturno, adecuado para demos de chatbots de personaje en aplicaciones de chat.
- Generacion de publicaciones y comentarios con estilo de red social: puede producir textos breves con jerga y tono de QQ空间, util para prototipos de contenido sintetico o pruebas de interfaz en productos de redes sociales.
- Investigacion sobre destilacion inversa de datos: sirve como caso reproducible de como construir un dataset de instrucciones a partir de un corpus de respuestas usando un modelo profesor, con hiperparametros y composicion del dataset documentados.
- Pruebas de despliegue en hardware minimo: la cuantizacion Q4_K_M de aproximadamente 1,1 GB permite validar pipelines de Ollama o llama.cpp en equipos sin GPU dedicada, por ejemplo en pruebas de integracion continua o entornos de desarrollo locales.
- Evaluacion de QLoRA con Unsloth y TRL: el repositorio incluye el adaptador LoRA por separado, lo que facilita reproducir el ajuste, comparar hiperparametros o continuar el entrenamiento con datos adicionales.
- Filtrado y moderacion de contenido en chino: el modelo reproduce expresiones coloquiales que pueden incluir lenguaje soez, por lo que puede usarse como generador de casos adversarios para entrenar o evaluar clasificadores de moderacion en foros y redes sociales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en 16 bits (bf16) para el modelo fusionado de 1,7 mil millones de parametros; aproximadamente 1,1-1,5 GB con la cuantizacion GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (por ejemplo, RTX 3050, RTX 4060, T4); para la version GGUF cuantizada basta con CPU o una GPU integrada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en modo CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (`from_pretrained` con `dtype=torch.bfloat16` y `device_map="auto"`), Ollama (con Modelfile sobre el GGUF), llama.cpp (`llama-cli` con `--jinja`, `--reasoning-budget 0` y `-ngl 99`). El modelo esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles. El autor recomienda `max_new_tokens=128` en el ejemplo de transformers y `num_predict 512` con `num_ctx 4096` en Ollama, con temperatura 0,75, top_p 0,85, top_k 20 y repetition_penalty 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fimall/tcs-alpha | 1,7 mil millones | 1280 en entrenamiento; 4096 configurado | Roleplay y estilo QQ空间 en chino, no-thinking | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-1.7B | 1,7 mil millones | no disponible en la informacion proporcionada | Modelo base generalista multilingue con modo thinking | Apache-2.0 | Hugging Face |
| Adaptadores de roleplay sobre Qwen3-1.7B (otros autores) | 1,7 mil millones | variable | Roleplay generico, habitualmente en ingles | variable segun autor | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de adaptadores de roleplay, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la informacion proporcionada. Frente a Qwen3-1.7B, tcs-alpha sacrifica capacidades generalistas y el modo thinking a cambio de especializacion estilistica en chino.

## Limitaciones y advertencias

- Sesgos y estilo: el corpus de entrenamiento procede de publicaciones reales de QQ空间, por lo que las respuestas pueden incluir lenguaje soez, expresiones negativas o contenido inapropiado para entornos profesionales. El propio autor lo advierte explicitamente.
- Riesgo de alucinacion: al estar entrenado sobre 447 muestras y estar orientado a la imitacion de estilo, no es fiable para tareas de conocimiento factual, matematicas o codigo.
- Limitaciones de contexto e idioma: solo chino; la longitud de contexto usada en entrenamiento es de 1280 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado aunque se configuren 4096 en el runtime.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede reproducir expresiones del corpus original; conviene revisar el uso en productos publicos.
- Caveat de produccion: el modelo esta fijado en modo no-thinking; usar el modo thinking del template de Qwen3 degradaria la coherencia con el formato de entrenamiento. El autor recomienda `enable_thinking=False` o `--reasoning-budget 0`.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo (4,6 GB) incluye pesos fusionados en 16 bits, GGUF y adaptador LoRA, no un unico artefacto de inferencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Fimall/tcs-alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Base cuantizada usada en el entrenamiento: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

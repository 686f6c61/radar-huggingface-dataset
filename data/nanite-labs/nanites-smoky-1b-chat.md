# Nanite-Labs/nanites-smoky-1b-chat

## Resumen

Nanites-smoky-1b-chat es un ajuste fino mediante QLoRA de Llama-3.2-1B-Instruct, desarrollado por Nanite-Labs, disenado para interpretar el papel de un anciano residente de las Great Smoky Mountains en la decada de 1930. El modelo responde en 1-3 frases con vocabulario regional y registro de epoca a preguntas sobre la vida en la montana: trabajo, familia, comida, musica, religion y penalidades. No es un modelo de conocimiento general, sino un personaje conversacional de nicho.

Tecnicamente se trata de un adaptador LoRA (r=16 sobre todas las proyecciones de atencion y MLP) entrenado sobre la version 4-bit de Llama-3.2-1B-Instruct de Unsloth, con un total de 1.235.814.400 parametros. El contexto de entrenamiento es de 1024 tokens y el dataset es minimo: 84 pares pregunta-respuesta en formato Alpaca para entrenamiento y 9 para validacion, destilados por un LLM profesor (nemotron-3-nano:30b servido con ollama) a partir de las transcripciones de las grabaciones de campo de Joseph Sargent Hall de 1939.

Su relevancia es acotada pero clara: sirve como motor de lenguaje para las voces TTS CosyVoice2 del mismo autor (Earl y Ethel), permitiendo construir una experiencia texto-voz coherente con el personaje. Es un ejemplo de ajuste fino ultra-ligero para roleplay historico y de preservacion de registro dialectal, no una herramienta de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA sobre base 4-bit |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (codigo y receta); modelo base bajo Meta Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre todas las proyecciones de atencion y MLP de Llama-3.2-1B-Instruct, cuya base se carga cuantizada en 4 bits (unsloth-bnb-4bit). El entrenamiento se realizo con QLoRA mediante Unsloth, con una longitud de secuencia maxima de 1024 tokens. No se especifica en la informacion disponible el numero de pasos, la tasa de aprendizaje ni el numero de epocas.

Los datos de entrenamiento consisten en 84 pares Q&A de entrenamiento y 9 de validacion en formato Alpaca. Una parte semilla fue escrita manualmente y el grueso se destilo a partir de las transcripciones de la Coleccion Joseph Sargent Hall (Universidad de Carolina del Sur), grabaciones de campo de 1939, usando un LLM profesor local (nemotron-3-nano:30b) al que se le pidio parafrasear en una voz regional generalizada. Este diseno evita reproducir las palabras o voces de hablantes concretos: no hay clonacion de voz ni persona unica. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con registro dialectal apalachano de los anos 30 ("warn't", "pore", "y'all", "holler", "crick", "taters", "a-going", "nigh onto").
- Interpretacion de personaje (roleplay) de un anciano de las Smoky Mountains, con respuestas de 1-3 frases.
- Respuesta a preguntas sobre vida cotidiana historica: trabajo, familia, comida, musica, religion, penalidades y entorno natural.
- Evitacion de referencias modernas dentro del personaje.
- Integracion con TTS: su salida esta pensada para sintetizarse con las voces CosyVoice2 Earl (masculina) y Ethel (femenina) del mismo autor.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso; el alcance es conversacional de un turno corto.
- No genera audio por si mismo.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Demo de personaje historico en un chatbot o instalacion interactiva: el modelo mantiene el registro de epoca en respuestas breves, adecuado para una experiencia de museo o exhibit sobre la vida apalachana de los anos 30.
- Motor de lenguaje para experiencia texto-voz: combinado con las voces CosyVoice2 Earl o Ethel, permite construir un asistente hablado con personaje coherente; el chat genera el texto y el TTS lo sintetiza.
- Prototipado rapido de roleplay dialectal: con 1B parametros y un adaptador LoRA pequeno, sirve para experimentar con preservacion de registro regional sin infraestructura pesada.
- Educacion y divulgacion sobre dialectologia: util como ejemplo didactico de como un ajuste fino ligero puede reproducir un registro linguistico concreto a partir de un corpus de entrevistas.
- Base para experimentos de destilacion de datos: la receta (dataset semilla + profesor LLM + QLoRA sobre 1B) es replicable para otros personajes o registros historicos.
- Generacion de dialogos para ficcion o narrativa ambientada en los Apalaches: el modelo produce lineas de dialogo breves y consistentes con el personaje para guiones o prototipos de videojuego.
- Pruebas de integracion TTS en pipelines ligeros: el modelo cabe en GPU de consumo y permite iterar rapidamente en la cadena texto-voz-personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB con la base en 4-bit y el adaptador LoRA, segun el ejemplo de carga de la model card (load_in_4bit=True).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. En A100/H100 el modelo queda muy sobredimensionado en cuanto a memoria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (FastLanguageModel) con PyTorch; al ser un adaptador PEFT sobre Llama-3.2-1B, es compatible con el ecosistema Hugging Face (transformers + peft). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible; la conversion a GGUF requeriria fusionar el adaptador con la base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (1B, contexto 1024) se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanites-smoky-1b-chat | 1,24B (adaptador LoRA sobre 1B) | 1024 | Roleplay historico dialectal | Apache 2.0 (adaptador); Llama 3.2 Community (base) | Hugging Face, 7 descargas |
| Llama-3.2-1B-Instruct | 1,24B | 128k (modelo base) | Asistente general | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Asistente general multilingue | Apache 2.0 | Hugging Face |

La comparativa es orientativa: los modelos generalistas citados superan ampliamente a este ajuste en conocimiento, contexto y capacidades, pero no estan especializados en el registro dialectal ni en el personaje. No se dispone de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- No es una fuente historica autoritativa: los "hechos" reflejan la experiencia de los hablantes entrevistados en 1939, no historia academica.
- Dataset minimo (93 pares en total): el modelo no es un modelo de conocimiento y fallara ante preguntas factuales generales sobre los Apalaches.
- Riesgo de alucinacion alto fuera del dominio del personaje; las respuestas pueden inventar detalles coherentes con el registro pero no verificables.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo ingles; no hay soporte multilingue.
- No genera audio; requiere un TTS externo para la experiencia hablada.
- No soporta tool calling ni razonamiento multi-paso.
- Sesgos: el registro dialectal es una generalizacion producida por un LLM profesor, no la voz de un hablante real; puede simplificar o estereotipar el habla apalachana.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base queda sujeto a la Meta Llama 3.2 Community License, que impone condiciones adicionales para uso comercial.
- Las transcripciones originales estan protegidas por copyright (Montgomery y Reed, 2017) y no se redistribuyen; los datos Q&A derivados tampoco son el texto crudo.
- Uso comercial: verificar el cumplimiento de la licencia de Llama 3.2 ademas de la Apache 2.0 del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-smoky-1b-chat
- Voz TTS masculina (Earl): https://huggingface.co/Nanite-Labs/nanites-smoky-speech-earl
- Voz TTS femenina (Ethel): https://huggingface.co/Nanite-Labs/nanites-smoky-speech-ethel
- Modelo base: https://huggingface.co/unsloth/llama-3.2-1b-instruct-unsloth-bnb-4bit
- Modelo original: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Archivo de transcripciones (Joseph Sargent Hall Collection, University of South Carolina): https://appalachian-english.library.sc.edu/transcripts.html

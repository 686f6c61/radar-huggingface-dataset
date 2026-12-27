# henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct

## Resumen

Kintu-4.0-Qwen2.5-0.5B-Instruct es un ajuste fino de Qwen/Qwen2.5-0.5B orientado a conversacion en luganda e ingles, con soporte explicito para code-switching luganda-ingles (conocido como Luglish). Lo desarrolla el usuario de Hugging Face henryhale y esta pensado para funcionar sin conexion en dispositivos de 2 GB de memoria, como telefonos Android economicos o Raspberry Pi. La ficha registra 494.032.768 parametros, formato safetensors y GGUF, y un tamano total de repositorio de 7,2 GB por las multiples variantes cuantizadas.

El problema que resuelve es la falta de modelos de chat ligeros con competencia real en luganda: la mayoria de los modelos pequenos disponibles estan entrenados predominantemente en ingles y degradan mucho en lenguas africanas de bajos recursos. Kintu-4.0 ataca ese hueco partiendo de una base de 0,5B parametros, con entrenamiento continuo sobre datos en luganda (noticias, Wikipedia, cuentos simples, FineWeb-2 en codigo `lug_Latn`) y posterior ajuste conversacional con datos traducidos y sinteticos.

Es relevante ahora por su enfoque de despliegue local de bajo coste y por publicar variantes GGUF cuantizadas con una matriz de importancia bilingue, algo poco habitual en modelos de lenguas de bajos recursos. La longitud de contexto declarada en la configuracion de Ollama de la model card es de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (configuracion indicada en el Modelfile de Ollama) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q6_K, Q4_K_M, IQ4_XS (cuantizadas con matriz de importancia bilingue) |
| Idiomas soportados | Luganda (`lg`) e ingles (`en`), incluido code-switching luganda-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only denso de la familia Qwen2 con atencion causal estandar, y hereda la plantilla de chat ChatML de Qwen2.5-0.5B-Instruct (`<|im_start|>`, `<|im_end|>`). El autor describe dos etapas de entrenamiento, ambas con scheduler coseno, 500 pasos de warmup, AdamW en 8 bits y 64 secuencias por paso sobre 2x T4.

La primera etapa es pretraining continuo con 1 epoca, bloques empaquetados de 1024 tokens y learning rate de 1e-4, sobre noticias en luganda, FineWeb-2 en `lug_Latn`, Luganda SimpleStories, Wikipedia en luganda, pares ingles-luganda y replay de Wikipedia en ingles. La segunda etapa es ajuste fino conversacional con 1 epoca, learning rate de 3e-5 y calculo de perdida solo en turnos del asistente, sobre Luganda LIMA, dialogos diarios, blended skill talk, tinychat-lug, conversaciones cotidianas de smoltalk y semillas curadas de Luglish. El ajuste parece ser de tipo SFT; la informacion disponible no menciona RLHF, DPO ni preferencias humanas.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento y respuestas en luganda, en ingles y en mezcla de ambos (Luglish) dentro del mismo turno.
- Comprension y generacion en contextos de code-switching, con un prompt de sistema que pide responder en el idioma del usuario.
- Ajuste fino conversacional con perdida solo en el asistente, orientado a seguir instrucciones breves.
- Capacidad de ejecucion local en dispositivos limitados gracias a variantes GGUF de 4 a 16 bits.
- No se declara soporte de tool calling, function calling, uso de agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de chat offline en telefono Android de 2 GB: usando `IQ4_XS` o `Q4_K_M` con llama.cpp, el modelo responde conversaciones breves en luganda o ingles sin red, adecuado para zonas con conectividad intermitente.
- Atencion en luganda con mezcla de ingles en comercio local: con el prompt de sistema indicado en la model card, mantiene respuestas naturales ante usuarios que alternan idiomas dentro de una misma frase.
- Demo educativa en Raspberry Pi: con `Q8_0` o `Q6_K` en modo headless y 2048 tokens de contexto, sirve como ejemplo reproducible de ajuste fino de un modelo de 0,5B para una lengua de bajos recursos.
- Traduccion asistida ingles-luganda de frases cortas: aunque no es un modelo dedicado de traduccion, el entrenamiento con pares ingles-luganda y noticias permite usarlo para borradores y normalizacion de texto en contextos de pocas lineas.
- Normalizacion y generacion de contenido en plataformas comunitarias: con el dataset de noticias en luganda como referencia, puede redactar respuestas o resumenes breves de titulares en luganda para foros y bots.
- Prototipado de pipelines conversacionales desde el endpoint de Streamlit o desde `transformers`: al ser un modelo Apache 2.0 de 0,5B, sirve para iterar plantillas de chat, prompts y evaluaciones de calidad linguistica antes de escalar a modelos mayores.
- Integracion como base para experimentos de code-switching: el inventario de datasets y la licencia permiten reutilizarlo como punto de partida para fine-tuning adicional en escenarios bilingues luganda-ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 por los 494M de parametros; aproximadamente 0,3-0,6 GB en cuantizaciones de 4 a 8 bits.
- GPU recomendadas: el autor no indica GPU concretas; el entrenamiento se realizo en 2x T4, lo que sugiere que la inferencia cabe con holgura en cualquier GPU de 4 GB o superior.
- Cabe en GPU consumer: si, incluidas tarjetas de gama baja con 2-4 GB de VRAM; el objetivo declarado son dispositivos de 2 GB.
- Opciones de despliegue: `transformers`, llama.cpp (`llama-cli -m ... -cnv`), Ollama (Modelfile incluido en la model card) y cualquier runtime que consuma GGUF; la model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo especifica variantes recomendadas por dispositivo (Q8_0 o Q6_K en Raspberry Pi 2 GB headless, Q4_K_M en Raspberry con escritorio o portatil, IQ4_XS o Q4_K_M en movil Android de 2 GB).
- Uso en memoria: el repositorio completo ocupa 7,2 GB por la combinacion de safetensors y multiples GGUF; para desplegar conviene descargar solo el archivo GGUF necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kintu-4.0-Qwen2.5-0.5B-Instruct | 494M | 2048 | lg, en (con Luglish) | Apache 2.0 | Ajuste conversacional en luganda, GGUF cuantizado con matriz de importancia bilingue |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Multilingue, no luganda especifico | Apache 2.0 | Modelo base; mejor en ingles general, sin entrenamiento especifico en luganda |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en la informacion | Principalmente en | Apache 2.0 | Preentrenado sin instrucciones; peor para chat |
| Alternativas especializadas en lenguas africanas de 0,5B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Con 0,5B parametros son esperables errores factuales, repeticiones y faltas de ortografia en luganda, especialmente por debajo de 4 bits.
- Buena parte de los datos de chat es sintetica o traducida, por lo que las respuestas pueden sonar poco naturales.
- No apto para consejo medico, legal o financiero.
- La ventana practica es de 2048 tokens; conversaciones largas exigen truncar o resumir contexto.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe evaluar la calidad del modelo en su dominio antes de ponerlo en produccion.
- El modelo no declara soporte de tool calling ni agentes; intentar usarlo como orquestador de herramientas probablemente produzca salidas invalidas.
- El repositorio no registra descargas ni likes en el momento de la consulta y fue creado el 26 de diciembre de 2026, por lo que no existe validacion comunitaria; el autor pide que las evaluaciones se hagan antes de depender en produccion.
- No se han publicado benchmarks que respalden las afirmaciones de calidad; cualquier comparacion con otros modelos en luganda debe medirse con una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct
- Repositorio de codigo: https://github.com/henryhale/kintu4-qwen
- Licencia: https://github.com/henryhale/kintu4-qwen/blob/HEAD/LICENSE.txt
- Demo: https://kintu4-qwen-ufhp6ghrfu9vmqzu3xjyed.streamlit.app/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset `henryhale/luganda-news`: https://huggingface.co/datasets/henryhale/luganda-news
- Dataset `HuggingFaceFW/fineweb-2`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset `henryhale/luganda-simplestories`: https://huggingface.co/datasets/henryhale/luganda-simplestories
- Dataset `wikimedia/wikipedia`: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset `henryhale/english-luganda-translation`: https://huggingface.co/datasets/henryhale/english-luganda-translation
- Dataset `henryhale/luganda-lima`: https://huggingface.co/datasets/henryhale/luganda-lima
- Dataset `henryhale/english-daily-dialogues-10k-luganda`: https://huggingface.co/datasets/henryhale/english-daily-dialogues-10k-luganda
- Dataset `henryhale/luganda-blended-skill-talk`: https://huggingface.co/datasets/henryhale/luganda-blended-skill-talk
- Dataset `henryhale/tinychat-lug`: https://huggingface.co/datasets/henryhale/tinychat-lug
- Dataset `HuggingFaceTB/smoltalk`: https://huggingface.co/datasets/HuggingFaceTB/smoltalk

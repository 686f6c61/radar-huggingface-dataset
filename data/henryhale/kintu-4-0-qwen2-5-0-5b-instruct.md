# henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct

## Resumen

Kintu-4.0-Qwen2.5-0.5B-Instruct es un modelo de chat de 0,5B de parametros desarrollado por henryhale, especializado en luganda e ingles con soporte explicito para code-switching luganda-ingles (luglish). Se construye como fine-tuning conversacional sobre Kintu-4.0-Qwen2.5-0.5B, que a su vez deriva de Qwen2.5-0.5B-Instruct mediante preentrenamiento continuado en corpus de luganda (noticias, Wikipedia, FineWeb-2 `lug_Latn`, cuentos e pares de traduccion) con replay de ingles.

El objetivo es cubrir un nicho poco atendido: asistentes conversacionales en luganda que puedan ejecutarse sin conexion en dispositivos de 2 GB de memoria, como moviles Android economicos y Raspberry Pi. Con 494.032.768 parametros segun los metadatos del Hub y una ventana de contexto de 2048 tokens (segun la configuracion de Ollama en la model card), es un modelo disenado para despliegue en el borde, no para servidor.

Su relevancia actual radica en que combina una licencia permisiva (Apache-2.0), publicacion de pesos en safetensors y GGUF cuantizados con una matriz de importancia bilingue, y un formato de prompt ChatML compatible con el ecosistema Qwen. Cuenta con 4383 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, inferida de la model card y de los tags `qwen2`; no se detalla en la ficha) |
| Parametros totales | 494.032.768 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion indicada en el Modelfile de Ollama de la model card) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q6_K, Q4_K_M, IQ4_XS (cuantizados con matriz de importancia bilingue) |
| Idiomas soportados | Luganda (lg) e ingles (en), incluido luglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna; los metadatos y la herencia de Qwen2.5-0.5B-Instruct apuntan a un transformer causal estandar de la familia Qwen2.5, con tokenizador de Qwen y plantilla de chat ChatML (etiquetas `im_start` e `im_end`). El modelo base declarado es henryhale/Kintu-4.0-Qwen2.5-0.5B.

El entrenamiento consta de dos fases documentadas. La etapa 1 de preentrenamiento continuado usa noticias en luganda, FineWeb-2 `lug_Latn`, Luganda SimpleStories, Wikipedia en luganda, pares ingles-luganda y replay de Wikipedia en ingles, durante 1 epoca con bloques empaquetados de 1024 tokens y tasa de aprendizaje 1e-4. La etapa 2 de ajuste fino conversacional emplea Luganda LIMA, dialogos diarios, blended skill talk, tinychat-lug, conversaciones cotidianas de smoltalk y semillas de luglish seleccionadas, durante 1 epoca con perdida solo sobre turnos del asistente y tasa de aprendizaje 3e-5. Ambas etapas usan programacion coseno, 500 pasos de warmup, AdamW de 8 bits y 64 secuencias por paso sobre 2 GPU T4. No se indica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en luganda e ingles con plantilla ChatML.
- Manejo de code-switching luganda-ingles (luglish) dentro de una misma conversacion.
- Multi-turno con historial, limitado a la ventana de contexto de 2048 tokens.
- Ejecucion offline en dispositivos con 2 GB de memoria mediante GGUF y llama.cpp u Ollama.
- Instrucciones generales aparentemente heredadas de Qwen2.5-0.5B-Instruct, aunque sin garantia documentada de tool calling ni de function calling.
- No se documentan capacidades de razonamiento explicito, modo thinking, vision, audio, agentes ni busqueda en la red.

## Casos de uso

- Asistente conversacional offline en luganda: el modelo aplica una plantilla ChatML con etiquetas `im_start`/`im_end` y puede ejecutarse en llama.cpp con `llama-cli -m kintu-qwen2.5-0.5b-Q4_K_M.gguf -cnv` en dispositivos sin internet. Es adecuado por su huella de 0,5B y las variantes GGUF de baja precision.
- Atencion ciudadana en moviles Android de gama baja: con IQ4_XS o Q4_K_M cabe en 2 GB y permite responder consultas sencillas en luganda en contextos de conectividad intermitente, siempre que no se deleguen decisiones a sus respuestas factuales.
- Educacion y practica de idioma: el modelo responde en luganda a preguntas en luganga o en ingles, lo que permite montar ejercicios de traduccion y conversacion en el aula con hardware economico como Raspberry Pi.
- Prototipado de luglish para investigadores: los datos de ajuste incluyen semillas de luglish, por lo que sirve para estudiar como un modelo de 0,5B gestiona mezcla de idiomas en un turno o entre turnos.
- Chat de demostracion en Streamlit o servicios sin GPU: se puede exponer como endpoint de generacion de texto con `transformers` o mediante Ollama (`ollama create` con el Modelfile incluido), aprovechando la licencia Apache-2.0 para integraciones propias.
- Base para fine-tuning especifico en luganda: al publicar el checkpoint base y el fine-tuning conversacional por separado, el modelo actua como punto de partida para tareas de noticias, clasificacion o resumen en luganda con pocos recursos de computo (2 T4 documentadas).
- Generacion de respuestas de chat en entornos con restricciones de memoria: las variantes Q8_0 y Q6_K se recomiendan para Raspberry Pi headless, y Q4_K_M para portatiles y Raspberry Pi con escritorio, segun la tabla de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publican cifras. Por el tamano de 494 M de parametros, el peso en F16 ronda 1 GB y las variantes cuantizadas Q4_K_M o IQ4_XS alrededor de 300-400 MB mas overhead del runtime (estimacion derivada, no dato de la model card).
- Dispositivos objetivo declarados: Raspberry Pi con 2 GB, moviles Android con 2 GB y portatiles.
- GPU recomendadas: no se indican. El entrenamiento se realizo en 2 x NVIDIA T4; para inferencia no hay recomendacion de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, pero no se especifica ninguna GPU concreta; el foco es CPU y movil.
- Opciones de despliegue: transformers, llama.cpp (`llama-cli -m ... -cnv`), Ollama (Modelfile incluido en la model card) y subida a un endpoint Streamlit de demostracion.
- Latencia y throughput: no disponibles. El Modelfile recomienda `num_ctx 2048`, `temperature 0.7`, `top_p 0.9` y `repeat_penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque idiomatico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintu-4.0-Qwen2.5-0.5B-Instruct | 494.032.768 | 2048 tokens (config. Ollama) | Luganda e ingles con luglish | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-0.5B-Instruct | 0,5B (aproximado segun nombre) | No disponible en la informacion | Multilingue general; luganda no documentado | No disponible en la informacion | Modelo del que deriva su ajuste |
| Kintu-4.0-Qwen2.5-0.5B | No disponible en la informacion (referido como base) | No disponible | Luganda e ingles (fase de preentrenamiento) | No disponible en la informacion | Hugging Face, checkpoint base |
| Otros modelos especializados en luganda de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con 0,5B de parametros pueden esperarse errores factuales, repeticiones y faltas de ortografia en luganda, especialmente por debajo de 4 bits, segun la propia model card.
- Gran parte de los datos de chat son sinteticos o traducidos, por lo que las respuestas pueden sonar poco naturales.
- El modelo no debe usarse para consejo medico, legal o financiero.
- La ventana de contexto es de 2048 tokens, lo que limita conversaciones largas y tareas de documento extenso; no conviene asumir un contexto mayor aunque la arquitectura de base lo permita.
- No se documenta rendimiento en tool calling, function calling ni razonamiento multi-paso, por lo que no es recomendable para agentes o pipelines automatizados con efectos externos.
- No hay benchmarks publicados ni evaluacion cuantitativa de precision en luganda o luglish.
- La licencia Apache-2.0 permite uso comercial, pero sin garantias; el modelo se ofrece tal cual y no se documenta soporte ni mantenimiento.
- La model card no indica composicion exacta de los datasets ni numero de tokens, lo que dificulta auditar sesgos o cobertura de dominios.

## Enlaces

- Hugging Face: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct
- Modelo base (preentrenamiento continuado): https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B
- Repositorio de codigo: https://github.com/henryhale/kintu4-qwen
- Licencia: https://github.com/henryhale/kintu4-qwen/blob/HEAD/LICENSE.txt
- Demo de chat: https://kintu4-qwen-ufhp6ghrfu9vmqzu3xjyed.streamlit.app/
- Datasets citados en la model card: henryhale/luganda-news, HuggingFaceFW/fineweb-2, henryhale/luganda-simplestories, wikimedia/wikipedia, henryhale/english-luganda-translation, henryhale/luganda-lima, henryhale/english-daily-dialogues-10k-luganda, henryhale/luganda-blended-skill-talk, henryhale/tinychat-lug, HuggingFaceTB/smoltalk

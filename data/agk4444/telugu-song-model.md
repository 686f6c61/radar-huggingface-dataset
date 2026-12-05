# agk4444/telugu-song-model

## Resumen

telugu-song-model es un ajuste fino (fine-tune) de 278 millones de parámetros desarrollado por AGK FIRE INC sobre el modelo base udgamlabs/Vemana-Base, que emplea la disposición de texto de Gemma-4 y un tokenizador SentencePiece propio de 32.000 tokens. El modelo está especializado en generar letras de canciones de cine telugu con la estructura formal típica del género: pallavi, estrofas tipo charanam y estribillo recurrente. Se entrenó sobre 665 canciones de películas telugu estrenadas entre 1991 y 2024, procedentes del dataset Akashpalli/Telugu_songs_lyrics.

El problema que aborda es acotado y concreto: dado el primer verso de una canción, continuar en forma de letra de cine telugu con rima, frases paralelas y retorno del estribillo. No es un modelo de recuperación de letras reales; de hecho, su evaluación de coincidencia exacta es 0/40 tanto en el modelo base como en el ajustado, lo que el autor presenta como un resultado positivo (no memoriza canciones con derechos de autor).

Su relevancia actual es la de un caso práctico de ajuste fino pequeño y reproducible: entrenado en unas dos GPU T4 de Kaggle en aproximadamente 18 minutos y 126 pasos, con licencia Apache-2.0 y pesos disponibles en safetensors y GGUF Q8_0. Es un modelo de nicho, monolingüe (telugu) y de contexto corto (1.024 tokens), pensado para investigación y uso personal más que para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con disposición de texto Gemma-4 (capas con sliding_attention y full_attention; head_dim 128, sliding_window 4096) |
| Parametros totales | 278.214.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (aproximadamente 570 palabras en telugu) |
| Tipos de cuantizacion | GGUF Q8_0 (~285 MB); pesos originales en fp32 |
| Idiomas soportados | Telugu (te) únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 278M parámetros que hereda la disposición de texto de Gemma-4 del base Vemana-Base, con tokenizador SentencePiece propio de 32.000 tokens. El ajuste fino se realizó durante 3 épocas con learning rate 5e-5, decaimiento coseno y 3% de warmup, batch efectivo de 32 (micro-batch 2 × 2 GPU × 8 pasos de acumulación), pesos en fp32 con autocast fp16 (las T4 no admiten bf16), checkpointing de activaciones y longitud máxima de secuencia de 1.024 tokens. El entrenamiento se ejecutó en 2× NVIDIA T4 de Kaggle, con 126 pasos y aproximadamente 18 minutos; la pérdida final de entrenamiento fue de 2,45 (2,88 en el paso 20, 2,45 en el paso 80).

Los datos de entrenamiento son 1.330 documentos: 665 canciones en bruto y 665 pares primer verso → canción completa, extraídos de 717 canciones del dataset Akashpalli/Telugu_songs_lyrics (1991-2024, con metadatos de película, letrista, director musical y año). Las 40 canciones de evaluación se excluyeron de todos los tipos de documento. No se menciona RLHF ni DPO. Una innovación técnica destacable es la corrección de los campos de arquitectura en config.json (head_dim 128, primera capa sliding_attention, sliding_window 4096) para que llama.cpp pueda cargar el modelo, ya que los valores guardados desde el modelo base (head_dim 64, todas las capas full_attention) provocaban un fallo de aserción en el soporte de Gemma-4 de llama.cpp; los pesos no cambiaron.

## Capacidades

- Generación de texto en telugu con forma de letra de canción de cine: rima, frases paralelas, estrofas y estribillo recurrente.
- Continuación a partir de un primer verso proporcionado como indicación.
- Generación con decodificación por muestreo (temperature 0.8, top-p 0.9, repetition penalty 1.15); con decodificación greedy entra en bucles de repetición.
- Inferencia en CPU mediante GGUF Q8_0 con llama.cpp (llama-completion).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- No es multilingüe: solo telugu.

## Casos de uso

- Generación creativa de letras de cine telugu: dado un primer verso, el modelo produce estrofas con estructura pallavi-charanam y estribillo recurrente, útil para compositores o letristas que buscan borradores con la forma del género.
- Prototipado de canciones para proyectos audiovisuales independientes: permite generar letras originales (no copiadas) para cortometrajes o maquetas, con la advertencia de no reproducir canciones reales.
- Investigación sobre ajuste fino de modelos pequeños: sirve como caso reproducible de fine-tune de 278M parámetros en 2× T4 en 18 minutos, útil para estudiar el efecto del muestreo frente al greedy en modelos que generan texto repetitivo por diseño.
- Docencia y experimentación con decodificación: el contraste documentado entre greedy (bucles) y sampling (letras coherentes) lo convierte en un ejemplo didáctico sobre parámetros de generación.
- Pruebas de despliegue en CPU con llama.cpp: el GGUF Q8_0 de ~285 MB permite validar pipelines de inferencia local sin GPU en entornos con recursos limitados.
- Generación de variaciones estilísticas sobre un mismo primer verso: con muestreo y penalización de repetición se pueden obtener distintas continuaciones para explorar opciones creativas.
- Evaluación de memorización en modelos generativos: el test de coincidencia exacta 0/40 sobre canciones reservadas sirve como referencia metodológica para medir si un fine-tune reproduce material con derechos de autor.

## Benchmarks y rendimiento

El único dato de evaluación publicado es el test de coincidencia exacta literal sobre 40 canciones reservadas (primer verso como indicación, decodificación greedy, coincidencia exacta tras normalización Unicode y de espacios):

| Modelo | Coincidencia exacta literal |
|---|---|
| Vemana-Base (base) | 0 / 40 |
| telugu-song-model (ajustado) | 0 / 40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor señala que el valor bajo es deseable en este contexto: indica que el modelo no copia canciones reales con derechos de autor. La diferencia cualitativa frente al base es que el ajustado escribe en forma de canción (rimas, estrofas paralelas, estribillo recurrente) mientras que el base se sale de la forma.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los 278M parámetros (4 bytes por parámetro), más el overhead del runtime; cabe en cualquier GPU consumer con 4 GB o más.
- VRAM estimada con GGUF Q8_0: aproximadamente 285 MB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también funciona en T4, que fue la hardware de entrenamiento.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para fp32.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp con llama-completion para CPU (no usar llama-cli, que envuelve el prompt en una plantilla de chat inadecuada para un modelo de estilo base).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento de 126 pasos en 2× T4 en 18 minutos da una idea del orden de magnitud, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| telugu-song-model | 278M | 1.024 | Telugu | Apache-2.0 | safetensors, GGUF | Fine-tune especializado en letras de cine telugu |
| udgamlabs/Vemana-Base | 278M | no disponible | Telugu | Apache-2.0 | safetensors | Modelo base; escribe telugu general, no en forma de canción |
| Modelos generativos multilingües de tamaño similar | no disponible | no disponible | Múltiples | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (generación de letras en telugu) en la documentación consultada.

## Limitaciones y advertencias

- Sin recuperación literal de canciones reales: coincidencia exacta 0/40; no debe usarse como fuente de letras.
- La decodificación greedy entra en bucles: repite la línea indicada (por ejemplo, "చుట్టమల్లే చుట్టేస్తాంది" ×8, "రం రం" ×30 o más). Es obligatorio usar muestreo con penalización de repetición.
- Modelo base pequeño (278M): las estrofas posteriores pierden cohesión, inventa palabras y algunas líneas salen corruptas; las primeras estrofas son las más sólidas.
- Las letras de cine están sujetas a derechos de autor: el modelo es para uso personal o de investigación; no se deben publicar salidas que reproduzcan una canción real de forma literal.
- Solo telugu; no admite otros idiomas.
- Contexto limitado a 1.024 tokens (aproximadamente 570 palabras en telugu), insuficiente para canciones largas o conversaciones multi-turno.
- Las letras raspadas del dataset contienen erratas ocasionales que se mantuvieron tal cual, lo que puede reflejarse en las salidas.
- No dispone de tool calling, agentes, visión ni audio, por lo que no es adecuado para pipelines de automatización general.
- El dataset de fine-tune referenciado es privado, lo que dificulta la reproducción exacta del entrenamiento.
- La corrección de config.json para llama.cpp es necesaria: los valores originales del base (head_dim 64, todas las capas full_attention) provocan fallos de aserción en el soporte de Gemma-4 de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agk4444/telugu-song-model
- Modelo base Vemana-Base: https://huggingface.co/udgamlabs/Vemana-Base
- Dataset de fine-tune (privado): https://huggingface.co/datasets/agk4444/telugu-songs-finetune
- Dataset de origen de las letras: https://huggingface.co/datasets/Akashpalli/Telugu_songs_lyrics
- llama.cpp: https://github.com/ggml-org/llama.cpp

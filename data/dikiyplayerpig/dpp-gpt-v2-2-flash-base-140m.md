# dikiyplayerpig/dpp-gpt-V2.2-flash-base-140m

## Resumen

dpp-gpt V2.2 flash Base es un modelo de lenguaje base multilingue de 140 millones de parametros (119 millones unicos, con embeddings de entrada y salida atados) desarrollado por el usuario dikiyplayerpig y entrenado integramente desde cero en una unica GPU RTX 4060 de 8 GB. Emplea una arquitectura estilo Llama (`LlamaForCausalLM`) con 21 capas, dimension oculta de 640, atencion GQA (10 cabezas de consulta y 5 de clave/valor), FFN SwiGLU de 1792 y un vocabulario BPE propio de 32.768 tokens que tokeniza los numeros de una sola cifra de forma individual.

El modelo se preentreno con 34.000 millones de tokens en ruso, ingles y frances, usando corpus como Stack-Edu Python limpio, FineWeb-Edu, FineWeb2-HQ, Wikipedia y datos sinteticos de matematicas, texto y traducciones. Su interes tecnico esta documentado en la propia model card: durante el entrenamiento, en el hito de 26,7B tokens, el autor detecto que el learning rate inicial (0,0001) era cinco veces demasiado bajo; al subirlo a 0,0005, extender el contexto a 8192 y aplicar un decaimiento WSD hasta 0,000003, la convergencia se acelero aproximadamente 100 veces, el BPB de validacion bajo de 1,16 a 0,903 y la aritmetica zero-shot subio del 42,7 % al 57,6 %.

Se distribuye bajo licencia Apache 2.0 en safetensors para transformers, en GGUF en siete cuantizaciones y como pesos `.pth` sin codigo. Es una referencia util para investigacion en entrenamiento de LLMs a escala reducida con hardware domestico y para tareas de continuacion de texto o experimentos de ajuste posterior, no para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (`LlamaForCausalLM`), GQA, FFN SwiGLU |
| Parametros totales | 140M (119M unicos, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-6`) |
| Tipos de cuantizacion | GGUF f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K; safetensors en precision original; pesos `.pth` |
| Idiomas soportados | Ruso, ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y `.pth` (solo pesos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decoder causal estilo Llama con 21 capas, dimension de oculta 640, 10 cabezas de atencion y 5 cabezas KV (atencion con consultas agrupadas), FFN SwiGLU de dimension intermedia 1792 y normalizacion RMSNorm con epsilon 1e-6. El vocabulario es un BPE propio de 32.768 tokens disenado para separar las cifras individuales, detalle pensado para mejorar el rendimiento aritmetico. Los embeddings de entrada y salida estan atados, lo que reduce el conteo real de parametros a 119M unicos frente a los 140M nominales.

El preentrenamiento se realizo desde cero (sin inicializacion desde otro modelo) durante 34.000 millones de tokens sobre una RTX 4060 de 8 GB con un rendimiento aproximado de 21.000 tokens por segundo. La mezcla de datos incluye Stack-Edu Python limpio, FineWeb-Edu, FineWeb2-HQ, Wikipedia y datos sinteticos de matematicas, manipulacion de texto y traducciones. La model card no indica que se haya aplicado RLHF, DPO ni ningun tipo de ajuste conversacional sobre esta version base. La principal innovacion documentada es procedimental: el ajuste de hiperparametros (subida del learning rate a 0,0005, extension de contexto a 8192 y decaimiento WSD hasta 0,000003) aplicado a partir de los 26,7B tokens, que produjo una caida de loss ~100x mas rapida y el salto de calidad comentado en el resumen.

## Capacidades

- Generacion de texto autorregresiva por continuacion, en modo base (sin ajuste conversacional).
- Aritmetica basica zero-shot: un 57,6 % en un banco de 2.200 tareas aritmeticas segun la model card.
- Traduccion y manipulacion de texto de forma implicita, al haberse incluido datos sinteticos traducidos en el preentrenamiento.
- Capacidades de codigo derivadas del corpus Stack-Edu Python.
- Multilingue en ruso, ingles y frances.
- Perfilador de pensamiento (`THINK`/`NOTHINK`) que se activa mediante prefijos de prompt en la plantilla integrada para GGUF en LM Studio (`.` para `[NOTHINK]`, `..` para `[THINK]`).
- No dispone de tool calling ni de function calling documentados.
- No dispone de capacidades de vision, audio ni de razonamiento agente multi-paso documentadas.

## Casos de uso

- Investigacion sobre entrenamiento de LLMs en hardware domestico: permite reproducir y auditar experimentos de escalado de learning rate, WSD y extension de contexto en un modelo pequeno que cabe en una RTX 4060.
- Ajuste fino como modelo base para tareas de dominio: al ser una base pura con contexto de 8192 tokens y licencia Apache 2.0, sirve como punto de partida para fine-tuning supervisado en tareas concretas (clasificacion de texto, resumen, analisis de sentimiento) sin restricciones comerciales.
- Experimentos de decodificacion y cuantizacion: su tamano reducido permite comparar metricas de calidad (BPB, perplejidad) entre las siete cuantizaciones GGUF publicadas para analizar el impacto de cuantizacion en modelos pequenos.
- Generacion aritmetica controlada: con una exactitud del 57,6 % en el banco aritmetico y tokenizacion de digitos individual, es util como baseline para estudiar como afecta el BPE al rendimiento matematico de modelos pequenos.
- Pruebas comparativas de arquitectura: al emplear GQA con 10 y 5 cabezas, puede compararse frente a configuraciones estandar MHA en benchmarks de calidad por parametro.
- Desarrollo de evaluaciones multilingues en ru, en y fr: util como referencia de base entrenada con mezcla de estos tres idiomas y con BPB de validacion publicado (0,903 en avg5 y 0,877 en avg9).

## Benchmarks y rendimiento

La model card publica resultados zero-shot del modelo base y los compara con las variantes `flash-lite Base` (60M, 30B tokens) y `2.2 Pro Base` (260M, 31B tokens):

| Metrica | flash Base (140M, 34B) | flash-lite Base (60M, 30B) | 2.2 Pro Base (260M, 31B) |
|---|---:|---:|---:|
| Validation avg5 BPB (menor mejor) | 0,903 | 0,891 | 0,879 |
| Validation avg9 BPB (menor mejor) | 0,877 | 0,866 | no disponible |
| HellaSwag EN (0-shot, acc_norm) | 27,50 % | 28,23 % | 28,81 % |
| ARC-Easy (0-shot, acc_norm) | 35,94 % | 39,06 % | 39,18 % |
| PIQA (0-shot, acc_norm) | 58,22 % | 57,62 % | 57,73 % |
| BoolQ (0-shot) | 56,57 % | 55,26 % | no disponible |
| bench_math (2.200 tareas) | 57,6 % | 60,5 % | 47,2 % |

Las metricas en ingles se obtuvieron con `lm-evaluation-harness` (0-shot, `acc_norm` para HellaSwag, ARC-Easy y PIQA). El BPB se mide sobre particiones fijas reservadas de Wikipedia RU/EN/FR, FineWeb2-HQ RU, FineWeb-Edu EN, CulturaX RU/EN/FR y Stack-Edu Python. La model card compara estos resultados consigo mismos (variantes del proyecto) y no publica resultados frente a modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, sin margen de contexto, segun cuantizacion): ~15-20 MB en Q2_K, ~25-35 MB en Q4_K_M, ~40-50 MB en Q5_K_M, ~50-55 MB en Q6_K/Q8_0, ~75-80 MB en f16. Con un contexto de 8192 tokens se anade memoria para la cache KV, que con 21 capas, 5 cabezas KV y dimension de cabeza 64 resulta muy pequena (decenas de MB por secuencia).
- GPU recomendadas: cualquier GPU con mas de 2 GB de VRAM; se ha entrenado en una RTX 4060 de 8 GB, por lo que esa tarjeta y superiores (RTX 3060/4060/4070/4090, A100, H100) lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna; tambien en CPU con llama.cpp (el modelo es de 140M de parametros).
- Opciones de despliegue: `llama.cpp` y LM Studio (con el GGUF y la plantilla integrada de base), vLLM y TGI (con los safetensors y `LlamaForCausalLM`), Ollama si se importa el GGUF, y `transformers` en Python.
- Latencia y throughput: no disponible para inferencia; solo se documenta un throughput de entrenamiento aproximado de 21.000 tokens/s en una RTX 4060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpp-gpt V2.2 flash Base | 140M (119M unicos) | 8192 | avg5 BPB 0,903; bench_math 57,6 % | Apache 2.0 | Hugging Face, GGUF y safetensors |
| dpp-gpt V2.2 flash-lite Base | 60M | no disponible | avg5 BPB 0,891; bench_math 60,5 % | Apache 2.0 (mismo proyecto) | Hugging Face |
| dpp-gpt V2.2 Pro Base | 260M | no disponible | avg5 BPB 0,879; bench_math 47,2 % | Apache 2.0 (mismo proyecto) | Hugging Face |
| dpp-gpt V2.2 flash (chat + GRPO v4) | 140M | no disponible | 24,57 % en la metrica del autor | Apache 2.0 | Hugging Face |

Los benchmarks publicados solo comparan con variantes del propio proyecto; no hay datos de comparacion frente a modelos base externos de tamano similar.

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no debe usarse como asistente de chat ni soporta instrucciones estructuradas. Para dialogos la model card remite a la version `dpp-gpt-V2.2-flash-140m`.
- Riesgo de alucinacion alto por su tamano y porque el entrenamiento cubre solo 34B tokens; no razona de forma fiable fuera de tareas simples de continuacion, aritmetica y spelling.
- Los resultados en ingles en benchmarks estandar son bajos (HellaSwag 27,50 %, ARC-Easy 35,94 %), propios de un modelo base de este tamano y de una mezcla de datos limitada; no es apto para tareas de razonamiento complejo, coherencia factual ni generacion extensa de calidad.
- Cobertura linguistica limitada a ruso, ingles y frances; no hay documentacion sobre el comportamiento en castellano ni en otros idiomas.
- La tokenizacion BPE propia con digitos separados implica un vocabulario no compatible con tokenizers estandar; el uso con herramientas que asuman el vocabulario de Llama 3 requiere cargar el tokenizer publicado en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion siempre que se conserve el aviso de licencia y el aviso de cambios; no existe, segun la model card, una restriccion adicional.
- El contexto de 8192 tokens se introdujo durante la extension del entrenamiento; no se documenta la calidad del modelo en la zona mas alla de su ventana original de preentrenamiento, por lo que la calidad a contextos muy largos puede degradarse.
- Algunas metricas de la tabla (por ejemplo, `avg9 BPB` o BoolQ para variantes) son no disponibles o parciales, y el autor no publica un protocolo completo de evaluacion reproducible.

## Enlaces

- Hugging Face (modelo base): https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-base-140m
- Variante chat + GRPO v4: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-140m
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.

# Lazyshu/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal (decoder-only) de 9.974.350 parametros desarrollado por Lazyshu (publicado tambien bajo la organizacion EmotionMachine en el Hub), entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer denso de 12 capas y una unica pasada, con SwiGLU en la FFN, atencion con GQA, Partial RoPE y mecanismos propios de mezcla de residuos y mezcla local (Token Smear y convoluciones depthwise). Su tokenizador es un BPE a nivel de byte con vocabulario de 5.120 tokens.

El modelo esta disenado como un small language model (SLM) de menos de 10 millones de parametros, orientado a investigacion en arquitecturas eficientes y a tareas de generacion de texto en ingles con una ventana de contexto de 1.024 tokens. Su relevancia actual radica en que lidera, segun el autor, las categorias de menos de 10M en los leaderboards Open SLM (indice II 12,03) y BETU (Overall 27,21), con resultados en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark-3.0.

La licencia es MIT, los pesos se distribuyen en formato safetensors con codigo personalizado (`custom_code`), y el repositorio ocupa 0,0 GB segun los metadatos del Hub. Es, por tanto, un modelo extremadamente ligero, pensado para ejecutarse en CPU o en GPUs muy modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas, una sola pasada (`PyraLMNextForCausalLM`) |
| Parametros totales | 9.974.350 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo reporta evaluacion en FP32 local) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con `custom_code`) |

Datos adicionales de arquitectura: `d_model = 288`; atencion GQA con 9 cabezas de query, 3 cabezas KV y `head_dim = 32`; Partial RoPE con fraccion 0,5 y theta 10.000; QK-Norm por cabeza y puerta de salida por cabeza; ventana local de 16 en la capa 0; FFN SwiGLU con dimensiones [560x9, 544x3]; residual mixing con Block Attention Residuals (`block_attnres_size = 3`) y Layer-0 Value Residual; mezcla local con Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C con kernel 4; tokenizador BPE a nivel de byte con vocabulario de 5.120 (`bos_token = null`, `pad = 0`, `eos = 1`). SHA-256 de los pesos: `cbb54dc9b2db2e3f8ab1468a0642f4eda1421390e1b625cc08c2f6be189dd505`.

## Arquitectura y entrenamiento

PyraLM-10M-v2 emplea la arquitectura PyraLMNext, un transformer causal denso de 12 capas con una unica pasada de inferencia. Sobre el esquema clasico introduce varias modificaciones: atencion con GQA (9 cabezas de query y 3 KV, `head_dim` 32), Partial RoPE aplicado solo al 50% de las dimensiones con theta 10.000, normalizacion QK por cabeza y una puerta de salida por cabeza. La FFN usa SwiGLU con dos proyecciones de dimensiones 560 y 544. En la capa 0 se aplica una ventana de atencion local de 16 tokens.

El bloque de mezcla de residuos combina Block Attention Residuals con tamano de bloque 3 y un Layer-0 Value Residual. La mezcla local se realiza mediante Token Smear causal con mascara de documento (evita que la informacion cruce fronteras de documento) y convoluciones depthwise tipo Canon A/C con kernel 4. El tokenizador es un BPE a nivel de byte propio con vocabulario de 5.120 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El checkpoint publicado es un unico checkpoint de entrenamiento sin promediar (single unaveraged training checkpoint), lo que sugiere que no se ha realizado un proceso de weight averaging posterior.

## Capacidades

- Generacion de texto causal en ingles, con ventana de contexto de 1.024 tokens.
- Razonamiento basico y respuesta a preguntas de sentido comun y conocimiento elemental (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmetica basica (evaluado en ArithMark-3.0 con 63,10 de acc_norm).
- Modelo base sin ajuste por instrucciones: no se documenta soporte de chat, tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo de pensamiento ni decodificacion especulativa.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto de Block Attention Residuals, Token Smear, Partial RoPE y convoluciones depthwise en modelos de menos de 10M de parametros, comparando contra las variantes PyraLM-3M, PyraLM-10M y PyraLM-50M.
- Evaluacion de leaderboards de SLM: util para reproducir y comparar resultados en Open SLM y BETU, dado que el autor publica los valores por metrica y el SHA-256 de los pesos para verificar reproducibilidad.
- Prototipado en CPU y dispositivos embebidos: con menos de 10M de parametros en FP32 (unos 40 MB) o en cuantizacion de 8 bits (unos 10 MB), cabe en microcontroladores con suficiente RAM y en Raspberry Pi, lo que permite experimentar con generacion de texto en entornos sin GPU.
- Educacion y docencia: por su tamano reducido y su licencia MIT, es adecuado para explicar el funcionamiento interno de un transformer causal, inspeccionar pesos y analizar el efecto de cada componente arquitectonico en un entorno de aula.
- Generacion de texto de dominio muy acotado: con 1.024 tokens de contexto y entrenamiento en ingles, puede emplearse en tareas de continuacion de texto o completado de plantillas en dominios estrechos, siempre que se valide su calidad en el caso concreto.
- Base para fine-tuning ligero: al ser un checkpoint base con licencia MIT, puede ajustarse con LoRA o fine-tuning completo en un unico GPU consumer para tareas especificas de clasificacion o generacion en ingles.
- Comparacion de tokenizadores: su vocabulario BPE de 5.120 tokens a nivel de byte permite estudiar el compromiso entre tamano de vocabulario y calidad en modelos muy pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluacion 0-shot, FP32 local, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 29,37 |
| ARC-Easy (test) | acc_norm | 44,82 |
| ARC-Challenge (test) | acc_norm | 23,46 |
| PIQA (validation) | acc_norm | 60,55 |
| ArithMark-3.0 (test) | acc_norm | 63,10 |

Indices agregados reportados por el autor: Open SLM II (AM4) 12,03 y BETU Overall 27,21, ambos con el modelo en primera posicion de la categoria de menos de 10M segun la comprobacion del 20 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en FP32 (9,97M de parametros x 4 bytes), unos 20 MB en FP16/BF16 y unos 10 MB en cuantizacion de 8 bits. La KV cache para 1.024 tokens con 3 cabezas KV y `head_dim` 32 es del orden de unos pocos cientos de KB en FP16, despreciable frente a los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien funciona en CPU sin problema.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado `PyraLMNextForCausalLM`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura personalizada, la conversion a GGUF requeriria implementar la arquitectura en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con otros modelos de la misma categoria (menos de 10M de parametros) segun los datos de la model card:

| Modelo | Parametros | Contexto | Open SLM II (AM4) | BETU Overall | Licencia |
|---|---:|---:|---:|---:|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | MIT |
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT |
| TinyBrainBot-10M-v2-Base | 9,90M | No disponible | 10,06 | No disponible | No disponible |
| min-spark-1.7 | 9,98M | No disponible | 9,92 | No disponible | No disponible |
| Nexus-v1-10M | 9,97M | No disponible | 9,76 | No disponible | No disponible |
| Ethoric-10M | 9,97M | No disponible | 9,51 | No disponible | No disponible |
| ForgePlex-M2.2-10M | 9,99M | No disponible | 9,38 | No disponible | No disponible |
| ForgePlex-M2.1-10M | 9,99M | No disponible | 8,60 | No disponible | No disponible |

En la tabla de la model card tambien aparecen los resultados por metrica de cada peer (HellaSwag, ARC-Easy, ARC-Challenge, PIQA, AM4 y AM3). Por ejemplo, TinyBrainBot-10M-v2-Base obtiene 28,61 en HellaSwag, 44,49 en ARC-Easy, 26,54 en ARC-Challenge y 58,71 en PIQA, mientras que PyraLM-10M-v2 obtiene 29,37, 44,82, 23,46 y 60,55 respectivamente. La licencia y el contexto de los modelos comparables no se detallan en la informacion disponible salvo para la propia familia PyraLM.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no esta disenado para seguir instrucciones ni para mantener conversaciones; su salida es continuacion de texto.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de incoherencia, propio de un modelo de menos de 10M de parametros; los resultados en benchmarks (HellaSwag 29,37, ARC-Challenge 23,46) estan muy por debajo de modelos de mayor tamano.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); conviene reproducirlos antes de usarlos como referencia.
- Requiere `trust_remote_code=True` en `transformers` para cargar la arquitectura personalizada, lo que implica ejecutar codigo del autor; conviene auditar `modeling_pyralm_next.py` antes de desplegarlo en produccion.
- No se documenta soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en pipelines de produccion.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la composicion de los datos, por lo que no se pueden evaluar sesgos conocidos.
- La licencia MIT permite uso comercial, pero la ausencia de ajuste por instrucciones y la baja calidad esperada hacen que no sea adecuado para aplicaciones comerciales orientadas al usuario final sin un fine-tuning y una validacion exhaustivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Coleccion de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2 (organizacion EmotionMachine): https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- PyraLM-10M-v2 en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- TinyBrainBot-10M-v2-Base: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- Nexus-v1-10M: https://huggingface.co/Nexus-Labs/Nexus-v1-10M
- Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- ForgePlex-M2.2-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
- ForgePlex-M2.1-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M

# hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v86-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v86 es una publicacion de pesos GGUF de un modelo conversacional bilingue chino/ingles de aproximadamente 1.100 millones de parametros, derivado de `openbmb/MiniCPM5-1B` mediante una destilacion intermedia y un ajuste fino supervisado tipo LoRA. Lo publica el usuario `hUh63` bajo licencia Apache 2.0, con soporte para `llama.cpp` y metadatos de pesos completos de 1.080.632.832 parametros.

El interes de esta release no reside en una arquitectura nueva, sino en el procedimiento de cuantizacion: un importante matrix (imatrix) construido sobre 168 ventanas de 2048 tokens (344.064 tokens en total) y una mezcla de precision por tensor que promueve a Q6_K los tensores con mayor error de cuantizacion (`token_embd`, `attn_q`, `attn_k`, `attn_v`, `ffn_down`, `attn_output` y `output`). Se publican ademas numeros medidos de perplejidad para cada nivel (Q8_0, Q6_K, Q5_K_M y Q4_K_M) en lugar de asumir que mas bits implican siempre mejor calidad.

La relevancia practica es que proporciona un modelo de 1 B parametros ejecutable en CPU y GPUs de consumo, con niveles cuantizados de entre 0,80 GB y 1,15 GB, y una receta de reproduccion completa documentada con comandos de `llama-imatrix` y `llama-quantize`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo y actualizo el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia MiniCPM); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens usados en la calibracion y en la medida de perplejidad; contexto maximo oficial no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (con imatrix y mezcla de precision por tensor) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta release) |

## Arquitectura y entrenamiento

El punto de partida es `XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled`, a su vez una destilacion de `openbmb/MiniCPM5-1B`, cuyos pesos se mantienen sin cambios. Sobre esa base se aplica un adaptador LoRA de rango 32 y alfa 64 en todas las capas lineales (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_gate`, `ffn_up` y `ffn_down`), inicializado en caliente a partir de un adaptador anterior de correccion generado con la misma receta. El conjunto de datos son 143 muestras cortas supervisadas con correcciones factuales (conocimiento general en chino, fechas, unidades, citas clasicas y unas decenas de operaciones aritmeticas), reformuladas en varias superficies para evitar que la correccion dependa de una frase concreta.

El entrenamiento se ejecuta durante 2 epocas con tasa de aprendizaje 4e-7, un 3 % de warm-up seguido de decaimiento coseno hasta un minimo de 1e-6, AdamW con weight decay 0,01, precision bf16 y longitud de secuencia 128, alcanzando una NLL en el conjunto reservado de 10,69. La fusion se realiza con la formula `W = W_base + (α/r)·B·A` y posteriormente se exporta a GGUF F16. Se trata de un ajuste supervisado de correccion, no de una etapa de optimizacion de preferencias: los intentos con DPO sobre el mismo conjunto factual modificaron los margenes de entrenamiento pero no cambiaron el comportamiento en decodificacion voraz, por lo que no forman parte de esta release.

La cuantizacion emplea una matriz de importancia calibrada con seis dominios de texto mixto chino/ingles (prosa general, dialogo, seguimiento de instrucciones, codigo, matematicas y estilo de llamada a herramientas). El barrido se realiza con 168 ventanas de 2048 tokens (344.064 tokens), despues de comprobar en una escalera de cobertura de 28 a 168 ventanas que la perplejidad satura alrededor de 126 ventanas. Se emplean `--process-output` para incluir la capa de proyeccion de salida y `--parse-special` para tokenizar los tokens especiales del chat. Antes de cuantizar se aplica una ponderacion adicional de `ffn_down × 1,25` y `attn_output × 1,2`, las dos familias de tensores que concentran el error de cuantizacion en este rango de 4 a 6 bits.

## Capacidades

- Generacion de texto en chino e ingles con fines conversacionales.
- Correccion factual en conocimiento general chino, fechas, unidades y citas clasicas, objetivo principal del ajuste SFT.
- Aritmetica basica a traves de las muestras de correccion incluidas en el SFT.
- Seguimiento de instrucciones y formato conversacional mediante plantilla de chat; el repositorio incluye `chat_template_nothink.jinja`, plantilla sin bloque de razonamiento, lo que indica que la familia maneja plantillas con y sin etiquetas think.
- Estilo de llamada a herramientas contemplado en el corpus de calibracion; no se documenta soporte explicito de function calling en la model card.
- Razonamiento multi-paso y comportamiento de agente: no documentado.
- Vision, audio y otras modalidades: no disponibles; el pipeline declarado es `text-generation`.
- Capacidad multilingue limitada a zh y en segun los metadatos de idioma.

## Casos de uso

- Atencion al cliente bilingue chino/ingles en entornos con recursos limitados: el modelo ocupa entre 0,80 GB y 1,15 GB cuantizado, por lo que puede servirse en un solo nodo pequeño gestionando conversaciones multiturno con una ventana de 2048 tokens.
- Asistente de correccion factual en aplicaciones educativas: el SFT se diseno explicitamente para corregir respuestas erroneas sobre conocimiento general chino, fechas, unidades y citas clasicas, por lo que encaja en escenarios de preguntas y respuestas verificadas.
- Generacion de texto en produccion con presupuesto de memoria estricto: los niveles Q4_K_M (0,80 GB) y Q5_K_M (0,85 GB) permiten ejecutar el modelo en CPUs o GPUs integradas con una perdida medida de perplejidad de solo +1,85 % y +0,76 % frente a F16.
- Prototipado y evaluacion de pipelines de cuantizacion: el repositorio documenta comandos reproducibles de `llama-imatrix` y `llama-quantize`, la matriz de importancia y la ponderacion por tensor, lo que lo convierte en una referencia practica para comparar recetas de cuantizacion en modelos de 1 B.
- Despliegue local en `llama.cpp`, Ollama o servidores compatibles con la API de Hugging Face (`endpoints_compatible`): el formato GGUF y la plantilla de chat incluida permiten integrarlo como endpoint de generacion de texto sin GPU dedicada.
- Generacion asistida de codigo y matematicas basicas en entornos sin conexion: el corpus de calibracion incluye dominios de codigo Python y matematicas, aunque no se publican evaluaciones especificas de estas tareas.

## Benchmarks y rendimiento

La model card publica perplejidad medida sobre ventanas limpias de 2048 tokens, con porciones disjuntas y sin mezcla entre dominios.

| Modelo | prose_zh | prose_en | dlg_zh | dlg_en | writing_en | code_py | instr_zh | Media geometrica (10 dominios) |
|---|---|---|---|---|---|---|---|---|
| base · F16 | 16,966 | 33,741 | 2,874 | 5,616 | 28,916 | 2,745 | 3,021 | 5,151 |
| v86 · F16 | 16,937 | 33,949 | 2,876 | 5,612 | 29,099 | 2,740 | 2,997 | 5,148 |
| v86 · Q8_0 | – | – | – | – | – | – | – | 5,1567 |
| v86 · Q6_K | – | – | – | – | – | – | – | 5,1614 |
| v86 · Q5_K_M | – | – | – | – | – | – | – | 5,1872 |
| v86 · Q4_K_M | – | – | – | – | – | – | – | 5,2436 |

Tomando F16 = 5,148 como referencia, la degradacion de la media geometrica es de +0,17 % en Q8_0, +0,26 % en Q6_K, +0,76 % en Q5_K_M y +1,85 % en Q4_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,80 GB en Q4_K_M, 0,85 GB en Q5_K_M, 0,89 GB en Q6_K, 1,15 GB en Q8_0 y 2,17 GB en F16, sin contar la cache KV ni el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; el modelo es lo bastante pequeno para ejecutarse en GPUs integradas, RTX 3060, RTX 4060 o superiores; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en GPUs integradas, dado que el archivo mas grande (F16) ocupa 2,17 GB.
- Opciones de despliegue: `llama.cpp` (libreria declarada), Ollama y servidores compatibles con la API de Hugging Face (`endpoints_compatible`); vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de velocidad por token ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v86 (este) | 1,08 B | 2048 tokens usados en calibracion; maximo no disponible | Perplejidad geo-mean 5,148 en F16; +1,85 % en Q4_K_M | Apache 2.0 | GGUF en `hUh63`, 0 descargas al consultar |
| `openbmb/MiniCPM5-1B` | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face |
| `XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled` | no disponible en esta informacion | no disponible | Perplejidad geo-mean 5,151 en F16 segun la model card | no disponible | Hugging Face |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada mas alla de la fila base publicada por el autor. No se dispone de comparaciones con otras familias de modelos de tamano similar (Qwen, Llama, Gemma) en la informacion disponible.

## Limitaciones y advertencias

- El ajuste SFT cubre solo 143 muestras de correccion factual; los conocimientos corregidos son un subconjunto muy concreto y no implican una mejora general de capacidades.
- La ventana de contexto verificada es de 2048 tokens (usada en la calibracion); no hay documentacion sobre la longitud maxima soportada ni sobre su comportamiento mas alla de ese limite.
- Idiomas limitados a chino e ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo de 1 B parametros; la correccion factual aplicada es acotada y no se ha evaluado con benchmarks de veracidad.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que supone una validacion comunitaria nula.
- Los intentos con DPO no produjeron cambios en decodificacion voraz, por lo que el comportamiento optimizado se limita a la correccion factual del SFT.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la destilacion intermedia dependen de los terminos de `openbmb/MiniCPM5-1B`, cuyos datos de licencia no figuran en la informacion disponible.
- No se publican benchmarks estandar ni mediciones de latencia, throughput o consumo de memoria en produccion.
- La plantilla de chat sin bloque de razonamiento es un archivo jinja incluido en el repositorio; si el runtime no la aplica correctamente, el formato de salida puede degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v86-GGUF-imatrix-mix
- Modelo base (destilacion intermedia): https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original de la familia: `openbmb/MiniCPM5-1B` (citado en la model card; URL no encontrada en la busqueda web)

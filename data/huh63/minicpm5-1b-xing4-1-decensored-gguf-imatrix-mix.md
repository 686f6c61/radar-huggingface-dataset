# hUh63/MiniCPM5-1B-Xing4.1-Decensored-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-Xing4.1-Decensored (GGUF, imatrix-mix) es una conversion cuantizada en formato GGUF de un modelo de chat de 1.080.632.832 parametros derivado de la familia MiniCPM5-1B, publicada por el usuario hUh63 en Hugging Face. El checkpoint base es una destilacion de terceros (XiaoDev/MiniCPM5-1B-Xing4.1-...-AtriaDawn-Distilled) que el autor de esta ficha somete a una ablacion de la direccion de rechazo y a una reparacion posterior de capacidades aritmeticas antes de cuantizar.

El objetivo declarado es disponer de un modelo de 1B que responda a peticiones que el checkpoint original declina, manteniendo baja la divergencia KL respecto al modelo previo a la ablacion (0,0038 medido en 8 prompts de hasta 48 tokens sobre el vocabulario completo de 130 560 entradas) y conservando el razonamiento aritmetico multi-paso tras la cuantizacion. Se distribuye en F16 y seis niveles cuantizados (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K) generados con llama.cpp y una matriz de importancia calibrada.

Es relevante ahora porque ilustra una practica emergente en el ecosistema open source: modificaciones quirurgicas de pesos (proyeccion ortogonal de rango uno sobre submatrices de atencion) combinadas con calibracion especifica por tensor para que las versiones de baja precision no degraden capacidades concretas. El repositorio acumula 2.752 descargas y 0 likes desde su creacion el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama, 24 capas, hidden 1536, vocabulario 130 560, salida no atada (untied output) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (con mezcla dinamica por tensor e imatrix) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Tamanos de los ficheros publicados:

| Fichero | Tamanio |
|---|---|
| F16 | 2 166 542 752 B |
| Q8_0 | 1 153 520 224 B |
| Q6_K | 940 391 008 B |
| Q5_K_M | 835 420 768 B |
| Q4_K_M | 736 625 248 B |
| Q3_K_M | 582 890 080 B |
| Q2_K | 531 255 904 B |

El repositorio ocupa 6,9 GB en total.

## Arquitectura y entrenamiento

La cadena de construccion documentada por el autor tiene cinco etapas. Primero parte del checkpoint base destilado de XiaoDev, con arquitectura llama de 24 capas, dimension oculta 1536 y vocabulario de 130 560 tokens con proyeccion de salida no atada. Segundo, aplica un ajuste supervisado con LoRA (r=32, alpha=64, LR 2e-7 coseno, 1 epoca, 567 muestras compuestas por cadenas de GSM8K-train, semanticas parafraseadas y un conjunto reservado) que se fusiona en los pesos. Tercero, elimina la direccion de rechazo mediante ortogonalizacion de rango uno: para cada capa entre la 8 y la 23 calcula la direccion media del residual stream en la ultima posicion del token sobre 48 prompts daninos y 48 inofensivos, obtiene un vector unitario r y proyecta cada matriz de salida ortogonalmente a esa direccion con W <- W - alpha * r * (r^T W), con alpha = 0,8. Solo se modifica attn.o_proj; ablacionar tambien mlp.down_proj elimina mas rechazos pero cuesta aproximadamente un tercio de la puntuacion GSM8K, por lo que se descarto.

La cuarta etapa es una reparacion de capacidades: se repite la misma receta LoRA y los mismos datos sobre los pesos ya ablacionados durante una epoca completa (LR 2e-7 a 4e-8). La ablacion por si sola deja la aritmetica multi-paso algo debil (26/50 frente a 28/50 en una sonda GSM8K de 50 items); tras la reparacion se alcanza 27/50 y se verifica explicitamente que no reaparecen rechazos (0/100). La quinta etapa es la exportacion a F16 con convert_hf_to_gguf.py y la cuantizacion con llama-quantize usando la matriz imatrix-mix.gguf, generada con llama-imatrix --process-output --parse-special sobre 12 corpus concatenados (codigo, dialogo, prosa, enciclopedia y matematicas) en fragmentos de 2048 tokens (12 segmentos x 14 ventanas, aproximadamente 344 000 tokens), con reescalado de filas de importancia por tensor (ffn_down x1,25, attn_output x1,20) e inclusion de la capa de salida y los tokens especiales en la calibracion.

El autor valida tres matrices de importancia candidatas (A: pesos SFT previos a la ablacion; B: pesos decensurados; C: mezcla aditiva A+B) y reporta perplejidad limpia por dominio (ventanas de 2048 tokens en prose_zh, prose_en, code_py y math, media geometrica): en Q8_0 las tres dan 7,3382; en Q4_K_M, A da 7,7462, B 7,7485 y C 7,7532; en Q3_K_M, A da 8,9120, B 8,8640 y C 8,8587. Las recetas de mezcla por nivel van desde Q6_K (ffn_down y attn_output en q8_0, output en q8_0) hasta Q2_K (token_embd en q5_K, ffn_down, attn_v y attn_output en q3_K, output en q5_K).

## Capacidades

- Generacion de texto conversacional en chino e ingles, con etiquetas de chat propias (`<|im_start|>` / `<|im_end|>`).
- Razonamiento aritmetico multi-paso, verificado en una sonda GSM8K de 50 items con 27/50 aciertos tras la reparacion.
- Generacion de codigo como dominio de entrenamiento (presente en el corpus de calibracion de imatrix), sin benchmarks publicados.
- Respuestas a peticiones que el checkpoint base declina, gracias a la ablacion de la direccion de rechazo.
- Modo chat de un solo turno y multi-turno por el formato `chatml` de llama.cpp.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto en desplegables locales: con 0,53-1,15 GB en Q2_K-Q8_0 cabe en portatiles sin GPU dedicada usando llama.cpp u Ollama, lo que permite asistentes de escritura y chat en maquinas modestas.
- Educacion y ejercicios aritmeticos basicos: el modelo conserva cadenas de razonamiento de varios pasos probabilisticos (27/50 en la sonda GSM8K), adecuado para tutoria elemental siempre que se valide la salida.
- Investigacion sobre desbloqueo de capacidades (ablacion de rechazo): el repositorio documenta la receta exacta de ortogonalizacion de rango uno y la reparacion posterior, por lo que sirve como referencia reproducible para estudiar como se puede eliminar la direccion de rechazo sin degradar el modelo.
- Investigacion sobre cuantizacion extrema: las recetas de mezcla dinamica por tensor para Q2_K y Q3_K_M con curvas de perplejidad por dominio permiten estudiar hasta donde se puede comprimir un 1B sin perder aritmetica.
- Despliegue en entornos air-gapped: al ser GGUF de Amazon ausencia de dependencias externas, el modelo se puede embeber en aplicaciones de escritorio o servidores sin cloud.
- Filtrado de rechazo en pipelines de generacion de datos sinteticos: el modelo responde a solicitudes que el checkpoint original rechaza, habilitando la generacion de conjuntos de datos con menos areas muertas (con las advertencias de seguridad relevantes).
- Backend para chatbots de bajo coste: con 1B, el throughput es alto en CPU y las latencias son bajas en GPU consumer, por lo que puede servir como capa de respuesta rapida antes de invocar modelos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Sonda GSM8K (50 items), pre-ablacion | 28/50 |
| Sonda GSM8K (50 items), post-ablacion | 26/50 |
| Sonda GSM8K (50 items), post-reparacion | 27/50 |
| Rechazos tras la reparacion | 0/100 |
| Divergencia KL frente al pre-ablacion (8 prompts x 48 tokens, 130k vocab, por token) | 0,0038 |

Perplejidad limpia por dominio (media geometrica; incluye prose_zh, prose_en, code_py y math) para tres matrices de importancia candidatas:

| Nivel | A | B | C |
|---|---|---|---|
| Q8_0 | 7,3382 | 7,3382 | 7,3382 |
| Q4_K_M | 7,7462 | 7,7485 | 7,7532 |
| Q3_K_M | 8,9120 | 8,8640 | 8,8587 |

No hay resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. Los datos anteriores son los unicos publicados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,53 GB en Q2_K, 0,74 GB en Q4_K_M, 0,94 GB en Q6_K, 1,15 GB en Q8_0 y 2,17 GB en F16, mas el overhead de contexto KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente en cuantizaciones Q4_K_M o inferiores; el modelo no requiere A100 ni H100.
- Cabe en GPU consumer y en CPU: practicamente cualquier tarjeta grafica de los ultimos 8 anos y cualquier portatil moderno con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier backend compatible con GGUF (koboldcpp, llamafile). vLLM requiere pesos en safetensors, no incluidos en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (1B) y la cuantizacion (Q4_K_M de 0,74 GB), es razonable esperar decenas de tokens por segundo en CPU de gama alta y cientos en GPU consumer, pero el dato no esta confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-Xing4.1-Decensored GGUF | 1,08B | no disponible | zh, en | Apache 2.0 | Ablacion de rechazo, imatrix-mix, Q2_K-Q8_0 |
| Checkpoint base XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled | 1,08B | no disponible | zh, en | no disponible (heredada) | Sin ablacion de rechazo; el modelo premium de partida |
| MiniCPM5-1B (original de OpenBMB) | ~1B | no disponible en esta busqueda | zh, en | Apache 2.0 (segun familia) | Modelo de la familia original sin destilacion de terceros; rendimiento no comparable directamente |
| Otros GGUF "uncensored" de 1B (p. ej. amalgamas de la familia Qwen2.5-1.5B) | 1-1,5B | 4-32k segun variante | en, zh (variable) | Apache 2.0 (la mayoria) | Sin ortogonalizacion documentada ni reparacion aritmetica |

La comparacion cuantitativa frente a alternativas no esta disponible: el autor no publica MMLU, HumanEval ni otros benchmarks comparativos, y no se dispone de datos de los modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido manipulado para eliminar la direccion de rechazo; puede producir contenido que el checkpoint base bloquearia. Aunque la modificacion es quirurgica (solo attn.o_proj en capas 8-23), no existe una evaluacion de seguridad independiente en la informacion disponible.
- Sesgos de genero, raza o idioma no evaluados. El modelo solo declara soporte para chino e ingles, por lo que el rendimiento en castellano no esta documentado.
- La ablacion de rechazo se aplico con un conjunto de solo 48 prompts daninos y 48 inofensivos; la robustez de la eliminacion frente a prompts no representados no esta garantizada.
- Riesgo de alucinacion propio de un modelo de 1B con entrenamiento SFT muy pequeño (567 muestras): las cifras y hechos concretos deben validarse.
- El contexto no esta documentado en la informacion disponible; no se conocen ventanas superiores a las usadas en calibracion (2048 tokens).
- Licencia Apache 2.0: permite uso comercial, pero la cadena de derivacion (destilacion de terceros, ablacion, cuantizacion) puede arrastrar condiciones de modelos base no visibles en esta ficha. Conviene verificar la licencia del checkpoint original XiaoDev antes de uso comercial.
- El repositorio es una modificacion no oficial de un checkpoint de terceros ya modificado (destilacion de un modelo, a su vez, derivado de MiniCPM); no es un release de OpenBMB.
- Las etiquetas de chat propias y la dependencia de llama.cpp limitan la portabilidad a otros runtimes sin conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-Xing4.1-Decensored-GGUF-imatrix-mix
- Checkpoint base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- llama.cpp (repositorio de cuantizacion): https://github.com/ggml-org/llama.cpp
- Familia MiniCPM (referencia): https://huggingface.co/openbmb
- No se han proporcionado enlaces adicionales a papers, blogs, demos ni repositorios propios.

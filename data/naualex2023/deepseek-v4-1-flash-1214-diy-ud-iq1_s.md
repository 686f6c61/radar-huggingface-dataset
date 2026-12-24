# naualex2023/DeepSeek-V4.1-Flash-1214-DIY-UD-IQ1_S

## Resumen

DeepSeek-V4.1-Flash-1214-DIY-UD-IQ1_S es una cuantización dinámica de tipo IQ1_S, elaborada por el usuario naualex2023, del modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek. Se trata de una reconstrucción en formato GGUF para llama.cpp que reduce el checkpoint de FP8 a un archivo de 223 GB con una media ponderada de 2,38 bits por peso, aplicando cuantización agresiva a los expertos enrutados (MoE) y manteniendo en 4 a 8 bits las partes críticas para la identidad de tokens y la ruta densa.

El modelo base es un transformer de mezcla de expertos (MoE) con 748.494.643.824 parámetros totales según los metadatos del Hub, de los cuales 543,6 G (72,6 %) corresponden a expertos enrutados y 196,6 G (26,3 %) a un embedding de tokens por capa característico de esta arquitectura. La cuantización IQ1_S se reserva para los expertos, mientras que el embedding por capa se mantiene en Q4_K porque llama.cpp no puede cubrir tablas de embedding de tipo gather con la importance matrix.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 750 G de parámetros en equipos con memoria unificada de aproximadamente 128 GB mediante mmap y carga diferida, paginando expertos desde NVMe. Es una propuesta DIY validada frente a la referencia UD-Q2_K_XL de unsloth, con una divergencia KL media de 0,5692 y un incremento de perplejidad del 9 %, lo que la sitúa como una alternativa de bajo presupuesto de memoria a costa de calidad medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embedding de tokens por capa (per-layer token embedding), capa de atención con indexador/compresor DSA |
| Parametros totales | 748.494.643.824 (748,5 G) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del repositorio; la configuracion de ejemplo usa `-c 16384` |
| Tipos de cuantizacion | IQ1_S (expertos enrutados, 1,5625 bpw), Q4_K (embedding por capa, 4,5 bpw; expertos compartidos, 4,85 bpw), Q5_K (atención Q), Q6_K (indexador/compresor DSA), Q8_0 (KV, router, token_embd y output), F32 (norms); media ponderada 2,38 bpw |
| Idiomas soportados | en, ru, code |
| Licencia | other (deepseek-v4.1-license) |
| Formato de pesos | GGUF (llama.cpp), 1043 tensores, 223 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con dos componentes singulares según la model card: 120 tensores de expertos enrutados que suman 543,6 G de parámetros (72,6 %) y un embedding de tokens por capa de 196,6 G (26,3 %), además de expertos compartidos (1,4 G), router `ffn_gate_inp` (78,6 M), ruta de atención con indexador y compresor DSA y la ruta densa habitual. No se especifican en la información disponible el número de capas, el número de expertos ni los parámetros activos por token.

La cuantización se ha generado con `llama-quantize` a partir de una etapa BF16 reconstruida del checkpoint FP8 oficial, usando una importance matrix calculada sobre 400 chunks de un corpus mixto (wiki 30 %, código 25 %, chat 25 %, razonamiento 10 %, ruso 10 %) y refrescada con 200 chunks adicionales, totalizando 586 entradas sobre 550 chunks. El embedding por capa es una embedding de tipo gather (`ggml_get_rows`) y, al no estar cubierta por la imatrix de llama.cpp, se cuantiza con escalas planas Q4_K. El archivo `imatrix_v2.gguf` se incluye en el repositorio para reutilizarlo en otras variantes de bitrate del mismo checkpoint base.

La validación se realizó frente a la referencia UD-Q2_K_XL de unsloth (mismo checkpoint base) mediante un esquema de logits desacoplados: KL media de 0,5692 ± 0,0240, mediana 0,262, cuantil 99,9 % de 7,01, PPL(Q)/PPL(base) de 1,398, correlación del log-PPL por chunk del 88,5 % y perplejidad absoluta en un slice retenido de 20K tokens de 5,80 ± 0,14 frente a 5,30 ± 0,30 de la referencia (+9 %). Una reconstrucción independiente con una imatrix fusionada por separado reprodujo un KLD de 0,5674.

## Capacidades

- Generación de texto y conversación multilingüe en inglés y ruso, además de código.
- Razonamiento y soporte de modo "thinking" en la plantilla de chat original de DeepSeek (etiquetas think en la plantilla base), aunque la model card advierte que la plantilla KV almacenada en los GGUF no se parsea en minja.
- Generación de código y sondas funcionales de Python correctas según las pruebas del autor.
- Cálculo aritmético y copia literal (verbatim copy) verificados como sondas funcionales.
- Traducción RU→EN verificada en las sondas del autor.
- Compatibilidad con `endpoints_compatible` y flujo conversacional vía `llama-server`.
- Formato GGUF listo para llama.cpp con carga por mmap y carga diferida de expertos.

## Casos de uso

- Inferencia de un MoE de 748 G en un equipo con ~128 GB de memoria unificada: gracias al esquema mmap + lazy loading, los expertos y el embedding por capa se paginan desde NVMe, lo que permite ejecutar el modelo en estaciones de trabajo tipo AMD Ryzen AI Max+ 395 / Radeon 8060S sin tener que alojarlo entero en RAM.
- Generación asistida de código en local: el modelo mantiene la ruta densa en 4–8 bits y supera las sondas de Python, por lo que puede usarse con llama-server con plantilla chatml para autocompletado y generación de scripts en entornos sin GPU dedicada de gran VRAM.
- Traducción EN↔RU en pipeline local: dispone de ruso y código entre los idiomas soportados y las sondas RU→EN pasan, adecuado para traducción de documentación técnica con un presupuesto de memoria reducido.
- Prototipado de agentes conversacionales con contexto moderado: la configuración de ejemplo usa 16K de ventana (`-c 16384`), lo que permite conversaciones multi-turno con system prompt; la model card advierte que las respuestas tienden a ser concisas y que conviene añadir un system prompt explícito.
- Evaluación de técnicas de cuantización extrema en MoE: el repositorio incluye `imatrix_v2.gguf`, la layout de 1043 tensores y el método de validación por KL, lo que lo convierte en un banco de pruebas reproducible para comparar bitrates (Q2_K_XL frente a IQ1_S) con el mismo checkpoint.
- Demostración educativa de cuantización de 1 bit en expertos: la ficha y el repositorio detallan qué tensores toleran IQ1_S y cuáles no (embedding gather y ruta densa), útil como caso práctico para investigadores que estudian el impacto de la cuantización por componente en arquitecturas MoE.
- Servidor local de chat con `endpoints_compatible`: la integración con llama-server expone una API compatible con endpoints estándar, útil para entornos internos donde no se puede enviar tráfico a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de validación de cuantización frente a la referencia UD-Q2_K_XL:

| Metrica | IQ1_S (este repo) | Referencia UD-Q2_K_XL |
|---|---|---|
| KL media vs referencia | 0,5692 ± 0,0240 | referencia |
| Mediana KL | 0,262 | referencia |
| Cuantil 99,9 % KL | 7,01 | referencia |
| PPL(Q)/PPL(base) | 1,398 | referencia |
| Correlacion log-PPL por chunk | 88,5 % | referencia |
| PPL absoluta (slice 20K tokens) | 5,80 ± 0,14 | 5,30 ± 0,30 |
| KLD en rebuild independiente | 0,5674 | — |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 223 GB en disco, pero la ejecución valida en una máquina con ~128 GB de memoria unificada gracias a mmap + carga diferida.
- GPU recomendadas: la validación se hizo en AMD Ryzen AI Max+ 395 con Radeon 8060S; la ruta densa corre en la iGPU y los expertos enrutados y el embedding por capa en CPU mediante `--override-tensor` con `=CPU`.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en GPUs de consumo; el esquema de carga diferida requiere almacenamiento NVMe y memoria unificada/CPU.
- Despliegue: llama.cpp (`llama-server`, `llama-quantize`); la model card no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: 6,7 tok/s en frío y 7–8 tok/s en caliente en la máquina de referencia, con ~15 tok/s de procesamiento de prompt.
- Almacenamiento: 223 GB en NVMe; la paginación aleatoria de expertos desde HDD es impractical según el autor.
- Ajustes obligatorios: `--override-tensor` en una sola bandera separada por comas (el build solo respeta la última), `--flash-attn on`, `--jinja --chat-template chatml` o `--no-jinja`, y `--load-mode mmap --lazy-mode on`.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214-DIY-UD-IQ1_S | unsloth UD-Q2_K_XL (mismo base) | DeepSeek-V4.1-Flash-1214 (FP8 oficial) |
|---|---|---|---|
| Parametros totales | 748,5 G | 748,5 G (mismo base) | 748,5 G |
| Cuantizacion | IQ1_S en expertos, Q4_K–Q8_0 en resto, media 2,38 bpw | Dinamica UD (Q2_K_XL) | FP8 |
| Tamano en disco | 223 GB | ~30 % mayor (~30 % más que este repo según la model card) | no disponible en la informacion |
| Perplejidad (20K slice) | 5,80 ± 0,14 | 5,30 ± 0,30 | no disponible |
| KLD vs UD-Q2_K_XL | 0,5692 | referencia | no disponible |
| Licencia | deepseek-v4.1-license | deepseek-v4.1-license | deepseek-v4.1-license |
| Disponibilidad | Repo de comunidad, 0 descargas, 0 likes | Repo de unsloth | Repo oficial de DeepSeek |

## Limitaciones y advertencias

- Calidad medible por debajo de la referencia UD-Q2_K_XL: +9 % de perplejidad y KLD media de 0,5692; la model card explícitamente atribuye esta merma al precio de mantener una base de conocimiento de expertos a 1 bit.
- La etiqueta "IQ1_S" solo aplica a los tensores de expertos; el embedding por capa y la ruta densa están a 4–8 bits, por lo que no es un modelo de 1 bit uniforme.
- El embedding por capa (26,3 % de los parámetros) no está cubierto por la imatrix de llama.cpp al ser de tipo gather, y se cuantiza con escalas planas Q4_K.
- Requiere ~128 GB de memoria unificada o un esquema de paginación desde NVMe; no es viable en GPU de consumo ni en HDD.
- La plantilla de chat KV del GGUF convertido no se parsea en minja: hay que pasar `--chat-template chatml` de forma explícita o usar `--no-jinja`.
- Bug conocido del build: solo se respeta la última bandera `--override-tensor`, por lo que todos los overrides deben ir en una sola bandera separada por comas.
- La plantilla original de DeepSeek tiene kwargs de modo thinking; la model card no detalla la compatibilidad con dichos kwargs en este GGUF.
- Las respuestas tienden a ser concisas; se recomienda usar un system prompt para guiar la verbosidad.
- Idiomas limitados a inglés, ruso y código; no se declara soporte de castellano ni de otros idiomas.
- Licencia `deepseek-v4.1-license` (etiqueta "other"): las condiciones para uso comercial no están detalladas en la información proporcionada y deben consultarse en el enlace a la licencia del modelo base.
- Repositorio de comunidad sin descargas ni likes en el momento de los metadatos (0/0), sin garantías de mantenimiento.
- La cuantización puede introducir artefactos o alucinaciones en dominios no representados en la importancia matrix (wiki, código, chat, razonamiento, ruso).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/naualex2023/DeepSeek-V4.1-Flash-1214-DIY-UD-IQ1_S
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE
- Importance matrix del repositorio: `imatrix_v2.gguf` (archivo incluido en el propio repo)
- llama.cpp: https://github.com/ggml-org/llama.cpp (no referenciado explícitamente en la ficha; proyectos del ecosistema)
- unsloth (metodología UD y referencia Q2_K_XL): no se incluye URL en la informacion disponible

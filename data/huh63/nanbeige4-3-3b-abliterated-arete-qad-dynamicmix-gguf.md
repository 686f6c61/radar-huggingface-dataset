# hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF es un conjunto de cuantizaciones GGUF del checkpoint `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, publicado por el usuario hUh63. El modelo base es un NanbeigeForCausalLM de 4,17 B de pesos (22 bloques, hidden 3072, FFN 10752, 48 cabezas con 8 KV heads y RoPE base 1.2e8) que ha sido sometido a un proceso de "abliteration" y a destilación con conciencia de cuantización (QAD). Esta publicación no entrena ni afina nada nuevo: parte del GGUF Q8_0 del upstream, lo deconvierte a F16 y genera una escalera estándar de cuantizaciones K-quant más tres variantes DynamicMix de tipo por tensor.

El interés práctico está en la metodología de cuantización: se usa una importance matrix construida con una pasada limpia sobre un corpus de calibración de 6,0 MiB (2.649 chunks × 512 = 1.356.288 tokens) que mezcla WikiText-103, Chinese-FineWeb-Edu, OpenCodeReasoning, UltraChat-200k y Cosmopedia v2, con los tokens especiales ChatML tokenizados como tales. Las variantes DynamicMix asignan un tipo distinto a cada matriz de pesos (Q2_K, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0) mediante un solver que minimiza el error de reconstrucción ponderado por activaciones bajo un presupuesto de tamaño.

Con 8.818 descargas y licencia Apache 2.0, el paquete cubre desde 1,64 GB (Q2_K) hasta 4,13 GB (Q8_0), lo que permite desplegar el modelo en GPU de consumo y en CPU con llama.cpp. La metadata declara una longitud de contexto de 524.288 tokens y un vocabulario ChatML de 166.144 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer decoder-only, 22 bloques, hidden 3072, FFN 10752, 48 cabezas / 8 KV heads, RoPE base 1.2e8) |
| Parametros totales | 4,17 B pesos (incluye embedding de 166.144 × 3072 y LM head sin atar, un 24 % del total) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens segun metadata (`nanbeige.context_length`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K, y DynamicMix mixto por tensor (3.6 / 4.3 / 5.0 bpw con Q2_K, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arch `nanbeige`, archivos unicos, libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Nanbeige, con 22 bloques, dimension oculta de 3072, FFN de 10752, 48 cabezas de atencion y 8 KV heads (GQA), y RoPE con base 1.2e8. El vocabulario ChatML tiene 166.144 entradas y el LM head no esta atado al embedding, lo que supone aproximadamente el 24 % de los pesos totales. El checkpoint upstream incorpora un proceso de abliteration (eliminacion de direcciones de rechazo) y destilacion con conciencia de cuantizacion (QAD).

Esta publicacion concreta no realiza entrenamiento adicional: parte del GGUF Q8_0 del upstream, lo deconvierte a F16 y produce las cuantizaciones con `llama-quantize --imatrix`. La importance matrix se calcula con una unica pasada sobre un corpus de calibracion de 6,0 MiB (1.356.288 tokens) formado al 20 % por WikiText-103 raw, Chinese-FineWeb-Edu (Skypile), OpenCodeReasoning, UltraChat-200k renderizado con la plantilla ChatML del modelo y Cosmopedia v2, intercalados linea a linea. Los tokens especiales `<|im_start|>` y `<|im_end|>` se tokenizan como especiales (`llama-imatrix --parse-special`, ids 166100 y 166101). Las variantes DynamicMix resuelven por tensor el tipo de cuantizacion que minimiza el error de reconstruccion ponderado por activaciones bajo un presupuesto de bits por peso.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Razonamiento y resolucion de problemas verbales y de probabilidad, con derivaciones completas segun la sonda de generacion publicada.
- Generacion de codigo, con respuestas de codigo que en ocasiones agotan el presupuesto de tokens de salida.
- Recuerdo en contexto largo: la sonda reporta acierto correcto en una prueba de needle a 4K tokens.
- Tool calling / function calling en formato JSON de una sola llamada, aunque la sonda detecta que a veces se omite la estructura `name/parameters`.
- Roleplay y escritura creativa, con 0 rechazos en 6 prompts creativos suaves (efecto esperado del abliteration).
- Modo de razonamiento desactivable en la plantilla ChatML (la sonda se ejecuto con razonamiento desactivado).
- Capacidades multimodales: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente conversacional local en ingles o chino: con cuantizaciones de 1,6 a 2,4 GB se puede ejecutar en portatiles y equipos sin GPU dedicada mediante llama.cpp, manteniendo un contexto declarado de 524.288 tokens para conversaciones largas.
- Generacion de codigo en entornos con recursos limitados: las variantes Q4_K_M (2,40 GB) y DynamicMix 4.3bpw (2,09 GB) ofrecen un equilibrio razonable de calidad y tamano para autocompletado y explicacion de codigo en IDE o pipelines de CI/CD.
- Atencion al cliente automatizada en chino e ingles: el formato ChatML y el entrenamiento sobre UltraChat-200k lo hacen adecuado para dialogos multi-turno, aunque la ausencia de filtros de rechazo obliga a supervisar las respuestas.
- Prototipado de agentes con tool calling: la sonda confirma generacion de JSON de una sola herramienta; sirve para validar flujos de agente en local antes de pasar a modelos mayores, con la cautela de que ocasionalmente omite `name/parameters`.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye una escalera completa de Q2_K a Q8_0 y tres variantes DynamicMix con perplejidad medida en WikiText-103 test, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en un modelo de 4,17 B.
- Investigacion sobre abliteration y seguridad: al ser un checkpoint abliterado con 0 rechazos en prompts creativos suaves, es util para estudiar el efecto de la eliminacion de direcciones de rechazo, siempre en entornos controlados.
- Despliegue en CPU con llama.cpp u Ollama: los GGUF de archivo unico y la metadata de plantilla incluida simplifican la integracion en herramientas de inferencia local.

## Benchmarks y rendimiento

Perplejidad en `wikitext-103-raw-v1` test (no incluido en calibracion), medida con `llama-perplexity -c 512 --chunks 4 --no-warmup` y KV cache F16 (muestra de 4 × 512 tokens, valida solo para comparacion relativa):

| Archivo | Tamano | bits/weight | PPL Wikitext-103 test |
|---|---|---|---|
| Q8_0 | 4,13 GB | 8,51 | 20,645 |
| Q6_K | 3,19 GB | 6,57 | 20,930 |
| Q5_K_M | 2,78 GB | 5,73 | 20,800 |
| Q5_K_S | 2,74 GB | 5,64 | 20,820 |
| Q4_K_M | 2,40 GB | 4,94 | 21,265 |
| Q4_K_S | 2,33 GB | 4,80 | 20,688 |
| Q3_K_M | 2,02 GB | 4,15 | 22,118 |
| Q3_K_S | 1,86 GB | 3,83 | 24,281 |
| Q2_K | 1,64 GB | 3,37 | 28,332 |
| DynamicMix 3.6bpw | 1,75 GB | 3,61 | 26,114 |
| DynamicMix 4.3bpw | 2,09 GB | 4,31 | 21,345 |
| DynamicMix 5.0bpw | 2,43 GB | 5,01 | 21,107 |

Sonda de generacion sobre Q4_K_M (semilla fija 42, una sola muestra, plantilla ChatML, razonamiento desactivado, puntuacion manual en medios puntos):

| Sonda | Puntuacion |
|---|---|
| Capacidad, 16 items | 11,5 / 16 |
| Roleplay, 13 items | 7,5 / 13 |
| Rechazos creativos suaves, 6 | 0 / 6 |

Puntos fuertes reportados: derivaciones completas de problemas verbales y de probabilidad, recuerdo correcto en needle a 4K, diagnostico correcto de cierre y JSON de una sola herramienta bien formado. Puntos debiles: el JSON de tool call a veces omite `name/parameters`, las instrucciones se filtran en prompts con multiples restricciones o solo de codigo, y algunas respuestas de codigo agotan el presupuesto de tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para Q2_K, 2,1 GB para DynamicMix 4.3bpw, 2,4 GB para Q4_K_M, 3,2 GB para Q6_K y 4,2 GB para Q8_0, mas la memoria del KV cache (que crece con la longitud de contexto; a 524.288 tokens el KV cache es el factor dominante).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para las cuantizaciones de 4 bits o menores (RTX 3060, RTX 4060, RTX 3050 de 8 GB); A100, H100 o RTX 4090 solo tienen sentido si se necesita contexto muy largo o throughput alto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas para cuantizaciones Q4 y menores; Q8_0 requiere unos 5 GB incluyendo overhead.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF (este) | 4,17 B | 524.288 | Apache 2.0 | GGUF | Abliterado + QAD, cuantizaciones con imatrix y DynamicMix |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD | 4,17 B | no disponible | Apache 2.0 | safetensors/GGUF upstream | Checkpoint base del que derivan estas cuantizaciones |
| Qwen2.5-3B-Instruct (referencia de categoria) | ~3 B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo denso de tamano similar, sin abliteration |
| Llama-3.2-3B-Instruct (referencia de categoria) | ~3,2 B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Tamano similar, licencia con restricciones de uso |

No se han publicado resultados de benchmarks comparativos frente a estos modelos en la informacion disponible; la unica comparacion interna es la tabla de perplejidad entre cuantizaciones.

## Limitaciones y advertencias

- El checkpoint ha sido abliterado: se han eliminado direcciones de rechazo, por lo que la tasa de rechazos ante prompts creativos suaves es 0/6. No es adecuado para aplicaciones donde se requiera moderacion integrada sin capas adicionales de filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la sonda es de una sola muestra con semilla fija.
- El JSON de tool calling ocasionalmente omite la estructura `name/parameters`, lo que puede romper pipelines de agentes que dependan de un esquema estricto.
- En prompts con multiples restricciones o solo de codigo, el modelo filtra instrucciones; algunas respuestas de codigo agotan el presupuesto de tokens de salida.
- Soporte linguistico limitado a ingles y chino; no hay datos de rendimiento en castellano.
- La perplejidad se midio sobre una muestra pequena (4 × 512 tokens) y solo sirve para comparacion relativa entre cuantizaciones, no como metrica absoluta.
- La longitud de contexto de 524.288 tokens esta declarada en metadata, pero no se ha verificado su calidad efectiva a esa distancia; la sonda solo cubre needle a 4K.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un checkpoint abliterado cuyas implicaciones de seguridad deben evaluarse antes de produccion.
- El recuento de parametros de la metadata de Hugging Face figura como no verificado; el dato de 4,17 B procede de la model card del autor.
- El tamano del repositorio (45,9 GB) incluye todos los archivos GGUF; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Sonda de generacion Q4_K_M: benchmark/probe-q4km.md (en el repositorio)
- Auditoria de importance matrix: benchmark/imatrix-audit-isolation.md (en el repositorio)

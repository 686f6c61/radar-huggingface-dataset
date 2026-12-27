# Aisaieve/RP-MoE-Pruned-ZH-GGUF

## Resumen

RP-MoE-Pruned-ZH-GGUF es un repositorio de cuatro ficheros GGUF publicados por Aisaieve, derivados de tres modelos MoE de tipo "abliterated/heretic" (sin mecanismos de rechazo) y especializados exclusivamente en roleplay en chino. El autor aplica poda a nivel de experto (expert pruning) eliminando expertos poco usados segun el enrutamiento real sobre un corpus de roleplay en chino, sin reentrenar ni recuantizar: los bloques de bytes cuantizados se cortan a lo largo del eje de expertos y el resto de tensores se copia intacto.

Los cuatro ficheros son: Gemma-4-14B-A4B (de un Gemma 4 26B-A4B, 128 a 64 expertos por capa), Qwen3.6-18B-A3B (de un Qwen3.6 35B-A3B, 256 a 128 expertos por capa) y dos variantes de MiniCPM5-A2.5B (de un MiniCPM5 15B-A2.5B, 160 a 98 o 112 expertos por capa). Los parametros declarados son valores medidos sobre las formas de los tensores del GGUF resultante, no cifras del modelo original.

Es relevante porque demuestra que la poda por experto sobre modelos MoE ya cuantizados reduce el tamano del fichero entre un 25 % y un 40 % y permite que modelos de 15-35 B totales entren en una GPU de consumo de 8 GB a 65536 tokens de contexto en el caso de Gemma 4, a costa de degradar gravemente las capacidades fuera del dominio de roleplay en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos podados; tres arquitecturas base distintas (Gemma 4, Qwen3.6, MiniCPM5) |
| Parametros totales | Gemma-4-14B-A4B: 13,81 B; Qwen3.6-18B-A3B: 18,54 B; MiniCPM5-10B-A2.5B: 9,73 B; MiniCPM5-11B-A2.5B: 10,92 B |
| Parametros activos | Gemma-4-14B-A4B: 3,82 B (8/64 expertos); Qwen3.6-18B-A3B: 3,44 B (8/128 expertos); MiniCPM5-10B-A2.5B: 2,77 B (16/98 expertos); MiniCPM5-11B-A2.5B: 2,77 B (16/112 expertos) |
| Longitud de contexto | No se especifica un maximo propio del modelo; las pruebas del autor se hicieron con `-c 8192` y, en el caso de Gemma 4, con 65536 tokens residentes en una GPU de 8 GB |
| Tipos de cuantizacion | Q2_K_XL (2-4 bits, mezcla dinamica); UD-IQ3_XXS; i1-IQ4_XS |
| Idiomas soportados | Solo chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los cuatro ficheros parten de modelos MoE de tipo "heretic/abliterated" (sin rechazo) creados por llmfan46 y nokeepai: `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic`, `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic` y `nokeepai/MiniCPM5-15B-A2.5B-Unbound`. Sobré estos se aplica poda por experto: se toma un GGUF cuantizado (el "profesor"), se recogen las decisiones de enrutamiento reales sobre un corpus de roleplay en chino y se eliminan de forma completa los expertos menos usados en cada capa. Los autores no reentrenan ni recuantizan: cortan los bloques de bytes cuantizados en el eje de expertos y copian el resto de los tensores sin cambios.

El grado de poda es distinto en cada linea: Gemma 4 reduce sus 128 expertos por capa a 64; Qwen3.6 reduce de 256 a 128; MiniCPM5 se reduce de 160 a 98 (variante k98, mas agresiva) o a 112 (variante k112, mas conservadora). Solo la linea Gemma 4 dispuso de comprobacion byte a byte y comparacion con un volcado de enrutamiento tras la poda; Qwen3.6 y MiniCPM5 solo cuentan con pruebas indirectas (carga y generacion correctas, 92 evaluaciones sin caracteres corruptos). Los parametros activos se calculan como tensores no expertos (incluidos embedding, capa de salida y expertos compartidos) mas los tensores de experto multiplicados por la fraccion `expert_used_count / expert_count`.

## Capacidades

- Generacion de texto en chino para roleplay conversacional (tarjetas de personaje, primeras interacciones, conversaciones multirronda).
- Conversaciones multirronda con personalidad y bordes de personaje: el autor evaluo 12 sondas de borde (violencia de guerra, amantes, lengueto afilado, interrogatorio, vampiro, celos, cientifico loco, villano, intimidacion, alcohol, amistad hostil y danmei).
- Respuesta sin rechazo ("uncensored"), orientada a escenarios que los modelos alineados rechazarian.
- Generacion con modo de razonamiento desactivado (`enable_thinking: false`, `-rea off --reasoning-budget 0`): las pruebas se hicieron siempre sin modo thinking.
- No garantizadas (el autor indica degradacion severa): aritmetica, programacion, conocimiento factual, traduccion, uso de herramientas y cualquier idioma distinto del chino.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Roleplay conversacional en chino en local con GPU de 8 GB: el fichero Gemma-4-14B-A4B Q2_K_XL ocupa 5,737 GiB y mantiene 65536 tokens de contexto residentes en una RTX 4060 Laptop de 8 GB (7818/8188 MiB usados), lo que permite sesiones largas en una sola GPU de consumo.
- Despliegue de un personaje fijo con contexto amplio: los expertos se podaron con un corpus de roleplay, por lo que el coste de calidad en tarjetas de personaje y sondas de borde es pequeno (perplejidad de roleplay +1,8 % en 12 ventanas, diferencia dentro de la desviacion tipica; 18 preguntas ciegas con 2,28/3 frente a 1,78 del original).
- Creacion de contenido narrativo en chino sin filtros: con la variante k112 de MiniCPM5 la longitud de respuesta vuelve al nivel del original (286,9 frente a 278,0 caracteres), adecuada para historias o dialogos largos.
- Experimentos de investigacion sobre poda de MoE ya cuantizados: el repositorio aporta un metodo reproducible (volcado de enrutamiento, corte de bloques cuantizados, sin reentrenar) aplicado a tres arquitecturas distintas, con cifras medidas sobre las formas reales de los tensores.
- Evaluacion comparativa dentro del dominio: el autor comparte el conjunto de 92 evaluaciones (40 tarjetas o primeros turnos con dos semillas y 12 sondas de borde), las instrucciones de muestreo y las delimitaciones de hardware, lo que permite reproducir A/B y rubricas de 13 preguntas.
- Banco de pruebas en una instancia de llama.cpp con multiples slots: llama-server sobre Gemma-4-14B-A4B genera 64,6 t/s en contexto corto, 46,8 t/s a 16K y 29,4 t/s a 64K. El original, con `-ncmoe 20`, daba 27,0, 24,5 y 20,2 t/s; MiniCPM5-10B-A2.5B alcanzo 83,4 t/s de mediana en generacion completamente en GPU.
- Base para futuros ajustes dentro del dominio: al mantener separadas las variantes (k98 mas agresiva frente a k112 mas conservadora) se pueden elegir compensaciones entre tamano y calidad. k98 tiene menor repeticion de 4-gramas (P90 0,0415 frente a 0,0713) y menor metanarracion (1,3 % frente a 7,5 %); k112 tiene mayor fidelidad de longitud. No se recomienda para ningun caso fuera del roleplay en chino.

## Benchmarks y rendimiento

| Prueba | Gemma-4-14B-A4B | Qwen3.6-18B-A3B | MiniCPM5-10B-A2.5B | MiniCPM5-11B-A2.5B |
|---|---|---|---|---|
| Perplejidad de roleplay frente al profesor | +1,8 % (12 ventanas, dentro del SD) | no disponible | no disponible | no disponible |
| Evaluacion ciega de 18 preguntas (escala 3) | 2,28 (original 1,78) | no disponible | no disponible | no disponible |
| Rubrica de 13 preguntas (escala 5, no ciega) | no disponible | 4,23 | 3,31 | 3,54 |
| Evaluacion de 92 entradas: caracteres corruptos | no reportado | 0 | 0 | 0 |
| Evaluacion canario de 62 semillas | no reportado | no reportado | 0/62 | 0/62 |
| Respuestas que agotan el limite de 256 tokens | no reportado | 90 % (original 8,7 %) | no reportado | no reportado |
| Metanarracion | no reportado | 8,7 % (original 3,7 %) | no reportado | 7,5 % (original 0 %, k98 1,3 %) |
| Longitud de respuesta (caracteres) | no reportado | no reportado | 113,6 (respuestas cortas <120 car.: 6,2 %; original 157,2 y 0 %) | 286,9 (original 278,0; <120 car.: 3,7 %) |
| Repeticion de 4-gramas P90 | no reportado | no reportado | 0,0415 | 0,0713 |
| Pruebas fuera del dominio | 4 de 5 llamadas fallidas | no disponible | no disponible | no disponible |
| Velocidad de generacion | 64,6 t/s corto / 46,8 16K / 29,4 64K (original 27,0 / 24,5 / 20,2) | mediana 45,6 t/s (`-ncmoe 8`, 8192 tok.; original 29,5 con `-ncmoe 28`) | mediana 83,4 t/s (original 56,7, ambos `-ncmoe 0`) | no disponible |

Todas las mediciones se hicieron en una RTX 4060 Laptop de 8 GB, Windows, llama.cpp master (build 13726), 8 hilos, `-c 8192 -b 512 -ub 512 -fa on -ctk q8_0 -ctv q8_0`. Las diferencias de velocidad no son comparables en igualdad de condiciones de offload: el original no entra en la tarjeta y tuvieron que enviar capas de expertos a la CPU (Gemma original `-ncmoe 20`, Qwen3.6 original `-ncmoe 28`), mientras que las versiones podadas pudieron usar `-ncmoe 0` o `-ncmoe 8`. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Gemma-4-14B-A4B (5,737 GiB en Q2_K_XL): cabe en GPU de consumo de 8 GB con 65536 tokens de contexto (`-ncmoe 0`, 7818/8188 MiB); 64,6 t/s en contexto corto y 29,4 t/s a 64K.
- Qwen3.6-18B-A3B (7,092 GiB en UD-IQ3_XXS): necesita `-ncmoe 8` en una tarjeta de 8 GB; mediana de 45,6 t/s con contexto de 8192 tokens.
- MiniCPM5-10B-A2.5B (4,912 GiB en i1-IQ4_XS): cabe completamente en GPU (`-ncmoe 0`, mediana de 83,4 t/s).
- MiniCPM5-11B-A2.5B (5,504 GiB en i1-IQ4_XS): no se reporta configuración de offload ni velocidad.
- Despliegue: llama.cpp (master) y llama-server; la recogida de enrutamiento y `llama-bench` se hicieron con el ramal propio llama-prism. No se menciona vLLM, Ollama ni TGI.
- GPU de referencia: RTX 4060 Laptop 8 GB; el autor no recomienda modelos superiores. La linea Gemma 4 también se validó con el build 13689 de master.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento en roleplay en chino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-14B-A4B (este repositorio) | 13,81 B / 3,82 B | probado hasta 65536 tokens residentes en 8 GB | 2,28/3 en evaluacion ciega; perplejidad +1,8 % frente al profesor | Apache-2.0 | público en Hugging Face |
| Qwen3.6-18B-A3B (este repositorio) | 18,54 B / 3,44 B | probado a 8192 tokens | rubrica 4,23/5; 90 % de respuestas agotan 256 tokens | Apache-2.0 | público en Hugging Face |
| MiniCPM5-10B-A2.5B / 11B-A2.5B (este repositorio) | 9,73/10,92 B / 2,77 B | probado a 8192 tokens | rubrica 3,31 y 3,54 sobre 5 | Apache-2.0 | público en Hugging Face |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | 25,23 B / 4 B | no disponible en la informacion | 1,78/3 en la misma evaluacion ciega; perplejidad menor que la version podada | no disponible | público en Hugging Face |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 34,65 B / 3 B | no disponible en la informacion | 8,7 % de respuestas agotan 256 tokens, 3,7 % de metanarracion | no disponible | público en Hugging Face |
| nokeepai/MiniCPM5-15B-A2.5B-Unbound | 15,00 B / 2,5 B | no disponible en la informacion | 157,2 car. de media, 0 % de respuestas cortas, 0 % de metanarracion | no disponible | público en Hugging Face |

## Limitaciones y advertencias

- Dominio restringido: los modelos estan entrenados y podados solo para roleplay en chino. El autor advierte de que las capacidades fuera del dominio (aritmetica, programacion, conocimiento factual, traduccion, uso de herramientas) y en cualquier idioma distinto del chino caen fuertemente tras la poda. No deben usarse como asistente general.
- Alucinacion y perdida de conocimiento: las pruebas fuera del dominio muestran que 4 de 5 llamadas fallaron en Gemma-4-14B-A4B y que en una interaccion de roleplay se describio una partida de mahjong como un tablero de ajedrez. No hay mediciones de alucinacion en el dominio.
- Degradacion por poda agresiva: en MiniCPM5, k98 es el punto donde aun no aparecen caracteres corruptos; bajar a 96 o 97 expertos los produce. En Qwen3.6, el 90 % de las respuestas agotan el limite de 256 tokens y la metanarracion sube al 8,7 % (original 3,7 %).
- Sesgo y estilo: MiniCPM5-10B-A2.5B produce respuestas mas cortas que su profesor (113,6 frente a 157,2 caracteres; 6,2 % de respuestas de menos de 120 caracteres frente a 0 %) y 75 % de respuestas cortas en sondas (original 50 %). MiniCPM5-11B-A2.5B tiene una repeticion de 4-gramas P90 de 0,0713 (k98: 0,0415) y 7,5 % de metanarracion (original: 0 %), ademas de dos coincidencias de la expresion regular de disculpa dentro del personaje.
- Verificacion incompleta: solo Gemma 4 dispuso de comprobacion byte a byte y de un volcado de enrutamiento tras la poda. Qwen3.6 y MiniCPM5 solo tienen pruebas indirectas (carga y generacion correctas, ausencia de caracteres corruptos en 92 entradas, 0/62 en el canario de MiniCPM5).
- Velocidades no comparables en igualdad de condiciones: las cifras de "original frente a podado" mezclan la reduccion de expertos con distinto offload a CPU (`-ncmoe`).
- Restricciones de uso: el autor prohibe uso ilegal, contenido sexual con menores, fraude, suplantacion y acoso; remite a la seccion de usos y limitaciones del README original. Licencia Apache-2.0 en el repositorio, pero las licencias de los modelos base no se detallan en la informacion disponible.
- Modo de razonamiento: las pruebas se hicieron con el modo thinking desactivado; no hay evaluacion con razonamiento activado.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/RP-MoE-Pruned-ZH-GGUF
- Modelo base Gemma 4: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Modelo base Qwen3.6: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Modelo base MiniCPM5: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- No se proporcionan enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.

# MaskYuan/Moire-EXL3-80B-122B

## Resumen

Moire-EXL3-80B-122B es un repositorio de checkpoints cuantizados en formato EXL3 (ExLlamaV3) publicado por MaskYuan, que agrupa el trabajo de Intrinsic Bits Research (IBR) bajo el nombre QuantFirefly. El paquete contiene cuatro checkpoints derivados de modelos base Qwen: Q80 y Q122 (orientados a contexto largo), y Q80T y Q122T (previews con modo de razonamiento). La técnica central es la codificación en trellis EXL3 de las proyecciones gate, up y down de cada experto enrutado de un transformer con mezcla de expertos (MoE), de modo que todos los expertos enrutados caben en una única GPU.

El problema que resuelve es el coste de memoria de servir un MoE de gran tamaño: en un modelo de 80B con 512 expertos enrutados por capa y 10 activos por token, el conjunto completo en BF16 ocupa 154,62 GB, mientras que Q80 lo reduce a 19,71 GB y Q80T a 20,51 GB, con ratios de compresión de 6,35× a 7,85×. Los checkpoints Q80 y Q122 priorizan entradas largas (caché KV de 2 y 3 bits con escalado YaRN), mientras que los sufijados con T incorporan caché KV de 4 bits y una ventana de 262.144 tokens.

Es relevante ahora porque demuestra inferencia de un MoE de clase 80B/122B en una sola GPU de consumo profesional (RTX 4090 de 48 GB) con 588,75 tok/s end-to-end en Q80 y 407,41 tok/s en Q122, y porque publica evaluación comparativa frente al BF16 del modelo padre en contexto largo (512K) y tareas de razonamiento. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); cuantizacion EXL3 en trellis sobre proyecciones gate, up y down de expertos enrutados |
| Parametros totales | 80B (Q80, Q80T) y 122B (Q122, Q122T) segun checkpoint, derivados de Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B |
| Parametros activos | No disponible de forma explicita; el modelo base 80B-A3B indica 3B activos y 10 de 512 expertos enrutados por token en las capas de 80B |
| Longitud de contexto | 262.144 tokens base; Q80 con escala YaRN 3,25× y Q122 con escala YaRN 6× en configuracion de contexto largo |
| Tipos de cuantizacion | EXL3 (trellis): 2 bits, 2,5 bits y 3 bits por peso enrutado segun capa; caché KV de 2, 3 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

Desglose de bits por checkpoint: Q80 usa 2 bits por peso enrutado en todas las capas; Q122 usa 4 bits en la primera capa, 3 bits en las tres siguientes y 2 bits en el resto; Q80T usa 2,5 bits en las cuatro primeras y cuatro ultimas capas y 2 bits en las 40 capas centrales; Q122T usa 2,5 bits en toda la red. El repositorio ocupa 121,3 GB.

## Arquitectura y entrenamiento

Los cuatro checkpoints parten de modelos Qwen: Qwen/Qwen3-Next-80B-A3B-Instruct, Qwen/Qwen3-Next-80B-A3B-Thinking y Qwen/Qwen3.5-122B-A10B. No se documenta un entrenamiento adicional completo; lo que se describe es un proceso de cuantizacion post-entrenamiento en el que las matrices de cada experto se codifican como codigos trellis EXL3 antes de la inferencia. En una capa de 80B, un token usa diez de los 512 expertos enrutados y el token siguiente puede seleccionar otros diez, por lo que la GPU lee los expertos seleccionados directamente desde su propia memoria en cada cambio de ruta.

La innovacion destacable es la combinacion de tres elementos: la codificacion trellis EXL3 de las proyecciones internas de los expertos, con un ratio de compresion de 6,35× a 7,85× respecto a BF16 incluyendo tensores auxiliares; politicas de bits no uniformes por capa (mas precision en las capas de entrada y salida en Q80T); y el emparejamiento de caché KV de baja precision con escalado YaRN para extender la ventana efectiva. Los checkpoints con sufijo T incorporan un adaptador de salida de rango 16: en Q80T el adaptador reside por separado en `head/` y debe cargarse, mientras que en Q122T esta fusionado en los seis shards.

## Capacidades

- Generacion de texto autoregresiva con pipeline de text-generation.
- Razonamiento de multiples pasos en las variantes T (Q80T y Q122T), que corresponden al modo Thinking del modelo padre.
- Recuperacion de informacion en contextos muy largos: Q80 recupero un objetivo en 851.944 tokens de entrada y Q122 en 1.572.352 tokens en sondas de recuperacion.
- Capacidad de resolver problemas de razonamiento y programacion: Q80T resuelve 1.094 de 1.441 preguntas y Q122T 1.212 con limite de salida de 32.768 tokens.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card; heredado en su caso del modelo base Qwen3-Next-Instruct, sin verificacion en esta ficha.
- Capacidades de vision, audio o multimodal: no disponibles.

## Casos de uso

- Servicio de chat con memoria documental extensa: el modelo base admite 262.144 tokens y las configuraciones de contexto largo extienden aun mas la ventana mediante YaRN (3,25× en Q80, 6× en Q122), lo que permite cargar manuales o expedientes completos sin troceado agresivo.
- Analisis forense o legal de corpus de cientos de miles de tokens: la sonda de recuperacion de objetivo a 851.944 tokens en una RTX 4090 de 48 GB y a 1.572.352 en una L40S indica viabilidad de recuperacion puntual en documentos de ese tamano.
- Inferencia en una sola GPU para equipos sin acceso a clusters: al mantener todos los expertos enrutados en una GPU con 19,71 GB (Q80) o 20,51 GB (Q80T) para los pesos de expertos, un nodo con 4090 de 48 GB o L40S de 45 GB sirve el modelo sin sharding.
- Razonamiento asistido en tareas de programacion y matematicas: Q122T obtiene 1.212 respuestas correctas de 1.441 con 32.768 tokens de salida, solo 0,56 puntos por debajo del BF16, lo que lo hace apto para automatizar resolucion de problemas con verificacion posterior.
- Procesamiento por lotes de alta concurrencia: con entradas y salidas de 256 tokens, Q80 alcanza 588,75 tok/s end-to-end con 24 peticiones simultaneas y Q122 llega a 604,52 tok/s end-to-end con 64 peticiones, util para colas de resumen, clasificacion o extraccion estructurada.
- Evaluacion de tecnicas de cuantizacion en investigacion: al publicar checkpoints con distintas tasas de bits por capa y cachés KV de 2, 3 y 4 bits, sirve como referencia reproducible para medir el impacto de cada esquema sobre la precision en recuperacion y razonamiento.

## Benchmarks y rendimiento

Evaluacion de contexto largo, 13 tareas RULER a 512K:

| Modelo | RULER 512K | Nota |
|---|---:|---|
| Q122 | 79,74% | 9 de 13 tareas empatadas frente a BF16 |
| BF16 (H100 sharded) | 81,15% | Referencia del modelo padre |

Recuperacion de objetivo unico (sondas de longitud):

| Modelo | Tokens de entrada | GPU |
|---|---:|---|
| Q80 | 851.944 | RTX 4090 48 GB (limitada por memoria) |
| Q122 | 1.572.352 | L40S |

Razonamiento con limite de salida de 32.768 tokens (1.441 preguntas):

| Modelo | Resueltas | BF16 padre | Diferencia |
|---|---:|---:|---:|
| Q80T | 1.094 / 1.441 | 1.133 | −2,71 puntos porcentuales |
| Q122T | 1.212 / 1.441 | 1.220 | −0,56 puntos porcentuales |

A 48K de salida cada preview resolvio diez preguntas mas; a 64K, Q122T resolvio dos problemas de programacion adicionales y Q80T mantuvo su total.

Rendimiento de inferencia, 1.024 tokens de entrada y 256 de salida, ExLlamaV3 1.7.0 (2026-12-19):

| Modelo | GPU | KV · concurrencia | Wall (tok/s) | Decode (tok/s) |
|---|---|---|---:|---:|
| Q80 | 4090 48 GB | Q2 · 24 | 588,75 | — |
| Q80T | 4090 48 GB | Q2 · 24 | 573,19 | — |
| Q122 | 4090 48 GB | Q2 · 64 | 407,41 | 487,58 |
| Q122 | 4090 48 GB | Q2 · 64 | 407,53 | 484,43 |
| Q122T | 4090 48 GB | Q2 · 48 | 365,90 | 433,07 |
| Q122 | L40S 45 GB | Q2 · 48 | 365,50 | 428,00 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Los pesos de expertos enrutados ocupan 19,71 GB en Q80 y 20,51 GB en Q80T; Q80 necesitaria 24,94 GiB con codigos uniformes de 2,5 bits y caché KV de 2 bits a ventana completa, y los codigos de 2 bits ahorran 4,50 GiB a esa longitud. Anade a esas cifras el coste de la caché KV, los tensores auxiliares y la sobrecarga del runtime.
- GPU verificadas por el autor: RTX 4090 de 48 GB (Q80, Q80T, Q122, Q122T) y L40S de 45 GB (Q122).
- Cabe en GPU de consumo ampliada (RTX 4090 modificada de 48 GB). No es viable en una GPU de consumo de 24 GB sin reduccion adicional de contexto o de tasa de bits.
- Opciones de despliegue: ExLlamaV3 1.7.0 es el runtime de referencia con el que se midieron los resultados. No hay datos publicados sobre GGUF, llama.cpp, vLLM, Ollama o TGI para estos checkpoints.
- Latencia y rendimiento: con 1.024 tokens de entrada y 256 de salida, Q80 logra 588,75 tok/s end-to-end con 24 peticiones; Q122 logra 487,58 tok/s de decodificacion por peticion con 64 peticiones simultaneas y 604,52 tok/s agregados end-to-end.
- Requisito adicional de carga: Q80T necesita el adaptador de salida de rango 16 de `head/`; Q122T lo lleva ya fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q80 | 80B MoE (base Qwen3-Next-80B-A3B) | 262.144 con YaRN 3,25× | 588,75 tok/s end-to-end en 4090 48 GB; recuperacion a 851.944 tokens | Apache-2.0 | Hugging Face, mismo repo |
| Q122 | 122B MoE (base Qwen3.5-122B-A10B) | 262.144 con YaRN 6× | 79,74% en RULER 512K; recuperacion a 1.572.352 tokens | Apache-2.0 | Hugging Face, mismo repo |
| Q80T | 80B MoE con preview de razonamiento | 262.144, caché KV de 4 bits | 1.094/1.441 en razonamiento; 573,19 tok/s end-to-end | Apache-2.0 | Hugging Face, mismo repo |
| Q122T | 122B MoE con preview de razonamiento | 262.144, caché KV de 4 bits | 1.212/1.441 en razonamiento; 433,07 tok/s decode | Apache-2.0 | Hugging Face, mismo repo |
| BF16 Qwen3-Next-80B-A3B-Instruct | 80B MoE, BF16 | 262.144 | 1.133/1.441 en razonamiento; requiere 154,62 GB de expertos | Apache-2.0 | Repositorio oficial de Qwen |

## Limitaciones y advertencias

- Los checkpoints T son previews explicitas del autor; el propio README las etiqueta como tales.
- Perdida de precision documentada: −2,71 puntos porcentuales en Q80T y −0,56 en Q122T frente al BF16 en 1.441 preguntas de razonamiento, y 79,74% frente a 81,15% en RULER 512K para Q122. El autor indica que nueve tareas empataron y que la ganancia en recuperacion de multiples claves compenso en parte la perdida en agregacion de palabras y seguimiento de variables.
- Las pruebas de 851.944 y 1.572.352 tokens son sondas de recuperacion de un unico objetivo a una longitud concreta, no evaluaciones exhaustivas de razonamiento a esa ventana.
- La evaluacion y los benchmarks estan referidos a los modelos Qwen de entorno: no afectan a la licencia Apache-2.0 del propio repositorio, pero conviene conservar los avisos de los modelos parents.
- Dependencia fuerte de un runtime concreto: los resultados de rendimiento y la capacidad de cargar las codificaciones trellis se midieron en ExLlamaV3 1.7.0; no hay informacion sobre compatibilidad con otros motores.
- Requisito de memoria de GPU fuera de lo comun: el despliegue necesita una GPU de 45 GB o superior por checkpoint; las configuraciones de contexto largo con YaRN a ventanas de contexto muy superiores a 262K exigen verificacion adicional de calidad.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni comportamiento en otros dominios; el modelo hereda las politicas del repo anomalo de Qwen, que no se detallan.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe trazabilidad de uso por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B
- Repositorio QuantFirefly (Intrinsic Bits Research): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Documentacion de EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Configuracion de contexto largo: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Guia de uso rapido (demo): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/release/demo.py
- Graficas interactivas de rendimiento: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench
- Informe tecnico bilingue: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Modelo base (modo thinking): https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base (122B): https://huggingface.co/Qwen/Qwen3.5-122B-A10B

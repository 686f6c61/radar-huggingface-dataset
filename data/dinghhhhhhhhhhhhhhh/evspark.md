# dinghhhhhhhhhhhhhhh/EvSpark

## Resumen

EvSpark es un conjunto de checkpoints de *drafters* para decodificación especulativa sin pérdida sobre modelos de lenguaje de ADN de la familia Evo2 (7B, 20B y 40B), desarrollado por Hao Ding y colaboradores (repositorio de Hugging Face `dinghhhhhhhhhhhhhhh/EvSpark`). No es un modelo de lenguaje de ADN autónomo: cada drafter propone un bloque de bases y el modelo objetivo Evo2 lo verifica, restaurando el estado de las tres familias de capas de la arquitectura híbrida StripedHyena2 (convolucional, recurrente y de atención) en la posición aceptada sin necesidad de reproducir la secuencia desde el principio. En aritmética exacta, el muestreo preserva la distribución de salida de Evo2.

El interés de EvSpark reside en que la decodificación especulativa clásica asume un transformer puro con caché KV; en modelos híbridos como Evo2, el rollback del estado recurrente y convolucional es el cuello de botella. EvSpark resuelve ese rollback mediante *state-slice rollback* y consigue aceleraciones de entre 2,18× y 3,27× según el tamaño del objetivo y el conjunto de prompts, con una ventana de contexto de hasta 262k tokens. Los drafters se destilan *offline* a partir de estados ocultos congelados de Evo2, de modo que el modelo objetivo nunca se reentrena.

La relevancia actual es doble: por un lado, permite acelerar la inferencia de modelos genómicos de miles de millones de parámetros en hardware de consumo (el drafter de 7B se entrenó y evaluó en una RTX 4090); por otro, demuestra que la decodificación especulativa sin pérdida es viable más allá de los transformers densos, lo que abre la puerta a su aplicación en arquitecturas híbridas SSM/atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de una sola capa de inyección (single-layer injection) sobre Evo2 StripedHyena2 (híbrida convolucional + recurrente + atención); `d_model=1024` |
| Parametros totales | No disponible de forma explícita; los nombres de checkpoint indican presupuestos de destilación de 30M, 80M, 150M y similares. El repo ocupa 2,4 GB en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262k tokens en el objetivo Evo2 7B (medido en los experimentos del paper) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de dominio: secuencias de ADN, alfabeto de bases) |
| Licencia | MIT (checkpoints y código); los pesos y el runtime de Evo2/Vortex siguen sus licencias upstream |
| Formato de pesos | PyTorch `.pt` autocontenido (embedding congelado, cabeza de Markov, cabeza de confianza y metadatos) |

## Arquitectura y entrenamiento

EvSpark es un mecanismo de decodificación especulativa compuesto por un drafter pequeño y el verificador Evo2. El drafter es una única capa de inyección situada en un bloque concreto del objetivo (bloque 27 en Evo2 7B, bloque 20 en 20B, bloque 45 en 40B), con `d_model=1024`. Se destila *offline* a partir de estados ocultos congelados del modelo objetivo, que no se fine-tunea en ningún momento. Cada checkpoint es autocontenido e incluye el embedding congelado, una cabeza de Markov para proponer bases, una cabeza de confianza para decidir la longitud del borrador y metadatos. Los presupuestos de destilación documentados son de 10M, 30M, 80M y 150M de tokens, con semillas múltiples en el caso del 7B (s1/s2) y del 40B (b1/b2/b3).

La innovación técnica principal es el *state-slice rollback*: tras la verificación del bloque propuesto, EvSpark restaura el estado convolucional, el recurrente y el de atención en la posición aceptada sin reproducir la secuencia. Esto es lo que permite aplicar decodificación especulativa a una arquitectura híbrida como StripedHyena2, donde la caché KV no es el único estado relevante. Cada checkpoint admite longitudes de borrador en tiempo de decodificación hasta la longitud de borrador con la que fue entrenado; los borradores más cortos usan el prefijo causal correspondiente y no requieren reentrenamiento. En decodificación voraz (greedy) no se observaron divergencias no empatadas frente a Evo2 nativo en 48 prompts y seis checkpoints, lo que respalda la propiedad de sin pérdida.

## Capacidades

- Decodificación especulativa sin pérdida sobre Evo2 7B, 20B y 40B: preserva la distribución de salida del modelo objetivo en aritmética exacta.
- Generación de secuencias de ADN con borradores de longitud variable controlados por una cabeza de confianza.
- Verificación por bloques con rollback de estado híbrido (convolucional, recurrente y de atención) sin *replay*.
- Compatibilidad con decodificación voraz y con muestreo (por ejemplo, `T=1.0`, `top_k=4` en el ejemplo de la model card).
- Soporte de contexto largo: hasta 262k tokens en Evo2 7B, con aceleraciones medidas de 1,84× a 2,43× en *E. coli* y *B. subtilis*.
- No es un modelo de propósito general: no tiene capacidades de chat, tool calling, agentes, visión ni audio. Su dominio es exclusivamente genómico.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Generación de secuencias genómicas a gran escala: el drafter acelera la generación de 1.024 tokens por prompt entre 2,18× y 3,27× según el tamaño del objetivo, lo que reduce el coste de barridos masivos de secuencias sintéticas en estudios de genómica comparada.
- Diseño de ADN regulatorio: en el benchmark de diseño de ADN regulatorio del paper, EvSpark logra una aceleración mediana de extremo a extremo de 1,57× sobre una línea base nativa por lotes calibrada, útil en bucles de optimización iterativa de secuencias.
- Análisis de contextos largos (hasta 262k tokens): para genomas bacterianos completos o regiones extensas, la aceleración de 1,84× a 2,43× permite puntuar o generar secuencias largas sin degradar la distribución de Evo2.
- Evaluación de variantes y mutagenesis in silico: al preservar exactamente la distribución del modelo objetivo, los resultados de puntuación de variantes son idénticos a los de Evo2 nativo, por lo que el drafter se puede insertar en pipelines existentes sin recalibrar.
- Servicio de inferencia genómica en producción: con Evo2 7B y el drafter `L27_g12_150M`, el sistema cabe en una RTX 4090 con flash-attn, lo que permite desplegar generación de ADN acelerada en hardware de consumo.
- Investigación sobre decodificación especulativa en arquitecturas híbridas: los checkpoints sirven como referencia reproducible para estudiar rollback de estado en modelos SSM/atención, con semillas y hashes SHA-256 publicados.
- Destilación de bajo presupuesto: el checkpoint `L27_g12_30M` se entrenó con aproximadamente 1,06 GPU-horas en una RTX 4090 y mantiene 2,82× de aceleración en los 43 prompts reales, adecuado para equipos con recursos limitados.

## Benchmarks y rendimiento

Aceleración media sobre decodificación nativa de secuencia única para 1.024 tokens generados por prompt. El conjunto completo añade cinco controles sintéticos a los 43 prompts de secuencias reales.

| Objetivo Evo2 y drafter | 43 prompts reales | 48 prompts | Configuración |
|---|---:|---:|---|
| 7B, `L27_g12_150M` | 2,96× | 3,27× | RTX 4090, flash-attn, 3 semillas |
| 7B, `L27_g12_30M` | 2,82× | 3,15× | ~1,06 GPU-horas de destilación en una RTX 4090 |
| 20B, `phase3_20b_L20_g12_b1/b2` | 2,18× / 2,22× | 2,53× / 2,51× | H20, SDPA, 1 semilla |
| 40B, `phase3_40b_L45_g12_b1/b2/b3` | 2,44× / 2,46× / 2,42× | 2,72× / 2,78× / 2,72× | H20, SDPA, 1 semilla |

Otros resultados reportados: a 262k tokens de contexto, las aceleraciones de Evo2 7B van de 1,97× a 2,43× en *E. coli* y de 1,84× a 2,05× en *B. subtilis*. En el benchmark de diseño de ADN regulatorio, la aceleración mediana de extremo a extremo sobre una línea base nativa por lotes calibrada es de 1,57×. En decodificación voraz no hubo divergencias no empatadas frente a Evo2 nativo en 48 prompts y seis checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El drafter es pequeño (`d_model=1024`, presupuestos de 30M–150M), pero el consumo dominante es el del modelo objetivo Evo2 (7B, 20B o 40B) más el estado híbrido.
- GPU recomendadas: RTX 4090 para Evo2 7B con flash-attn (configuración usada en los experimentos); H20 de 96 GB para Evo2 20B y 40B con SDPA.
- Cabe en GPU de consumo: sí, para el objetivo 7B en una RTX 4090. Los objetivos 20B y 40B requieren la ruta oficial de Transformer-Engine y se midieron en una H20 de 96 GB; la model card indica que no hay ruta oficial en Ada para 20B/40B.
- Opciones de despliegue: motor EvSpark (repositorio GitHub `dhnihaoya/EvSpark`) con verificación por bloques y rollback de estado Hyena/atención; requiere Evo2 y su runtime. Los objetivos 20B/40B necesitan la ruta oficial de Transformer-Engine. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de latencia o tokens por segundo; solo factores de aceleración relativos a Evo2 nativo (ver tabla de benchmarks).

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros drafters de decodificación especulativa para modelos genómicos. La comparación más cercana es frente a la decodificación nativa de Evo2 (línea base de 1×), sobre la que EvSpark reporta entre 2,18× y 3,27× de aceleración. Como referencia de categoría:

| Sistema | Tipo | Contexto | Aceleración | Licencia |
|---|---|---|---|---|
| EvSpark + Evo2 7B | Drafter especulativo sobre híbrido | 262k tokens | 2,96× (43 prompts reales) | MIT (checkpoints y código) |
| EvSpark + Evo2 20B | Drafter especulativo sobre híbrido | No disponible | 2,18×–2,22× | MIT |
| EvSpark + Evo2 40B | Drafter especulativo sobre híbrido | No disponible | 2,42×–2,46× | MIT |
| Evo2 nativo (7B/20B/40B) | Modelo objetivo | 262k tokens (7B) | 1× (línea base) | Licencia upstream de Evo2/Vortex |

## Limitaciones y advertencias

- No es un modelo autónomo: los archivos son drafters y requieren Evo2 más el motor EvSpark para funcionar. No se pueden cargar como un modelo de lenguaje de ADN independiente.
- Los objetivos 20B y 40B necesitan la ruta oficial de Transformer-Engine de Evo2; la model card indica que no hay ruta oficial en GPU Ada para esos tamaños, lo que restringe el despliegue a hardware como la H20.
- La garantía de sin pérdida se establece en aritmética exacta; en precisión reducida o con kernels no deterministas puede haber desviaciones no documentadas.
- La decodificación voraz se validó sin divergencias no empatadas en 48 prompts y seis checkpoints; no se reporta una validación equivalente exhaustiva para muestreo estocástico más allá de la propiedad teórica.
- Los checkpoints solo admiten longitudes de borrador hasta la longitud de entrenamiento; borradores más largos no están soportados sin reentrenamiento.
- Sesgos conocidos: no disponibles. Al ser un modelo de dominio genómico, no aplican sesgos lingüísticos, pero tampoco se documenta evaluación de sesgos en secuencias.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo hereda el comportamiento generativo de Evo2, por lo que las secuencias generadas deben validarse biológicamente.
- Restricciones de licencia: los checkpoints y el código son MIT, pero los pesos y el runtime de Evo2/Vortex siguen sus licencias upstream, que deben revisarse antes de uso comercial.
- El repositorio tiene un tamaño de 2,4 GB y solo 29 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.
- No se documentan tipos de cuantización ni formatos GGUF, por lo que el despliegue en entornos sin PyTorch no está cubierto.

## Enlaces

- Hugging Face: https://huggingface.co/dinghhhhhhhhhhhhhhh/EvSpark
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.09.02.749017
- DOI: https://doi.org/10.64898/2026.09.02.749017
- GitHub: https://github.com/dhnihaoya/EvSpark
- ModelScope: https://www.modelscope.cn/models/dinghao1120/EvSpark
- Modelo base: https://huggingface.co/arcinstitute/evo2_7b

# CaptainArni/Qwen3.8-27B-unsloth-NVFP4-Basalt

## Resumen

Qwen3.8-27B-unsloth-NVFP4-Basalt es un fichero de modelo único en formato Basalt (`.basalt`, versión 2) construido por el usuario CaptainArni a partir de la cuantización mixta NVFP4 + FP8 que Unsloth publicó de Qwen/Qwen3.8-27B. No se trata de un modelo nuevo: es un reempaquetado optimizado para el motor de inferencia Basalt, que incluye el modelo de texto, la capa MTP, el drafter DFlash 2 de z-lab, la torre de visión, el tokenizador y la plantilla de chat en un solo contenedor de 23,5 GiB.

El modelo base Qwen3.8-27B es un transformer multimodal de 27.000 millones de parámetros con arquitectura híbrida (capas GDN y de atención clásica), pensado para tareas de texto e imagen-a-texto. La contribución de este fichero es la conversión de las 232 proyecciones FP8 del checkpoint de Unsloth a una única escala FP32 por matriz, de modo que los kernels densos de Basalt puedan leerlas, manteniendo los MLPs NVFP4 bit a bit y conservando la cabeza de salida con escala por fila.

Su relevancia práctica es doble: por un lado, es el pack Basalt con menor divergencia media respecto al modelo BF16 de los medidos por su autor (KLD 0,01995 frente a 0,02585 del pack QUASAR); por otro, sirve como caso de estudio de los compromisos entre fidelidad de cuantización, velocidad y comportamiento agéntico, ya que rinde peor que QUASAR en bucles multi-turno con herramientas pese a estar más cerca del BF16 por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GDN y de atención, multimodal (texto + visión), con capa MTP y drafter DFlash 2 |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; en RTX 5090 con `--kv int8` arranca a 192.000 en una ranura; con `--kv nvfp4` alcanza 262.144 en una ranura y 160.000 en dos |
| Tipos de cuantizacion | NVFP4 en MLPs de capas 0-55; FP8 E4M3 con escala FP32 única por matriz en 232 proyecciones; Q8_0 en proyecciones BF16 de MTP y drafter; cabeza de salida FP8 E4M3 con escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, formato versión 2); modelo base en safetensors NVFP4/FP8 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27.000 millones de parámetros con mezcla de capas GDN (gated delta network) y capas de atención clásica, más una torre de visión que habilita la modalidad image-text-to-text. Incluye una capa MTP (multi-token prediction) y un drafter DFlash 2 de decodificación especulativa por bloques, ambos integrados en el fichero Basalt y activos por defecto al servir el modelo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

La innovación técnica de este fichero está en la conversión de cuantización: Unsloth almacena las 144 proyecciones GDN y las 64 de atención, los MLPs de las capas 56-63 y la cabeza de salida en FP8 E4M3 con una escala BF16 por fila de salida; Basalt, en cambio, lee FP8 con una sola escala por matriz. El autor redondeó esas 232 proyecciones a una escala FP32 por matriz (amax/448, cada valor al código E4M3 más cercano) y conservó la cabeza de salida con escala por fila en FP32, que es exacta. También sustituyó el `tokenizer.json` del checkpoint por el de Qwen/Qwen3.8-27B porque la regla de pre-tokenización antigua era rechazada por Basalt, y descartó las escalas KV FP8 del checkpoint para que Basalt elija su propio formato KV. Se construyó y midió una variante Q8_0 de esas 232 proyecciones: es algo más fiel al BF16 (KLD medio 0,01785) pero lee prompts un tercio más despacio y decodifica un 10-15 % más lento, por lo que se descartó.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 262.144 tokens.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Decodificación especulativa con el drafter DFlash 2, activa por defecto, que acelera la generación en cargas conversacionales y estructuradas.
- Predicción multi-token mediante la capa MTP integrada.
- Servido de APIs compatibles con OpenAI y Anthropic en el puerto 8080 por defecto a través de `basalt serve`.
- Soporte de plantilla de chat de Unsloth y tokenizador de Qwen/Qwen3.8-27B (vocabulario, merges y tokens especiales idénticos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: el autor lo evalúa en un bucle agéntico real con herramientas, aunque con resultados inferiores al pack QUASAR (ver sección de benchmarks).

## Casos de uso

- Chat conversacional de un solo turno o de pocos turnos: el fichero está pensado explícitamente para calidad de chat y single-turn, donde su KLD de 0,01995 frente al BF16 ofrece la mayor fidelidad de los packs Basalt medidos.
- Asistente con documentos largos: con `--kv int8` en una RTX 5090 arranca a 192.000 tokens de contexto, suficiente para analizar repositorios, contratos o informes extensos en una sola pasada.
- Procesamiento de imágenes con descripción textual: la torre de visión integrada permite clasificar, resumir o extraer información de capturas, diagramas y documentos escaneados.
- Generación de texto estructurado (JSON, YAML, tablas): el drafter DFlash 2 alcanza un 86 % de aceptación en modo estructurado y 691 tok/s de decodificación, lo que lo hace adecuado para pipelines de extracción de datos.
- Prototipado de agentes en local sobre GPU Blackwell: el servidor expone APIs compatibles con OpenAI y Anthropic, de modo que se puede conectar a frameworks existentes sin adaptadores; conviene validar antes el comportamiento en bucles multi-turno, donde este pack rindió por debajo de QUASAR.
- Redacción y resumen de prosa: con 168 tok/s de decodificación en prosa y 38 % de aceptación del drafter, es viable para generación de borradores y resúmenes de longitud media en una estación de trabajo.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la fidelidad KLD frente al comportamiento agéntico, ya que el autor publica el desglose completo de KLD, perplejidad y aceptación del drafter.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5090 a 460 W, Windows, Basalt v0.6.0 (`23d0d815`), `basalt-bench --seed 1 -- --kv int8`, con las tres variantes en la misma sesión. La puerta KLD es wikitext-2, 100 fragmentos de 512 tokens, contra una base BF16 de Qwen3.8-27B (PPL base 6,7411).

| Metrica | Este fichero | Forma Q8_0 | QUASAR 27B |
|---|---:|---:|---:|
| KLD medio vs BF16 | 0,01995 | 0,01785 | 0,02585 |
| KLD p99 | 0,184 | 0,162 | 0,252 |
| Mismo top-1 | 94,00 % | 94,27 % | 92,89 % |
| Perplejidad (base 6,7411) | 6,856 | 6,826 | 6,826 |
| Prefill 16k / 64k (tok/s) | 11.657 / 8.780 | 7.782 / 6.366 | 13.972 / 9.998 |
| Decode conv / struct / prose (tok/s) | 207 / 691 / 168 | 189 / 600 / 143 | 249 / 768 / 187 |
| Aceptación drafter conv / struct / prose | 37 / 86 / 38 % | 42 / 88 / 30 % | 42 / 86 / 34 % |
| Memoria en tarjeta | 19,8 GiB | 20,4 GiB | 16,0 GiB |

Comparación emparejada sobre los 100 fragmentos frente a QUASAR: KLD −0,0059 (intervalo del 95 %: −0,0071 a −0,0047) y top-1 +1,1 puntos (+0,8 a +1,4); la perplejidad no es separable de la de QUASAR. Como referencia, los GGUF de Unsloth contra la misma base en llama.cpp dan KLD medio de 0,0057 (UD-Q4_K_XL) y 0,0023 (UD-Q5_K_XL); parte de la diferencia se atribuye a las activaciones de 4 bits de Basalt al leer el prompt.

En bucle agéntico (leer una skill, elegir como máximo tres tarjetas de referencia de un índice y escribir una respuesta JSON), 12 ejecuciones por agente de código, con thinking desactivado:

| Pack | Agente A | Agente B | Total |
|---|---|---|---|
| Este fichero | 8/12 (2 desbocados, 1 sobrerelación, 1 sin respuesta) | 3/12 (9 sobrerelaciones) | 11/24 |
| QUASAR 27B (control) | 8/12 (4 sobrerelaciones) | 10/12 (1 sobrerelación, 1 desbocado) | 18/24 |

Con el agente B, este fichero abrió entre cuatro y seis tarjetas frente al límite de tres en 9 de 12 ejecuciones (p de Fisher = 0,012 frente al control), aunque respondió igualmente; agrupado, la diferencia es 11/24 frente a 18/24 (p = 0,075).

## Requisitos de hardware

- GPU exclusivamente Blackwell (sm_120): el motor Basalt solo funciona en estas tarjetas. No hay soporte para Ampere, Ada ni arquitecturas anteriores.
- VRAM en tarjeta: 19,8 GiB para el fichero, más 2,4 GiB de embedding BF16 en RAM fijada (page-locked). El fichero en disco ocupa 25.243.146.320 bytes (23,5 GiB).
- RTX 5090 (32 GB): configuración de referencia del autor. Con 1 GiB de `vram-reserve-mib` y `--kv int8`, una ranura arranca a 192.000 tokens de contexto; 224.000 no cabe (el chequeo de arranque de Basalt lo rechazó por 473 MiB). Con `--kv nvfp4` caben 262.144 tokens en una ranura y 160.000 en dos.
- Otras GPU Blackwell de 32 GB o más: no hay datos publicados de rendimiento; el autor solo documenta la RTX 5090.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve`), que expone APIs compatibles con OpenAI y Anthropic en el puerto 8080. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario de ese motor.
- Compilación: se requiere una build de Basalt con el modelo `qwen35`; el fichero no necesita cambios en el motor.
- Latencia y throughput medidos: prefill de 11.657 tok/s a 16k y 8.780 tok/s a 64k; decodificación de 207 tok/s en conversación, 691 tok/s en estructurado y 168 tok/s en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio vs BF16 | Memoria en tarjeta | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este fichero (Basalt) | 27B | 192k con int8 en RTX 5090 | 0,01995 | 19,8 GiB | Apache 2.0 | Hugging Face, motor Basalt |
| QUASAR 27B (Basalt) | 27B | 262.144 con int8 en RTX 5090 | 0,02585 | 16,0 GiB | no disponible | Hugging Face, motor Basalt |
| Unsloth UD-Q4_K_XL (GGUF) | 27B | no disponible | 0,0057 | no disponible | Apache 2.0 (modelo base) | Hugging Face, llama.cpp |
| Unsloth UD-Q5_K_XL (GGUF) | 27B | no disponible | 0,0023 | no disponible | Apache 2.0 (modelo base) | Hugging Face, llama.cpp |

Frente a QUASAR, este pack gana en fidelidad (KLD 0,01995 frente a 0,02585) pero pierde en velocidad (prefill 11.657 frente a 13.972 tok/s a 16k; decodificación 207 frente a 249 tok/s en conversación), ocupa 3,8 GiB más y rinde peor en el bucle agéntico (11/24 frente a 18/24). Frente a los GGUF de Unsloth en llama.cpp, la fidelidad de Basalt es peor en KLD (0,01995 frente a 0,0057 y 0,0023), aunque la comparación no es directa porque los GGUF no usan activaciones de 4 bits.

## Limitaciones y advertencias

- Solo funciona en GPU Blackwell (sm_120) y con el motor Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso en infraestructura existente.
- El contexto máximo práctico en una RTX 5090 con `--kv int8` es de 192.000 tokens, no los 262.144 del modelo base; para el contexto completo hay que usar `--kv nvfp4`, con una ranura a 262.144 o dos a 160.000.
- Rendimiento agéntico deficiente: en el bucle multi-turno evaluado abrió más tarjetas de referencia de las permitidas en 9 de 12 ejecuciones con el agente B (p = 0,012), y en total resolvió 11/24 frente a 18/24 de QUASAR. El autor recomienda este pack para chat y single-turn, no para agentes.
- Mayor huella de memoria que QUASAR (19,8 frente a 16,0 GiB), lo que reduce el espacio disponible para KV cache y contexto.
- Fidelidad al BF16 inferior a la de los GGUF Q4/Q5 de Unsloth en términos de KLD, en parte por las activaciones de 4 bits al leer prompts.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para este fichero ni para el modelo base en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no documenta restricciones adicionales del drafter DFlash 2 ni de la torre de visión más allá de la licencia del conjunto.
- El tokenizador se sustituyó por el de Qwen/Qwen3.8-27B; aunque el autor afirma que vocabulario, merges y tokens son idénticos, conviene verificar la paridad en producción.
- Fichero creado y actualizado el 29 de noviembre de 2026, con 144 descargas y 0 likes: ecosistema muy reducido y poca validación independiente.

## Enlaces

- Fichero en Hugging Face: https://huggingface.co/CaptainArni/Qwen3.8-27B-unsloth-NVFP4-Basalt
- Modelo base de la cuantización: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Basalt: https://github.com/jesdga95/basalt
- Guía de compilación de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/building.md
- Pack QUASAR de referencia: no disponible
- Variante sin censura del mismo autor: https://huggingface.co/CaptainArni/Qwen3.8-27B-Uncensored-Basalt

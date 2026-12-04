# HawkBearPig/Ergo-dspark-EXL3-4bit

## Resumen

Ergo DSpark EXL3 4-bit es una cuantización del modelo borrador (draft model) Amazon-FMR/Ergo-dspark, publicada por el usuario HawkBearPig. No es un modelo generativo autónomo: se trata de un modelo auxiliar de decodificación especulativa que propone los siguientes tokens para que el modelo objetivo Ergo los verifique en una sola pasada. Su función es acelerar la inferencia del modelo grande sin alterar el texto generado, ya que el modelo objetivo decide cada token final.

El modelo base Ergo-dspark tiene 3,24 mil millones de parámetros organizados en cinco capas decodificadoras de anchura 8.192. Esta versión reduce las capas a 4 bits por peso (y la proyección tap a 6 bits) en el formato EXL3 de exllamav3, comprimiendo el checkpoint de 6,48 GB en BF16 a 1,91 GB. El resultado es un paso de borrador más corto y, por tanto, una generación más rápida con idéntica salida token a token.

La relevancia de esta ficha es acotada: el pack está pensado para servirse junto a los packs Ergo EXL3 en infraestructura concreta (cuatro DGX Sparks con dgpp), y su utilidad se mide en latencia y tasa de aceptación de propuestas, no en calidad de texto. La licencia es la Amazon Ergo Open-Weights License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (modelo borrador de decodificación especulativa), 5 capas de anchura 8.192 |
| Parametros totales | 952.806.913 (según safetensors del repo); el modelo base declara 3,24 B, de los que 3,10 B están cuantizados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4 bits por peso en las capas; proyección tap a 6 bits; normas, cabeza de Markov y cabeza de confianza en BF16 |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (EXL3, codebook mul1, un único archivo) |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador de cinco capas con anchura 8.192, concebido como borrador para decodificación especulativa: propone bloques de tokens que el modelo objetivo Ergo verifica en una pasada. La cuantización EXL3 representa cada matriz como una cuádrupla (trellis int16, factores suh y svh en float16 y el marcador escalar mul1). Las matrices q, k y v se apilan en una sola qkv_proj porque comparten entrada, y la proyección fc tiene dimensiones 8.192 × 40.960 a 6 bits.

La calibración usó 42 secuencias de 1.024 tokens con código fuente, escritura técnica, prosa y sesiones de chat. Los estados del objetivo tras las capas 1, 16, 31, 46 y 61 provienen del pack Ergo 3.25 bpw tal como lo sirve dgpp, y la pasada de referencia del borrador ejecuta bloques de siete filas sobre ellos. La proyección tap y la primera capa se calibraron sobre el flujo BF16; cada capa posterior, sobre el flujo de las capas ya cuantizadas, de modo que cada capa absorbe el error de las anteriores. El pack mueve una potencia de dos del factor de entrada al de salida en diez matrices (listadas en exl3_input_shift de config.json) para mantener la precisión de entrada en half precision sin alterar la matriz.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa: propone bloques de hasta siete tokens que el modelo objetivo verifica.
- No genera texto de forma autónoma: requiere Ergo como modelo objetivo.
- Cabeza de Markov y cabeza de confianza en BF16 que informan la profundidad de verificación.
- Soporte de tool calling, agentes, visión o audio: no disponible (el modelo no expone estas capacidades por sí mismo).
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Variante con cabeza de salida propia sobre tokens de inglés y código (Ergo-dspark-EXL3-4bit-english-code) que acorta aún más el paso de borrador.

## Casos de uso

- Aceleración de inferencia de Ergo en producción: desplegar este pack como borrador en un fichero de despliegue de dgpp (campo dflash_model) reduce el paso de borrador de 7,5 ms a 6,1 ms y eleva el throughput de 39,9 a 40,7 tokens/s con un solo request en prompt de código, sin cambiar el texto generado.
- Servicio de chat de baja latencia: con respuestas de chat, el pack pasa de 36,9 a 37,9 tokens/s a un request, manteniendo idéntica salida token a token, lo que lo hace adecuado para asistentes conversacionales servidos sobre Ergo.
- Despliegue multiusuario en clúster: con cuatro requests concurrentes alcanza 64,5 tokens/s frente a 63,2 del checkpoint BF16, útil en clústeres de cuatro DGX Sparks que ya sirven los packs Ergo EXL3.
- Generación de código asistida: la tasa de aceptación de propuestas es máxima en código fuente (3,36 propuestas aceptadas por bloque, 98,6 % de acuerdo en la primera propuesta), por lo que encaja en pipelines de autocompletado y generación de código sobre Ergo.
- Reducción de huella de memoria en nodos: al ocupar 1,91 GB frente a 6,48 GB del BF16, permite reservar más VRAM para el modelo objetivo o para lotes mayores en cada nodo.
- Evaluación de decodificación especulativa: sirve como referencia para medir tasas de aceptación y latencia de borradores cuantizados frente a BF16 en un mismo despliegue.

## Benchmarks y rendimiento

Datos de la model card. La tabla de precisión mide propuestas aceptadas por bloque de siete y acuerdo con el borrador BF16, sobre 10.240 tokens no vistos en calibración:

| Texto | Bloques | Aceptadas, borrador BF16 | Aceptadas, este pack | Acuerdo 1.ª propuesta | Acuerdo 7.ª |
|---|---:|---:|---:|---:|---:|
| Todo el texto | 10.160 | 2,31 | 2,30 | 97,2 % | 86,6 % |
| Sesiones de chat | 1.016 | 3,09 | 3,09 | 95,9 % | 83,1 % |
| Código fuente | 4.064 | 3,36 | 3,36 | 98,6 % | 90,0 % |
| Escritura técnica | 3.048 | 1,18 | 1,17 | 96,2 % | 82,9 % |
| Prosa | 2.032 | 1,50 | 1,49 | 96,4 % | 87,4 % |

Rendimiento medido en cuatro DGX Sparks con el pack Ergo 3.25 bpw, filas K y V en FP8 y profundidad de verificación según la confianza del borrador:

| Métrica | BF16, FP8 al cargar | Este pack | Cabeza inglés y código |
|---|---:|---:|---:|
| Paso de borrador, un request | 7,5 ms | 6,1 ms | 4,3 ms |
| Tokens/s, un request, prompt de código | 39,9 | 40,7 | 42,1 |
| Tokens/s, un request, respuesta de chat | 36,9 | 37,9 | 38,9 |
| Tokens/s, cuatro requests | 63,2 | 64,5 | 65,5 |

Ergo sin borrador: 25,5 tokens/s a un request y 46,5 a cuatro.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 1,91 GB en disco; la VRAM efectiva depende del modelo objetivo Ergo y del runtime, no disponible con precisión.
- GPU recomendadas: el rendimiento publicado se midió en cuatro DGX Sparks con dgpp; no hay datos para A100, H100 o RTX 4090.
- GPU de consumo: no disponible; el formato EXL3 requiere exllamav3 y no se documenta soporte en GPUs de consumo para este caso.
- Opciones de despliegue: dgpp (runtime de referencia, con el pack declarado como dflash_model y mtp_schedule activado); exllamav3 como cuantizador y formato; otros runtimes no disponibles.
- Latencia y throughput: paso de borrador de 6,1 ms a un request; 40,7 tokens/s en código y 37,9 en chat a un request; 64,5 tokens/s a cuatro requests (cifras del clúster de cuatro DGX Sparks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-dspark EXL3 4-bit (este) | 952,8 M en safetensors (base 3,24 B) | no disponible | Borrador cuantizado | Amazon Ergo Open-Weights | Hugging Face |
| Amazon-FMR/Ergo-dspark (BF16) | 3,24 B | no disponible | Borrador sin cuantizar | Amazon Ergo Open-Weights | Hugging Face |
| Ergo-dspark EXL3 4-bit english-code | no disponible | no disponible | Borrador con cabeza inglés/código | Amazon Ergo Open-Weights | Hugging Face |

No se dispone de comparación con borradores de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no produce texto por sí solo y necesita Ergo como objetivo.
- Una entrada muy fuera del rango del texto de calibración puede desbordar la entrada half precision de un producto durante un bloque; Ergo rechaza las propuestas de ese bloque y el texto no se ve afectado.
- Las cifras de precisión provienen de un único conjunto de calibración.
- Idioma limitado al inglés.
- Licencia Amazon Ergo Open-Weights: revisar LICENSE.md antes de uso comercial; no es una licencia de código abierto estándar.
- Riesgo de alucinación: recae en el modelo objetivo, no en el borrador, ya que este no decide el texto final.
- Dependencia de herramientas concretas (exllamav3 y dgpp) y del ecosistema de packs Ergo; el soporte en otros runtimes no está documentado.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Variante con cabeza inglés y código: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit-english-code
- Packs Ergo EXL3: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Runtime dgpp: https://github.com/HawkBearPig/dgpp
- exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia: LICENSE.md (en el repositorio de Hugging Face)

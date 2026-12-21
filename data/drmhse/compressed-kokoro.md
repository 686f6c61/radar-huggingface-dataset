# drmhse/compressed-kokoro

## Resumen

Compressed Kokoro es una familia de decodificadores de voz (vocoders) destilados y podados a partir de Kokoro-82M, un modelo de texto a voz (TTS) de 81,8 millones de parametros. Lo publica el usuario drmhse bajo licencia Apache 2.0 y su proposito es reducir el coste computacional del decodificador de forma que la salida sea indistinguible o casi indistinguible de la de Kokoro, manteniendo intacta la parte de texto del modelo original.

La clave del diseno es que no se reentrena todo el modelo: se conservan el codificador ALBERT, el codificador de texto, el predictor de prosodia y las 28 voces en ingles de Kokoro, de modo que la pronunciacion, el ritmo y la prosodia son identicos a los del original. Solo se sustituye el decodificador de forma de onda, que concentra el 65 % de los parametros del modelo. Cada variante se obtiene por poda inicializada por importancia y posterior destilacion con excitacion compartida (sine y ruido aleatorio).

Se publican cuatro variantes con distintos compromisos entre tamano y velocidad: desde 59,3 M de parametros (73 % del original) con calidad practicamente identica hasta 44,0 M (54 %) con el decodificador 2,65 veces mas rapido pero con artefactos audibles en algunos sonidos sonoros. El modelo esta pensado para despliegues en los que el coste del vocoder es el cuello de botella (sintesis en tiempo real en CPU, GPU de consumo o servidores de alta concurrencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con codificador de texto ALBERT + predictor de prosodia + decodificador iSTFTNet (bloques AdaIN residuales y generador de forma de onda por iSTFT) |
| Parametros totales | 81,8 M (Kokoro-82M de referencia); variantes: 59,3 M (H512_G512), 46,8 M (H512_G256_S128-128), 45,2 M (H512_G256_S128-96), 44,0 M (H512_G256) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo TTS por fonemas) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | ingles (variantes de acento US y UK mediante el codigo de idioma de KPipeline) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (decoder.safetensors en float32, con weight norm plegada en pesos planos) + config.json |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, cuyo decodificador se compone de dos bloques: una pila de bloques residuales AdaIN de anchura 1024 y un generador de forma de onda iSTFTNet con dos etapas de sobremuestreo (256 y 128 canales) seguido de una STFT inversa. En las variantes publicadas, los nombres codifican las anchuras: `H` es la anchura AdaIN, `G` la entrada del generador y `S` las anchuras por etapa cuando difieren del valor por defecto `G/2, G/4`.

El proceso de compresion tiene dos fases. Primero se realiza una poda inicializada por importancia: se ordenan los canales por importancia de peso y se conservan de forma coherente en todos los tensores que los leen o escriben, de modo que cada estudiante arranca desde los canales mas fuertes de Kokoro. Despues se aplica destilacion con excitacion compartida: el generador se alimenta con una excitacion aleatoria de seno y ruido, y se destila frente al decodificador original sobre las mismas entradas (fonemas, duraciones, prosodia y excitacion). No se menciona uso de RLHF ni DPO.

Los pasos de entrenamiento varian por variante: 15k para `H512_G512` y `H512_G256_S128-128`, 5k para `H512_G256_S128-96` y 30k para `H512_G256`. Segun el autor, mas entrenamiento mejora la cercania a Kokoro (log-mel, SNR) pero no reduce la tasa de artefactos, que viene determinada por la anchura de la etapa final del generador.

## Capacidades

- Sintesis de voz en ingles (US y UK) a partir de texto, con 28 voces de Kokoro conservadas sin cambios.
- Pronunciacion, timing y prosodia identicos a Kokoro-82M, al conservarse intacta la parte de texto (ALBERT, codificador de texto y predictor de prosodia).
- Control de velocidad mediante el parametro `speed=` de `KPipeline`.
- Interoperabilidad directa con el paquete `kokoro` (version 0.9.4): `slim.load` construye el `KModel` oficial y sustituye el decodificador.
- Salida de audio a 24 kHz en formato float32.
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Sintesis de voz en tiempo real en CPU: las variantes con decodificador hasta 2,65 veces mas rapido permiten generar audio por debajo del tiempo real en equipos sin GPU, util para asistentes locales y lectura de pantalla.
- Servidores TTS de alta concurrencia: al reducir el coste del decodificador (que concentra el 65 % de los parametros), se puede atender mas peticiones simultaneas por GPU manteniendo la misma calidad de voz que Kokoro.
- Audiolibros y narracion larga: el modelo conserva las 28 voces y la prosodia de Kokoro, por lo que es adecuado para generar horas de narracion con consistencia de voz y sin reentrenamiento.
- Integracion en aplicaciones existentes con Kokoro: al ser un reemplazo directo del decodificador (`slim.load` + `KPipeline`), permite migrar sin cambiar el pipeline de texto ni las voces.
- Prototipado en GPU de consumo (por ejemplo, Apple M4 con MPS, donde se midieron las velocidades): util para desarrolladores que quieren TTS de calidad Kokoro en portatiles.
- Evaluacion comparativa de tecnicas de compresion de vocoders: el repositorio incluye informes por archivo en `results/` y muestras en `samples/`, lo que facilita reproducir los experimentos de poda y destilacion.
- Generacion de voces para videojuegos o interfaces conversacionales locales donde el presupuesto de computo es limitado y se prioriza la latencia del decodificador.

## Benchmarks y rendimiento

Conjunto de prueba: 112 frases de tres libros de dominio publico no usados en entrenamiento, 4 por voz para las 28 voces (13,9 minutos). Cada decodificador se compara con el de Kokoro sobre entradas identicas.

| Metrica | Kokoro | H512_G512 | H512_G256_S128-96 | H512_G256_S128-128 | H512_G256 |
|---|---:|---:|---:|---:|---:|
| Whisper small.en WER | 2,51 % | 2,43 % | 2,31 % | 2,39 % | 2,43 % |
| log-mel L1 vs Kokoro (menor mejor) | — | 0,157 | 0,269 | 0,222 | 0,274 |
| SNR de forma de onda vs Kokoro (mayor mejor) | — | 9,5 dB | 7,0 dB | 7,7 dB | 6,2 dB |
| Coseno de espectro a largo plazo (media / peor) | — | 0,9987 / 0,994 | 0,9964 / 0,984 | 0,9975 / 0,988 | 0,9954 / 0,982 |
| Tasa de artefactos en tramos sonoros (menor mejor) | — | 4,9 % | 8,1 % | 6,7 % | 20,7 % |
| Pasos de entrenamiento | — | 15k | 5k | 15k | 30k |
| Velocidad del decodificador (RTF relativo) | 1,00x | 1,02x | 1,74x | 1,39x | 2,65x |
| Tamano total del modelo | 81,8 M (100 %) | 59,3 M (73 %) | 45,2 M (55 %) | 46,8 M (57 %) | 44,0 M (54 %) |

Prueba de escucha ciega (pares con mismo volumen y orden aleatorio, incluyendo pares trampa de Kokoro contra si mismo):

| Comparacion | Prefiere Kokoro | "Igual" | Prefiere el decodificador reducido |
|---|---:|---:|---:|
| Kokoro vs H512_G512 (20 pares) | 1 | 18 | 1 |
| Kokoro vs H512_G256_S128-128 (12 pares) | 7 | 5 | 0 |
| H512_G512 vs H512_G256_S128-128 (8 pares) | — | 8 | — |

Las pruebas de escucha usaron checkpoints de 5.000 pasos; los pesos publicados estan entrenados a 15.000 pasos y son mas cercanos a Kokoro (log-mel de `H512_G512`: 0,179 a 0,157; `H512_G256_S128-128`: 0,245 a 0,222) con la misma tasa de artefactos. Los pares trampa se respondieron "igual" en 4 de 4 ocasiones. Las diferencias de WER (57-62 errores) estan dentro del ruido de una prueba de este tamano.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,5 GB y los pesos se publican en float32, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: no se especifican; las mediciones de velocidad se hicieron en Apple M4 con PyTorch MPS, batch 1.
- GPU de consumo: si, cabe en cualquier GPU de consumo actual e incluso en CPU, dado el tamano de 44-82 M de parametros.
- Opciones de despliegue: paquete `kokoro` 0.9.4 con `KPipeline` y `slim.load` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un vocoder de este tipo.
- Latencia y throughput: el decodificador de `H512_G256` es 2,65 veces mas rapido que el de Kokoro en M4 con MPS, batch 1; `H512_G256_S128-96` 1,74x; `H512_G256_S128-128` 1,39x; `H512_G512` 1,02x. No se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M (referencia) | 81,8 M | no aplica | WER 2,51 %; linea base de calidad | Apache 2.0 | Hugging Face (hexgrad/Kokoro-82M) |
| Compressed Kokoro H512_G512 | 59,3 M (73 %) | no aplica | Indistinguible de Kokoro en escucha ciega; WER 2,43 % | Apache 2.0 | Hugging Face (drmhse/compressed-kokoro) |
| Compressed Kokoro H512_G256_S128-96 | 45,2 M (55 %) | no aplica | Mejor equilibrio velocidad/calidad; 1,74x; sin prueba ciega | Apache 2.0 | Hugging Face (drmhse/compressed-kokoro) |
| Compressed Kokoro H512_G256 | 44,0 M (54 %) | no aplica | 2,65x; artefacto audible (20,7 % de tramos sonoros) | Apache 2.0 | Hugging Face (drmhse/compressed-kokoro) |

No se dispone de comparacion con otros vocoders o modelos TTS de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La variante `H512_G256` presenta un artefacto audible descrito como un silbido ronco tenue en algunos sonidos sonoros (20,7 % de tramos sonoros afectados en el conjunto de validacion).
- `H512_G256_S128-128` fue audiblemente algo inferior a Kokoro en la prueba ciega (perdio 7 de 12, no gano ninguna), aunque no se distingue de `H512_G512` en comparacion directa.
- `H512_G256_S128-96` no ha sido evaluada en prueba de escucha ciega.
- La tasa de artefactos no mejora con mas pasos de entrenamiento: esta fijada por la anchura de la etapa final del generador.
- Las pruebas de escucha se hicieron con checkpoints de 5.000 pasos, no con los pesos finales de 15.000 pasos.
- El conjunto de prueba es pequeno (112 frases, 13,9 minutos), por lo que las diferencias de WER no son estadisticamente concluyentes.
- No se publican datos de sesgos, riesgo de alucinacion (no aplica a un vocoder, pero si a la pronunciacion de texto fuera de dominio) ni comportamiento con entradas fuera del ingles.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero el modelo base Kokoro-82M tambien es Apache 2.0 y debe respetarse su licencia.
- Los pesos se distribuyen en float32 sin cuantizaciones oficiales; cualquier cuantizacion adicional es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmhse/compressed-kokoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Paper: https://huggingface.co/drmhse/compressed-kokoro/blob/main/paper.pdf
- Demo de escucha comparativa: https://drmhse.github.io/compressed-kokoro-listen/
- Repositorio de resultados y muestras: incluido en el propio repo de Hugging Face (`results/`, `samples/`, `assets/`)

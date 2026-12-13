# kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance

## Resumen

Inkling 2 Mini i8-u6e-dflash2-radiance es una cuantización en formato `.rad` del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario kr4ckhe4d para el motor de inferencia Radiance 2.9.0 sobre ROCm (GPU AMD). El paquete combina atención y cabeza de salida en int8 rotado, expertos enrutados en 6 bits (códigos trellis IQR) y el drafter especulativo incoai/Inkling-2-Mini-DFlash2 en 4 bits, además de la torre de visión en bf16. El resultado es un contenedor de 22,07 GB que se sitúa en calidad entre la versión 4-bit IQ4R-V4 y una build int8 completa.

El modelo base es un transformer con mezcla de expertos (MoE) y capacidades de imagen-texto, orientado a razonamiento, código y conversación multimodal. Esta ficha se centra en el artefacto cuantizado: su receta de conversión, su divergencia respecto a BF16, su rendimiento medido en hardware AMD y las instrucciones de despliegue con Radiance en Docker.

Es relevante ahora porque demuestra un flujo de cuantización mixta (int8 + 6-bit + drafter especulativo) sobre ROCm, con métricas de KLD y throughput publicadas, y porque ofrece una alternativa práctica para servir un modelo multimodal de ~20 GB en GPUs de consumo AMD de 16 GB mediante tensor parallelism de dos tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión; el artefacto incluye drafter especulativo DFlash2 |
| Parametros totales | no disponible (el repo ocupa 22,1 GB; el modelo base no publica el recuento en la informacion disponible) |
| Parametros activos | no disponible (MoE, pero sin cifra publicada) |
| Longitud de contexto | 200.000 tokens maximos en la conversion; 131.072 configurados en el ejemplo de despliegue |
| Tipos de cuantizacion | Atencion y cabeza de salida int8 rotado (Hadamard cada 128 de K, escala bf16 por 128 columnas); expertos enrutados 6-bit IQR (trellis, `codes=u6 tcq=16`, Hadamard); drafter 4-bit IQR con proyecciones MLP down en int8; torre de visión bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance 2.9.0) mas fichero `.recipe` con la receta de conversion |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) que incorpora una torre de visión, lo que le permite procesar entradas de imagen y texto. El artefacto aquí descrito no reentrena el modelo: aplica una receta de cuantización post-entrenamiento sobre los pesos publicados. La atención y la cabeza de salida se cuantizan a int8 mediante rotación de Hadamard sobre cada bloque de 128 elementos de K, con una escala bf16 por cada 128 columnas y búsqueda de escala con redondeo al más cercano. Los expertos enrutados pasan a 6 bits en formato IQR (códigos trellis, `codes=u6 tcq=16`, rotación de Hadamard) en forma GPTQ sin datos de calibración (Hessiano identidad); según la model card, los expertos originales del release son 4-bit NVFP4, por lo que 6 bits quedan cerca de esa precisión.

El drafter incoai/Inkling-2-Mini-DFlash2 se incluye a 4-bit IQR con las proyecciones MLP down en int8, siguiendo la receta IQ4R-V4. La torre de visión se añade en bf16 con `rad-convert --add-vision`. El error relativo declarado por `rad-convert` es del 0,63 % en las capas lineales int8, 2,2 % en los expertos y 7-10 % en el drafter. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` low, medium, high, con presupuestos de tokens de 2048, 8192 y 12288 respectivamente).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida en bf16.
- Decodificación especulativa con drafter DFlash2, que acelera la generación en función del tipo de texto.
- Generación de código y demostraciones matemáticas: la model card reporta velocidades de decodificación de 220-235 tok/s en código y una prueba matemática sobre una R9700.
- Servicio mediante API compatible con OpenAI en el puerto 8060, con soporte de texto e imágenes.
- Ventana de contexto larga: hasta 200.000 tokens en la conversión y 131.072 configurados en el ejemplo de despliegue.
- Multi-stream: el motor soporta 1, 2 y 4 secuencias concurrentes con throughput agregado medido.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta texto e imágenes y mantiene conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite adjuntar historiales largos o capturas de pantalla sin truncar.
- Generación de código en local sobre GPU AMD: con decodificación especulativa alcanza 220-235 tok/s en código sobre una R9700, adecuado para autocompletado o revisión de parches en un flujo de desarrollo sin depender de la nube.
- Razonamiento matemático y demostraciones: el modo de esfuerzo alto con presupuesto de 12.288 tokens permite cadenas de razonamiento largas; la model card cita una prueba matemática decodificada a 220-235 tok/s.
- Procesamiento de documentos con imágenes: al incluir torre de visión, puede extraer y razonar sobre diagramas, tablas escaneadas o capturas dentro de un pipeline de extracción de información.
- Servicio de inferencia multi-cliente: con `max-num-seqs: 4` y throughput agregado de hasta 416,5 tok/s en dos tarjetas, sirve varias sesiones concurrentes para equipos pequeños.
- Despliegue en estaciones de trabajo con dos GPUs AMD de consumo: el tensor parallelism permite repartir el modelo entre una RX 9070 XT (16 GB) y una R9700 (32 GB), con un consumo de 14,7 + 15,3 GB de VRAM.
- Evaluación comparativa de cuantizaciones: el fichero `.recipe` y las métricas de KLD publicadas permiten reproducir la conversión y comparar recetas sobre el mismo modelo base.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente a BF16 (ggml-org `Inkling-2-Mini-BF16.gguf` en llama.cpp), con 32 prompts de chat respondidos de forma greedy a `reasoning_effort` 0, teacher forcing sobre las respuestas, top-20 logprobs y 5.000 posiciones, sin drafter:

| Frente a BF16 | KLD media | Mediana | Percentil 99 | Mismo token top |
|---|---:|---:|---:|---:|
| Este fichero | 0,00272 ± 0,00010 | 0,00021 | 0,035 | 98,62 % |
| StillDeadcode/inkling-2-mini-iq4r-v4 | 0,00717 ± 0,00025 | 0,00075 | 0,084 | 97,50 % |
| llama.cpp unsloth UD-Q8_K_XL | 0,00135 ± 0,00006 | 0,00008 | 0,019 | 98,88 % |

Velocidad en Radeon AI PRO R9700 (32 GB) y RX 9070 XT (16 GB), contexto 128K, KV en bf16, kernels `libr4d`, greedy, `reasoning_effort` 0:

| Metrica | R9700 sin drafter | R9700 con DFlash2 | Dos tarjetas (tp 2) con DFlash2 |
|---|---:|---:|---:|
| Decode (tok/s) | 84,3 | 163,7 | 229,5 |
| Prefill ~2K / ~8K (tok/s) | 6.080 / 6.068 | 6.305 / 5.863 | 8.838 / 8.641 |
| Prefill ~32K / ~64K (tok/s) | 5.423 / 4.764 | 5.432 / 4.771 | 7.951 / 7.256 |
| Decode tras ~2K / ~32K / ~64K | 60,0 / 54,5 / 49,9 | 135,8 / 99,3 / 86,1 | 208,0 / 144,7 / 118,7 |
| 1 / 2 / 4 streams, total (tok/s) | 83,4 / 132,2 / 181,0 | 131,6 / 231,5 / 282,7 | 205,8 / 320,1 / 416,5 |
| VRAM | 31,5 GB | 31,5 GB | 14,7 + 15,3 GB |

Referencia en la misma R9700: llama.cpp UD-Q8_K_XL 62 tok/s; IQ4R-V4 199 tok/s. La ganancia del drafter depende del texto: en una tarjeta, código y una prueba matemática decodifican a 220-235 tok/s, mientras que una narración baja a 115-118 tok/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 31,5 GB en una sola tarjeta R9700 (32 GB) con contexto 128K y KV bf16; en configuración de dos tarjetas, 14,7 GB en la RX 9070 XT y 15,3 GB en la R9700.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) para una sola tarjeta; RX 9070 XT (16 GB) junto a una R9700 para tensor parallelism. No hay datos de funcionamiento en A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: cabe en una R9700 de 32 GB; en 16 GB solo mediante reparto entre dos tarjetas (tp 2), con la limitación de que la tarjeta pequeña fija el espacio de KV (unas 1,7 sesiones completas de 128K con una 16 GB junto a una 32 GB).
- Host: el contenedor bloquea aproximadamente 4,7 GiB de RAM del sistema; la torre de visión se coloca en RAM (`vision-tower-placement: ram`).
- Despliegue: exclusivamente mediante Radiance 2.9.0 (`stilldeadcode/radiance:2.9.0`) en Docker sobre ROCm, con los dispositivos `/dev/kfd` y `/dev/dri`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto `.rad`.
- Latencia y throughput: decode de 84,3 tok/s sin drafter y 163,7 tok/s con DFlash2 en una R9700; 229,5 tok/s en dos tarjetas; prefill entre 4.764 y 8.838 tok/s según longitud y configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media vs BF16) | Decode en R9700 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este fichero (i8 attention, u6 expertos, DFlash2) | no disponible | 200K en conversion, 131.072 configurado | 0,00272 | 163,7 tok/s con drafter | apache-2.0 | `.rad` |
| StillDeadcode/inkling-2-mini-iq4r-v4 | no disponible | no disponible | 0,00717 | 199 tok/s | apache-2.0 (heredada) | `.rad` |
| llama.cpp unsloth UD-Q8_K_XL | no disponible | no disponible | 0,00135 | 62 tok/s | no disponible | GGUF |

La comparativa se limita a variantes de cuantización del mismo modelo base, que es lo único documentado en la información disponible. No hay datos de modelos alternativos de otros autores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El artefacto está atado al motor Radiance 2.9.0 y a ROCm; no es un GGUF ni safetensors estándar, por lo que no se puede cargar directamente en llama.cpp, vLLM, Ollama o TGI.
- La cuantización de expertos usa GPTQ sin datos de calibración (Hessiano identidad), lo que puede degradar más la calidad en dominios alejados de la distribución de los prompts de evaluación.
- El error relativo del drafter es del 7-10 %, muy superior al de las capas lineales (0,63 %) y los expertos (2,2 %); la calidad de las propuestas especulativas puede afectar a la fidelidad en tareas de alta precisión.
- La evaluación de calidad se hizo con 32 prompts de chat, 5.000 posiciones y top-20 logprobs; es una muestra limitada y no cubre tareas multimodales ni de código de forma específica.
- El rendimiento del drafter es muy dependiente del texto (220-235 tok/s en código frente a 115-118 tok/s en narración), lo que hace difícil predecir el throughput en producción.
- En configuraciones de dos tarjetas, la de menor VRAM fija el espacio de KV, reduciendo el número de sesiones largas concurrentes.
- No se dispone de información sobre sesgos, tasas de alucinación, cobertura de idiomas ni evaluación de seguridad del modelo base en la información proporcionada.
- La licencia apache-2.0 se hereda del modelo base y del drafter según la model card; conviene verificar las condiciones del modelo original antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Cuantización de referencia IQ4R-V4: https://huggingface.co/StillDeadcode/inkling-2-mini-iq4r-v4
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.9.0`

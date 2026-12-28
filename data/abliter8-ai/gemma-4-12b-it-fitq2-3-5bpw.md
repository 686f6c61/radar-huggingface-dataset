# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw es una cuantización de 3,5 bits por peso (bpw) del modelo multimodal google/gemma-4-12B-it de Google, publicada por el usuario abliter8-ai el 24 de diciembre de 2026. El modelo base tiene 11,96 mil millones de parámetros, recibe texto, imagen y audio como entrada y dispone de una ventana de contexto de 262.144 tokens. Esta versión emplea el formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation, de Morrowmake), diseñado para retener precisión por debajo de 4 bpw mediante codificación trellis y decodificación rápida con aritmética entera de 32 bits.

El repositorio ocupa 6,7 GB (6,21 GiB en 5 ficheros grandes, 25 ficheros en total) y se distribuye como safetensors canónicos de FITQ 2.0 con 328 matrices de texto y 4,42 bpw de shard, pensados como checkpoint padre para packs de motor para ExLlamaV3 CUDA, TensorFold v1.4.10 y runtimes Metal/NAX. La librería declarada es exllamav3 y el pipeline es image-text-to-text.

La relevancia de esta ficha radica en el compromiso que documenta el propio autor: a 3,5 bpw se obtiene alta velocidad de decodificación (91,2 tok/s en RTX 5070 Ti, 140,2 tok/s en configuraciones medidas), pero con una KLD media elevada de 0,3646 frente a la referencia BF16 (PPL 22,5146 frente a 20,8800) y un empeoramiento de matemáticas y código respecto a la variante de 4,5 bpw (KLD 0,0703).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 de Google; familia gemma4_unified; multimodal texto, imagen y audio) |
| Parametros totales | 11,96 mil millones en el modelo base; 3.302.972.464 parametros en los pesos indexados del Hub para esta cuantizacion |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (328 matrices de texto, 4,42 bpw de shard; codigos fitq_fq2 en 121 matrices, fitq_q3k5 en 72, fitq_q4k6 en 69) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 en los metadatos del Hub; la model card enlaza la licencia de Google Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (shards FITQ 2.0 canonicos, 6,61 GB; 5 ficheros grandes y 25 en total) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada, salvo que pertenece a la familia Gemma 4 de Google, operada bajo el codigo gemma4_unified, y que procesa entradas multimodales de texto, imagen y audio. Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica explicita esta en la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato y cuantizador de pesos abiertos de Morrowmake, con especificacion del formato bajo CC BY 4.0 y cuantizador bajo Apache-2.0. Se sustenta en tres ideas: codificacion trellis, donde cada simbolo almacenado depende de sus vecinos en lugar de redondear cada peso por separado, lo que preserva mas precision a igualdad de bits; decodificacion barata, recuperando 4, 8 o 16 pesos por operacion con aritmetica entera de 32 bits y sin tablas de busqueda; y asignacion trellis que combina distintos codigos de bits segun la sensibilidad de cada matriz. El repositorio incluye measurements.json con el hash de traza y SHA256SUMS. No se registra ninguna ejecucion de verificacion de esta revision en el registro del autor: las cifras disponibles proceden de la revision anterior.

## Capacidades

- Entrada multimodal: texto, imagen y audio (pipeline image-text-to-text).
- Conversacion multi-turno con etiquetas de chat y contexto de 262.144 tokens.
- Razonamiento, matematicas y generacion de codigo, aunque degradados de forma notable por la cuantizacion a 3,5 bpw (ver benchmarks).
- Seguimiento de instrucciones (IFEval segun la evaluacion uniforme 4K del autor).
- Compatibilidad multi-motor mediante shards FITQ 2.0 canonicos: ExLlamaV3 CUDA, constructores nativos, TensorFold v1.4.10 Metal/NAX y runtimes HIP en AMD Strix Halo.
- No se indica soporte de tool calling o function calling en la informacion disponible.
- No se confirma modo de pensamiento (thinking mode) extendido.

## Casos de uso

- Despliegue en GPU de consumo: con 6,21 GiB de descarga y velocidades medidas de 91,2/140,2 tok/s en RTX 5070 Ti y 54,9/84,4 tok/s en RTX 5060 Ti, es adecuado para inferencia local interactiva en equipos de 16 GB de VRAM.
- Asistente multimodal de escritorio: al aceptar texto, imagen y audio, puede usarse como chat local sobre documentos, capturas o grabaciones sin salir del equipo.
- Procesamiento de contexto largo con presupuesto de memoria muy ajustado: la ventana de 262.144 tokens combinada con 3,5 bpw permite cargar conversaciones o documentos extensos donde una cuantizacion de 4,5 bpw no cabria en la misma VRAM, aceptando menor fidelidad.
- Entorno Apple Silicon o AMD Strix Halo: los shards canonicos estan pensados para TensorFold Metal y para HIP (amm encapsulado .faf / -STRATA, con 52,6/81,0 tok/s y B=16 176,3 en Strix Halo), lo que permite ejecutarlo en portatiles y mini-PC sin GPU NVIDIA.
- Servidor GB10 (DGX Spark): los datos del autor reportan 51,3/59,9 tok/s en modo s8 con C12 a 146,6 tok/s en modo plano y 1.615 pp/s de prefill, adecuado para un nodo de codificacion o resumen de bajo consumo.
- Prototipado y validacion de pipelines de imagen-a-texto: para pruebas donde prima la velocidad y no la exactitud numerica, el modelo puede generar descripciones o respuestas sobre imagenes en entornos de desarrollo.
- Generacion de codigo y matematicas solo si el presupuesto de VRAM es estricto y se tolera el rigor: la propia model card advierte que el ruido por debajo de 4,5 bpw degrada estas tareas (LCB 3/10 y MATH 3/10 en la evaluacion uniforme).

## Benchmarks y rendimiento

Evaluacion uniforme 4K del modelo base no abliterado, segun el autor: 55,0 % (22/40) en total, con LCB 3/10, MATH 3/10, MMLU 9/10 e IFEval 7/10. Metricas de fidelidad de la cuantizacion a 3,5 bpw: PPL 22,5146 frente a 20,8800 en BF16 de referencia; KLD media 0,3646, mediana 0,1779 y p90 0,8523.

| Metrica | FITQ2 3,5 bpw | FITQ2 4,5 bpw | Heretic 4,5 bpw |
|---|---|---|---|
| PPL | 22,5146 | No disponible | No disponible |
| KLD media | 0,3646 | 0,0703 | No disponible |
| Evaluacion uniforme 4K | 55,0 % (22/40) | 80,0 % | 82,5 % |
| VRAM aproximada | Menos de 8,6 GiB | ~8,6 GiB | ~8,6 GiB |

Rendimiento medido por el autor: RTX 5070 Ti 91,2/140,2 tok/s; RTX 5060 Ti 54,9/84,4 tok/s; Spark GB10 51,3/59,9 tok/s (146,6 tok/s en modo plano, 1.615 pp/s); AMD Strix Halo 52,6/81,0 tok/s y 176,3 tok/s con B=16.

## Requisitos de hardware

- VRAM de inferencia: los pesos ocupan 6,21 GiB de descarga; la card indica que si el presupuesto de VRAM permite ~8,6 GiB conviene elegir la variante de 4,5 bpw por su mucho menor KLD. Con 3,5 bpw el checkpoint esta pensado para equipos por debajo de ese umbral, sumando a los pesos la cache de contexto y los buffers del motor.
- GPU recomendadas: RTX 5070 Ti (sm_120) y RTX 5060 Ti de 16 GB, DGX Spark GB10 (sm_121a), RTX 3090 (sm_86) y AMD Strix Halo con 128 GB UMA.
- GPU de consumo: si, cabe en RTX 5070 Ti y 5060 Ti de 16 GB con margen para la cache; los datos de 35,3/44,7 tok/s corresponden a 12B en la matriz de compatibilidad del autor.
- Opciones de despliegue: ExLlamaV3 CUDA (exllamav3_ext, paquetes opt2 .so), TensorFold v1.4.10 Metal/NAX en Apple Silicon (no probado), runtimes HIP en AMD (.faf / -STRATA) y constructores nativos. El modelo base apunta a 262.144 tokens de contexto, por lo que la cache crece de forma proporcional a la longitud elegida.
- Latencia y throughput: ver tabla de benchmarks; el kernel CUDA opt2 ha sido verificado con 18/18 pmax y 0 spills en GB10 y RTX 3090 (495,9 y 678,1 GB/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD / evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw | 11,96 B (base); 3,3 B en peso | 262.144 tokens | FITQ 2.0 3,5 bpw | KLD 0,3646; 55,0 % | apache-2.0 / Gemma 4 | Hugging Face, 167 descargas |
| abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw | 11,96 B (base) | 262.144 tokens | FITQ 2.0 4,5 bpw | KLD 0,0703; 80,0 % | apache-2.0 / Gemma 4 | Hugging Face |
| abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96 B (base) | 262.144 tokens | FITQ 2.0 4,5 bpw | No disponible; 82,5 % | apache-2.0 / Gemma 4 | Hugging Face |
| google/gemma-4-12B-it | 11,96 B | 262.144 tokens | BF16 | PPL 20,8800 (referencia) | Gemma 4 | Hugging Face oficial |

## Limitaciones y advertencias

- Perdida de calidad notable: la KLD media de 0,3646 y un p90 de 0,8523 implican una divergencia apreciable frente a la referencia BF16; con 4,5 bpw la KLD cae a 0,0703. El propio autor recomienda dicha variante si hay VRAM suficiente.
- Tareas sensibles: en la evaluacion uniforme 4K solo alcanza 3/10 en LCB y MATH, frente a 22/40 en total; no es recomendable para generacion de codigo o razonamiento matematico en produccion.
- Riesgo de alucinacion: no se ha documentado una evaluacion de fidelidad para esta revision y no hay ninguna ejecucion registrada en el registro del autor; las capacidades proceden de la ficha anterior.
- Licencia: los metadatos del Hub declaran apache-2.0, pero la model card enlaza la licencia de Google Gemma 4, con terminos propios de uso responsable; conviene revisar cual prevalece antes de un uso comercial.
- Idiomas: no hay listado de idiomas soportados, por lo que no se puede garantizar calidad en castellano ni en otros idiomas distintos del entrenamiento base.
- Despliegue: requiere runtime compatible con FITQ 2.0 (ExLlamaV3, TensorFold v1.4.10 o constructores nativos); no se ha confirmado el soporte en vLLM, llama.cpp u Ollama, y las rutas Apple Silicon y Metal figuran sin probar.
- Estado de mantenimiento: la ficha deja constancia de que la variante de 4,5 bpw existe y es preferible en calidad, y de que el repositorio tiene 0 likes y 167 descargas, lo que limita la validacion independiente.

## Enlaces

- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw/tree/705113a4427b1df82c8685c2e7d5d19889564b4e (arbol de ficheros de la revision)
- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw/blob/main/card.json
- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw/blob/main/AGENTS.md
- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- https://huggingface.co/google/gemma-4-12B-it
- https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- https://ai.google.dev/gemma/docs/gemma_4_license
- https://github.com/Morrowmake/fitq
- https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png

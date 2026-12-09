# hipfire-models/ornith-1.5-35b-a3b

## Resumen

Ornith-1.5-35B-A3B (variante hipfire) es una cuantización del modelo base `ornith-ai/Ornith-1.5-35B-A3B`, un MoE híbrido de 35 mil millones de parámetros totales con 3 mil millones activos por token. Lo publica el colectivo hipfire-models, orientado a artefactos cuantizados de alto rendimiento para GPUs AMD (gfx1100, gfx1151, gfx1201), y combina un tronco de texto con una torre de visión y una cabeza de predicción multi-token (MTP) para decodificación especulativa. La arquitectura emplea 40 capas, de las cuales 30 son de atención lineal y 10 de atención completa, con 256 expertos y enrutamiento top-8.

La relevancia de esta ficha no está en el modelo base, sino en dos decisiones de ingeniería: la sustitución deliberada de la cabeza MTP nativa por una tercera entrenada por shisa-ai (destilada por KL contra los estados ocultos de Ornith 1.5, partiendo de los pesos MTP de Qwen3.6), y la introducción de un artefacto `.mq4r` con tronco uniforme MQ4G256V2 que alcanza 169,8 tok/s en una RX 7900 XTX y 179,0 tok/s en una Radeon AI PRO R9700, frente a los 155,4 y 58,2 tok/s del `.mq4` graduado.

El resultado es un paquete de inferencia para hardware de consumo y estaciones AMD que ocupa unos 22 GB de VRAM con caché KV en Q8, con decodificación especulativa modulada por ngramas que llega a ~150 tok/s (2,1× sobre autorregresivo) en una Strix Halo. Es, por tanto, un artefacto de despliegue más que un modelo nuevo, y así debe evaluarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas de atención lineal + 10 de atención completa, 256 expertos, top-8; torre de visión; cabeza MTP |
| Parámetros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parámetros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MQ4G256V2 graduada (qt44) en `.mq4`; MQ4G256V2 uniforme sin qt13 en `.mq4r`; F16 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache 2.0 combinadas (`mit-and-apache-2.0`), con NOTICE adicional |
| Formato de pesos | `.mq4` / `.mq4r` (tronco de texto), `.mtp` (cabeza de borrador), `.vl` (torre de visión); formato propietario de hipfire, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El tronco es un MoE híbrido con 40 capas: 30 de atención lineal y 10 de atención completa, lo que reduce el coste de atención en secuencias largas manteniendo capacidad de recuperación global en las capas completas. El enrutamiento es top-8 sobre 256 expertos, lo que explica la relación 35B/3B entre parámetros totales y activos. Sobre el tronco se montan dos componentes auxiliares: una torre de visión en F16 (865 MiB) que habilita entrada multimodal, y una cabeza de predicción multi-token para decodificación especulativa.

El detalle técnico más relevante es la cabeza MTP. La versión nativa de Ornith 1.5 presenta tensores `mtp.*` con desviación típica exactamente 0.0200 (el `initializer_range` de la configuración) y estadísticas gaussianas limpias, lo que sugiere que no recibió entrenamiento efectivo; la discusión #10 del repo base reporta ~13% de aceptación. hipfire midió el mismo comportamiento en dos motores: aceptación del primer token borrador de 0,82–0,93 y colapso posterior (0,29 en profundidad 2 con hipfire, 0,15 con llama.cpp), lo que hace que la decodificación especulativa sea más lenta que el decode autorregresivo plano. La cabeza redistribuida aquí procede de `shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY`, inicializada desde los pesos MTP de Qwen3.6 y destilada por KL contra los estados ocultos de Ornith 1.5. La aceptación por posición en gfx1151 con prompt de código y decodificación greedy pasa a 0,877 / 0,620 / 0,528 en profundidades 1–3, frente a 0,823 / 0,292 / 0,179 de la nativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la documentación proporcionada. La decodificación especulativa es sin pérdidas respecto al tronco: este verifica cada token borrador, de modo que una cabeza débil cuesta throughput, nunca corrección.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento desactivable (`max_think_tokens = 1`), condición necesaria para activar la modulación por ngramas.
- Generación de código: los benchmarks internos de throughput usan prompts de edición de código y el artefacto `.mq4r` se validó con un prompt HTML exigente, produciendo HTML coherente sin atractor de tokens.
- Visión: la torre `.vl` en F16 (865 MiB) habilita entrada de imágenes, aunque no se detallan las tareas concretas soportadas.
- Decodificación especulativa con cabeza MTP y modulación por ngramas, con factores de aceleración medidos de hasta 2,1× sobre autorregresivo.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Etiquetas think para el modo de razonamiento, gestionadas por el runtime de hipfire.

## Casos de uso

- Edición de código asistida en local: el artefacto está optimizado para prompts de código, donde la aceptación de borradores es máxima; con 169,8 tok/s en RX 7900 XTX y decodificación especulativa activa, resulta viable para autocompletado y refactorización interactiva en una estación de trabajo AMD.
- Despliegue en estaciones con GPU de consumo AMD: los 22 GB de VRAM con caché KV en Q8 permiten ejecutar el modelo en una única GPU de 24 GB, sin necesidad de infraestructura de centro de datos.
- Procesamiento de documentos con imagen: la torre de visión en F16 permite alimentar capturas o páginas escaneadas junto con instrucciones de texto en un mismo prompt.
- Generación de HTML y prototipos front-end: la validación del artefacto `.mq4r` sobre un prompt HTML exigente, con salida coherente y sin atractor de tokens, respalda este uso.
- Servicio de inferencia con daemon nativo: hipfire expone un path de daemon con caché KV VMM en Q8, adecuado para servir el modelo a varias peticiones en una máquina con gfx1100 o gfx1201.
- Investigación en decodificación especulativa: la comparación entre cabeza nativa y cabeza destilada, con métricas de aceptación por profundidad, sirve como banco de pruebas reproducible para estudiar el impacto de la calidad de la cabeza MTP en el throughput.
- Evaluación comparada de recetas de cuantización: los pares `.mq4` / `.mq4r` sobre el mismo tronco permiten medir el compromiso entre esquema graduado y uniforme en hardware RDNA3 y RDNA4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de throughput y aceptación de borradores.

Throughput en Strix Halo (gfx1151, Radeon 8060S), 256 tokens generados, greedy, razonamiento desactivado, KV en Q8, prompt de edición de código:

| Configuración | tok/s | τ | Aceptación |
|---|---:|---:|---:|
| Autorregresivo (sin especulación) | ~70 | — | — |
| MTP, K=3 | 77,4 | 2,5 | 0,61 |
| MTP + borrador modulado por ngramas | ~150 | 5,43 | 0,937 |

Aceptación por profundidad de borrador (gfx1151, greedy, prompt de código):

| Cabeza | Profundidad 1 | Profundidad 2 | Profundidad 3 |
|---|---:|---:|---:|
| Nativa de Ornith 1.5 | 0,823 | 0,292 | 0,179 |
| Cabeza redistribuida | 0,877 | 0,620 | 0,528 |

Decode autorregresivo del artefacto `.mq4r`, 128 tokens, prompt de merge-sort idéntico byte a byte, mediana de tres ejecuciones tras tres calentamientos:

| GPU | Artefacto | Mediana decode (tok/s) | Muestras (tok/s) |
|---|---|---:|---|
| RX 7900 XTX (gfx1100) | `.mq4r` | 169,8 | 169,9; 169,8; 169,8 |
| RX 7900 XTX (gfx1100) | `.mq4` | 155,4 | 155,4; 155,3; 155,4 |
| Radeon AI PRO R9700 (gfx1201) | `.mq4r` | 179,0 | 176,7; 179,0; 180,6 |
| Radeon AI PRO R9700 (gfx1201) | `.mq4` | 58,2 | 58,7; 58,2; 58,2 |

El autor advierte que `.mq4` y `.mq4r` son recetas de cuantización distintas, no una comparación de kernels uno a uno: `.mq4` conserva los niveles graduados MQ6/Q8 y `.mq4r` usa el tronco uniforme MQ4G256V2, de modo que las cifras reflejan una diferencia de artefacto bajo este fixture, no una regresión ni una afirmación general de calidad.

## Requisitos de hardware

- VRAM estimada: ~22 GB con caché KV en Q8 por defecto, incluyendo tronco de 17,7 GiB (`.mq4`) o 17,4 GiB (`.mq4r`), cabeza MTP de 462 MiB y torre de visión de 865 MiB.
- GPU validadas: RX 7900 XTX (gfx1100), Radeon AI PRO R9700 (gfx1201) y Radeon 8060S integrada en Strix Halo (gfx1151).
- Cabe en GPU de consumo de 24 GB; no se documenta funcionamiento en GPUs de 16 GB ni en hardware NVIDIA.
- Despliegue mediante el runtime hipfire, con path de daemon nativo, caché KV VMM en Q8 y verificación de grafos (`HIPFIRE_VERIFY_GRAPH`).
- Requisito crítico para `.mq4r`: usar hipfire PR #664 (commit `0b368cf17`) o una versión posterior. Runtimes anteriores pueden seleccionar una ruta de gate MoE MQ4G256V2 inválida en gfx1100 y emitir salida corrupta.
- Latencia y throughput: 169,8 tok/s (RX 7900 XTX, `.mq4r`), 179,0 tok/s (R9700, `.mq4r`) y ~150 tok/s en Strix Halo con MTP y modulación por ngramas. En gfx1100, el GEMV residual de MQ4G256V2 que usa scratch sigue cayendo a HIP en la ruta PM4.
- Los números son específicos de hardware y prompt: los prompts de prosa aceptan muchos menos borradores que los de código y deben tratarse como cota superior, no como garantía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (hipfire, esta ficha) | 35B totales / 3B activos | no disponible | MQ4G256V2 (`.mq4`, `.mq4r`) | MIT + Apache 2.0 | Hugging Face, 27 descargas, 2 likes |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | pesos originales | no disponible | Hugging Face, mantenido por ornith-ai |
| shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY | cabeza MTP sobre el mismo tronco | no aplica | pesos MTP | no disponible | Hugging Face, origen de la cabeza redistribuida |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento frente a alternativas de la misma categoría. La comparación relevante aquí es de recetas de decodificación: la cabeza MTP redistribuida frente a la nativa del modelo base, con aceptación a profundidad 3 de 0,528 frente a 0,179.

## Limitaciones y advertencias

- La cabeza MTP redistribuida no es la del modelo base: es una sustitución deliberada, entrenada por un tercero (shisa-ai) e inicializada desde pesos de Qwen3.6. Si se requiere la cabeza original, debe extraerse del checkpoint base, ya que no se redistribuye aquí.
- La licencia es una combinación MIT y Apache 2.0 con un fichero NOTICE adicional; conviene revisar dicho NOTICE antes de uso comercial, y la licencia del modelo base figura como "other" en Hugging Face.
- Riesgo de corrupción de salida con `.mq4r` en runtimes hipfire anteriores al PR #664 sobre gfx1100: la ruta de gate MoE puede ser inválida. Verificar la versión del runtime es obligatorio en producción.
- El soporte de hardware está limitado y validado únicamente en GPUs AMD (gfx1100, gfx1151, gfx1201); no hay datos de funcionamiento en NVIDIA ni en GPUs de menos de 24 GB.
- El formato de pesos es propietario de hipfire (`.mq4`, `.mq4r`, `.mtp`, `.vl`), no safetensors ni GGUF, lo que limita la portabilidad a vLLM, llama.cpp u Ollama para estos artefactos concretos.
- La aceleración por modulación de ngramas solo se activa con el razonamiento desactivado (`max_think_tokens = 1`); con razonamiento activo se pierde la mayor parte de la ganancia.
- Los datos de throughput son específicos de prompt y hardware; los prompts de prosa aceptan menos borradores y el rendimiento real puede caer notablemente respecto a las cifras de código.
- No se dispone de información sobre sesgos, tasas de alucinación, cobertura idiomática ni longitud de contexto, por lo que no pueden evaluarse esos riesgos con los datos disponibles.
- El repositorio tiene 27 descargas y 2 likes, con un tamaño de 81,5 GB: es un artefacto de nicho con validación comunitaria escasa.
- Los artefactos se renombraron el 2026-08-25 de `ornith1.5-*` a `ornith-1.5-*`; los pesos son idénticos byte a byte, pero las rutas y alias de registro deben actualizarse en scripts de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/ornith-1.5-35b-a3b
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cabeza MTP de terceros: https://huggingface.co/shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY
- Discusión upstream sobre la cabeza MTP nativa: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/discussions/10
- Fichero NOTICE de licencia: https://huggingface.co/hipfire-models/ornith-1.5-35b-a3b/blob/main/NOTICE
- Pull request del runtime hipfire: https://github.com/warpfront/hipfire/pull/664

# doctorjei/Goated-Qw3.8FN-I4R-HT4

## Resumen

Goated-Qw3.8FN-I4R-HT4 es una cuantización de precisión mixta del modelo Qwen3.8-Flash-Next (Qwen), publicada por el usuario doctorjei bajo el paraguas del proyecto Goated. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos reempaquetados en formatos propietarios (I4R128 para expertos enrutados y HT4 para proyecciones densas) que requieren el runtime Goated, un fork de llama.cpp orientado a hardware Strix Halo (gfx1151). El objetivo es ejecutar un modelo multimodal de gran tamaño (51.200 millones de parámetros según metadatos del Hub, repositorio de 102,4 GB) con un promedio de 4,27 bits por peso y contexto de hasta 1M de tokens en una única máquina con memoria unificada.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (rotación fija de 128 puntos para expertos, tabla n-gram en IQ4_NL leída desde disco, decodificación especulativa MTP) con métricas de calidad (NLL) y velocidad (prefill/decode) publicadas por el autor; por otro, advierte de que los pesos no cargan en llama.cpp estándar ni en Gufo sin los parches correspondientes, lo que limita su uso a entornos controlados.

El modelo base, Qwen3.8-Flash-Next, es de tipo image-text-to-text (multimodal), con licencia qwen-community-1.0. Esta release concreta no incluye benchmarks de tareas (MMLU, HumanEval, etc.), solo evaluaciones de perplejidad y latencia internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados y atención lineal; detalles completos del base no disponibles |
| Parametros totales | 51.200.245.760 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (probado hasta 971K en la model card) |
| Tipos de cuantizacion | I4R128 (expertos enrutados, 4,125 bits/peso), HT4 (proyecciones densas), Q6_K (cabeza de salida), IQ4_NL (tabla n-gram), BF16 (normas y tensores pequeños); promedio 4,27 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (4 shards de texto + tabla n-gram + proyector multimodal + MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next no se describe en detalle en la información disponible: la model card se centra en el proceso de cuantización, no en el entrenamiento original. Por los nombres de los tensores mencionados (expertos enrutados, expertos compartidos, atención lineal, proyecciones densas) se deduce una arquitectura híbrida con mezcla de expertos y atención lineal, pero no se especifican número de capas, dimensión oculta, número de expertos ni composición del dataset de entrenamiento.

La innovación técnica de esta release reside en el esquema de compresión: los expertos enrutados se codifican en I4R128 (códigos de 4 bits sobre una rotación fija de 128 puntos), las proyecciones densas en HT4, la cabeza de salida en Q6_K y la tabla de embeddings por capa (n-gram) en IQ4_NL, almacenada en un fichero separado de 28,8 GB que se lee desde disco bajo demanda en lugar de mantenerse en memoria. El runtime Goated añade decodificación especulativa mediante un cabezal MTP (multi-token prediction) de 1,49 GB, con tasas de aceptación del 68,1 % en prompts de agente y del 73,5 % al 82,3 % en conversaciones largas. También es compatible con un drafter alternativo DFlash2 (362 MB, aceptación del 60,7 %). No se documenta RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno con contexto extremadamente largo (hasta 1M de tokens).
- Procesamiento de imágenes: incluye proyector multimodal `mmproj-BF16.gguf` (0,91 GB) para entrada image-text-to-text.
- Razonamiento de tipo agente: la model card documenta conversaciones de agente de 91 turnos y 971K tokens de contexto.
- Decodificación especulativa con MTP (opcional pero recomendada) y compatibilidad con DFlash2.
- Tabla n-gram por capa leída desde disco, pensada para reducir huella de memoria en contextos largos.
- Capacidades multilingües: no disponibles (el modelo base probablemente las soporta, pero no se documentan).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Conversaciones de agente de muy largo recorrido: el modelo mantiene coherencia en sesiones de 91 turnos y casi 1M de tokens con caché de prompt reutilizada, adecuado para asistentes que acumulan historial extenso sin reiniciar contexto.
- Análisis de documentos técnicos largos: con 1M de tokens de ventana puede ingerir tesis, manuales o bases de código completas; el autor mide NLL sobre wikitext-2, código y una disertación de 2020.
- Procesamiento multimodal en local: el proyector BF16 permite tareas image-text-to-text en una estación de trabajo con GPU Strix Halo, sin depender de API externa.
- Inferencia en hardware de memoria unificada: el formato de 4,27 bits/peso está diseñado para caber en equipos con ~90-92 GiB de memoria de GPU compartida, como un framework Strix Halo.
- Evaluación de técnicas de cuantización: útil para investigadores que comparan NLL entre tablas FP8G e IQ4_NL o entre MTP y DFlash2 en condiciones controladas.
- Despliegue de agentes con decodificación especulativa: el MTP reduce la latencia de decode de 31,27 a ~18,2 ms/token en prompts de 1K-10K tokens, relevante para pipelines interactivos.
- Prototipado de asistentes con contexto masivo en una sola máquina: la tabla n-gram en disco permite ampliar contexto sin agotar RAM del sistema (25-26 GiB libres con caché de prompt activa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad por perplejidad (NLL, nats/token, menor es mejor) comparando la tabla IQ4_NL frente a FP8G:

| Texto | Tokens | FP8G | IQ4_NL (esta release) | Diferencia |
|---|---:|---:|---:|---:|
| Prosa (wikitext-2 test) | 56.728 | 1,058562 | 1,062492 | +0,37 % |
| Código y docs (Gufo, 2026) | 58.142 | 1,883539 | 1,880029 | −0,19 % |
| Disertación (2020) | 52.166 | 1,733578 | 1,733338 | −0,01 % |
| *The Flapper Wife* | 60.359 | 1,768712 | 1,769294 | +0,03 % |
| *The Treble Clef* | 55.107 | 2,655691 | 2,655403 | −0,01 % |
| *New Grub Street* (1891) | 62.807 | 2,169240 | 2,169782 | +0,03 % |

Rendimiento en Strix Halo (gfx1151), contexto 1M, caché KV q8_0, MTP activo, temperatura 0:

| Contexto | Turnos | Prefill (ms/token nuevo) | Decode (ms/token) | Aceptación MTP |
|---|---:|---:|---:|---:|
| 46K, arranque en frío | 1 | 0,845 | — | — |
| hasta 128K | 9 | 0,930 | 14,64 | 73,5 % |
| 128K-256K | 12 | 0,954 | 12,83 | 79,9 % |
| 256K-404K | 14 | 1,032 | 12,31 | 82,3 % |
| 256K-512K (run diurno) | 25 | 1,241 | 13,45 | 81,7 % |
| 512K-971K (run diurno) | 44 | 1,481 | 14,13 | 82,1 % |

MTP frente a no drafting (8 prompts de agente de 1K-10K tokens, 256 tokens de salida): 31,27 ms/token sin drafting frente a 18,27 y 18,10 ms/token con MTP (aceptación 68,1 %). Memoria medida en la build predecesora: 90,9-92,6 GiB de pico en GPU con caché de prompt en RAM; 86,3-86,4 GiB con caché desactivada.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 90,9 a 92,6 GiB con contexto de 1M y caché de prompt en RAM; 86,3-86,4 GiB con caché desactivada. El fichero de tabla n-gram (28,8 GB) no se mantiene en memoria.
- GPU validadas: AMD Strix Halo (gfx1151) con el runtime Goated. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere un equipo de memoria unificada grande o multi-GPU con ~96 GB agregados.
- Despliegue: exclusivamente el runtime Goated (`doctorjei/goated-halo`, tag `goated-0.1.20261211` o posterior). llama.cpp estándar y Gufo no cargan estos pesos todavía; el autor ha enviado parches upstream a Gufo.
- Latencia: prefill de 0,845-1,481 ms por token nuevo según banda de contexto; decode de 12,31-15,41 ms/token con MTP en conversaciones largas, y ~18,2 ms/token en prompts cortos de agente.
- RAM del sistema: entre 25,0 y 25,9 GiB libres en el peor caso medido con caché de prompt activa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goated-Qw3.8FN-I4R-HT4 | 51,2B | 1M | I4R128/HT4 (4,27 bits/peso) | qwen-community-1.0 | Solo runtime Goated |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 original | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2-GGUF (incoai) | mismo base | 1M | GGUF con drafter DFlash2 | qwen-community-1.0 | Rama `dflash-q8-copies` de Goated |

No se dispone de datos de benchmarks de tareas para comparar calidad frente a otras cuantizaciones del mismo base ni frente a modelos de tamaño similar. La comparación se limita a formato, licencia y compatibilidad de runtime.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en el runtime Goated; llama.cpp y Gufo no los soportan aún, lo que rompe la portabilidad habitual de GGUF.
- Licencia qwen-community-1.0: conviene revisar sus términos antes de uso comercial; el Hub la etiqueta como "other".
- Sin benchmarks de tareas: no hay MMLU, HumanEval ni GSM8K publicados para esta release; la única evidencia de calidad es NLL sobre tres textos y tres novelas.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo general de modelos generativos de este tamaño.
- Idiomas: no se documenta qué lenguas soporta ni su calidad relativa.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Dependencia de hardware específico: las métricas de velocidad y memoria proceden de un único sistema Strix Halo; el rendimiento en otras GPUs es desconocido.
- Fragmentación en múltiples ficheros: requiere mantener los 4 shards, la tabla n-gram, el proyector y el MTP en la misma carpeta; el primer shard referencia a los demás.
- La tabla n-gram se lee desde disco, por lo que un almacenamiento lento puede penalizar la latencia en contextos largos.
- Repositorio de 102,4 GB: la descarga y el almacenamiento son costosos.

## Enlaces

- Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8FN-I4R-HT4
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter alternativo DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF

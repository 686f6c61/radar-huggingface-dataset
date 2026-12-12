# Aconium/Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF es una recuantizacion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Qwen (Alibaba) y posteriormente modificado por AtomicChat mediante tecnicas de abliteration para eliminar los mecanismos de rechazo. El autor de esta ficha, Aconium, ha realizado una recuantizacion especifica orientada a la inferencia hibrida GPU+CPU en procesadores con instrucciones AVX2, partiendo del checkpoint Q8_0 del mismo modelo.

La innovacion principal de esta variante es la sustitucion selectiva de tipos de cuantizacion en las capas de expertos enrutados que se ejecutan en CPU (capas 0-24): los i-quants originales (IQ3_S, IQ2) se reemplazan por K-quants (Q4_K, Q3_K), que se descomprimen mucho mas rapido en AVX2. El resultado es una mejora del 13-14% en velocidad de generacion respecto al layout RCO IQ3_S original, manteniendo una divergencia KL practicamente identica (0.119 frente a 0.117).

El modelo esta pensado para equipos con GPUs de gama consumer (12 GB de VRAM) y CPUs de gama media, permitiendo ejecutar un modelo de aproximadamente 56.000 millones de parametros totales mediante offload de expertos a CPU. La licencia es Apache 2.0, la misma que el modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 64K tokens (configuracion recomendada por el autor; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q8_0 para tensores BF16, Q4_K para expertos enrutados de capas 0-24 (originalmente IQ3_S/IQ3_XXS), Q3_K para expertos enrutados de capas 0-24 (originalmente IQ2_*/IQ1_M), IQ4_NL para embeddings por capa |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 30,5 GB) + mmproj F16 para vision (0,9 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer de tipo Mixture of Experts (MoE) basado en Qwen4-35B-A3B. El modelo original fue desarrollado por Qwen y posteriormente modificado por AtomicChat mediante abliteration, una tecnica que elimina direcciones de activacion asociadas al rechazo de peticiones, dando lugar a la variante "Uncensored". Sobre esa variante, Aconium aplica una recuantizacion selectiva.

La innovacion tecnica de esta ficha es puramente de cuantizacion, no de entrenamiento. Partiendo del Q8_0 del checkpoint, se mantiene el layout RCO (per-tensor types) en todas las capas excepto en los expertos enrutados (`ffn_up/gate/down_exps`) de las capas 0-24, que son las que se ejecutan en CPU con `--n-cpu-moe 24`. En esas capas, los i-quants se sustituyen por K-quants para acelerar la descompresion en AVX2. Se utiliza la imatrix de Unsloth para el modelo base, convertida al formato legacy .dat porque el cuantizador de ik_llama.cpp no podia leer la imatrix GGUF. El proceso se realizo con `llama-quantize --allow-requantize` de ik_llama.cpp (aproximadamente 16 minutos, 2 GB de RAM) y el resultado solo emplea tipos estandar, por lo que carga en llama.cpp mainline y LM Studio.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades especificas no detalladas en la informacion disponible).
- Capacidad de vision: el repositorio incluye un proyector multimodal `mmproj-Qwen4-35B-A3B-F16.gguf` (0,9 GB) procedente del repositorio original, lo que habilita entrada de imagenes.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": el modelo ha sido abliterated, por lo que no aplica los mecanismos de rechazo tipicos del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en equipos de gama consumer: con una RTX 3060 de 12 GB y un Ryzen 5 5600G, el modelo se ejecuta con `--n-cpu-moe 24` y 6 hilos, dejando unos 640 MB de VRAM libres. Adecuado para desarrolladores que quieren probar un MoE de gran tamano sin hardware de datacenter.
- Prototipado de asistentes conversacionales sin filtros: la naturaleza abliterated permite explorar respuestas en dominios donde los modelos alineados rechazan peticiones, util para investigacion sobre seguridad y alineamiento.
- Procesamiento de documentos largos: la ventana de 64K tokens configurada permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Analisis de imagenes y graficos: gracias al mmproj F16 incluido, puede describir o razonar sobre capturas, diagramas y graficos (el autor verifico respuestas identicas entre mmproj Q8_0 y F16 en imagenes de texto y graficos).
- Entornos con CPU limitada: al requerir solo 6 hilos en lugar de 11, deja margen de CPU para otras tareas del sistema, util en estaciones de trabajo compartidas.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia practica para estudiar el impacto de i-quants frente a K-quants en inferencia hibrida GPU+CPU.
- Despliegue en LM Studio o llama.cpp mainline: al usar solo tipos estandar, se integra sin parches en herramientas de inferencia habituales.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente a Q8_0 (llama-perplexity, 3 x 8192 tokens de Moby-Dick) y velocidades en LM Studio (f16 KV, flash attention, contexto 64K, RTX 3060 12 GB + Ryzen 5 5600G):

| Quant | Tamano | KLD medio | KLD 99% | Mismo token top | PPL (Q8 = 1.503) |
|---|---|---|---|---|---|
| IQ4_XS | 35,4 GB | 0,045 | – | 96,4% | 1,530 |
| RCO IQ3_S | 28,1 GB | 0,117 | 2,45 | 93,7% | 1,608 |
| C (cpuC, expertos CPU Q4_K/Q3_K) | 30,5 GB | 0,119 | 2,63 | 93,7% | 1,659 |
| B (solo tipos ik) | – | 0,143 | 2,95 | 92,9% | 1,675 |
| A (expertos CPU Q3_K/Q2_K) | 27,9 GB | 0,150 | 3,18 | 92,9% | 1,695 |

Velocidad (tokens/s):

| Setup | Capas expertos en CPU | Hilos | Corto | Prompt | 30K ctx | VRAM libre |
|---|---|---|---|---|---|---|
| IQ4_XS (q8 KV) | 28 | 6 | 31,8 | 956 | 27,0 | 360 MB |
| RCO IQ3_S | 23 | 11 | 32,4 | 1219 | 30,7 | 453 MB |
| C (cpuC) | 24 | 6 | 36,9 | 1093 | 34,8 | 642 MB |
| A | 23 | 6 | 39,7 | 1204 | 37,4 | 440 MB |

Nota del autor: los margenes de error del KLD medio son de aproximadamente ±0,005, por lo que C y RCO IQ3_S son practicamente equivalentes; las velocidades son ejecuciones unicas con ruido de ±1 tok/s. No se realizaron benchmarks de tareas ni pruebas de rechazo sobre la variante C.

## Requisitos de hardware

- VRAM: aproximadamente 11,4 GB utilizables en una GPU de 12 GB con la configuracion recomendada (`--n-cpu-moe 24`, KV f16, flash attention, 64K de contexto), dejando unos 640 MB libres.
- RAM del sistema: suficiente para alojar los expertos de las capas 0-24 en CPU; el autor no especifica el minimo exacto, pero el archivo completo pesa 30,5 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); cualquier GPU con 12 GB o mas de VRAM deberia funcionar. GPUs de 8 GB requeririan mas capas de expertos en CPU (no verificado).
- CPU: se recomienda AVX2; el autor usa un Ryzen 5 5600G con 6 hilos. CPUs con AVX-512 o RAM mas rapida pueden reducir la ventaja de esta recuantizacion.
- Cabe en GPU consumer: si, en GPUs de 12 GB mediante offload de expertos a CPU.
- Opciones de despliegue: llama.cpp mainline, LM Studio (verificado), ik_llama.cpp (probado por el autor, con peores resultados en 12 GB por mayor consumo de VRAM del buffer de computo). Ollama y vLLM no se mencionan en la informacion.
- Throughput estimado: 36,9 tok/s en generacion corta y 34,8 tok/s a 30K de contexto con la configuracion recomendada; prompt processing de aproximadamente 1093 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs Q8_0 | Velocidad (30K, tok/s) | Licencia |
|---|---|---|---|---|---|
| cpuC (esta ficha) | 56,4B totales | 64K (config.) | 0,119 | 34,8 | Apache 2.0 |
| RCO IQ3_S (base de esta recuantizacion) | 56,4B totales | 64K (config.) | 0,117 | 30,7 | Apache 2.0 |
| IQ4_XS | 56,4B totales | 64K (config.) | 0,045 | 27,0 | Apache 2.0 |
| Variante A (Q3_K/Q2_K en CPU) | 56,4B totales | 64K (config.) | 0,150 | 37,4 | Apache 2.0 |

La comparativa se limita a las variantes de cuantizacion del mismo checkpoint evaluadas por el autor. No se dispone de datos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de rendimiento proceden de una unica maquina (RTX 3060 12 GB + Ryzen 5 5600G); CPUs con AVX-512 o RAM mas rapida pueden reducir o eliminar la ventaja de los K-quants.
- El KLD se calculo sobre aproximadamente 25.000 tokens de una sola novela (Moby-Dick), lo que explica la PPL tan baja; deben compararse rankings, no valores absolutos.
- Las velocidades son ejecuciones unicas con ruido de ±1 tok/s.
- No se ejecutaron benchmarks de tareas ni pruebas de rechazo sobre esta variante concreta; el comportamiento "uncensored" no esta verificado empiricamente en esta ficha.
- El modelo es abliterated: puede generar contenido que los modelos alineados rechazan, con implicaciones de seguridad y cumplimiento normativo en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino (idiomas habituales de la familia Qwen) no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de uso de plataformas de despliegue o requisitos regulatorios locales.
- El contexto de 64K es la configuracion recomendada por el autor, no necesariamente el maximo nativo del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aconium/Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF
- Modelo base (AtomicChat, abliteration y layout RCO): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor de los pesos base: https://huggingface.co/AtomicChat
- Cuantizador ik_llama.cpp: no disponible como enlace directo en la informacion proporcionada
- Imatrix de Unsloth: no disponible como enlace directo en la informacion proporcionada

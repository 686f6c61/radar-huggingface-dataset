# Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 Uncensored GSQ-RCO StrixHalo es una cuantización GGUF de muy bajo bit de un modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001. El objetivo declarado es hacer que un modelo MoE de gran tamaño quepa y funcione en una única APU AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, apuntando a una ventana de contexto de 64K. Para ello se combinan técnicas de poda de expertos, cuantización de precisión mixta con matrices de importancia y decodificación especulativa.

Según los metadatos, el checkpoint contiene 14.225.362.923 parámetros, aunque la model card describe un modelo MoE con 384 expertos por capa del que se conservan 312 o 320 según la build. La distribución es poco convencional: el repositorio ocupa 875 GB, pero solo se descarga una build de unos 215 GB, de los cuales aproximadamente 97 GiB se cargan en memoria de GPU y una tabla Engram de 110 GB permanece en SSD y se lee bajo demanda.

La relevancia actual es doble: por un lado, demuestra un flujo de trabajo de despliegue de modelos MoE grandes en hardware consumer de memoria unificada; por otro, es una variante "uncensored" que elimina los rechazos del modelo original mediante edición de pesos (abliteration), lo que exige una evaluación de riesgos explícita antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con decodificación especulativa; modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | 14.225.362.923 (metadatos safetensors); la model card menciona 384 expertos por capa, de los que se conservan 312 o 320 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) como objetivo de la build |
| Tipos de cuantizacion | ROCmIQ1_S (1,73 bit), GSQ-RCO IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX, IQ4_NL (Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build; shard 4 contiene la tabla Engram) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de DeepSeek-V4.1-Flash-1017. La model card no detalla el número total de tokens de entrenamiento ni la composición del dataset del modelo base; sí describe el proceso de construcción de estas builds. Los expertos se ordenan por capa según la puntuación REAP calculada sobre el modelo completo y se conservan los mejores (312 de 384 en la build recomendada, 320 en la alternativa), lo que cubre el 96,4 % del peso de enrutamiento. La cuantización se realiza desde los expertos MXFP4 nativos con una matriz de importancia calibrada con texto de tipo agéntico y de programación; el resto de tensores se guarda en Q8_0 y la tabla Engram en IQ4_NL.

La build `IQ1_M-E320` parte de los expertos GSQ-RCO de ISTA-DASLab, podados a 320, e incorpora la edición de rechazos de AtomicChat en 82 tensores (salida de atención, down del experto compartido y valor de Engram). La variante `DStrix` es un drafter de decodificación especulativa basado en el propio DSpark de DeepSeek (3 capas MTP), con escalas de tensor ROCmFPX e importancia recogida durante decodificación especulativa real. El runtime necesario es un fork de llama.cpp llamado ROCmFPX, ya que llama.cpp upstream no soporta aún DeepSeek-V4.1.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (planificación extendida antes de responder).
- Capacidades de programación y texto agéntico, según la composición de la matriz de calibración.
- Decodificación especulativa mediante el drafter DStrix, con unas 2,65 tokens aceptados por pasada del modelo principal.
- Despliegue en memoria unificada con tabla Engram en SSD leída bajo demanda.
- Compatible con endpoints (tag `endpoints_compatible`).
- Variante "uncensored": responde a peticiones que el modelo original rechaza.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos MoE grandes en hardware consumer: permite probar un modelo de decenas de miles de millones de parámetros en una APU Strix Halo sin clúster de GPUs, gracias a la combinación de poda de expertos y cuantización de 1,7 bit.
- Investigación sobre cuantización extrema: la build publica métricas de divergencia KL, coincidencia de token superior y perplejidad, lo que la hace útil para estudiar el impacto de IQ1 en calidad frente al modelo completo.
- Estudio de abliteration y edición de pesos: la model card documenta la reducción de rechazos medida con JailbreakBench (98 % a 3 %) y XSTest (8,4 % a 0 %), lo que sirve para analizar técnicas de eliminación de rechazos.
- Experimentación con decodificación especulativa: el drafter DStrix y su integración en llama-server permiten medir tasas de aceptación y aceleración en un entorno controlado.
- Desarrollo de pipelines agénticos en local: el contexto de 64K y la compatibilidad con endpoints permiten probar flujos multi-paso sin depender de APIs externas.
- Prototipado de asistentes de código en local: la calibración incluye texto de programación y la build mantiene los tensores no experto en Q8_0, lo que la hace adecuada para pruebas de generación de código en un equipo único.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo, salvo una mención aislada de GSM8K 196/200 para la build `IQ1_M-E320`. Sí incluye métricas de calidad de cuantización frente al modelo completo:

| Build | Divergencia KL | Mismo token superior | Perplejidad |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4 % | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Medición sobre wikitext-2, 32 fragmentos de 2048 tokens, en CPU. El drafter DStrix acepta entre el 55,5 % y el 56,1 % de tokens redactados frente al 56,0 % del drafter original, con unas 2,65 tokens por pasada del modelo principal. El autor indica que no se han medido velocidades en Strix Halo (`llama-bench` pp512/tg128) y solicita a la comunidad que las comparta.

## Requisitos de hardware

- VRAM estimada: aproximadamente 97,3 GiB en memoria de GPU para ambas builds; unos 102 GiB con el drafter (4,4 GiB adicionales para IQ2_XXS).
- GPU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada; el modelo está pensado para Vulkan/ROCm mediante el fork ROCmFPX.
- Cabe en GPU consumer solo en el caso de APUs con memoria unificada de 128 GB; no cabe en GPUs discretas de 24 GB o 48 GB.
- Es necesario configurar unos 100 GiB de memoria gráfica (BIOS en Windows o límite GTT en Linux) y mantener los ficheros en un SSD NVMe rápido.
- Despliegue: fork ROCmFPX de llama.cpp (`llama-server`, `llama-cli`, `llama-bench`); se requiere `-lm mmap` para no cargar la tabla Engram en RAM, y `-ngl 99 -c 65536 --jinja`.
- Latencia y throughput: no disponible; el autor no ha publicado mediciones en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ1_S_ROCMIQ-E312) | 14,2 B (metadatos); MoE con 312/384 expertos | 64K | MIT | GGUF en Hugging Face | Cuantización de 1,73 bit para Strix Halo |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Pesos originales | Modelo de referencia sin poda ni cuantización extrema |
| Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored | no disponible | no disponible | no disponible | MXFP4 en Hugging Face | Variante uncensored en precisión nativa MXFP4 |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face | Cuantización GSQ-RCO sin poda a 312 expertos |

## Limitaciones y advertencias

- Modelo "uncensored": responde a peticiones que el original rechaza; el autor declara que la responsabilidad de uso recae en el usuario y que deben respetarse las leyes aplicables.
- La edición de rechazos puede degradar la calidad en tareas que dependían de las capas de atención modificadas; el autor no ha medido rechazos en la build recomendada.
- La cuantización a 1,73 bit introduce una divergencia KL de 0,524 frente al modelo completo y una perplejidad de 3,43 frente a 2,28, con solo el 78,4 % de coincidencia en el token superior.
- La poda de expertos descarta 72 de 384 expertos por capa (o 64 en la build alternativa), lo que puede afectar a dominios poco representados en la calibración.
- El contexto de 64K es un objetivo, no un valor verificado en hardware Strix Halo; el autor no ha publicado mediciones de velocidad ni de estabilidad.
- Requiere un fork específico de llama.cpp (ROCmFPX) y una versión mínima de build (`bb36a5fdb` o posterior); llama.cpp upstream no soporta DeepSeek-V4.1.
- La tabla Engram de 110 GB debe residir en SSD y leerse bajo demanda; sin `-lm mmap` el runtime intenta cargarla en RAM y falla en GPUs integradas.
- Con el modo thinking activado, el modelo puede planificar durante mucho tiempo antes de responder a peticiones que el original rechazaría; conviene ajustar el presupuesto de tokens.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Licencia MIT, lo que permite uso comercial, pero la naturaleza uncensored y la falta de evaluaciones de seguridad publicadas desaconsejan su uso directo en producción sin auditoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF
- Foro de discusión del modelo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored: https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored
- pqhaz/DeepSeek-V4.1-Flash-1017-heretic: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649

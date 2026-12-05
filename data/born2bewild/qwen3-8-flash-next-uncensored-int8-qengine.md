# born2bewild/Qwen3.8-Flash-Next-Uncensored-INT8-QEngine

## Resumen

Qwen3.8-Flash-Next-Uncensored-INT8-QEngine es una conversión a INT8 de un checkpoint derivado de la familia Qwen3.8-Flash-Next, publicada por el usuario born2bewild a partir del modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored (revision da29941aee972c7eeab497e05a292c569da1f1d6). Se trata de un modelo de gran tamano con 126.192.584.851 parametros totales (unos 126,2 mil millones) y un repositorio de 133,3 GB, distribuido en formato safetensors y cuantizado con la libreria compressed-tensors.

El interés de esta ficha no reside en un modelo nuevo, sino en el formato de despliegue: el autor proporciona pesos INT8 nativos pensados para una implementación concreta, QEngine, mediante un pull request especifico (PR #26) que anade soporte para expertos enrutados y compartidos en INT8 con grupo de tamano 128, carga del cuerpo y del modulo MTP, proyecciones PLE en W8 y paralelismo tensorial explicito en cinco GPU. El checkpoint incluye un manifest (qfn-int8-manifest.json) con los detalles de conversion y depende de una tabla n-gram INT8 externa que no se distribuye en el repositorio.

La relevancia practica es acotada pero clara: demuestra inferencia funcional de un modelo de ~126B en cinco RTX 3090 de 24 GB con contexto de hasta 131.072 tokens, con throughput medido de 95,57 tok/s en decodificacion narrativa y 54,41 tok/s en codigo. No es un modelo listo para produccion generalista, sino una pieza de infraestructura para quien quiera reproducir ese stack concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen4_exp; pesos organizados con expertos enrutados y compartidos, cuerpo mas modulo MTP) |
| Parametros totales | 126.192.584.851 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (maximo configurado en la validacion de inferencia) |
| Tipos de cuantizacion | INT8 simetrico, grupo de tamano 128, redondeo nearest-even, escalas BF16, punto cero 0, RTN con absmax BF16 por grupo dividido entre 127; proyecciones PLE en W8 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como license: other en Hugging Face) |
| Formato de pesos | safetensors (model.safetensors de 130.580.392.128 bytes y model_mtp.safetensors de 2.670.277.592 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de las etiquetas del repositorio (qwen, qwen4_exp) y de la estructura de los pesos: el checkpoint se organiza en un cuerpo principal mas un modulo MTP (multi-token prediction), con expertos enrutados y compartidos, y proyecciones PLE. El proceso de cuantizacion esta documentado en el manifest: INT8 simetrico por grupo de 128 elementos, escalas BF16, punto cero fijo a 0 y cuantizacion RTN basada en el absmax BF16 de cada grupo dividido entre 127, con escala 1 para los grupos nulos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime: la implementacion de QEngine (rama integration/qfn-int8-20261115T161932Z, commit bfb4ce0b8d307e8b1cb707786c028540502afcd3, sobre QEngine 1.3.5.9) soporta expertos INT8 nativos con grupo 128, carga del cuerpo y del MTP, proyecciones PLE en W8 y paralelismo tensorial explicito en cinco GPU mediante FLASH_PAR=tp. El checkpoint depende ademas de una tabla n-gram INT8 externa de 51,84 GB referenciada en qfn-int8-manifest.json, que debe aportarse por separado en la ruta indicada; descargar solo el repositorio no la incluye.

## Capacidades

- Generacion de texto: validada en cargas narrativas con completaciones de 1000 tokens y en cargas de codigo con completaciones de entre 333 y 800 tokens.
- Generacion de codigo: el benchmark canonico incluye un workload de codigo con decodificacion medida a 54,41 tok/s.
- Razonamiento aritmetico: se ejecutaron comprobaciones de humo (smoke checks) aritmeticas en streaming y no streaming que pasaron correctamente.
- Contexto largo: soporta hasta 131.072 tokens; se midieron prefills de aproximadamente 10K y 90K tokens.
- Decodificacion multi-token: el modulo MTP se usa con k=3 durante la validacion.
- Vision: el checkpoint incluye configuraciones de preprocesamiento de imagen y video, pero la validacion se hizo en modo solo texto (--vision 0) y la vision no fue evaluada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la validacion se ejecuto con thinking desactivado; no hay datos sobre su comportamiento con thinking activo.

## Casos de uso

- Reproduccion de inferencia de un modelo de ~126B en hardware de consumo: el caso principal documentado es ejecutar el checkpoint en cinco RTX 3090 de 24 GB con TP5, transporte host-staged y KV en RAM, util para laboratorios que quieran validar stacks de cuantizacion INT8 sin GPU de centro de datos.
- Evaluacion de tecnicas de cuantizacion: el manifest y la implementacion permiten estudiar el efecto de INT8 simetrico por grupo de 128 con escalas BF16 frente a BF16 o INT4, aunque el propio autor advierte que las mediciones no establecen equivalencia de calidad.
- Generacion narrativa de longitud media: con 95,57 tok/s de media y TTFT de 163 ms en decodificacion narrativa, es adecuado para prototipos de escritura asistida por lotes donde el throughput importa mas que la latencia interactiva.
- Asistencia de codigo en entornos controlados: el workload de codigo rinde 54,41 tok/s con TTFT de 253 ms, suficiente para pipelines internos de generacion de fragmentos y pruebas, no para autocompletado de baja latencia.
- Procesamiento de documentos largos: con contexto de 131.072 tokens y prefills medidos de hasta 93.331 tokens, sirve para resumir o extraer informacion de documentos extensos en modo batch, asumiendo un TTFT de 66,7 s en el caso de 90K tokens.
- Banco de pruebas de transporte multi-GPU: la configuracion TP5 con QE_P2P=0, FLASH_COMM=auto y QE_DECODE_COMM=auto permite experimentar con estrategias de comunicacion y cache de expertos (margen de 256 MiB por tarjeta) en topologias PCIe Gen3.
- Investigacion sobre modelos sin censura: al derivar de un checkpoint Uncensored, puede emplearse en estudios comparativos de comportamiento, siempre dentro de los limites de la Qwen Community License 1.0 y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

Mediciones del autor en cinco RTX 3090 de 24 GB a 230 W por tarjeta, PCIe Gen3 (tres x16 y dos x8), aproximadamente 189 GiB de RAM de sistema, CUDA 13.1.1, TP5, transporte host-staged, dos slots de secuencia, KV en RAM, contexto maximo de 131.072 tokens, MTP k=3, tabla n-gram INT8 fijada, margen de cache de expertos de 256 MiB por tarjeta, solo texto y thinking desactivado. Benchmark canonico club-3090: tres calentamientos y cinco ejecuciones medidas de narrativa y codigo, tres prompts nuevos medidos por profundidad de prefill, sampler con temperatura 0,6, top_p 0,95, top_k 20 y min_p 0.

| Carga de trabajo | Throughput medio | TTFT medio |
|---|---:|---:|
| Decodificacion narrativa | 95,57 tok/s (94,10 tok/s de wall time) | 163 ms |
| Decodificacion de codigo | 54,41 tok/s (52,92 tok/s de wall time) | 253 ms |
| Prefill de aproximadamente 10K | 1165,97 tok/s | 8462 ms |
| Prefill de aproximadamente 90K | 1349,67 tok/s | 66685 ms |

Coeficiente de variacion: 3,7 % en narrativa y 10,4 % en codigo. Las completaciones narrativas fueron de 1000 tokens; las de codigo, de 333, 480, 800, 414 y 646 tokens. Los prompts de prefill medidos fueron de 10003, 9646 y 9646 tokens, y de 89998, 86665 y 93331 tokens. La sesion final registro 27 peticiones y cero errores; los fixtures CUDA fisicos de TP5 y compute-sanitizer memcheck pasaron sin errores reportados. El autor advierte que estas mediciones demuestran inferencia funcional en esa configuracion, no equivalencia de calidad frente a BF16 o INT4 ni una garantia de rendimiento en hardware general. No se evaluaron vision, el transporte P2P/copy-engine del build final ni la estabilidad de larga duracion.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa unos 133 GB en disco; con TP5 en cinco tarjetas de 24 GB (120 GB totales) el autor mantiene el KV en RAM y reserva un margen de cache de expertos de 256 MiB por tarjeta, por lo que el ajuste es estrecho y depende del staging en host.
- GPU recomendadas: la unica configuracion validada son cinco RTX 3090 de 24 GB a 230 W con PCIe Gen3. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: si cabe en RTX 3090, pero solo en configuracion multi-GPU de cinco unidades; no hay evidencia de que quepa en una sola tarjeta de consumo.
- Memoria de sistema: aproximadamente 189 GiB de RAM en la validacion, necesarios en parte por el KV en RAM y el transporte host-staged.
- Opciones de despliegue: exclusivamente QEngine con la implementacion del PR #26 (rama integration/qfn-int8-20261115T161932Z, commit bfb4ce0b8d307e8b1cb707786c028540502afcd3), con Dockerfile.flash-int8. Una release upstream sin los cambios INT8 no es suficiente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Dependencia externa: tabla n-gram INT8 de 51,84 GB que debe aportarse en la ruta registrada en qfn-int8-manifest.json.
- Latencia y throughput: TTFT de 163 ms en narrativa y 253 ms en codigo; 95,57 tok/s y 54,41 tok/s de decodificacion respectivamente; prefill de 1165,97 tok/s a 10K y 1349,67 tok/s a 90K.
- Software: CUDA 13.1.1, QEngine 1.3.5.9 como base, variables QE_P2P=0, FLASH_COMM=auto, QE_DECODE_COMM=auto, FLASH_PAR=tp.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales del propio checkpoint y su modelo base.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-INT8-QEngine | 126,2B | 131.072 tokens | safetensors INT8 (compressed-tensors) | Qwen Community License 1.0 | Hugging Face, requiere QEngine PR #26 |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~100B-130B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta de un build no publicado de forma upstream: sin el PR #26 de QEngine y el commit indicado, los pesos no se pueden cargar; una release estandar de QEngine no sirve.
- Dependencia externa no incluida: la tabla n-gram INT8 de 51,84 GB no forma parte del repositorio y debe obtenerse por separado; sin ella el checkpoint no funciona segun lo documentado.
- Validacion muy acotada: solo se probo texto, con thinking desactivado, en cinco RTX 3090, con dos slots de secuencia y KV en RAM. Vision, transporte P2P/copy-engine y estabilidad de larga duracion no fueron evaluados.
- Sin garantia de calidad: el autor indica explicitamente que las mediciones no establecen equivalencia de calidad frente a BF16 o INT4; no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion. Al derivar de un checkpoint Uncensored, cabe esperar una menor resistencia a contenido sensible, sin que se documenten salvaguardas.
- Idiomas: no se declaran idiomas soportados ni evaluaciones multilingues.
- Licencia: Qwen Community License 1.0 impone condiciones especificas para productos comerciales y servicios de modelo alojados; debe leerse antes de cualquier uso comercial.
- Contexto y memoria: el contexto maximo de 131.072 tokens se alcanzo con KV en RAM y un TTFT de 66,7 s en prefills de 90K, lo que limita su uso interactivo en esa franja.
- Madurez del artefacto: 160 descargas y 0 likes en Hugging Face, creado el 2026-11-09 y actualizado el 2026-11-15; no es un artefacto con adopcion contrastada.
- Repositorio de 133,3 GB: requiere espacio en disco suficiente y descarga completa mediante hf download antes de cualquier prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/born2bewild/Qwen3.8-Flash-Next-Uncensored-INT8-QEngine
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Pull request de soporte INT8 en QEngine: https://github.com/bpx03/QEngine/pull/26
- Rama de integracion: https://github.com/cristianflorett/QEngine/tree/integration/qfn-int8-20261115T161932Z
- Licencia Qwen Community License 1.0: incluida como LICENSE en el repositorio del modelo

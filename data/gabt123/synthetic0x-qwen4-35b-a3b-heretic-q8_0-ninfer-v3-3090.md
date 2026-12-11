# Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090

## Resumen

Este repositorio empaqueta el modelo `synthetic0x/Qwen4-35B-A3B-Heretic` en un artefacto propietario del motor de inferencia NInfer, optimizado para la linea `ninfer-3090` (arquitectura sm_86, tarjetas RTX 3090). Se trata de una cuantizacion Q8_0 en formato GGUF de un modelo MoE multimodal de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, al que se le ha aplicado un proceso de abliteracion (eliminacion de rechazos) heredero del proyecto Heretic. El artefacto incluye la torre de vision y una tabla PLE de n-gramas externa de 21,8 GB.

El modelo base es un transformer con mezcla de expertos (MoE) que acepta entradas de imagen y texto (`image-text-to-text`) y que ha sido modificado para minimizar la tasa de rechazos manteniendo baja la divergencia KL respecto al modelo original, mediante una busqueda multiobjetivo de Pareto. El resultado es un modelo "sin censura" orientado a escenarios donde las respuestas evasivas del modelo alineado resultan un obstaculo.

La relevancia de este checkpoint es doble: por un lado, demuestra el empaquetado de un MoE de gran tamano en un formato que cabe, con trucos de residencia parcial en RAM, en una GPU de consumo de 24 GB; por otro, documenta de forma muy detallada los requisitos tecnicos del motor NInfer (cache KV INT8, memoria bloqueada, volumen n-gram externo) que son poco habituales en el ecosistema GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), clase `Qwen4ExpForCausalLM` |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 8192 tokens (configurado en la validacion del autor; maximo nativo no disponible) |
| Tipos de cuantizacion | Q8_0 (GGML blocks copiados sin recuantizar); cache de atencion INT8 obligatoria |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer, contenedor v3) + volumen `.ninfer.ngram` externo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos, segun la nomenclatura A3B. El artefacto empaquetado conserva los 40 bloques del GGUF original y copia los bloques GGML Q8_0 sin recuantizacion, anadiendo la torre de vision procedente del `mmproj` del mismo repositorio. No incluye componente MTP (multi-token prediction) ni DFlash2: el modelo `qwen4_exp` de esta linea solo enlaza texto, MTP y vision. La tabla PLE (probablemente una tabla de embeddings de n-gramas) es externa, de 21,8 GB, y se lee bajo demanda desde SSD.

El proceso de abliteracion procede de Heretic, proyecto de Philipp Emanuel Weidmann archivado tras su fallecimiento. Sobre esa base, synthetic0x implemento una busqueda multiobjetivo de Pareto especifica para `qwen4_moe` que minimiza simultaneamente los rechazos y la divergencia KL respecto al modelo original. El artefacto se construyo a partir de los pesos V1; el trabajo V2 posterior de synthetic0x es un LoRA DenseOnly de 1,30 MiB publicado por separado y no esta fusionado en estos pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto combinados (`image-text-to-text`): la torre de vision esta incluida en el artefacto, aunque el autor indica que no fue ejercitada en la validacion.
- Respuestas sin rechazos: el proceso de abliteracion elimina los patrones de negativa del modelo alineado.
- Razonamiento multi-paso y uso como base para agentes (capacidad inferida de la familia Qwen4, no verificada en la informacion disponible).
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el checkpoint permite estudiar el efecto de la eliminacion de rechazos sobre la calidad general, comparando con el modelo base sin modificar y con los resultados V2 publicados por synthetic0x.
- Procesamiento de documentos con imagenes en ingles o chino: la torre de vision permite extraer informacion de capturas, formularios o diagramas y generar resumenes textuales, con la ventaja de un MoE de solo 3B activos que reduce el coste por token.
- Generacion de contenido creativo sin filtros: escenarios de escritura de ficcion, guiones o material editorial donde los rechazos del modelo alineado interrumpen el flujo, aprovechando la ventana de 8192 tokens para mantener coherencia en textos largos.
- Despliegue en una RTX 3090 de 24 GB: con `--partial-ram-residency` y una cache de expertos de 24 GB, el modelo cabe en la GPU dejando el resto de expertos en RAM bloqueada, lo que permite servir un MoE de 35B en hardware de consumo.
- Evaluacion comparativa de motores de inferencia: el artefacto documenta con precision el comportamiento de NInfer (cache KV INT8, tabla n-gram externa, promociones de expertos), lo que lo hace util para medir throughput y tasa de acierto de cache frente a llama.cpp u otros motores.
- Analisis de conversaciones multi-turno en chino: la combinacion de contexto de 8192 tokens y soporte nativo de chino permite resumir o clasificar hilos de soporte tecnico, aunque la calidad en chino no esta verificada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de inferencia medidas en una tarjeta Blackwell de 32 GB (no en una 3090 real), con cache de expertos de 24 GB:

| Metrica | Valor |
|---|---|
| VRAM modelo | 3,15 GiB |
| VRAM cache KV (INT8) | 0,14 GiB |
| VRAM workspace | 0,53 GiB |
| VRAM cache de expertos | 23,4 GiB (7.529 de 10.240 expertos) |
| VRAM libre tras carga | 3.631 MiB |
| Tiempo de arranque | 46,4 s (warmup 32,5 s) |
| Prefill (31 tokens) | 0,84 s |
| Decode (17 tokens) | 1,13 s (14,12 tok/s) |
| Acierto de cache de expertos | 81,8% (347 promociones) |

## Requisitos de hardware

- Almacenamiento: 38,5 GB para el artefacto `.ninfer` mas 21,8 GB para el volumen `.ninfer.ngram`; el volumen debe residir en SSD porque las filas se leen bajo demanda.
- VRAM: el modelo completo en Q8_0 ocupa 38,5 GB, por lo que no cabe entero en ninguna GPU de consumo. Con residencia parcial en RAM, una RTX 3090 de 24 GB puede alojar aproximadamente 7.500 expertos (23,4 GiB) y dejar unos 9 GiB de expertos en RAM bloqueada.
- GPU recomendadas: RTX 3090 (sm_86, objetivo de la linea `ninfer-3090`); el autor valido en una tarjeta Blackwell de 32 GB mediante JIT PTX del binario sm_86. GPUs de 48 GB o mas (A6000, A100) permitirian mayor cache de expertos y menor dependencia de RAM.
- Memoria del sistema: `ulimit -l unlimited` obligatorio; el motor rechaza arrancar con limite de memlock a 0. Con cache de 14 GB se necesitan unos 21 GiB de RAM bloqueada; con cache de 24 GB, unos 9 GiB.
- Opciones de despliegue: exclusivamente el motor NInfer (build `ninfer-3090` revision `3ed9869e0` o posterior). No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: 14,12 tok/s en decode y 0,84 s de prefill para 31 tokens en la validacion del autor; no se dispone de cifras en una 3090 real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B-Heretic Q8_0 NInfer) | 35B totales / 3B activos | 8192 (configurado) | Apache 2.0 | `.ninfer`, motor NInfer | Abliterado, multimodal, solo sm_86 |
| Qwen4-35B-A3B-Heretic (base synthetic0x) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Modelo sin cuantizar a NInfer; incluye V2 LoRA separado |
| Modelos MoE abliterados de la familia Qwen (genericos) | variable | variable | variable | GGUF / safetensors | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos, lo que implica que el modelo puede generar contenido danino, sesgado o inapropiado sin las salvaguardas del modelo alineado original. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; al ser un modelo abliterado, la calibracion de la confianza puede diferir del modelo base.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el formato `.ninfer` es propietario y requiere el motor NInfer, lo que limita la portabilidad y crea dependencia de un unico runtime.
- El artefacto se construyo con los pesos V1; el LoRA V2 DenseOnly de synthetic0x no esta fusionado, por lo que las mejoras de V2 no estan incluidas.
- La validacion se realizo en una GPU Blackwell de 32 GB mediante JIT PTX, no en una RTX 3090 real; el rendimiento en sm_86 puede diferir.
- Requiere `ulimit -l unlimited` y cache KV INT8 obligatoria; el motor rechaza configuraciones distintas.
- La torre de vision no fue ejercitada en la validacion, por lo que su funcionamiento no esta verificado.
- El contexto maximo nativo no esta documentado; el autor solo valido con 8192 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/synthetic0x-Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Motor NInfer (repositorio): https://github.com/ashalliants/ninfer-3090
- PR de correccion del conversor Qwen4: https://github.com/ashalliants/ninfer-3090/pull/734
- Issue relacionada: https://github.com/ashalliants/ninfer-3090/issues/720

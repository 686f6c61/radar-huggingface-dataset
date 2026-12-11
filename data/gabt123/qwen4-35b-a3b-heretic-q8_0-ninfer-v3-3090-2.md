# Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-Ninfer-V3-3090

## Resumen

Qwen4-35B-A3B-Heretic-Q8_0-Ninfer-V3-3090 es un artefacto de inferencia publicado por el usuario Gabt123 que empaqueta los pesos del modelo sintético `synthetic0x/Qwen4-35B-A3B-Heretic` en el formato propietario NInfer v3, orientado a la línea de despliegue `ninfer-3090` sobre GPUs de arquitectura sm_86 (RTX 3090). Se trata de una cuantización Q8_0 en GGUF copiada sin recuantizar, a la que se añade la torre de visión del `mmproj` del mismo repositorio, dando lugar a un modelo multimodal de tipo image-text-to-text.

El modelo subyacente es un MoE de 35B parámetros totales con aproximadamente 3B activos por token (de ahí el sufijo A3B), derivado de la familia Qwen4 y sometido a un proceso de "abliteration" (eliminación de rechazos) mediante la herramienta Heretic, que aplica una búsqueda multiobjetivo de Pareto para minimizar simultáneamente las negativas del modelo y la divergencia KL respecto al original. El resultado es un checkpoint "uncensored" que mantiene la estructura del modelo base pero con la capa de alineación de seguridad atenuada.

La relevancia de este artefacto es doble: por un lado, demuestra un flujo de despliegue de un MoE de 35B en una GPU de 24 GB mediante residencia parcial en RAM fijada (pinned memory) y caché de expertos; por otro, documenta con detalle los requisitos de compilación, tipos de caché KV y volúmenes externos de tablas n-gram que el motor NInfer necesita. El repositorio ocupa 60,4 GB y acumula 36 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4ExpForCausalLM), multimodal texto+visión |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 8192 tokens en la configuración de validación documentada (no se especifica el máximo arquitectónico) |
| Tipos de cuantizacion | Q8_0 (GGUF, copiado sin recuantización); caché KV obligatoriamente INT8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3) + `.ninfer.ngram` (volumen externo de tabla PLE) |
| Componentes | `text`, `vision` (sin drafter MTP) |
| Tamaño del artefacto | 38.513.189.888 bytes (dos ficheros) + 21.845.827.584 bytes de volumen n-gram |
| Caché de atención | INT8 (obligatorio, `--kv-dtype int8`) |
| Librería de inferencia | ninfer (build `ninfer-3090` rev. `3ed9869e0` o posterior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y unos 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B manteniendo la capacidad de representación de uno mucho mayor. El artefacto incluye la torre de visión, por lo que el pipeline es image-text-to-text. Según la model card, el GGUF de origen tiene 40 bloques y no incluye bloque `nextn` ni drafter MTP: el modelo `qwen4_exp` de esta línea enlaza únicamente texto, MTP y visión, sin componente de decodificación especulativa dentro del artefacto.

El proceso de abliteration proviene de Heretic, la herramienta de Philipp Emanuel Weidmann. Tras el archivado del repositorio original, synthetic0x implementó una versión específica para `qwen4_moe` de la búsqueda multiobjetivo de Pareto, que minimiza conjuntamente la tasa de rechazos y la divergencia KL respecto al modelo original. Los pesos empaquetados corresponden a la versión V1; la V2 posterior de synthetic0x es un LoRA DenseOnly separado de 1,30 MiB (`Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf`) que no está fusionado en estos pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

Una particularidad técnica del artefacto es la tabla PLE (probablemente positional/lookup embedding) en formato n-gram, almacenada externamente en un volumen de 21,8 GB que se lee bajo demanda desde SSD y que el motor valida por geometría y volume id. El conversor ensanchó exactamente un tensor (`blk.1.ple_conv1d.weight`, BF16 en el GGUF) a FP32 para satisfacer el binding `QType::FP32` del loader.

## Capacidades

- Generación de texto y razonamiento general en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante la torre de visión incluida.
- Razonamiento multi-paso y conversación multi-turno dentro de la ventana de contexto configurada.
- Capacidad de mezcla de expertos con enrutamiento disperso (3B activos de 35B).
- Modelo "uncensored"/"abliterated": la capa de rechazos ha sido atenuada deliberadamente, por lo que responde a peticiones que el modelo base rechazaría.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo "thinking" ni etiquetas think en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar empíricamente el efecto de la abliteration comparando respuestas con el modelo base original, gracias a que la metodología de Heretic minimiza la divergencia KL y preserva en gran medida el comportamiento general.
- Despliegue de un MoE de 35B en hardware de consumo: con residencia parcial en RAM y una caché de expertos de 14-24 GB, el modelo puede servirse en una RTX 3090 de 24 GB, lo que lo hace adecuado para laboratorios con presupuesto limitado que necesitan capacidad de un modelo grande.
- Procesamiento de documentos con imagen y texto: la torre de visión permite tareas de image-text-to-text como descripción de figuras, extracción de información de capturas o análisis de diagramas combinados con texto.
- Generación de contenido en inglés y chino: útil para pipelines bilingües de redacción, traducción asistida o resumen donde se requiera un modelo con cobertura de ambos idiomas.
- Experimentación con cuantización Q8_0 y caché KV INT8: sirve como banco de pruebas para medir el impacto de la cuantización de 8 bits en calidad y latencia en un MoE grande.
- Evaluación del motor NInfer: el artefacto está pensado para validar las capacidades del runtime `ninfer-3090` (caché de expertos, volúmenes n-gram externos, residencia parcial), por lo que es útil para desarrolladores que integren o comparen este motor frente a llama.cpp o vLLM.
- Investigación sobre modelos sin censura: para estudios que requieran un modelo que no aplique negativas por defecto, con la advertencia de que esto implica riesgos de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente aporta métricas funcionales de la validación realizada en una GPU Blackwell de 32 GB mediante JIT PTX del binario sm_86, que no deben interpretarse como rendimiento de una RTX 3090 real:

| Métrica | Valor |
|---|---|
| Tiempo de arranque del motor | 46,4 s (warmup 32,5 s) |
| Prefill (31 tokens de prompt) | 0,84 s |
| Decode (17 tokens generados) | 1,13 s (14,12 tok/s) |
| Aciertos de caché de expertos | 81,8% de 8224 expertos enrutados |
| Promociones de expertos | 347 |
| VRAM: modelo | 3,15 GiB |
| VRAM: KV cache | 0,14 GiB |
| VRAM: workspace | 0,53 GiB |
| VRAM: caché de expertos | 23,4 GiB (7529 de 10240 expertos) |
| VRAM libre tras carga | 3631 MiB |
| Prueba aritmética | 17*23 -> 391 (correcto) |

## Requisitos de hardware

- Almacenamiento: 38,5 GB para el artefacto más 21,8 GB para el volumen n-gram, que debe residir en SSD porque las filas se leen bajo demanda.
- VRAM: el modelo completo en Q8_0 ocupa 38,5 GB, por lo que no cabe en una GPU de 24 GB. Con `--partial-ram-residency` y una caché de expertos de 24 GB se retienen 7529 de 10240 expertos en VRAM (23,4 GiB); con 14 GB de caché se retienen 4231 expertos y el resto va a unos 21,2 GiB de RAM fijada.
- RAM del sistema: aproximadamente 21 GiB de slots con caché de 14 GB y unos 9 GiB con caché de 24 GB, en memoria fijada (pinned).
- GPU recomendadas: RTX 3090 (24 GB, sm_86, objetivo de la línea), GPUs Blackwell de 32 GB para pruebas; no se documentan requisitos para A100/H100, aunque por capacidad de VRAM podrían alojar el modelo completo si el motor lo soporta.
- Cabe en GPU de consumo solo mediante residencia parcial: una RTX 3090 de 24 GB es el mínimo práctico documentado.
- Despliegue: exclusivamente mediante el motor NInfer (`ninfer-serve`), build `ninfer-3090` rev. `3ed9869e0` o posterior. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Requisitos del sistema: `ulimit -l unlimited` (o `--ulimit memlock=-1` en Docker) y `--kv-dtype int8` obligatorio; el loader rechaza otros tipos de caché.
- Throughput estimado: 14,12 tok/s en decode sobre una GPU Blackwell de 32 GB con JIT PTX; el rendimiento real en RTX 3090 no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Q8_0-Ninfer-V3-3090 | 35B | ~3B | 8192 (config. validada) | Apache 2.0 | NInfer `.ninfer` + volumen n-gram, solo motor NInfer |
| synthetic0x/Qwen4-35B-A3B-Heretic (base) | 35B | ~3B | no disponible | Apache 2.0 | GGUF (llama.cpp) |
| Qwen4-35B-A3B-Heretic-V2-DenseOnly | 35B | ~3B | no disponible | Apache 2.0 | LoRA GGUF de 1,30 MiB, no fusionado |
| Modelos MoE de ~30-35B de la familia Qwen (originales) | ~35B | ~3B | no disponible | Apache 2.0 | safetensors/GGUF |

La comparativa se limita a variantes del mismo linaje porque no se dispone de datos de benchmarks que permitan contrastar rendimiento con alternativas de otros desarrolladores. La diferencia clave frente al base es el formato: el artefacto NInfer solo se ejecuta con el motor NInfer, mientras que el GGUF original es portable a llama.cpp y derivados.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que puede generar contenido dañino, ofensivo o inapropiado sin las salvaguardas del modelo original. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa con aparente seguridad; la abliteration puede agravar este riesgo al reducir la tendencia a declinar respuestas inciertas.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- Contexto validado de 8192 tokens; no se especifica el máximo arquitectónico y el motor puede rechazar configuraciones superiores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden conllevar obligaciones adicionales no documentadas; conviene revisar la licencia del modelo original de Qwen4.
- Dependencia estricta del motor NInfer: no funciona con llama.cpp, vLLM ni Ollama, lo que limita la portabilidad y la integración en stacks existentes.
- Requisitos operativos frágiles: memoria fijada ilimitada, caché KV INT8 obligatoria, volumen n-gram externo en SSD y build mínima del motor; cualquier desviación provoca rechazo en el arranque.
- Rendimiento no verificado en RTX 3090: las métricas publicadas provienen de una GPU Blackwell de 32 GB con JIT PTX, no de sm_86 nativo.
- Solo 36 descargas y 0 likes: ecosistema muy reducido, sin validación comunitaria independiente.
- La versión V2 (LoRA DenseOnly) no está fusionada; quien la necesite debe aplicarla por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-Ninfer-V3-3090
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Motor NInfer (repositorio): https://github.com/ashalliants/ninfer-3090
- PR #734 del motor NInfer: https://github.com/ashalliants/ninfer-3090/pull/734
- Issue #720 del motor NInfer: https://github.com/ashalliants/ninfer-3090/issues/720
- Perfil del autor de Heretic: https://github.com/p-e-w

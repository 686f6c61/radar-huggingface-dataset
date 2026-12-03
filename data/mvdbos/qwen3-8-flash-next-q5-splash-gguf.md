# mvdbos/Qwen3.8-Flash-Next-Q5-Splash-GGUF

## Resumen

Qwen3.8-Flash-Next-Q5-Splash es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario mvdbos. No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para el runtime Splash sobre Apple silicon, que combina expertos enrutados en Q5_K/Q5_1 con atencion, expertos compartidos y cabeza de salida en Q8_0, manteniendo la tabla n-gram por capa en BF16 sin cuantizar.

El modelo base es un transformer de tipo image-text-to-text con 179.551.050.368 parametros totales (unos 179,6 mil millones), lo que lo situa en la categoria de modelos grandes con capacidad multimodal. La cuantizacion ocupa 200,5 GB en el repositorio, aunque el autor indica que los pesos residentes en Splash son de aproximadamente 86,9 GiB, con la tabla n-gram transmitida desde SSD. Esto permite ejecutarlo en un Mac de 128 GB con una ventana de contexto completa de 256K tokens.

La relevancia de esta ficha radica en que documenta una estrategia de cuantizacion poco habitual: precision mixta por tipo de tensor, preservacion lossless de la tabla n-gram y verificacion byte a byte de los expertos contra los pesos oficiales en BF16. El autor reporta una divergencia KL media de 0,0638 frente a BF16, inferior a la de UD-Q5_K_XL (0,0751) y muy por debajo de UD-Q4_K_XL (0,0869), con un consumo de memoria unos 10 GiB menor que UD-Q5_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados, atencion GDN, indexador QSA y tabla n-gram por capa; bloque MTP adicional |
| Parametros totales | 179.551.050.368 (aprox. 179,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun el autor, contexto completo en un Mac de 128 GB) |
| Tipos de cuantizacion | GGUF de precision mixta: Q5_K/Q6_K (expertos enrutados gate/up), Q5_1/Q8_0 (expertos down), Q8_0 (atencion, GDN, expertos compartidos, cabeza), F32 (proyecciones Q/K del indexador QSA e inyeccion de hiperconexion), F16 (up/down de hiperconexion), BF16 (tabla n-gram y embeddings de tokens), Q4_K/MXFP4 (bloque MTP) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (repo con safetensors y gguf); disenado para el runtime Splash |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna completa del modelo base Qwen/Qwen3.8-Flash-Next, pero la model card de la cuantizacion revela varios componentes: expertos enrutados distribuidos en 48 capas, atencion con mecanismo GDN, un indexador QSA con proyecciones Q/K en 12 capas, matrices de inyeccion y up/down de hiperconexion, una tabla n-gram por capa (`per_layer_token_embd`) de 320M x 160, embeddings de tokens y un bloque MTP (`blk.48`) que Splash no utiliza. La presencia de expertos enrutados y de una tabla n-gram por capa sugiere una arquitectura hibrida orientada a eficiencia en inferencia, aunque no se dispone de la composicion exacta del dataset de entrenamiento ni del numero de tokens utilizados.

El proceso de cuantizacion es el aspecto tecnico mas destacado de esta publicacion. Los tensores de expertos se copiaron byte a byte desde el donante Vardaan97/Qwen3.8-Flash-Next-Splash-GGUF (variante Q5-PLE8), y cada uno se decodifico y verifico contra los pesos oficiales en BF16: tres expertos por tensor, mas uno adicional por tensor tras la construccion. Las proyecciones Q/K del indexador QSA y las matrices de inyeccion de hiperconexion se mantienen en F32 exacto respecto al BF16 oficial. La tabla n-gram se conserva en BF16 sin cuantizar, lo que la hace lossless frente a los quants de Unsloth que la distribuyen como IQ4_NL o Q8_0. No se dispone de informacion sobre RLHF, DPO ni otras fases de alineamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal: el pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.
- Razonamiento y generacion de codigo: la model card menciona evaluaciones sobre textos de codigo en Rust, SQL y Python, lo que indica soporte para tareas de programacion.
- Texto estructurado: se evalua sobre "structured text" y "agent code", lo que sugiere capacidad para generar y procesar formatos estructurados.
- Procesamiento de lenguaje natural general: evaluado sobre prosa y pasajes de WikiText-2.
- Contexto largo: ventana de 256K tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a traves de infraestructura de endpoints compatible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la presencia de textos de evaluacion etiquetados como "agent" sugiere cierta orientacion a flujos agenticos.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: la vision esta implicita en el pipeline image-text-to-text; no se confirma modo thinking ni audio.

## Casos de uso

- Inferencia local en Apple silicon: el modelo esta disenado para el runtime Splash en Macs de 128 GB, con unos 86,9 GiB de pesos residentes y la tabla n-gram transmitida desde SSD. Es adecuado para desarrolladores que quieran ejecutar un modelo de 179,6 mil millones de parametros en hardware de escritorio de Apple sin depender de la nube.
- Procesamiento de documentos largos: con 256K tokens de contexto, puede ingerir informes, bases de codigo o expedientes completos en una sola pasada, algo util para resumen y extraccion de informacion en entornos con requisitos de privacidad.
- Asistentes conversacionales con contexto extendido: la ventana de 256K permite mantener conversaciones multi-turno con historial largo sin truncamiento agresivo, adecuado para atencion al cliente o asistencia tecnica.
- Generacion y revision de codigo: los textos de evaluacion incluyen Rust, SQL y Python, por lo que puede integrarse en flujos de revision de codigo, generacion de tests o migracion de fragmentos entre lenguajes.
- Tareas multimodales imagen-texto: al declarar el pipeline image-text-to-text, puede emplearse para descripcion de imagenes, respuesta a preguntas sobre capturas o extraccion de informacion de documentos escaneados.
- Investigacion sobre cuantizacion: el repositorio incluye metodologia de evaluacion KL, referencias de logits BF16 y comparaciones con quants de Unsloth, lo que lo convierte en un caso de estudio para quienes investigan tecnicas de cuantizacion de precision mixta.
- Despliegue en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` facilita su integracion en infraestructuras de servicio que acepten el formato GGUF.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. En su lugar, reporta metricas de fidelidad de cuantizacion frente a los logits BF16 de referencia, medidas en el runtime Splash 1.7.3 sobre 24 textos y 37.236 posiciones.

| Metrica | UD-Q4_K_XL | Este modelo | UD-Q5_K_XL |
|---|---:|---:|---:|
| KL media vs BF16 (24 textos, 37.236 posiciones) | 0,0869 | 0,0638 | 0,0751 |
| KL media relativa a este modelo (IC 95%) | +36% (+11% a +62%) | — | +18% (+3% a +32%) |
| KL 99% / 99,9% | 1,48 / 5,50 | 0,89 / 5,31 | 1,16 / 4,94 |
| Acuerdo top-1 con BF16 | 92,50% | 93,69% | 93,62% |
| Top-1 relativo a este modelo (IC 95%) | −1,2 pt (−1,7 a −0,8) | — | −0,1 pt (−0,4 a +0,2) |
| Textos con menor KL que este modelo | 4 de 24 | — | 13 de 24 |

Las referencias BF16 proceden de los datasets jyohukuchan/qwen38-flash-next-bf16-logits (21 textos: codigo, agente, prosa, WikiText-2) y nitinpanj/Qwen3.8-Flash-Next-reference-logits (3 pasajes de Splash). La KL se calcula en FP64 sobre 248.077 identificadores de token validos. El autor advierte que no cita las cifras KL de Unsloth porque se midieron con otras herramientas y otro texto, lo que impide compararlas directamente.

## Requisitos de hardware

- VRAM/residentes: aproximadamente 86,9 GiB de pesos residentes en Splash, con la tabla n-gram (102,4 GB) transmitida desde SSD. El repositorio completo ocupa 200,5 GB.
- Mac recomendado: Mac de 128 GB de memoria unificada, con contexto completo de 256K tokens.
- GPU dedicadas: no se proporcionan datos de VRAM para A100, H100 o RTX 4090. Dado el tamano de los pesos, no cabe en GPUs de consumo de 24 GB ni en configuraciones de 48 GB sin offloading agresivo.
- Cabe en consumer GPU: no, segun los datos disponibles. Requiere al menos un Mac de 128 GB o hardware con memoria equivalente.
- Opciones de despliegue: runtime Splash (incoai/splash), disenado especificamente para Apple silicon. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Memoria residente |
|---|---|---|---|---|---|
| Este modelo (Q5-Splash) | 179,6 mil millones | 256K | GGUF precision mixta | qwen-community-1.0 | 86,9 GiB |
| Unsloth UD-Q5_K_XL | 179,6 mil millones (base comun) | 256K | GGUF dinamico | qwen-community-1.0 | ~97 GiB |
| Unsloth UD-Q4_K_XL | 179,6 mil millones (base comun) | 256K | GGUF dinamico | qwen-community-1.0 | ~77 GiB |
| Qwen/Qwen3.8-Flash-Next (BF16) | 179,6 mil millones | 256K | safetensors | qwen-community-1.0 | no disponible |

Los tres quants comparten el mismo modelo base y la misma licencia. La diferencia principal esta en la estrategia de cuantizacion: este modelo preserva la tabla n-gram en BF16 y usa Q5_K/Q5_1 en expertos, mientras que UD-Q5_K_XL emplea Q8_0 en los expertos down y Q8_0 en la tabla n-gram, y UD-Q4_K_XL usa Q4_K y IQ4_NL. En calidad medida por KL, este modelo supera a ambos, con un consumo de memoria inferior al de UD-Q5_K_XL.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo, existe riesgo, pero no se aportan datos especificos.
- Limitaciones de contexto o idioma: la ventana es de 256K tokens, pero el rendimiento en contextos muy largos no se documenta. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia es qwen-community-1.0, etiquetada como "other". Es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial.
- Dependencia de runtime: el modelo esta construido especificamente para Splash en Apple silicon. No se garantiza su funcionamiento en llama.cpp, Ollama, vLLM u otros runtimes, lo que limita la portabilidad.
- Requisito de hardware elevado: necesita un Mac de 128 GB o equivalente; no es viable en GPUs de consumo.
- Tabla n-gram desde SSD: el rendimiento puede depender de la velocidad del almacenamiento, ya que la tabla se transmite desde disco.
- Bloque MTP no utilizado: el bloque `blk.48` se conserva pero Splash no lo usa, lo que anade peso sin funcionalidad en este runtime.
- Fecha de creacion: el repositorio data de noviembre de 2026, por lo que la informacion puede estar sujeta a actualizaciones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Splash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Splash: https://github.com/incoai/splash
- Quants de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Donante de expertos: https://huggingface.co/Vardaan97/Qwen3.8-Flash-Next-Splash-GGUF
- Logits de referencia BF16: https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
- Logits de referencia adicionales: https://huggingface.co/nitinpanj/Qwen3.8-Flash-Next-reference-logits

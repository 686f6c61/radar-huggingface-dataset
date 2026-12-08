# bouroo/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantizacion de 3 bits (aproximadamente 3,8 bits por peso) del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario bouroo para su uso en LM Studio sobre Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales, de los cuales solo una fraccion se activa por token (A3B), lo que reduce el coste computacional por inferencia. Esta version concreta esta pensada para agentes de programacion y flujos agenticos en Mac con chip de la serie M.

El artefacto emplea el formato MLX (libreria `mlx`, pesos `safetensors`) y anade una capa de decodificacion especulativa MTP (multi-token prediction) que acelera la generacion. Segun las mediciones del autor en un M4 Pro con 48 GB de RAM unificada y contexto de 32K, la decodificacion alcanza unos 92 tokens por segundo con MTP activado, frente a unos 72 sin el, lo que supone una mejora de 1,27 veces. Los pesos son identicos byte a byte a los del repositorio upstream `mlx-community/Qwen4-35B-A3B-oQ3e-mtp`; el valor anadido del repo es la configuracion medida de MTP y las notas especificas para Apple Silicon.

El modelo es relevante para desarrolladores que trabajan en local sobre Mac y necesitan un modelo de codigo y agentico con contexto largo sin depender de la nube. La licencia Apache 2.0 permite uso comercial. La model card advierte de que requiere Trust Remote Code, ya que el tokenizador y el renderizador de chat se distribuyen como ficheros Python dentro del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B; formato MLX |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | 3B nominales (sufijo A3B del modelo base); no disponible el desglose exacto |
| Longitud de contexto | 32.768 tokens (configurado en la carga y en `model.yaml`) |
| Tipos de cuantizacion | 3 bits, ~3,8 bits por peso (oQ3e); tambien existe contrapartida GGUF UD-IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); variante GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: dispone de 56.800 millones de parametros totales pero activa aproximadamente 3.000 millones por token, lo que permite un rendimiento alto con un coste de computo por token mucho menor que un modelo denso del mismo tamano. Esta version concreta no reentrena el modelo: es una cuantizacion de 3 bits realizada con la herramienta omlx (`quantized_by: jundot/omlx`) y empaquetada en formato MLX para Apple Silicon. Los pesos son identicos byte a byte a los del repositorio upstream de mlx-community, segun el autor.

La innovacion tecnica destacable es la incorporacion de una capa MTP (multi-token prediction) que actua como borrador de decodificacion especulativa. LM Studio la expone como un interruptor de carga (`--speculative-draft-mtp`), con una profundidad de borrador de 2 tokens que el autor identifica como el punto optimo; profundidades de 3 o 4 resultaron mas lentas en sus mediciones. El repositorio incluye un fichero `model.yaml` que fija `draftMtp: true`, `draftMaxTokens: 2`, `contextLength: 32768` y el preset de muestreo de modo pensamiento, de modo que la configuracion viaja con el modelo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento (thinking mode), con esfuerzo de razonamiento configurable (`xhigh`, `high`, `low`, `off` en la plantilla; LM Studio valida `none`, `minimal`, `low`, `medium`, `high`, `xhigh`).
- Generacion de codigo y tareas agenticas, segun los tags del repositorio (`coding`, `agentic`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), es decir, capacidades multimodales de entrada.
- Decodificacion especulativa mediante capa MTP, con aceleracion de aproximadamente 1,27 veces en decodificacion.
- Compatibilidad con LM Studio y el motor omlx en Apple Silicon; no funciona con el motor `mlx-llm` por la busqueda de `mlx_vlm.speculative.drafters.qwen4_moe`.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Agentes de programacion en local sobre Mac: el modelo esta empaquetado especificamente para agentes de codigo en Apple Silicon, con MTP activado por defecto y 32K de contexto, lo que permite mantener conversaciones largas con el codigo del proyecto en memoria.
- Asistencia de edicion rapida en el IDE: con `reasoning_effort=none` y el preset de muestreo no pensante (`temperature 0.7`, `top_p 0.8`, `top_k 20`, `presence_penalty 1.5`), el modelo responde con baja latencia para autocompletado y refactorizaciones puntuales.
- Generacion de codigo en pipelines locales: al ejecutarse en LM Studio con la API compatible con OpenAI, puede integrarse en scripts y flujos de CI/CD que corran en hardware Apple sin enviar codigo a la nube.
- Razonamiento multi-paso con contexto largo: los 32.768 tokens de ventana permiten analizar ficheros de codigo extensos, documentacion o trazas de error completas en una sola pasada.
- Prototipado de aplicaciones multimodales: al aceptar entrada de imagen y texto, sirve para experimentar con descripcion de capturas, diagramas o interfaces en local.
- Evaluacion y comparacion de cuantizaciones: el repositorio incluye mediciones comparativas MLX frente a GGUF (llama.cpp) en el mismo hardware, util para decidir el artefacto de despliegue.
- Uso educativo e investigacion en entornos con RAM unificada limitada: con 28,7 GiB residentes y offload de n-gramas por SSD si hay menos de unos 36 GB de RAM, cabe en portatiles de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta mediciones de velocidad de decodificacion en un M4 Pro de 48 GB con contexto de 32K y generacion de 500 tokens de codigo:

| Motor | Artefacto | Disco | RAM residente | Decodificacion | MTP |
|---|---|---:|---:|---:|---|
| MLX (omlx) | oQ3e-mtp, 3,8 bpw | 30,9 GB | 28,7 GiB | ~92 tok/s | activo, por defecto |
| llama.cpp | UD-IQ4_XS | 30,7 GiB | 30,7 GiB | ~69 tok/s | activo |
| llama.cpp | UD-IQ4_XS, MTP off | no disponible | no disponible | ~51 tok/s | desactivado |

## Requisitos de hardware

- VRAM/RAM estimada: 28,7 GiB residentes en inferencia con contexto de 32K; 30,9 GiB en disco. El autor reporta 16,8 GiB residentes segun upstream, no medidos en este repo.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se hicieron en un M4 Pro de 48 GB. No se documenta soporte para GPU NVIDIA ni AMD en este artefacto.
- Cabe en GPU de consumo: si, en Mac con al menos unos 32-36 GB de RAM unificada; por debajo de ~36 GB se activa el offload de n-gramas por SSD.
- Opciones de despliegue: LM Studio con el motor omlx 0.8.0 (`omlx-mac-arm64-apple-metal-advsimd`); el motor `mlx-llm` falla en esta arquitectura. Existe contrapartida GGUF para llama.cpp.
- Latencia y throughput: aproximadamente 92 tok/s en decodificacion con MTP activo (profundidad 2) y 72 tok/s sin el; profundidades de borrador de 3-4 son mas lentas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56,8B totales, ~3B activos | 32.768 | Apache 2.0 | MLX safetensors, 3,8 bpw | MTP integrado, optimizado para Apple Silicon |
| Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen4-35B-A3B-UD-IQ4_XS-GGUF | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, ~4 bits | Contrapartida para llama.cpp, ~69 tok/s con MTP |

No se dispone de datos de rendimiento de benchmarks que permitan comparar la calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizador de chat son ficheros Python incluidos en el repositorio, lo que implica ejecutar codigo del autor.
- Cuantizacion agresiva de 3 bits: puede degradar la calidad frente al modelo base en tareas de razonamiento o codigo complejo; no se han publicado evaluaciones que lo cuantifiquen.
- Solo Apple Silicon: el artefacto MLX no funciona en GPU NVIDIA ni AMD; el motor `mlx-llm` falla con esta arquitectura y se requiere omlx 0.8.0.
- El preset de modo no pensante no puede fijarse por completo: `presence_penalty` no se lee desde `generation_config.json`, por lo que debe pasarse por peticion.
- El `model.yaml` no debe colocarse dentro de una carpeta de modelo local: oculta el modelo del indice de LM Studio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue en esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del codigo de tokenizacion incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bouroo/Qwen4-35B-A3B-oQ3e-mtp
- Repositorio upstream MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Contrapartida GGUF: https://huggingface.co/bouroo/Qwen4-35B-A3B-UD-IQ4_XS-GGUF
- Herramienta de cuantizacion omlx: https://github.com/jundot/omlx

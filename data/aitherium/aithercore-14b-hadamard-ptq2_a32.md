# Aitherium/AitherCore-14B-Hadamard-PTQ2_A32

## Resumen

AitherCore-14B-Hadamard-PTQ2_A32 es una compresion densa de 40 capas del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, desarrollada por Aitherium bajo el paraguas de la familia AitherCore. El modelo resuelve un problema concreto de despliegue: servir un modelo de 14B con contexto de 256K en GPUs de consumo mediante cuantizacion post-entrenamiento agresiva a 2,5 bits (PTQ2_A32) combinada con rotaciones Hadamard, reduciendo el peso principal a 6,04 GiB.

La propuesta se amplia con un stack multimodal "omni" nativo formado por un proyector de vision Pixtral ViT, un proyector de audio Whisper-Small y una LoRA de 280 tensores que anade capacidades de audio, vision y GUI, todo ejecutable integramente en una GPU de portatil de 12 GB. Se distribuye en formato GGUF y esta disenado para los motores propietarios de Aitherium (awzeal, awzeal-core, awsh, awdk, awnix), lo que condiciona su portabilidad a otros entornos.

Su relevancia actual radica en la combinacion de licencia diferenciada (orrl-1.0), arquitectura base Apache-2.0 y una estrategia de "train clean in BF16, serve at 2.5 bits" que permite hot-swap de LoRAs FP16 de 116 MiB sin re-cuantizar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 40 capas con GQA (derivado de Ministral-3-14B) |
| Parametros totales | 14B (modelo base); recuento de parametros del GGUF no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (heredada del base) |
| Tipos de cuantizacion | PTQ2_A32 (2,5 bits efectivos en FFN con rotacion Hadamard H_128), Q8_0 en atencion y proyector vision, FP16 en LoRA |
| Idiomas soportados | No disponible (tokenizador Tekken de 131K tokens) |
| Licencia | orrl-1.0 (licencia propia de Aitherium) |
| Formato de pesos | GGUF (spine principal 6,04 GiB; mmproj vision 445,5 MiB; audioproj 88,1 MiB; LoRA omni 232,5 MiB) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-14B-Instruct-2512-BF16, del que hereda la arquitectura transformer densa, 40 capas, atencion con GQA y ventana de 256K tokens. Sobre esa base, Aitherium aplica una cuantizacion post-entrenamiento en dos regimenes: Q8_0 para los pesos de atencion y PTQ2_A32 con rotaciones Hadamard H_128 para las matrices feed-forward, logrando un factor de compresion de 27,89 GB a 4,57 GiB segun los blog posts del autor. La cuantizacion es de tipo PTQ (no QAT), por lo que no se reentrena el modelo base.

El entrenamiento adicional se limita a adaptadores LoRA: una LoRA "omni" de 280 tensores de tipo mistral3 a escala 1,0 que incorpora capacidad de audio, vision y GUI, disenada para aplicarse en espacio pre-Hadamard en FP16 mediante los kernels half2 del motor awzeal-core. La vision se proporciona mediante un proyector Pixtral ViT en Q8_0 con paridad CUDA/FP entre el motor y la implementacion de Hugging Face (coseno 0,999998), y el audio mediante un proyector Whisper-Small de 12,5 Hz con arquitectura stack_swiglu. El motor awzeal-core incluye ademas FlashAttention-2 tileado en SRAM, necesario para el rendimiento reportado.

## Capacidades

- Generacion de texto en modo conversacional y base.
- Razonamiento y comprension de contexto largo (hasta 256K tokens segun el modelo base).
- Generacion y analisis de codigo (capacidad heredada de Ministral-3-Instruct).
- Vision nativa (proyector Pixtral ViT): descripcion de imagenes y grounding de elementos GUI.
- Audio nativo (proyector Whisper-Small a 16 kHz): transcripcion y discriminacion de eventos de audio simples.
- Salida estructurada en JSON con adherencia a esquema, validada en las pruebas de GUI del autor.
- Hot-swap de LoRAs FP16 pre-Hadamard de 116 MiB sin re-cuantizar la base, manteniendo 95-96% de la velocidad de prefill del base.
- Soporte de atencion optimizada tipo FlashAttention-2 y ejecucion 100% GPU-resident en el motor awzeal.
- Capacidad de "sleep-wake" de la columna de pesos (Sleep-Wake Spine) segun la documentacion del autor.

## Casos de uso

- Inferencia soberana en portatil con GPU de 12 GB: el spine de 6,04 GiB cabe completo en una RTX 5070 Laptop junto con proyector vision y audio, permitiendo ejecutar un 14B con contexto largo sin coste de nube ni PyTorch.
- Asistente local multimodal de escritorio: combina vision para interpretar capturas de pantalla con audio para transcribir comandos de voz, todo en un solo proceso sobre GPU consumer, util en entornos offline o con requisitos de privacidad estrictos.
- Automatizacion de GUI: el proyector Pixtral mas la LoRA omni permiten grounding de elementos de interfaz y generacion de JSON de alto riesgo; el autor lo orienta a tareas de guiado de interfaz aunque recomienda otro modelo para clics de baja latencia.
- Transcripcion de audio de baja latencia: el proyector Whisper-Small de 12,5 Hz reproduce de forma verbatim clips cortos (1.028-1.413 ms en las pruebas del autor), adecuado para transcripcion de notas de voz o comandos en aplicaciones locales.
- Prototipado experimental en investigacion: la combinacion de cuantizacion PTQ2_A32 con rotacion Hadamard y LoRAs pre-Hadamard es evaluable como caso de estudio de compresion extrema de modelos densos, con paper tecnico publicado por el autor.
- Despliegue con adaptadores intercambiables: la hot-swap de LoRAs permite servir varios dominios (código, audio, vision) sobre una misma base cuantizada, reduciendo huella de almacenamiento en entornos edge.

## Benchmarks y rendimiento

| Metrica | Valor reportado (RTX 5070 Laptop 12 GB) |
|---|---|
| Decode batch=1 | 42,45 tok/s (pico 44,19 tok/s) |
| Prefill | 317,6 tok/s (490 tok/s en el showcase de lanzamiento) |
| VRAM libre | 1.610 MiB |
| VRAM ocupada (weights + vision + audio + LoRA) | ~6,08 GiB |
| Audio (4/5 exactos) | 100% verbatim en 2 clips (1.028-1.413 ms) |
| Vision GUI | 2/2 JSON y esquema valido, 2/2 coincidencia alto riesgo (1.935-4.077 ms) |
| Grounding punto-en-bbox | 0/2 en smoke rapido |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima estimada: ~6,08 GiB para el spine completo con proyectores y LoRA omni (4,57 GiB solo el spine, segun el autor).
- GPU recomendadas: RTX 5070 Laptop (12 GB, validada por el autor), en general cualquier GPU consumer con 8-12 GB o superior.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas si se omite la vision o el audio; para el stack omni completo conviene 12 GB.
- Opciones de despliegue: awzeal / awzeal-core v1.6.0 (motor propio basado en C/CUDA sin PyTorch), ecosistema GGUF compatible (llama.cpp, Ollama con soporte Mistral 3, vLLM y TGI no estan validados en la informacion proporcionada).
- Latencia y throughput: 42,45 tok/s decode batch=1 y 317,6 tok/s prefill en RTX 5070 Laptop; proyector de audio con latencia de ejecucion de ~0,5-1,4 s para clips cortos; grounding GUI con 1,9-4,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B (base), ~6,04 GiB cuantizado | 256K | orrl-1.0 | Stack omni propio, motores awzeal |
| Mistral-3-14B-Instruct-2512-BF16 | 14B | 256K | Apache-2.0 | Modelo base sin cuantizar (BF16) |
| AitherCore Anima 8B (familia Aitherium) | 8B | No disponible | orrl-1.0 | Menor huella (3,98 GiB), mismo stack omni |
| AitherCore Anima 3B (familia Aitherium) | 3B | No disponible | orrl-1.0 | Huella reducida (1,77 GiB) |

## Limitaciones y advertencias

- Licencia orrl-1.0: no es Apache-2.0; los terminos comerciales deben consultarse en el archivo LICENSE del repositorio, ya que el upstream es Apache-2.0 pero la cuantizacion y adaptadores estan bajo licencia propia.
- Dependencia fuerte del stack awzeal / awsh / awdk / awnix; la inferencia en otros motores GGUF puede no soportar los tensores PTQ2_A32 ni las LoRAs pre-Hadamard.
- Los datos de rendimiento provienen unicamente del autor y de una GPU concreta (RTX 5070 Laptop), sin validacion independiente.
- Riesgo de alucinacion esperable en un modelo cuantizado a 2,5 bits: el downgrade de precision en FFN con rotacion Hadamard puede degradar tareas de razonamiento numerico, matemáticas y codigo.
- El proyector de vision no logra grounding punto-en-bbox fiable (0/2) en la prueba rapida; el autor recomienda otro modelo para clics GUI de baja latencia.
- El proyector de audio presenta alias de octava (un tono de 440 Hz se reconoce como 880 Hz).
- No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan cuantificar la perdida frente al base en BF16.
- Idiomas soportados no documentados explicitamente en la ficha; el tokenizador Tekken no garantiza cobertura multilingue equivalente entre idiomas.
- El proyecto depende de motores propietarios y de un repositorio con muy pocos likes y descargas limitadas (3.905), lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Motor awzeal-core v1.6.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.6.0
- Recibos Omni (omni.a30.run): https://omni.a30.run/
- Blog Anima Sleep-Wake: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Demo Anima Proof Lab: https://aitherium.com/demo/molora-proof/
- Blog de lanzamiento (compresion 27,89 GB a 4,57 GiB): https://aitherium.com/blog/aithercore-14b-train-clean-bf16-serve-2-5-bits/
- Paper tecnico: https://aitherium.com/blog/aithercore-14b-bf16-to-2-5-bit-pre-hadamard-lora-research/
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Proyector de audio Whisper-Small: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherZeal-35B-Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed

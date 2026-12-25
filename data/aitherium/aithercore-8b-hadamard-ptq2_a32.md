# Aitherium/AitherCore-8B-Hadamard-PTQ2_A32

## Resumen

AitherCore-8B-Hadamard-PTQ2_A32 es un checkpoint cuantizado de la familia AitherCore, desarrollado por Aitherium, construido sobre el modelo base denso `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Se distribuye en formato GGUF y emplea una cuantizacion post-entrenamiento propia denominada PTQ2_A32 con rotaciones Hadamard (H_128) sobre las capas de la red, orientada a servir el modelo en torno a 2,5 bits efectivos con un peso de unos 2,99 GiB.

El modelo se presenta como una compresion densa de 34 capas con atencion GQA, derivada de Ministral-3-8B, con una ventana de contexto heredada de 256K tokens y tokenizador Tekken de 131K entradas. Su propuesta principal es la ejecucion sin PyTorch en una sola GPU mediante el motor `awzeal-core`, con soporte de LoRA en FP16 pre-Hadamard intercambiables en caliente y sin recuantizar el modelo base.

La relevancia actual radica en que ofrece un punto intermedio de la familia AitherCore (3B / 8B / 14B) con extensiones multimodales (proyector de vision Pixtral, proyector de audio Whisper-Small y una LoRA "Omni" para audio, vision y GUI), lo que permite desplegar un modelo conversacional con entrada de imagen y audio en hardware de consumo. La licencia es `orrl-1.0`, propia del autor y distinta de la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (34 capas, GQA) derivado de Mistral 3 / Ministral-3-8B |
| Parametros totales | 8B nominales (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (heredada del modelo base Ministral-3-8B) |
| Tipos de cuantizacion | PTQ2_A32 (Hadamard H_128, ~2,5 bits efectivos) y variante Mixed (atencion Q8_0 + FFN PTQ2_A32) |
| Idiomas soportados | No disponible |
| Licencia | orrl-1.0 (licencia propia del autor; el modelo base es Apache-2.0) |
| Formato de pesos | GGUF |
| Tamano del repo | 8,1 GB |
| Tokenizador | Tekken (131K tokens), heredado de Ministral-3-8B |
| Proyectores multimodales | Pixtral ViT (Q8_0, 434,9 MiB), Whisper-Small AudioProj (60,1 MiB), LoRA Omni (127,5 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 34 capas con atencion por grupos de consultas (GQA), obtenido a partir de `mistralai/Ministral-3-8B-Instruct-2512-BF16`. La innovacion tecnica central es la cuantizacion post-entrenamiento PTQ2_A32 con rotaciones Hadamard de dimension 128 aplicadas antes de la cuantizacion, lo que reduce la magnitud de los valores atipicos y permite bajar a ~2,5 bits efectivos manteniendo el modelo en 2,99 GiB (variante PTQ2) o 3,98 GiB (variante Mixed, con atencion en Q8_0 sin rotar y FFN en PTQ2_A32). El autor indica que el entrenamiento se realiza en BF16 puro y que las LoRA se aplican en FP16 antes de la rotacion Hadamard, sin recuantizar el modelo base.

El modelo base Ministral-3-8B-Instruct-2512-BF16 es un modelo denso instructivo de Mistral AI con 256K de contexto. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Se menciona una "LoRA Omni" de etapa 2 con 238 tensores `mistral3` y escala 1.0, orientada a audio, vision y GUI, con entrenamiento "debiased". El motor de inferencia `awzeal-core` implementa FlashAttention-2 con tiles en SRAM, procesamiento por chunks de T=256 y prefill de LoRA con TensorCores.

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredada de Ministral-3-8B-Instruct.
- Razonamiento y generacion de codigo y matematicas (el autor reporta sondas de codigo/matematicas en su benchmark interno AitherBench).
- Entrada de imagen mediante el proyector de vision Pixtral ViT (Q8_0), con paridad CUDA frente a Hugging Face reportada como `cos=0.999998`.
- Entrada de audio mediante el proyector acustico Whisper-Small `stack_swiglu` a 12,5 Hz, con soporte de `input_audio` en WAV a 16 kHz.
- Capacidades "GUI" mediante la LoRA Omni, con salida JSON validada por esquema en las pruebas del autor.
- Soporte de LoRA en FP16 intercambiables en caliente sobre el modelo cuantizado.
- Ventana de contexto de 256K tokens (heredada del modelo base).
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 2,99-3,98 GiB de pesos, el modelo cabe en tarjetas de 8-12 GB y permite conversaciones multi-turno con contexto largo (hasta 256K tokens) sin depender de la nube.
- Procesamiento de documentos con imagen: el proyector Pixtral permite extraer y razonar sobre capturas, formularios o diagramas en un flujo de texto, util para automatizacion documental en local.
- Transcripcion y comprension de audio: el proyector Whisper-Small admite clips WAV de 16 kHz, adecuado para dictado, notas de voz o analisis de grabaciones cortas en entornos sin conexion.
- Automatizacion de interfaz grafica (GUI grounding): la LoRA Omni genera salidas JSON con esquema validado, lo que permite integrar el modelo en agentes que localizan elementos de pantalla.
- Prototipado de agentes con LoRA intercambiables: al soportar LoRA en FP16 en caliente, se pueden mantener varias especializaciones (por ejemplo, una LoRA de dominio y otra Omni) y alternarlas sin recargar el modelo base.
- Despliegue en entornos con restricciones de VRAM: la variante PTQ2 de 2,99 GiB permite inferencia en portatiles con GPU de 8 GB, con decodificacion reportada de 58,35 tok/s a batch=1.
- Evaluacion comparativa de tecnicas de cuantizacion: el par PTQ2/Mixed con scorecards firmados sirve como referencia reproducible para estudiar el impacto de la cuantizacion Hadamard en calidad.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark interno del autor (AitherBench, 225 items) y de mediciones de velocidad, no de benchmarks academicos estandar.

| Variante | Tamano GGUF | Decode (batch=1) | AitherBench (225 items) | Sondas codigo / matematicas |
|---|---|---|---|---|
| 8B-Mixed (recomendada) | 3,98 GiB | 46,45 tok/s | 0,6397 | 5/6 · 1/6 |
| 8B-PTQ2 | 2,99 GiB | 58,35 tok/s | 0,4899 | 3/6 · 1/6 |

Otras mediciones reportadas por el autor: prefill de 765 tok/s en el caso PTQ2; en modo Omni sobre una RTX 5070 Laptop, 12,17 tok/s a batch=1 con 204,0 tok/s de prefill y 4.232 MiB de VRAM libre; Pixtral GUI 2/2 JSON valido con 2.079,8 ms de grounder; 4/5 clips de audio exactos (entre 1.588,3 y 4.045,9 ms). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,99 GiB (PTQ2) o 3,98 GiB (Mixed) para los pesos; el pack Omni completo anade 434,9 MiB (vision), 60,1 MiB (audio) y 127,5 MiB (LoRA), en torno a 4,6 GiB en total.
- GPU recomendadas: el autor reporta ejecucion en una RTX 5070 Laptop de 12 GB con 4.232 MiB de VRAM libre en modo Omni; cualquier GPU con 8 GB o mas deberia acomodar las variantes sin Omni.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB (por ejemplo, RTX 4060/4070/5070).
- Opciones de despliegue: `awzeal-core` / `awzeal-d` v1.6.0 (motor propio sin PyTorch); al ser GGUF, es compatible en principio con motores GGUF estandar, aunque las rotaciones Hadamard de PTQ2_A32 requieren soporte especifico segun el autor.
- Latencia y throughput: 46,45 tok/s (Mixed) y 58,35 tok/s (PTQ2) a batch=1 en el entorno del autor; prefill de 765 tok/s (PTQ2); 12,17 tok/s en modo Omni con audio y vision activos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AitherCore-8B-Hadamard-PTQ2_A32 | 8B denso | 256K | GGUF | orrl-1.0 | Cuantizacion Hadamard ~2,5 bits, pack Omni opcional |
| Ministral-3-8B-Instruct-2512-BF16 | 8B denso | 256K | BF16 | Apache-2.0 | Modelo base; mayor huella de VRAM |
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B denso | No disponible | GGUF | orrl-1.0 | Variante superior de la misma familia (4,57 GiB) |
| AitherCore-3B-Hadamard-PTQ2_A32 | 3B denso | No disponible | GGUF | orrl-1.0 | Variante ultraligera (~2 GB) de la misma familia |

No se dispone de datos comparativos frente a otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `orrl-1.0` es propia del autor y no se detallan sus terminos en la informacion disponible; debe revisarse antes de uso comercial, aunque el modelo base sea Apache-2.0.
- El recuento de parametros de 8B no esta verificado y no debe inferirse de el el tamano de los pesos ni la VRAM.
- La variante PTQ2 pierde calidad frente a Mixed segun el propio benchmark del autor (0,4899 frente a 0,6397 en AitherBench), por lo que para tareas sensibles se recomienda Mixed.
- El soporte de cuantizacion PTQ2_A32 con rotaciones Hadamard depende de motores que lo implementen (`awzeal-core`); otros motores GGUF pueden no cargar o no interpretar correctamente estos pesos.
- Riesgo de alucinacion inherente a los modelos de 8B, no cuantificado en la informacion disponible.
- Los idiomas soportados no estan documentados; el modelo base es multilingue, pero no se garantiza el rendimiento fuera del ingles.
- En audio, el autor reporta un fallo de aliasing de octava (440 Hz reconocido como 880 Hz), lo que indica imprecisiones en tareas de analisis de frecuencia.
- Los benchmarks presentados son internos del autor y no equivalen a evaluaciones academicas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor awzeal-core v1.6.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.6.0
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Receipts Omni: https://omni.a30.run/
- Blog (sleep-wake spine consolidation): https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Blog (14B, BF16 a 2,5 bits): https://aitherium.com/blog/aithercore-14b-train-clean-bf16-serve-2-5-bits/
- Paper tecnico: https://aitherium.com/blog/aithercore-14b-bf16-to-2-5-bit-pre-hadamard-lora-research/
- Variante 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Variante 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Proyector de audio Whisper-Small: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall

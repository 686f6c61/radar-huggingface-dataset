# heart666888/OmniRUA-27B

## Resumen

OmniRUA-27B es un checkpoint de 27.356.728.560 parametros (unos 27,36 B) publicado por el usuario heart666888, y es la variante de 27B del modelo unificado OmniRUA, orientado a agentes roboticos en tiempo real y en modo full-duplex. Deriva del modelo base Qwen/Qwen3.5-27B mediante fine-tuning y combina un backbone VLM hibrido con audio nativo: incorpora un codificador de audio en streaming de 648 M de parametros (16 kHz) dentro de `audio_tower/`, un puente `CTCAudioBridge`, un `AudioExpertLoRA` de rango 32 activado por tokens y una cabeza de activacion acustica de 2 capas.

Su relevancia practica esta en el pipeline de inferencia de baja latencia: usa salida temprana (`L32/64`, 22,5 Hz), monitorizacion visual espacial Top-8, backfill perezoso de KV cache (5,75x de aceleracion en 8K con 100 % de recall), rollback de KV tras interrupcion (0,0 % de alucinacion posterior) y un estado activo plano de solo 227,75 MB a lo largo de 600 frames. La activacion por voz a 16 kHz se situa en 8,66 ms en GPU y 9,63 ms extremo a extremo, 4,4x mas rapida que Whisper-large-v3-turbo, con 0/100 de falsos positivos en ruido.

El checkpoint se distribuye en safetensors (56,9 GB de repositorio) con licencia Apache 2.0 y soporte para ingles y chino. La model card reporta cifras de control bilingue (F1 de 93,18 % en ingles limpio y 94,16 % con 10 dB de ruido; F1 de 95,0 % con 0,0 % de FPR en chino a 10 dB) y de deteccion visual (FPR cero-shot de 0/1.050, es decir, 0,00 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido Gated DeltaNet + atencion completa (familia Qwen3.5-27B), con salida temprana, puente CTC de audio, LoRA experto de audio (r=32) y cabeza de wakeup acustica de 2 capas; codificador de audio en streaming de 648 M integrado |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (indicado en la model card; ~19,95 GB de VRAM en 1x RTX 5090); BF16 para multi-GPU, tamano exacto no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`; repo de 56,9 GB) |

## Arquitectura y entrenamiento

El backbone es un VLM de 27,36 B de la familia Qwen3.5-27B, con arquitectura hibrida de Gated DeltaNet y atencion completa, sobre el que se anaden componentes propios de OmniRUA: salida temprana en la capa `L32/64`, monitorizacion visual espacial Top-8, un puente `CTCAudioBridge`, un adaptador `AudioExpertLoRA` de rango 32 activado por tokens y una cabeza de activacion acustica de 2 capas (`ee16_loop_heads.pt`, con `sha256[:8] = c4d94fdd`). El codificador de audio que se incluye en `audio_tower/` trabaja en streaming a 16 kHz con 648 M de parametros, lo que permite prescindir de un ASR externo en el despliegue.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos figuran como no disponibles. Las innovaciones tecnicas documentadas son de sistema mas que de entrenamiento: salida temprana a 22,5 Hz, backfill perezoso de KV cache (5,75x de aceleracion a 8K, 100 % de recall), rollback de KV tras interrupcion (0,0 % de alucinacion post-interrupcion) y un estado activo plano O(1) de 227,75 MB a 600 frames, con 21,8x de compresion total y 60,2x de compresion de KV.

## Capacidades

- Entrada conjunta de imagen y texto (`image-text-to-text`) gestionada como VLM.
- Audio nativo en streaming a 16 kHz con activacion por voz sin ASR externo: 8,66 ms en GPU y 9,63 ms extremo a extremo.
- Control full-duplex con deteccion de barge-in e interrupciones, incluido rollback de KV.
- Razonamiento multi-paso y planificacion propios de un agente robotico ("robot-use agent").
- Salida temprana a 22,5 Hz para ciclos de control en tiempo real.
- Monitorizacion visual espacial Top-8 (seguimiento de regiones relevantes sin deriva visual: diferencia maxima de logits 0.000000 en entradas no auditivas).
- Bilingue en ingles y chino; las cifras de control bilingue se reportan con umbral tau=0,50.
- Capacidades de generacion de texto, razonamiento y codigo disponibles en la medida que lo permita el base model Qwen3.5-27B; no se publican evaluaciones especificas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: si (pipeline image-text-to-text).

## Casos de uso

- Teleoperacion y control de robots manipuladores: el modelo consume video y audio en streaming y emite decisiones a 22,5 Hz gracias a la salida temprana (`L32/64`), lo que permite cerrar el bucle de control en el propio modelo sin un ASR ni un planificador externos.
- Interaccion natural en robotica de servicio: la activacion acustica de 8,66 ms y el barge-in con 100 % de precision en RoboDojo-42 permiten que un usuario interrumpa al robot a mitad de tarea y que el modelo reaccione sin esperar al fin de la locucion.
- Atencion al cliente con interfaz de voz: el puente CTC nativo y el LoRA experto de audio permiten atender dialogos bilingues (ingles/chino) con 93,18 % de F1 en ingles limpio y 94,16 % con 10 dB de ruido, sin desplegar un pipeline ASR+TTS separado.
- Supervision de espacios y seguridad industrial: la monitorizacion visual Top-8 y el FPR cero-shot de 0/1.050 (0,00 %) en el conjunto RoboDojo-42 reducen las alertas falsas en deteccion de eventos visuales estaticos.
- Robots moviles con autonomia extendida: el estado activo plano O(1) de 227,75 MB a 600 frames (21,8x de compresion total y 60,2x de KV) permite mantener sesiones largas sin crecimiento de memoria, algo critico en plataformas embebidas.
- Conduccion asistida o vehiculos guiados por voz: el control bilingue con 95,0 % de F1 y 0,0 % de FPR en chino a 10 dB, junto con el backfill perezoso de KV cache (5,75x a 8K con 100 % de recall), encaja en escenarios de cabina con ruido y contextos largos.
- Evaluacion e investigacion en agentes full-duplex: la combinacion de salida temprana, rollback de KV y activacion acustica lo convierte en una plataforma de referencia para medir latencia e interrupciones en tareas de robot-use.
- Despliegue en una unica RTX 5090 en 4-bit NF4 (~19,95 GB de VRAM) para prototipado rapido con `uniduplex.server`, sin dependencias de ASR externo.

## Benchmarks y rendimiento

| Metrica | Resultado | Detalle |
|---|---|---|
| Deriva visual | 0.000000 de diferencia maxima de logits | Entradas no auditivas |
| FPR estatico cero-shot | 0/1.050 (0,00 %) | Conjunto RoboDojo-42 |
| Precision de barge-in y chat | 100,0 % | Conjunto RoboDojo-42 |
| Wakeup de voz a 16 kHz | 8,66 ms GPU / 9,63 ms extremo a extremo | 4,4x mas rapido que Whisper-large-v3-turbo; 0/100 de FPR en ruido |
| Control bilingue EN (tau=0,50) | F1 de 93,18 % limpio / 94,16 % a 10 dB | +21,56 pp sobre Whisper-large-v3-turbo -> 27B |
| Control bilingue ZH (tau=0,50) | F1 de 95,0 % a 10 dB | FPR de 0,0 % |
| Frecuencia de salida temprana | 22,5 Hz | `L32/64` |
| Backfill perezoso de KV a 8K | 5,75x de aceleracion | 100 % de recall |
| Alucinacion post-interrupcion | 0,0 % | Rollback de KV |
| Estado activo total | 227,75 MB | Plano O(1) sobre 600 frames; 21,8x de compresion total, 60,2x de KV |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~19,95 GB con cuantizacion 4-bit NF4, sin ASR externo, en una unica RTX 5090; la variante BF16 se plantea para multi-GPU y su huella exacta no esta publicada.
- GPU recomendadas: multi-GPU con BF16 para el checkpoint completo; una RTX 5090 para la cuantizacion NF4. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 5090 en 4-bit NF4; el codificador de audio de 648 M va incluido en el mismo repositorio.
- Opciones de despliegue: servidor `uniduplex.server` incluido en el repositorio `boss-server-ops/OmniRUA` (`pip install -e ".[fast,quant]"`, `--quant nf4`, `--real-robot-preset`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,5 Hz de salida temprana, 8,66 ms de activacion de voz en GPU y 9,63 ms extremo a extremo; throughput de generacion de texto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniRUA-27B | 27,36 B | No disponible | 22,5 Hz de salida temprana; F1 de 93,18 % EN limpio; 95,0 % ZH a 10 dB; wakeup de 8,66 ms | Apache 2.0 | Hugging Face (`heart666888/OmniRUA-27B`) |
| OmniRUA-9B | 9 B (no confirmado con precision) | No disponible | Checkpoint por defecto a 1x RTX 5090 en BF16; metricas especificas no disponibles | Apache 2.0 | Hugging Face (`heart666888/OmniRUA-9B`) |
| Qwen/Qwen3.5-27B | 27 B (base) | No disponible | Base sin los modulos de audio y salida temprana de OmniRUA | No disponible en la informacion | Hugging Face (`Qwen/Qwen3.5-27B`) |
| Whisper-large-v3-turbo | No disponible | No disponible | 4,4x mas lento en activacion de voz; -21,56 pp en F1 EN a 10 dB frente a OmniRUA-27B | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- El checkpoint NO es un modelo de proposito general validado: las metricas publicadas son de un subconjunto robotico y de audio (RoboDojo-42 y conjunto de activacion acustica de 100 muestras), sin evaluaciones estandar tipo MMLU, HumanEval o GSM8K.
- La longitud de contexto no esta documentada; el backfill de KV se reporta a 8K pero no se especifica el maximo soportado.
- Riesgo de alucinacion: la model card solo cuantifica la alucinacion tras interrupcion (0,0 % con rollback de KV); no hay datos de alucinacion en generacion de texto libre.
- El LoRA experto de audio se activa por tokens y solo funciona dentro del pipeline `uniduplex`; usar los pesos con una integracion alternativa de `transformers` puede degradar el comportamiento de audio.
- El repositorio tiene 0 descargas y 0 likes y fue creado tres dias antes de esta ficha (23 de diciembre de 2026), por lo que no existe validacion independiente de la comunidad.
- La licencia Apache 2.0 se declara en los metadatos; conviene verificar que los terminos del modelo base Qwen3.5-27B y los datos de audio/video empleados sean compatibles antes de uso comercial.
- El despliegue recomendado depende de un servidor propio (`uniduplex.server`) y de un preset de robot (`--real-robot-preset`); no hay integracion documentada con servidores de inferencia estandar.
- El hardware minimo documentado (RTX 5090 en NF4) es un requisito alto para GPU de consumo; no se ofrecen cuantizaciones GGUF ni rutas de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heart666888/OmniRUA-27B
- Checkpoint de 9B: https://huggingface.co/heart666888/OmniRUA-9B
- Pagina del proyecto (6 demos de robot real, 1.0x sin cortes): https://boss-server-ops.github.io/OmniRUA-Page/
- Codigo y despliegue en robot real: https://github.com/boss-server-ops/OmniRUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B

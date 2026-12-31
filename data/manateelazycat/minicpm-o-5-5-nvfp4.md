# manateelazycat/MiniCPM-o-5.5-NVFP4

## Resumen

MiniCPM-o-5.5-NVFP4 es una cuantización agresiva del modelo multimodal omni openbmb/MiniCPM-o-5_5 (unos 21.857 millones de parámetros) publicada por el usuario manateelazycat en diciembre de 2026. La ficha técnica cubre la conversión a NVFP4 (formato de 4 bits de precisión de NVIDIA) diseñada específicamente para ejecutarse en la NVIDIA Jetson AGX Thor (arquitectura SM110a), un SoC de borde con memoria unificada y soporte de bloques de punto flotante de 4 bits.

La relevancia del modelo radica en que consigue mantener toda la pila omni (Thinker, visión SigLIP, audio Whisper, TTS Llama y vocoder Causal Token2Wav) en un residente de VRAM de 22,37 GiB, lo que permite desplegar un asistente multimodal completo en un dispositivo Jetson sin tocar el modelo BF16 completo. La cuantización se aplica solo a los expertos MoE en un esquema "4-over-6 MSE" y mantiene 1.641 tensores (no-MoE, visión, audio, TTS, norms, gates y heads) en BF16/FP32 sin pérdida, con una paridad de logits frente al BF16 oficial de 0,995514.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con Thinker (lenguaje/razonamiento), SigLIP (vision), Whisper (audio) y Llama TTS + Causal Token2Wav (voz) |
| Parametros totales | 21.857.038.034 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits float) para expertos MoE; BF16/FP32 para 1.641 tensores no-MoE, vision, audio, TTS, norms, gates y heads |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code y assets/token2wav_causal_vocoder) |

## Arquitectura y entrenamiento

La arquitectura heredada de openbmb/MiniCPM-o-5_5 es un modelo multimodal "omni" de tipo without mixture de expertos que integra un componente Thinker para razonamiento y generación de texto, un codificador de visión SigLIP, un codificador de audio Whisper y un módulo de síntesis de voz compuesto por un Llama TTS y un vocoder causal Token2Wav. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; toda esa información se delega en el modelo base openbmb/MiniCPM-o-5_5.

La aportación específica de esta versión es la cuantización NVFP4 con estrategia "4-over-6 MSE": se cuantiza únicamente la parte MoE, dejando los 1.641 tensores restantes en punto de flotante sin pérdida. Los datos reportados por el autor muestran una paridad coseno mínima de 0,995878 y promedio de 0,996151 en los expertos MoE, y una paridad de logits de 0,995514 frente al BF16 oficial. El objetivo es reducir el peso para que el modelo pueda residir en memoria de la Jetson AGX Thor.

## Capacidades

- Generacion de texto y razonamiento con el modulo Thinker.
- Comprension de imagenes mediante el codificador SigLIP.
- Comprension de audio (voz y sonido) mediante Whisper.
- Sintesis de voz de extremo a extremo con Llama TTS y vocoder causal Token2Wav.
- Procesamiento multimodal conjunto (texto, vision y audio en el mismo modelo).
- Despliegue en dispositivo de borde con VRAM unificada de la Jetson AGX Thor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no se listan).
- Modo think explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz en el borde para Mitsubishi/MITSUBISHI/Jetson AGX Thor: al combinar Thinker + Whisper + Llama TTS + Causal Token2Wav en 22,37 GiB de VRAM, puede atender turnos de voz a texto y texto a voz sin salir del dispositivo, útil en entornos con baja conectividad o requisitos de privacidad.
- Robótica y automatización industrial: el módulo de visión SigLIP junto al Thinker permite interpretar imágenes de cámara y emitir respuestas en tiempo real ejecutándose localmente en una Jetson AGX Thor integrada en un brazo o vehículo.
- Análisis de imagen en sistemas embebidos: aplicaciones de inspección visual o lectura de documentos en campo donde no se puede depender de la nube y el modelo BF16 completo no cabría en la memoria del dispositivo.
- Transcripción y respuesta interactiva en recepción: Whisper transcribe la voz del usuario, el Thinker redacta la respuesta y el TTS la sintetiza sobre el mismo dispositivo.
- Investigación y benchmarking de cuantización NVFP4: el repositorio es útil como referencia reproducible para validar la estrategia "4-over-6 MSE" frente al BF16 oficial comparando las paridades coseno/logits reportadas.
- Prototipado de aplicaciones omni con pesos cuantizados: desarrolladores que quieran explorar el pipeline completo de MiniCPM-o en hardware Blackwell/Thor sin partir de los 70+ GiB de un BF16 de 21,8 B de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento publicados por el autor son métricas de paridad de cuantización:

| Metrica | Valor |
|---|---|
| Paridad MoE (min_cos) | 0,995878 |
| Paridad MoE (avg_cos) | 0,996151 |
| Paridad de logits Thinker vs BF16 oficial | 0,995514 |
| VRAM residente (Thinker + SigLIP + Whisper + Llama TTS + Causal Token2Wav) | 22,37 GiB |

## Requisitos de hardware

- VRAM residente: 22,37 GiB para la pila omni completa (Thinker + SigLIP Vision + Whisper Audio + Llama TTS + Causal Token2Wav) según el autor.
- Hardware objetivo: NVIDIA Jetson AGX Thor (arquitectura SM110a), que soporta nativamente NVFP4 y dispone de memoria unificada suficiente para alojar los pesos cuantizados y el vocoder.
- Compatibilidad con GPU consumer (RTX 4090, 5090, etc.): no está explícitamente indicada; NVFP4 requiere soporte de bloque de 4 bits en la arquitectura, por lo que la superioridad frente a otros formatos no está verificada en la información proporcionada.
- Opciones de despliegue: el repositorio usa custom_code y safetensors NVFP4; no se listan integraciones verificadas con vLLM, llama.cpp, Ollama o TGI. La cuantización NVFP4 y el custom_code sugieren ejecución con librerías de NVIDIA (TensorRT / ModelOpt) en la Jetson Thor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-NVFP4 (este) | 21,86 B | no disponible | NVFP4 en MoE + BF16/FP32 en resto | Apache-2.0 | Jetson AGX Thor (22,37 GiB) |
| openbmb/MiniCPM-o-5_5 (base BF16) | 21,86 B | no disponible | BF16 nativo | Apache-2.0 | GPU con memoria suficiente para BF16 |
| Otros modelos omni de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa claramente comparable en la información disponible es el modelo base openbmb/MiniCPM-o-5_5 en BF16: mismo tamaño (21.857.038.034 parámetros) y misma licencia, pero sin cuantización NVFP4; este repositorio reduce el peso a un estado que cabe en 22,37 GiB en la Jetson Thor, a costa de una pérdida mínima de paridad (coseno ~0,995–0,996) frente al BF16.

## Limitaciones y advertencias

- Las paridades coseno/logits de 0,995 solo se reportan frente al modelo base en BF16; no hay evaluación de rendimiento en benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.
- La cuantización NVFP4 exige hardware con soporte para ese formato (SM110a / Jetson Thor), lo que limita la portabilidad a GPUs sin esa capacidad.
- No se han publicado datos de sesgos, idiomas soportados, ni riesgos de alucinación específicos de esta versión cuantizada.
- El repositorio no incluye instrucciones detalladas de uso; la ejecución depende de librerías de NVIDIA y del custom_code incluido, lo que puede complicar la integración en producción.
- Licencia Apache-2.0: permite uso comercial con las condiciones habituales (atribución y conservación del aviso), pero conviene revisar también la licencia del modelo base openbmb/MiniCPM-o-5_5.
- El autor reporta 0 descargas y 1 like, por lo que se trata de una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manateelazycat/MiniCPM-o-5.5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Vocoder incluido en el repo: assets/token2wav_causal_vocoder (dentro del propio repositorio)
- Otros enlaces (paper, blog, demo): no disponible.

# ArifiLabs/Overtone-GGUF

## Resumen

Overtone-GGUF es la conversión a formato GGUF del modelo generativo de restauración de audio Overtone, desarrollado originalmente por mrfakename y empaquetado por ArifiLabs para su motor de inferencia en C++20 llamado llama-voice.cpp. El modelo resuelve un problema concreto de la cadena de producción de audio: reconstruir contenido armónico genuino en la banda de 12 a 24 kHz y reparar degradaciones de códec o cinta magnética en voz y música, entregando audio nativo a 48 kHz sin depender de Python ni PyTorch en la ruta crítica de inferencia.

La arquitectura subyacente es un Dual-Scale Conv Axial DiT con flow matching, orientado a superresolución de banda y restauración de audio. El repositorio GGUF incluye tres variantes cuantizadas (base q8_0, base f16 y small f16) con tamaños entre 35 y 59 MiB, lo que permite ejecutar el modelo en hardware modesto, incluida una iGPU Radeon 780M, con velocidades superiores a 1,9x tiempo real. Con licencia Apache-2.0 y pesos publicados en safetensors en el modelo base, es una opción práctica para pipelines de postproducción, restauración de archivo y mejora de TTS en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Scale Conv Axial DiT con flow matching |
| Parametros totales | 30.780.998 (base); 18,7 M (variante small) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | q8_0 y f16 (GGUF) |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base mrfakename/overtone) |

## Arquitectura y entrenamiento

El modelo emplea un Dual-Scale Conv Axial DiT (Diffusion Transformer con convoluciones axiales a dos escalas) entrenado con flow matching, una formulación de modelos generativos continuos que aprende un campo vectorial que transporta ruido hacia la distribución de audio limpio. La combinación de convoluciones axiales con atención en un transformer permite modelar dependencias de largo alcance en el eje temporal y frecuencial del espectro, lo que resulta adecuado para reconstruir armónicos coherentes en la banda alta sin artefactos de discontinuidad.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. El modelo base fue publicado por mrfakename bajo Apache-2.0, y ArifiLabs ha realizado la conversión a GGUF para su motor llama-voice.cpp v0.7.0+, con fusions específicas en la versión v1.2.8 que reducen el tiempo de inferencia un 30,8 % en la iGPU Radeon 780M. La paridad numérica frente a la implementación PyTorch FP32 está verificada con correlación 1.000000 en las tres variantes publicadas.

## Capacidades

- Restauración generativa de audio a 48 kHz nativo con reconstrucción de la banda de 12 a 24 kHz.
- Reparación de degradaciones de códec (compresión con pérdida) y de cinta magnética.
- Procesamiento de voz y música, en mono o estéreo.
- Superresolución de audio (bandwidth extension) desde fuentes de 24 kHz o inferiores.
- Funcionamiento íntegro en C++20 con backend ggml-vulkan, sin Python ni PyTorch en la ruta de inferencia.
- Integración con el motor llama-voice.cpp mediante CLI y descarga directa de modelos.
- Acoplamiento con modelos de denoising (DPDFNet-8 48 kHz HR) para cadenas de restauración de audio vintage o ruidoso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo de audio-to-audio.

## Casos de uso

- Restauración de archivo sonoro: digitalización de cintas y grabaciones históricas con reparación de ruido de cinta y extensión de banda a 48 kHz, usando el modo acoplado con DPDFNet-8 y el pause gate para preservar silencios.
- Mejora de TTS en producción: los motores de síntesis de voz suelen generar a 24 kHz; Overtone reconstruye la banda alta para entregar WAV de 24 bits a 48 kHz listo para máster.
- Postproducción de podcast y locución: reparación de grabaciones comprimidas con códecs de baja tasa (por ejemplo, llamadas VoIP o audios de mensajería) antes de la mezcla final.
- Restauración de música en streaming: mejora de catálogos antiguos codificados a baja tasa para su reemisión en plataformas que exigen 48 kHz.
- Pipeline de doblaje y localización: extensión de banda de voces sintéticas o grabadas a 24 kHz para igualar la cadencia de una pista máster a 48 kHz.
- Procesamiento en tiempo real en hardware de borde: la variante small f16 alcanza 3,49x a 3,80x tiempo real en una Radeon 780M, lo que permite restauración en vivo en equipos sin GPU dedicada.
- Herramientas de escritorio offline: integración en DAWs o utilidades de línea de comandos que no pueden depender de un entorno Python.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones de velocidad y paridad numérica realizadas por ArifiLabs en un Beelink SER7 (AMD Ryzen 7 7840HS con iGPU Radeon 780M RDNA3, Mesa RADV):

| Fichero | Tamano | Velocidad (Radeon 780M Vulkan0) | Paridad PyTorch FP32 | Notas |
|---|---|---|---|---|
| overtone-base-q8_0.gguf | 35,2 MiB | 1,91x a 2,73x RT (-30,8 % con fusions v1.2.8) | corr = 1,000000 | Recomendado por defecto (WeSpeaker cos = 1,0000) |
| overtone-base-f16.gguf | 58,9 MiB | 2,54x RT (clip de 1 s) | corr = 1,000000 | Referencia FP16 completa |
| overtone-small-f16.gguf | 35,7 MiB | 3,49x a 3,80x RT | corr = 1,000000 | Variante ligera (18,7 M parámetros) |

No se han publicado resultados de benchmarks objetivos de calidad de audio (PESQ, STOI, ViSQOL, MOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes (el fichero mayor, base f16, ocupa 58,9 MiB en disco; el modelo completo en memoria ronda unas pocas centenas de MiB).
- GPU recomendadas: cualquier GPU con soporte Vulkan mediante ggml-vulkan; verificado en iGPU Radeon 780M RDNA3. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU con Vulkan, incluidas iGPU integradas; también es viable en CPU.
- Opciones de despliegue: llama-voice.cpp (v0.7.0+, con CLI `llama-voice-cli`), descarga directa de modelos mediante `--download overtone-base` o `--download overtone-pack`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 1,91x a 2,73x tiempo real en base q8_0 y 3,49x a 3,80x tiempo real en small f16 sobre Radeon 780M; la variante base f16 alcanza 2,54x tiempo real en clips de 1 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de restauración de audio o superresolución de banda (por ejemplo, AudioSR, AERO o Demucs). La única referencia interna es la propia familia Overtone: base q8_0 (35,2 MiB, 1,91x-2,73x RT), base f16 (58,9 MiB, 2,54x RT) y small f16 (35,7 MiB, 3,49x-3,80x RT, 18,7 M parámetros). No disponible información sobre alternativas comparables.

## Limitaciones y advertencias

- Modelo de audio-to-audio: no procesa texto, no admite tool calling ni razonamiento, y no debe evaluarse con benchmarks de lenguaje.
- Riesgo de artefactos generativos: al ser un modelo de flow matching, puede introducir contenido armónico plausible pero no presente en la fuente original; en material crítico conviene revisión humana.
- No se han publicado métricas objetivas de calidad de audio (PESQ, STOI, MOS) en la información disponible, por lo que la evaluación cualitativa queda a cargo del usuario.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- La variante small tiene 18,7 M parámetros frente a los 30,78 M de la base; no se documenta en la información disponible la degradación de calidad asociada.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de copyright y la atribución a mrfakename y ArifiLabs.
- Dependencia de llama-voice.cpp v0.7.0+ para la ejecución; no se documenta compatibilidad con otros motores GGUF.
- El backend verificado es Vulkan (ggml-vulkan); no se han publicado mediciones en CUDA, Metal ni CPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/Overtone-GGUF
- Modelo base: https://huggingface.co/mrfakename/overtone
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723

# mlboydaisuke/VibeVoice-Realtime-0.5B-LiteRT

## Resumen

VibeVoice-Realtime-0.5B-LiteRT es una reimplementación del modelo de text-to-speech VibeVoice-Realtime-0.5B de Microsoft, adaptada por mlboydaisuke para ejecutarse completamente en dispositivos móviles mediante LiteRT y TFLite. El modelo original emplea una arquitectura híbrida de transformers y difusión autoregresiva que sintetiza audio a 24 kHz sin utilizar FFT, gracias a un tokenizador acústico σ-VAE convolucional.

La adaptación divide el backbone Qwen2.5-0.5B de 24 capas en un LM de texto de 4 capas y un LM de TTS de 20 capas. En cada paso, el estado oculto del LM de TTS condiciona una cabeza DDPM de 4 capas que, tras un bucle DPM-Solver++ de 5 pasos, genera un latente acústico de 64 dimensiones que el decodificador σ-VAE convierte en audio. El modelo se presenta como una prueba de concepto centrada en la corrección numérica, verificada en un Pixel 8a con Tensor G3, más que en el rendimiento en tiempo real.

Su relevancia radica en demostrar que es posible ejecutar un modelo TTS autoregresivo con difusión completamente en un dispositivo móvil mediante grafos TFLite optimizados para CPU y GPU, lo que abre la puerta a aplicaciones de síntesis de voz sin conexión y con privacidad local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B) con LM de texto de 4 capas y LM de TTS de 20 capas; cabeza de difusión DDPM de 4 capas; decodificador VAE convolucional σ-VAE |
| Parametros totales | 0,5 B (backbone Qwen2.5-0.5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (LM de texto, LM de TTS, decodificador σ-VAE), fp16 (cabeza de difusión, embeddings), fp32 con precisión de ejecución fp32 en GPU |
| Idiomas soportados | inglés (voz única incluida, Emma) |
| Licencia | MIT |
| Formato de pesos | TFLite (litert), f16 / f32 para embeddings y caches |

## Arquitectura y entrenamiento

La arquitectura adaptada a LiteRT mantiene el esquema del modelo base de Microsoft: un backbone Qwen2.5-0.5B de 24 capas dividido en dos bloques, un LM de texto de 4 capas y un LM de TTS de 20 capas. En cada paso generativo, el estado oculto del LM de TTS condiciona una cabeza de difusión DDPM de 4 capas que, mediante un bucle DPM-Solver++ de 5 pasos, denoisa un latente acústico de 64 dimensiones. Este latente se decodifica mediante un σ-VAE convolucional en audio de 24 kHz, eliminando la necesidad de FFT.

La conversión a LiteRT emplea cuatro grafos TFLite (`vv_base_lm_kv_fp32`, `vv_tts_lm_kv_fp32`, `vv_diffhead_fp16` y `vv_decoder_fp32`) más una orquestación en el host. La caché KV de ambos LMs se mantiene en el host empaquetada como `[1, L·nkv, Pmax, 64]` y se pasa como entrada/salida en cada paso. Los embeddings de tokens (`embed_tokens.f16`) y la caché de prompt de voz (`voice_en-Emma_woman.bin`) se gestionan como activos externos mapeados en memoria. Cada grafo es bit-exacto respecto a la referencia de PyTorch en el acelerador elegido. No se dispone de información sobre datos de entrenamiento ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés con una única voz incluida (Emma) mediante caché de prompt precalculada.
- Generación autoregresiva con difusión estocástica: cada ejecución produce variaciones.
- Streaming de audio a 24 kHz mediante pasos de TTS-LM y denoise DPM-Solver++.
- Ejecución on-device en LiteRT con reparto híbrido CPU/GPU.
- No soporta clonación de voz on-device: el checkpoint en tiempo real es decoder-only.
- No dispone de capacidades multilingües ni de tool calling, visión o audio de entrada.

## Casos de uso

- Síntesis de voz sin conexión en aplicaciones móviles: el modelo puede integrarse en apps Android mediante LiteRT CompiledModel para leer notificaciones, correos o textos en inglés sin salir del dispositivo, garantizando privacidad.
- Audiolibros o lectura de contenido en dispositivos Android: dado que el modelo genera audio a 24 kHz con voz natural, puede integrarse en lectores que conviertan texto a audio localmente.
- Accesibilidad para usuarios con discapacidad visual: un asistente en Android podría narrar la interfaz y los mensajes mediante el modelo, aprovechando que no requiere conexión a red.
- Prototipos de asistentes conversacionales por voz: el modelo puede servir como capa de salida de voz en prototipos de agentes embebidos, aunque no es adecuado para tiempo real en Pixel 8a.
- Investigación en TTS on-device: el proyecto documenta el proceso de conversión, la depuración de delegates de ML Drift y los grafos TFLite, sirviendo como referencia para otros desarrolladores que quieran portar modelos de difusión autoregresiva a LiteRT.
- Evaluación comparativa de aceleradores: los grafos permiten evaluar el rendimiento de CPU frente a GPU (ML Drift) en dispositivos con Mali o Tensor G3, con corrección numérica verificada.
- Integración en aplicaciones educativas: generación de locuciones para ejercicios de idiomas o materiales didácticos en inglés, ejecutándose localmente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad TTS (MOS, etc.) en la información disponible. La model card reporta métricas de paridad numérica con la referencia de PyTorch:

| Metrica | Valor |
|---|---|
| Correlación del LM base (CPU) | 313/313 nodos delegados; correlación 0,999964 (GPU en LiteRT 2.1.5) |
| Correlación del LM de TTS | 1559/1559 nodos delegados; correlación 0,999852 (GPU en LiteRT 2.1.5) |
| Decodificador σ-VAE en GPU | 1578 nodos delegados; salida errónea (std 0,030584, absmax 0,134888, corr 0,0254) |

## Requisitos de hardware

- El paquete publicado ocupa 3,2 GB, aunque las cuantizaciones fp32 y fp16 distribuyen el peso entre grafos.
- No se especifican requisitos de VRAM para servidor; está orientado a dispositivos móviles con GPU Mali o Tensor G3.
- Verificado en Pixel 8a (Tensor G3) con ejecución híbrida CPU/GPU.
- Despliegue mediante LiteRT (`ai_edge_litert.interpreter.Interpreter` en Python o `CompiledModel` en Kotlin/Android).
- El modelo no es apto para tiempo real en Pixel 8a según la propia model card: los dos LMs en fp32 y el decodificador fp32 son demasiado lentos para streaming en tiempo real.
- No se reportan mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VibeVoice-Realtime-0.5B-LiteRT | 0,5 B | no disponible | MIT | Hugging Face (LiteRT) | Adaptación on-device, verificación en Pixel 8a |
| microsoft/VibeVoice-Realtime-0.5B | 0,5 B | no disponible | MIT | Hugging Face (PyTorch) | Modelo base original de Microsoft |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se disponen de otros modelos comparables en la documentación |

## Limitaciones y advertencias

- Modelo de una sola voz en inglés; no ofrece capacidades multilingües ni clonación de voz on-device.
- Generación estocástica: dos ejecuciones del mismo texto producen audio diferente.
- Orientado a corrección numérica, no a rendimiento: no es apto para tiempo real en Pixel 8a.
- La model card advierte que el desajuste numérico del decodificador σ-VAE en GPU (ML Drift) sigue abierto y re-verificado; el decodificador debe ejecutarse en CPU en fp32.
- La corrección del 10 de julio de 2026 retira la afirmación anterior sobre el bloqueo de LMs en GPU: en LiteRT 2.1.5 los LMs sí delegan correctamente, pero se mantienen en CPU por fiabilidad.
- Requiere LiteRT 2.1.3 o superior; en versiones anteriores el delegate ML Drift rechaza los grafos KV.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda revisar la documentación original de Microsoft.
- Riesgo de alucinación fonética o artefactos acústicos en textos largos o poco frecuentes, dado que no hay datos de calidad anunciados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/VibeVoice-Realtime-0.5B-LiteRT
- Modelo base de Microsoft: https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B
- Solicitudes de otros modelos on-device: https://github.com/john-rocky/on-device-requests

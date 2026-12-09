# gpuprog/trafit-whisper-turbo-acft-litert

## Resumen

Trafit Whisper Turbo ACFT LiteRT es una conversión a formato LiteRT (TFLite) del modelo de reconocimiento automático de voz MahmoudAshraf/acft-whisper-large-v3-turbo, que a su vez es un ajuste fino de OpenAI Whisper large-v3-turbo orientado a ventanas de audio cortas mediante la herramienta futo-org/whisper-acft. Lo publica el usuario gpuprog con el objetivo de permitir inferencia en dispositivo (on-device) sobre GPU, empaquetando el encoder y el decoder como dos grafos TFLite independientes con pesos en int8.

El modelo resuelve el problema de ejecutar un sistema ASR de calidad cercana a Whisper large-v3 en entornos con recursos limitados, sin depender de un servidor. La conversión separa el encoder (con firmas para ventanas de 300, 500 y 1500 posiciones) del decoder autorregresivo de un solo paso, de modo que el llamante gestiona la decodificación greedy, el fallback de temperatura y la caché de autoatención.

Es relevante porque demuestra un patrón de despliegue de Whisper en LiteRT con pesos cuantizados a int8 y activaciones en coma flotante, orientado a aplicaciones móviles y embebidas. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a LiteRT/TFLite |
| Parametros totales | no disponible (el modelo base es Whisper large-v3-turbo; el autor no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 300, 500 y 1500 posiciones (50 posiciones por segundo); caché de autoatención del decoder de 128 tokens |
| Tipos de cuantizacion | Pesos int8 (encoder con dynamic range, decoder int8); activaciones en coma flotante |
| Idiomas soportados | no disponible (heredados del modelo base; no declarados en la model card) |
| Licencia | Apache 2.0 (pesos originales de Whisper bajo MIT) |
| Formato de pesos | TFLite (.tflite), mas mel_filters.bin (float32 [128,201]), tokens.txt y whisper.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un transformer encoder-decoder con atención completa en el encoder y decoder autorregresivo. El ajuste fino ACFT (whisper-acft, de futo-org) adapta el modelo a ventanas de audio cortas, lo que permite trocear el audio en segmentos de duración variable en lugar de forzar siempre la ventana de 30 segundos. El modelo base es MahmoudAshraf/acft-whisper-large-v3-turbo.

La conversión a LiteRT produce dos artefactos. El encoder (`whisper_encoder.tflite`) acepta log-mel de forma [1,128,2P] y devuelve claves de atención cruzada [4,20,64,P] y valores [4,20,P,64], con firmas `enc_300`, `enc_500` y `enc_1500` para distintas longitudes de ventana. El decoder (`whisper_decoder.tflite`) ejecuta un único paso `dec_<P>(token, pos, k_cache, v_cache, cross_k, cross_v)` con caché de autoatención de 128 tokens y devuelve los logits junto con la caché actualizada. La decodificación greedy, el cálculo de probabilidades por token y el fallback de temperatura estilo whisper.cpp quedan a cargo del código llamante. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio troceado en ventanas cortas, con selección de la ventana más corta que contenga la frase más 128 posiciones.
- Inferencia en dispositivo sobre GPU mediante LiteRT, sin necesidad de servidor.
- Pesos cuantizados a int8 para reducir huella de memoria y ancho de banda.
- Decodificación greedy con probabilidades por token y fallback de temperatura gestionados por el llamante.
- Soporte de tres tamaños de ventana (300, 500 y 1500 posiciones), lo que permite equilibrar latencia y cobertura de audio.
- Capacidades multilingües: no disponibles de forma explícita en la model card (dependen del modelo base).
- No se declaran capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción en aplicaciones móviles: el formato TFLite y los pesos int8 permiten ejecutar el encoder y el decoder en la GPU del dispositivo, transcribiendo notas de voz sin enviar audio a la nube.
- Subtitulado en tiempo casi real de fragmentos cortos: usando la ventana `enc_300`, el llamante puede trocear el audio en segmentos de pocos segundos y decodificar con la caché de 128 tokens para mantener baja la latencia.
- Asistentes de voz embebidos: la separación encoder/decoder facilita integrar el ASR en pipelines donde el texto transcrito alimenta un NLU local.
- Procesamiento por lotes de audios cortos en el borde (edge): la firma `enc_1500` cubre ventanas más largas para locuciones de mayor duración sin recompilar.
- Investigación en despliegue de ASR: sirve como referencia para estudiar el equilibrio entre cuantización int8 de pesos, activaciones float y calidad de transcripción en LiteRT.
- Transcripción offline en entornos sin conectividad: al no requerir servidor, encaja en escenarios de campo, vehículos o dispositivos industriales.
- Integración en apps Android/iOS con aceleración GPU: LiteRT ofrece delegados de GPU que aprovechan el hardware del dispositivo para el encoder y el decoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB y los pesos están en int8, por lo que la huella de memoria es sustancialmente menor que la del modelo original en float16.
- GPU recomendadas: el destino es GPU integrada o discreta de dispositivos móviles y embebidos mediante delegados de LiteRT; no se especifican modelos de escritorio.
- Cabe en GPU de consumo: previsiblemente sí en GPU de consumo modernas, dado el tamaño del repositorio, aunque el autor no publica requisitos de VRAM ni listas de GPU verificadas.
- Opciones de despliegue: LiteRT/TFLite con delegado de GPU; el llamante debe implementar la decodificación greedy, la gestión de caché y el fallback de temperatura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trafit Whisper Turbo ACFT LiteRT | no disponible (base large-v3-turbo) | Ventanas de 300/500/1500 posiciones; caché de 128 tokens | TFLite int8 | Apache 2.0 | Hugging Face (gpuprog) |
| MahmoudAshraf/acft-whisper-large-v3-turbo | large-v3-turbo | Ventanas cortas ACFT | Pesos originales (safetensors) | no disponible en la informacion | Hugging Face |
| OpenAI Whisper large-v3-turbo | large-v3-turbo | 30 s de audio | PyTorch/safetensors | MIT | OpenAI / Hugging Face |
| whisper.cpp (implementación) | large-v3-turbo | 30 s de audio | GGUF | MIT | GitHub |

## Limitaciones y advertencias

- El modelo solo realiza ASR; no cubre otras tareas multimodales.
- La decodificación no está incluida en los grafos TFLite: el llamante debe implementar greedy, probabilidades por token y fallback de temperatura, lo que añade complejidad de integración.
- Los idiomas soportados no se declaran en la model card; deben verificarse contra el modelo base antes de usarlo en producción multilingüe.
- La cuantización int8 de pesos con activaciones float puede degradar la precisión respecto al modelo original; no hay métricas publicadas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio o ruido; el fallback de temperatura mitiga parcialmente el problema pero no lo elimina.
- La licencia Apache 2.0 del artefacto convive con la licencia MIT de los pesos originales de OpenAI; conviene revisar ambas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación.
- No se documentan sesgos específicos; los heredados del corpus de entrenamiento de Whisper no están cuantificados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpuprog/trafit-whisper-turbo-acft-litert
- Modelo base: https://huggingface.co/MahmoudAshraf/acft-whisper-large-v3-turbo
- Herramienta de ajuste fino ACFT: https://github.com/futo-org/whisper-acft
- Repositorio de OpenAI Whisper: no disponible en la informacion proporcionada
- Documentación de LiteRT: no disponible en la informacion proporcionada

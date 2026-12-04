# BuboAI/whisper-large-v3-turbo-coreml

## Resumen

Whisper Large v3 Turbo CoreML es una conversión precompilada del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo` para ejecutarse íntegramente en la Apple Neural Engine (ANE) mediante CoreML. Lo publica el usuario BuboAI y su objetivo es ofrecer una variante totalmente sin estado (stateless) que funcione de forma fiable en iOS 18–27, incluyendo ejecución en segundo plano y con la pantalla bloqueada, algo que las conversiones CoreML convencionales con operaciones `MLState` suelen comprometer.

La innovación principal es el uso de ventanas de audio multi-bucket con pesos compartidos (6 s, 12 s y 30 s) y un encoder fragmentado en cuatro trozos de 8 capas con cuantización INT6, más un decoder de 4 capas con atención Delta-KV explícita. Esto reduce drásticamente el coste de compilación en primera ejecución y el consumo de RAM en interacciones cortas.

El bundle ocupa 771 MB y está pensado para transcripción en dispositivo (on-device), sin dependencia de servidores, en aplicaciones de dictado, comandos de voz y subtitulado en tiempo real sobre hardware Apple. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CoreML con atención Delta-KV explícita y cross-attention KV precalculada |
| Parametros totales | no disponible (derivado de whisper-large-v3-turbo; el bundle pesa 771 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 6 s (300 frames), 12 s (600 frames) y 30 s (1.500 frames) |
| Tipos de cuantizacion | INT6 (fast_kmeans en chunks 0–2, kmeans1d en chunk 3), INT8 en embeddings, FP16 en LM head y embeddings posicionales |
| Idiomas soportados | multilingüe (heredado de Whisper large-v3-turbo; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | CoreML (`.mlmodelc`), binarios `.bin` (INT8/FP16) y JSON de manifiesto |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de reconocimiento del habla. La conversión a CoreML reorganiza el encoder en cuatro chunks de 8 capas cada uno (`enc_chunk_0..3.mlmodelc`), con el chunk final fusionando las proyecciones cross-KV de 4 capas del decoder. El decoder es una variante de 4 capas con atención Delta-KV explícita y sin operaciones `MLState`, lo que permite ejecución determinista y compatible con el ANE en segundo plano.

No se ha realizado entrenamiento adicional: se trata de un proceso de conversión y cuantización del modelo base. La cuantización usa INT6 con `fast_kmeans` en los tres primeros chunks y `kmeans1d` óptimo en el cuarto, mientras que los embeddings de tokens se almacenan en INT8 con mmap de RAM cero y el LM head en FP16. El cálculo del espectrograma mel se hace en CPU (AMX) con un filtro Slaney de 128×201 en FP32, eliminando la necesidad de un modelo CoreML separado para el mel.

## Capacidades

- Reconocimiento automático del habla multilingüe (transcripción de audio a texto).
- Procesamiento por ventanas adaptativas: 6 s para comandos cortos y parciales en streaming, 12 s para utterances medios y 30 s para dictado largo.
- Ejecución 100 % en Apple Neural Engine, sin estado, compatible con segundo plano y pantalla bloqueada.
- Carga diferida del bucket de 30 s para evitar coste de compilación y RAM en interacciones normales.
- Sin soporte declarado de tool calling, agentes ni otras capacidades multimodales más allá del audio.
- No se documentan modos de razonamiento extendido ni etiquetas think.

## Casos de uso

- Dictado en aplicaciones iOS: el bucket de 6 s permite transcripciones rápidas de frases cortas con baja latencia y sin cargar el encoder de 30 s.
- Comandos de voz en asistentes: utterances de menos de 3,5 s se procesan con `enc_6s`, reduciendo el coste computacional frente al padding fijo de 30 s.
- Subtitulado en tiempo real: los parciales de streaming se generan con el bucket de 6 s mientras se mantiene la ventana de 30 s disponible para segmentos largos.
- Notas de voz y reuniones: el bucket de 30 s se carga de forma perezosa solo cuando la duración supera los 9,5 s, manteniendo el consumo de RAM bajo en el resto de la sesión.
- Transcripción offline y privada: al ejecutarse íntegramente en el dispositivo, el audio no sale del terminal, adecuado para entornos con requisitos de privacidad.
- Aplicaciones con ejecución en segundo plano: la ausencia de `MLState` permite transcripciones con la pantalla bloqueada o en background, útil para grabadoras y apps de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones relativas de velocidad: el bucket de 6 s es aproximadamente 6× más rápido que el padding fijo de 30 s, y el de 12 s aproximadamente 3× más rápido.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine (ANE), es decir, chips Apple Silicon (iPhone, iPad, Mac con chip M-series).
- VRAM: no aplica; el modelo usa memoria unificada del dispositivo. El bundle completo ocupa 771 MB en disco.
- RAM: reducida gracias a embeddings INT8 con mmap de RAM cero y carga perezosa del bucket de 30 s; cifra exacta no disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato CoreML está orientado a Apple Silicon.
- Despliegue: CoreML en apps iOS/macOS; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en términos absolutos; solo se documentan las relaciones relativas entre buckets.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/whisper-large-v3-turbo-coreml | no disponible | 6/12/30 s | CoreML (INT6/INT8/FP16) | MIT | Hugging Face (0 descargas) |
| openai/whisper-large-v3-turbo | no disponible | 30 s | PyTorch/safetensors | MIT | Hugging Face (oficial) |
| whisper-large-v3 | no disponible | 30 s | PyTorch/safetensors | MIT | Hugging Face (oficial) |

La comparativa con alternativas CoreML de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Apple con Neural Engine; no es portable a otras plataformas.
- La lista concreta de idiomas soportados no está documentada en la ficha, aunque hereda el carácter multilingüe del modelo base.
- Al ser una conversión cuantizada a INT6/INT8, puede presentar una ligera pérdida de precisión frente al checkpoint original en FP16, aunque no se cuantifica en la model card.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o dominios alejados del entrenamiento.
- Sesgos del modelo base no documentados en esta conversión.
- No se han publicado benchmarks ni evaluaciones comparativas, por lo que el rendimiento real en producción debe validarse por el usuario.
- Repositorio con 0 descargas y 0 likes: madurez y soporte comunitario limitados.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base `openai/whisper-large-v3-turbo`.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/whisper-large-v3-turbo-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo

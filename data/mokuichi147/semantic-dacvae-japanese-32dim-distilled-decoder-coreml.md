# Mokuichi147/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-CoreML

## Resumen

Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-CoreML es la conversión a Core ML del decodificador de audio Semantic-DACVAE-Japanese-32dim-Distilled-Decoder, desarrollado originalmente por DeNA (dena-ai). El modelo transforma representaciones latentes semánticas de 32 dimensiones a 25 fps en formas de onda de audio de 48 kHz, actuando como la etapa de decodificación de un códec neuronal de audio orientado a japonés.

La relevancia de esta versión concreta reside en su formato: los pesos se han compilado como modelos Core ML (`.mlmodelc`) divididos en cuatro etapas, lo que permite ejecutar la decodificación en Apple Silicon aprovechando CPU, GPU y Neural Engine. Se ofrecen dos variantes de capacidad (`w384-48k`, de unos 21 MB, y `w768-48k`, de unos 63 MB) con los mismos canales de entrada y salida pero distinto ancho de red.

La conversión no modifica los valores de los pesos originales y mantiene la licencia MIT del modelo base. El modelo está pensado para integrarse en pipelines de síntesis de voz (TTS) o codecs neuronales que operen en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador neuronal de audio (DACVAE) dividido en 4 etapas, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de latentes T de 1 a 4096 frames a 25 fps |
| Tipos de cuantizacion | FP32 (etapa 0) y FP16 (etapas 1-3); sin cuantizacion entera |
| Idiomas soportados | japones (ja) |
| Licencia | MIT (derivada de facebook/dacvae-watermarked, Apache 2.0) |
| Formato de pesos | Core ML compilado (`.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo es un decodificador de códec neuronal de audio basado en DACVAE (Denoising Autoencoder Codec VAE). Toma latentes de 32 dimensiones a 25 fps y los reconstruye como audio a 48 kHz mediante una arquitectura de convoluciones y convoluciones transpuestas organizada en cuatro etapas: la etapa 0 aplica la proyección de entrada (`projection`/`intro`, equivalente a `quantizer.out_proj` del códec original), y las etapas 1 a 3 realizan el sobremuestreo progresivo (factores de 12x, 10x y 16x respectivamente) hasta alcanzar la frecuencia de muestreo final.

La conversión a Core ML introduce varias adaptaciones técnicas: la etapa 0 se ejecuta en FP32 sobre CPU, mientras que las etapas 1-3 usan FP16; la convolución transpuesta de factor 8 de la etapa 3 se sustituye por una convolución de kernel 3 más una permutación, porque la convolución transpuesta producía salidas corruptas en Neural Engine con anchura de entrada 1536; y las etapas 1-3 se procesan por ventanas con contexto añadido (5 frames en etapas 1 y 2, 10 muestras en etapa 3). La SNR frente a la referencia PyTorch FP32 en Apple M3 con Neural Engine es de 135 dB en etapa 0, 49-53 dB en etapa 1, 51-56 dB en etapa 2 y 51-56 dB en etapa 3.

El modelo base fue entrenado y evaluado con latentes generados por Irodori-TTS v4.1-Small. No se dispone de información sobre el número de tokens, composición del dataset ni técnicas de alineamiento (RLHF/DPO) en la información proporcionada.

## Capacidades

- Decodificación de latentes de audio de 32 dimensiones a 25 fps en formas de onda de 48 kHz.
- Dos variantes de capacidad: `w384-48k` (canales 192/96/1, ~21 MB) y `w768-48k` (canales 384/192/1, ~63 MB).
- Ejecución nativa en Apple Silicon mediante Core ML, con soporte de Neural Engine.
- Procesamiento por ventanas con contexto para secuencias largas (T hasta 4096 frames).
- Integración en pipelines de TTS y codecs neuronales en japonés.
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un decodificador de audio.

## Casos de uso

- Síntesis de voz en japonés en aplicaciones macOS/iOS: el modelo decodifica latentes producidos por un TTS (como Irodori-TTS v4.1-Small) a audio de 48 kHz directamente en el dispositivo, aprovechando Neural Engine para reducir el consumo energético.
- Codecs neuronales de bajo bitrate: al operar sobre latentes de 32 dimensiones a 25 fps, permite transmitir o almacenar audio comprimido y reconstruirlo localmente con calidad de 48 kHz.
- Asistentes de voz embebidos en Apple Silicon: la variante `w384-48k` (~21 MB) cabe en memoria de dispositivos con recursos limitados y permite decodificación en tiempo real sin conexión.
- Pipelines de generación de audio por lotes en servidores Mac: la variante `w768-48k` (~63 MB) ofrece mayor capacidad de reconstrucción para aplicaciones de mayor fidelidad.
- Prototipado de investigación en TTS japonés: permite evaluar rápidamente la calidad de decodificación de latentes sin necesidad de montar el stack PyTorch completo.
- Integración en aplicaciones de accesibilidad: conversión de texto a voz en japonés en dispositivos Apple con latencia baja y sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión (SNR frente a PyTorch FP32):

| Etapa | w384-48k | w768-48k |
|---|---|---|
| Etapa 0 (CPU) | 135 dB | 135 dB |
| Etapa 1 | 52-53 dB | 49-52 dB |
| Etapa 2 | 56 dB | 51 dB |
| Etapa 3 | 51-56 dB | 52-54 dB |

Medido en Apple M3 con Neural Engine, excluyendo los bordes de ventana donde falta contexto.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 21 MB (`w384-48k`) y 63 MB (`w768-48k`) de pesos, más el estado intermedio de las ventanas de procesamiento.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores) con Neural Engine; el formato Core ML no está pensado para GPU NVIDIA.
- Cabe en cualquier dispositivo Apple Silicon, incluidos iPhone y iPad compatibles con Core ML.
- Opciones de despliegue: Core ML directamente en aplicaciones macOS/iOS; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-CoreML | Decodificador de audio Core ML | ~21 MB / ~63 MB | T 1-4096 frames (25 fps) | MIT | Hugging Face |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | Decodificador de audio (PyTorch) | no disponible | no disponible | MIT | Hugging Face |
| facebook/dacvae-watermarked | Códec VAE de audio (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La versión Core ML se diferencia de la versión PyTorch original por su formato compilado y su optimización para Apple Silicon; el modelo base `facebook/dacvae-watermarked` es el origen arquitectónico del que deriva.

## Limitaciones y advertencias

- Solo produce salida a 48 kHz; no admite otras frecuencias de muestreo.
- Hereda las limitaciones del modelo original, entrenado y evaluado con latentes de Irodori-TTS v4.1-Small; puede degradarse con latentes de otras fuentes.
- El idioma soportado es únicamente japonés.
- La etapa 3 requiere sustituir la convolución transpuesta por convolución + permutación para funcionar en Neural Engine; no es una conversión directa sin adaptaciones.
- Las etapas 1-3 deben procesarse por ventanas con contexto (5 frames en etapas 1-2, 10 muestras en etapa 3); los bordes sin contexto se excluyen de las métricas de SNR.
- Restricción ética explícita: no debe usarse para clonación de voz sin consentimiento, suplantación, deepfakes ni desinformación.
- Licencia MIT, pero los pesos derivan de `facebook/dacvae-watermarked` (Apache 2.0); el archivo LICENSE incluye ambas licencias.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, generación de texto ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Mokuichi147/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-CoreML
- Modelo base: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Modelo de origen arquitectónico: https://huggingface.co/facebook/dacvae-watermarked
- Licencia: https://huggingface.co/Mokuichi147/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-CoreML/blob/main/LICENSE

# goosepa/GPT-SoVITS-v5turbo-android

## Resumen

GPT-SoVITS v5turbo Android es un paquete de modelos comprimido para la app móvil GPT-SoVITS v5 Android, publicado por el usuario goosepa en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de artefactos de inferencia para síntesis de voz (text-to-speech) empaquetados en formato ONNX y binarios nativos precompilados para el acelerador NPU Hexagon V73 de Qualcomm. El pack está pensado para descarga reanudable dentro de la aplicación, verificación de integridad mediante SHA-256 y extracción automática.

El contenido cubre el pipeline completo de inferencia TTS: extracción de características con HuBERT, un codificador de texto (RoBERTa en INT8), encoder y decoder T2S con caché KV cuantizada a INT8, módulos SoVITS de referencia y codificación de prompt, preparación CFM, un fallback CFM en INT8 y un vocoder HiFi-GAN a 48 kHz. Además, incluye binarios nativos HTP FP16 en dos partes (cfm_p1_v73 y cfm_p2_v73) específicos para el SoC Snapdragon 8 Gen 2.

La relevancia de este pack reside en que demuestra un despliegue de TTS de alta calidad (48 kHz) en hardware móvil de gama alta, combinando cuantización INT8 para CPU y FP16 sobre la NPU Hexagon. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT. No se dispone de información sobre idiomas soportados, pipeline declarado ni métricas de calidad en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline GPT-SoVITS v5 (HuBERT + RoBERTa + T2S Encoder/Decoder + SoVITS + CFM DiT + HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (RoBERTa, decoder T2S con KV-cache, fallback CFM), FP16 (binarios HTP NPU) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, binarios nativos HTP (Qualcomm Hexagon V73), ZIP empaquetado |
| Tamano del repositorio | 1,4 GB |
| Frecuencia de muestreo de audio | 48 kHz (vocoder HiFi-GAN) |
| Plataforma objetivo | Android, Qualcomm Snapdragon 8 Gen 2 (Hexagon V73) |
| Verificacion de integridad | SHA-256 (manifest.json) |

## Arquitectura y entrenamiento

El pack no incluye información sobre el entrenamiento de los modelos subyacentes; solo describe los artefactos de inferencia. La arquitectura es la del sistema GPT-SoVITS v5, un pipeline TTS de dos etapas que combina un modelo autorregresivo de texto a semántica (T2S) con un modelo de síntesis de voz basado en SoVITS. El pipeline incluye HuBERT para extracción de características de referencia, RoBERTa para codificación del texto, un encoder y un decoder T2S con caché KV cuantizada a INT8, módulos SoVITS de referencia y codificación de prompt, un módulo de preparación CFM, un fallback CFM en INT8 y un vocoder HiFi-GAN a 48 kHz.

La innovación técnica destacable es la compilación de los binarios CFM DiT en dos partes (cfm_p1_v73, cfm_p2_v73) para ejecución FP16 sobre la NPU Hexagon V73 del Snapdragon 8 Gen 2, con un fallback INT8 para CPU cuando la NPU no está disponible. El pack está diseñado para descarga reanudable y verificación SHA-256 dentro de la app. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) de alta calidad a 48 kHz mediante vocoder HiFi-GAN.
- Clonación de voz zero-shot o few-shot mediante módulos SoVITS de referencia y codificación de prompt.
- Inferencia en dispositivo Android con aceleración por NPU Qualcomm Hexagon V73 en FP16.
- Fallback a ejecución CPU con cuantización INT8 cuando la NPU no está disponible.
- Extracción de características de audio con HuBERT para condicionamiento de la voz de referencia.
- Codificación de texto con RoBERTa en INT8.
- Decodificación autorregresiva T2S con caché KV cuantizada a INT8.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Aplicaciones de lectura en voz alta en Android: el pack permite integrar TTS de 48 kHz en una app móvil con descarga reanudable y verificación de integridad, adecuado para lectores de libros o accesibilidad.
- Asistentes de voz en dispositivo: la ejecución sobre NPU Hexagon V73 reduce la latencia y evita enviar audio a servidores, lo que resulta adecuado para asistentes con requisitos de privacidad.
- Clonación de voz personal: los módulos SoVITS de referencia permiten generar una voz sintética a partir de muestras del usuario, útil en apps de accesibilidad para personas con pérdida de habla.
- Doblaje y locución automatizada en móvil: el vocoder a 48 kHz y la cuantización INT8 permiten generar audio de calidad aceptable para vídeos cortos o pódcast sin infraestructura de servidor.
- Integración en apps de navegación o conducción: la inferencia local con fallback CPU garantiza funcionamiento sin conexión en dispositivos Snapdragon 8 Gen 2.
- Prototipado de pipelines TTS en Android: el pack incluye todos los artefactos ONNX y binarios NPU, lo que facilita a desarrolladores evaluar el pipeline completo en un dispositivo real antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 1,4 GB para el repositorio completo; el pack core ocupa 759,4 MB y el pack NPU 588,5 MB.
- SoC objetivo: Qualcomm Snapdragon 8 Gen 2 con NPU Hexagon V73 para los binarios HTP FP16.
- VRAM/RAM: no disponible; al ser un pack Android, se ejecuta sobre memoria unificada del dispositivo.
- GPU recomendadas: no aplica; el pack está orientado a NPU Hexagon V73 y CPU con cuantización INT8.
- ¿Cabe en GPU consumer? No aplica; es un pack para dispositivos Android.
- Opciones de despliegue: app GPT-SoVITS v5 Android con descarga reanudable y extracción automática; runtime ONNX para CPU y runtime HTP de Qualcomm para NPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El pack está específicamente compilado para Snapdragon 8 Gen 2 (Hexagon V73); en otros SoC solo funcionará el fallback CPU INT8, con posible degradación de latencia y calidad.
- No se dispone de información sobre idiomas soportados; no se puede garantizar cobertura multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación ni calidad de la clonación de voz.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia de los modelos GPT-SoVITS subyacentes y de los datos de entrenamiento originales.
- El uso de clonación de voz implica riesgos éticos y legales (suplantación de identidad, deepfakes); se recomienda consentimiento explícito y mecanismos de verificación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.
- No se dispone de información sobre el pipeline declarado ni sobre métricas de calidad objetivas (MOS, WER).

## Enlaces

- Hugging Face: https://huggingface.co/goosepa/GPT-SoVITS-v5turbo-android
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

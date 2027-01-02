# HanzoHuang/SenseVoice-RKNN2

## Resumen

SenseVoice-RKNN2 es una conversión del modelo de reconocimiento automático del habla SenseVoiceSmall de FunAudioLLM (Alibaba/ModelScope) a formato RKNN y librerías de inferencia RKNN Runtime 2.3.2, un stack del fabricante Rockchip para acelerar modelos sobre la NPU integrada (RKNPU) de sus SoC. El autor, HanzoHuang, publica dos paquetes específicos por placa: uno para RK3576 y otro para RK3588, con el codificador en FP16 ejecutándose en la NPU y el decodificador en CPU mediante RK Speech, un servicio en contenedor Docker con API HTTP compatible con transcripciones.

El modelo resuelve la transcripción de audio corto (hasta 20 segundos por petición) en inglés y mandarín con detección automática de idioma, de forma completamente local, sin conexión a Internet ni GPU convencional. La relevancia principal es que permite desplegar ASR en placas embebidas ARM64 de bajo consumo, como los kits RK3588 y RK3576 usados en edge computing e IoT industrial, sustituyendo llamadas a servicios en la nube.

El repositorio ocupa 1,0 GB e incluye los grafos RKNN, los ficheros auxiliares de normalización (`am.mvn`), embeddings (`embedding.npy`) y el modelo de tokenizador BPE. No se publican métricas de calidad (WER) ni de rendimiento (RTF); solo se confirma que la transcripción funcional en inglés y mandarín funciona en ambas placas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoiceSmall (basado en encoder transformer + decoder, convertido a RKNN2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio limitada a 20 s por petición) |
| Tipos de cuantizacion | FP16 (codificador); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y mandarin (verificados); el tokenizador BPE incluye `chn_jpn_yue_eng_ko` pero RK Speech solo admite `auto`, `en` y `zh` |
| Licencia | FunASR Model Open Source License (`funasr-model-license`, "other") |
| Formato de pesos | RKNN2 (grafo para NPU), ficheros auxiliares `am.mvn`, `embedding.npy`, `chn_jpn_yue_eng_ko_spectok.bpe.model` |
| Plataformas soportadas | RK3576 y RK3588 (RKNPU, RKNN Runtime 2.3.2) |
| Entrada de audio | WAV PCM 16 bits, mono o estéreo, 8-48 kHz (se remuestrea a 16 kHz) |
| Tamano del repo | 1,0 GB |
| Licencia original del modelo base | FunASR Model Open Source License (requiere atribución de autoria y código fuente) |

## Arquitectura y entrenamiento

El modelo es una conversión de SenseVoiceSmall de FunAudioLLM, originalmente un modelo de reconocimiento automático del habla del ecosistema FunASR/ModelScope. La conversión usa el export ONNX de lovemefan y los assets de sherpa-onnx de csukuangfj como base, y ha sido recompilada con RKNN Toolkit2 2.3.2 para generar un grafo específico por SoC. El codificador se ejecuta en la NPU (RKNPU) en FP16; el host prepara las características de audio (con `am.mvn` como normalización y `embedding.npy` para embeddings) y decodifica la salida mediante el tokenizador BPE `chn_jpn_yue_eng_ko_spectok.bpe.model`.

No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del modelo original más allá de su naturaleza ASR. La conversión no añade entrenamiento: es un port de inferencia. Los avisos de licencia del repositorio señalan términos de redistribución no resueltos para el tokenizador y activos auxiliares, por lo que conviene revisar la licencia de FunASR antes de redistribuir imágenes construidas. No hay decodificación especulativa, atención lineal ni técnicas similares documentadas para esta variante.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y mandarín.
- Detección automática del idioma cuando se omite el campo `language` (`auto`, `en` o `zh`).
- Acepta grabaciones cortas de hasta 20 segundos por petición.
- Soporte de audio mono o estéreo en WAV PCM de 16 bits, con frecuencia de muestreo entre 8 y 48 kHz; el servicio mezcla estéreo a mono y remuestrea a 16 kHz.
- Interfaz HTTP compatible con `/v1/audio/transcriptions` (similar a la API de OpenAI para transcripciones) y campo JSON `text` como salida.
- Interfaz web incluida en el contenedor en `http://127.0.0.1:8081`.
- Detección de modelos y errores mediante endpoint `/healthz`.
- Sin soporte de tool calling, agentes, visión, audio multilingüe adicional ni modo de razonamiento.

## Casos de uso

- Transcripción local en dispositivos edge: integración en kits RK3576/RK3588 para dictado por voz sin salida a Internet, usando la API HTTP local del contenedor y las rutas `/v1/audio/transcriptions`.
- Automatización industrial y voz en planta: captura de instrucciones habladas de operarios en inglés o mandarín durante turnos cortos (≤20 s), con el modelo ejecutándose en la NPU y sin GPU dedicada.
- Asistentes de voz embebidos: pipeline con micrófono WAV PCM 16 kHz conectado al servicio local, donde la detección automática de idioma simplifica entornos bilingües.
- Sistemas de accesibilidad para kioscos: transcripción en tiempo real de comandos cortos en placa ARM64 con bajo consumo, valorando que las imágenes se construyen desde fuente (no hay imagen preconstruida publicada).
- Prototipado de servicios ASR en edge: uso de la API estilo OpenAI para sustituir un endpoint en la nube por uno local durante pruebas de concepto en un SoC concreto, respetando la limitación de 20 s por petición.
- Transcripción bilingüe en centros educativos o sanitarios: registro de notas habladas cortas en inglés y mandarín, con la salvedad de la licencia FunASR que obliga a atribución de autoria y código fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Placas soportadas: RK3576 y RK3588 con NPU RKNPU y RKNN Runtime 2.3.2. El grafo debe coincidir con el SoC aunque los nombres de fichero sean iguales.
- Paquete RK3576: 482,8 MiB; paquete RK3588: 467,8 MiB.
- Repositorio completo: 1,0 GB.
- El codificador se ejecuta en la NPU; el host (CPU ARM64) prepara características y decodifica.
- Contenedor Docker en Linux ARM64 con acceso privilegiado a dispositivos (`--privileged`, `/dev/dri/card*`, `/dev/dri/renderD*`) y Python 3.11 o superior para la construcción desde fuente.
- No puede ejecutarse en GPU de consumo convencional (RTX, A100, H100): está empaquetado para la NPU de Rockchip.
- Opciones de despliegue: la imagen Docker de RK Speech servida en `127.0.0.1:8081` con API HTTP estilo OpenAI; no se mencionan vLLM, llama.cpp ni Ollama. La imagen no se publica preconstruida: hay que compilarla con Docker Buildx.
- Latencia y throughput: no disponible (el autor declara solo validación funcional en inglés y mandarín, sin WER ni RTF).

## Comparativa con modelos similares

| Modelo | Plataforma | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseVoice-RKNN2 (esta ficha) | RK3576 y RK3588 (RKNPU, FP16) | Inglés y mandarín verificados | FunASR Model Open Source License | HF, conversión del autor |
| SenseVoiceSmall (FunAudioLLM) | GPU/CPU con FunASR | Multilingüe (tokenizador chn/jpn/yue/kor/eng) | FunASR Model Open Source License | Hugging Face / ModelScope |
| SenseVoice-onnx (lovemefan) | ONNX Runtime (CPU/GPU) | Multilingüe | FunASR Model Open Source License | Hugging Face |
| sherpa-onnx (csukuangfj) | ONNX Runtime, diverso hardware | Multilingüe | FunASR Model Open Source License | GitHub / Hugging Face |

Los modelos comparables son variantes de exportación del mismo SenseVoiceSmall; no se dispone de compara de rendimiento numérica entre ellos.

## Limitaciones y advertencias

- Solo se han validado inglés y mandarín en RK Speech; cualquier otro idioma que sugiera el tokenizador devolverá HTTP 422.
- Limite duro de 20 segundos por petición de audio: audios más largos deben trocearse.
- Entrada restringida a WAV PCM 16 bits, 8-48 kHz (mono o estéreo mezclado a mono).
- No se ha publicado WER, RTF ni comparativa de calidad: la validación es solo funcional, por lo que no se puede garantizar precisión en producción.
- Licencia FunASR Model Open Source License con obligaciones de atribución y fuente; los avisos de RK Speech señalan términos no resueltos para tokenizador y activos auxiliares, riesgo a tener en cuenta antes de redistribuir imágenes.
- Requiere acceso privilegiado al contenedor y a dispositivos DRI/RKNPU; la API carece de autenticación, por lo que conviene enlazarla solo a `localhost`.
- Construcción únicamente desde fuente en arquitectura ARM64; no hay imágenes preconstruidas publicadas en el autor.
- El grafo RKNN es específico de SoC: mezclar paquetes RK3576 y RK3588 puede producir fallos de inferencia.
- Riesgo de alucinación no evaluado en la ficha; al ser un modelo ASR, la salida es siempre texto transcrito y puede contener errores en audio ruidoso.
- El repositorio tiene 0 descargas y 0 likes, y es reciente (creado en diciembre de 2026): soporte comunitario y mantenimiento limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/SenseVoice-RKNN2
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Export ONNX de referencia: https://huggingface.co/lovemefan/SenseVoice-onnx
- RK Speech (proyecto del autor): https://github.com/Hanzo-Huang/rk-speech
- Documentación de modelos RK Speech: https://github.com/Hanzo-Huang/rk-speech/blob/main/docs/models.md
- Troubleshooting de nodos RKNPU: https://github.com/Hanzo-Huang/rk-speech#troubleshooting
- Licencia FunASR Model License: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Repositorio del ecosistema FunASR: https://github.com/modelscope/FunASR

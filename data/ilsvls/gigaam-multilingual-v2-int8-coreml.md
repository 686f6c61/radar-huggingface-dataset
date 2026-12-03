# ilsvls/gigaam-multilingual-v2-int8-coreml

## Resumen

GigaAM Multilingual-v2 Adaptive Core ML (INT8) es una conversión independiente del modelo de reconocimiento automático del habla GigaAM Multilingual-v2, desarrollado originalmente por el equipo ai-sage. Esta versión, publicada por el usuario ilsvls, adapta el checkpoint original a Core ML para su ejecución nativa en Apple Silicon, cuantizando el codificador a INT8 simétrico por canal. El modelo resuelve la transcripción de voz multilingüe (21 idiomas) en dispositivos Mac con chip de Apple, aprovechando la Neural Engine y reduciendo el tamaño del paquete de 1,58 GB a unos 812 MB.

La arquitectura subyacente es un sistema RNN-T (transductor recurrente neuronal) con un codificador basado en Zapformer, que emplea pesos compartidos entre cuatro perfiles estáticos de 512, 1024, 2048 y 3072 tramas mel (nominalmente 5, 10, 20 y 30 segundos). El modelo conserva las dos cabezas RNN-T originales, el preprocesador, los vectores de condicionamiento de idioma y el VAD (detección de actividad de voz) sin modificar, y no ha sido reentrenado.

Es relevante ahora porque ofrece una vía práctica para desplegar ASR multilingüe de calidad en hardware de consumo Apple (M3 Pro y superiores) sin depender de servicios en la nube, con una degradación de precisión prácticamente nula respecto al control FP16 según la validación del autor. Su licencia MIT y su formato nativo Core ML lo hacen atractivo para aplicaciones de dictado y transcripción local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T con codificador Zapformer (pesos compartidos, 5 etapas) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | segmento máximo de voz de 29,9 s; perfiles de 512/1024/2048/3072 tramas mel |
| Tipos de cuantización | INT8 simétrico por canal (codificador); FP16 en el resto de componentes |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (21 idiomas) |
| Licencia | MIT |
| Formato de pesos | Core ML (multifunción, perfiles estáticos); no es un checkpoint de Transformers |
| Tamaño del paquete | 812.061.956 bytes (~812 MB) |
| Modelo base | ai-sage/GigaAM-Multilingual-v2 (revisión c21483b) |
| Requisito de sistema | macOS 15+ para carga multifunción de Core ML |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint GigaAM Multilingual-v2 de ai-sage, que emplea una arquitectura RNN-T con un codificador Zapformer de cinco etapas. La conversión mantiene intactas las dos cabezas RNN-T, el preprocesador de audio, los vectores de condicionamiento de idioma y el módulo VAD. El codificador adaptativo de pesos compartidos en FP16 se cuantizó a INT8 simétrico por canal con un umbral de peso de 2048, usando Core ML Tools 9.0. Dado que la API pública no soporta cuantización directa de funciones múltiples, el autor extrajo las especificaciones de cada función por separado, las cuantizó y luego fusionó las etapas cuantizadas con pesos compartidos. No hubo reentrenamiento.

La innovación principal es la compartición de pesos entre cuatro perfiles estáticos de distinta longitud (512, 1024, 2048 y 3072 tramas mel), lo que permite cubrir segmentos de 5 a 30 segundos con un único paquete de pesos. El runtime nativo mantiene la etapa 1 del codificador (la más sensible) en CPU y usa CPU+ANE para el resto. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que esos detalles pertenecen al modelo base y no se incluyen en la model card de esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 21 idiomas, con detección automática de idioma (`language: auto`).
- Transcripción con marcas de tiempo por palabra (word times acotados y monotónicos según la validación).
- Procesamiento de segmentos de hasta 29,9 segundos mediante cuatro perfiles de longitud fija.
- Detección de actividad de voz (VAD) integrada.
- Condicionamiento explícito por idioma mediante vectores dedicados.
- Ejecución nativa en Apple Silicon con aceleración por Neural Engine.
- No se menciona soporte de tool calling, agentes ni multi-step reasoning (no es un modelo de lenguaje, sino de ASR).
- No se mencionan capacidades de visión ni audio más allá del ASR.

## Casos de uso

- Dictado local en macOS: la aplicación "Dictate it" integra este modelo mediante el helper nativo `gigaam-runtime`, permitiendo transcripción en tiempo real sin enviar audio a la nube, con perfiles de 5 a 30 segundos según la duración de la frase.
- Transcripción de reuniones: el modelo fue validado con cinco reuniones rusas naturales (WER 17,53% en INT8), por lo que es adecuado para generar actas o resúmenes a partir de audio de reuniones en ruso y otros idiomas soportados.
- Subtitulado y transcripción de contenido multimedia: los perfiles de 20 y 30 segundos permiten procesar fragmentos de audio de forma eficiente, con marcas de tiempo por palabra útiles para alinear subtítulos.
- Aplicaciones de accesibilidad: conversión de voz a texto en local para usuarios con discapacidad, sin dependencia de conectividad ni de servicios externos, gracias a la licencia MIT y al formato Core ML.
- Investigación en ASR multilingüe: el paquete INT8 de 812 MB facilita el despliegue en portátiles Apple para experimentos con 21 idiomas (incluidos idiomas de bajos recursos como bakir, turcomano o tayiko), comparando con el control FP16.
- Transcripción de notas de voz en aplicaciones móviles de escritorio: integración en apps de productividad para Mac que necesiten procesar audio corto (5-10 s) con baja latencia (mediana de 60 ms en el perfil de 512 tramas para el codificador).
- Procesamiento por lotes de archivos de audio en pipelines locales: el helper permite preparar y precalentar los cuatro perfiles, y procesar múltiples solicitudes mediante entrada JSON con rutas de audio.

## Benchmarks y rendimiento

Resultados de validación del autor (WER, ignorando puntuación y mayúsculas, normalizando ё en ruso):

| Corpus | Adaptive FP16 WER | Adaptive INT8 WER |
|---|---:|---:|
| 304 FLEURS, 18 idiomas | 6,13% | 6,08% |
| 163 clips cortos en ruso | 12,70% | 12,96% |
| 84 clips medios en ruso | 4,12% | 4,12% |
| Cinco reuniones rusas naturales | 17,64% | 17,53% |
| Todas las 556 solicitudes | 10,356% | 10,307% |

La diferencia pareada fue de -0,049 puntos porcentuales, con intervalo de confianza del 95% por bootstrap de archivos de [-0,142, +0,048]. Se obtuvieron 523/556 transcripciones formateadas exactas y 532/556 transcripciones en bruto exactas.

Rendimiento del codificador (pruebas sintéticas pareadas, 12 predicciones alternas por perfil):

| Tramas mel | Mediana FP16 | Mediana INT8 |
|---|---:|---:|
| 512 | 74,69 ms | 60,04 ms |
| 1024 | 138,91 ms | 135,91 ms |
| 2048 | 180,96 ms | 170,01 ms |
| 3072 | 379,15 ms | 350,35 ms |

La mejora del codificador fue de aproximadamente 2-20% en estas pruebas. No se midió el consumo energético ni la memoria del sistema. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM/RAM: el paquete portátil ocupa ~812 MB en disco; los modelos compilados de Core ML y las cachés del sistema son adicionales. El autor indica que la memoria pico del helper nativo fue similar a la de FP16, por lo que no se reclama una reducción proporcional de RAM.
- GPU/SoC: probado en Apple M3 Pro con 18 GiB. Requiere macOS 15+ para la carga multifunción de Core ML. No validado en Macs Intel, iOS, Windows, Android ni Linux.
- Aceleración: el runtime usa CPU+ANE para las etapas 2-5 y mantiene la etapa 1 en CPU. Para los cuatro perfiles cortos acelerados, MLComputePlan reporta 680/522/522/430 operaciones no constantes preferidas en ANE y cero operaciones preferidas en CPU.
- Cabe en hardware de consumo Apple (M3 Pro y superiores); no se dispone de datos para otros SoC.
- Despliegue: helper nativo `gigaam-runtime` con comandos `--prepare` y entrada JSON (`{"path":"...","language":"auto"}`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: preparación inicial observada de ~72 s (compila y precalienta los cuatro perfiles); latencia del codificador por perfil según la tabla anterior (60-350 ms en INT8). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/segmento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaAM Multilingual-v2 INT8 Core ML (este) | RNN-T + Zapformer | 21 | 29,9 s | MIT | Core ML | Hugging Face |
| GigaAM Multilingual-v2 FP16 Core ML (control) | RNN-T + Zapformer | 21 | 29,9 s | MIT | Core ML | Hugging Face |
| Whisper large-v3 | Transformer encoder-decoder | ~99 | 30 s | MIT | safetensors, GGUF, etc. | Hugging Face, múltiples runtimes |
| Whisper small | Transformer encoder-decoder | ~99 | 30 s | MIT | safetensors, GGUF, etc. | Hugging Face, múltiples runtimes |

No se dispone de datos de benchmarks comparativos directos entre este modelo y Whisper en la información proporcionada. La comparación se limita a características estructurales.

## Limitaciones y advertencias

- No validado en Macs Intel, iOS, Windows, Android ni Linux; solo se probó en Apple M3 Pro con macOS 15+.
- Los idiomas bakir (ba), turcomano (tk) y tatar (tt) están soportados por el modelo base pero no fueron evaluados en el corpus local de validación.
- El WER en clips cortos en ruso (12,96%) y en reuniones naturales (17,53%) es notablemente superior al de FLEURS (6,08%), lo que indica degradación en audio espontáneo y ruidoso.
- No se garantiza igualdad universal ni paridad bit a bit con FP16; la validación es descriptiva sobre 556 solicitudes.
- No se midió el consumo energético ni la memoria del sistema; la reducción de RAM no está cuantificada.
- Riesgo de alucinación inherente a los modelos ASR en segmentos con ruido o silencio; el VAD integrado mitiga parcialmente este riesgo.
- La licencia MIT se hereda del modelo base; se conserva el LICENSE original. Es una conversión independiente, no una versión oficial de ai-sage.
- El modelo no es un checkpoint de Transformers ni un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsvls/gigaam-multilingual-v2-int8-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Revisión fijada del modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8
- Control FP16 anterior: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreml/tree/bd5052d5f9d58188868b3bee9c74bf72da59f839
- FORMAT.md: incluido en el repositorio del modelo
- runtime.json: incluido en el repositorio del modelo
- release.json: incluido en el repositorio del modelo

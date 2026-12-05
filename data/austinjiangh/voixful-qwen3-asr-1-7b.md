# AustinJiangH/voixful-qwen3-asr-1.7b

## Resumen

voixful-qwen3-asr-1.7b es una conversión del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Alibaba Cloud al formato Apple Core AI, publicada por el desarrollador AustinJiangH. El modelo original combina un codificador de audio con un decodificador Qwen3 de 1.700 millones de parámetros y está diseñado para transcripción multilingüe en 52 idiomas y dialectos; esta conversión concreta está pensada para inferencia local en Apple Silicon.

La relevancia de esta ficha no está en el modelo base, sino en la conversión: aplica cuantización paletizada de 4 bits al codificador de audio y de 6 bits al decodificador, reduciendo el peso del repositorio a 1,5 GB (1,4 GB según la model card). El motor Voixful ejecuta el codificador en la CPU y el decodificador en el Neural Engine, una separación obligatoria porque el codificador devuelve transcripciones vacías si se ejecuta en Neural Engine o GPU.

Está orientado a transcripción privada en dispositivo, sin envío de audio a servidores externos, y se distribuye bajo licencia Apache-2.0. Requiere macOS 27 sobre Apple Silicon y la versión 0.3.0 o superior del motor Voixful.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador Qwen3 (modelo de lenguaje aumentado con audio) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codificador de audio en 4 bits paletizado; decodificador en 6 bits paletizado |
| Idiomas soportados | en, zh, de, fr, es, it, pt, ru, ja, ko, ar, nl, tr, pl, id, vi, th, hi (18 declarados en la ficha; 52 idiomas y dialectos en el modelo original) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI (.aimodel) |
| Tamano del repositorio | 1,5 GB (1,4 GB segun la model card) |
| Libreria | voixful |
| Modelo base | Qwen/Qwen3-ASR-1.7B |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un modelo de lenguaje aumentado con audio: un codificador de audio que transforma la señal de voz en representaciones que consume un decodificador basado en Qwen3. Esta conversión no reentrena el modelo; aplica un pipeline de conversión y cuantización paletizada sobre los pesos originales de Alibaba Cloud. La decisión de usar 6 bits en el decodificador en lugar de 4 bits responde a que, según la model card, un decodificador a 4 bits colapsa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable de esta publicación es la separación de ejecución entre CPU (codificador) y Neural Engine (decodificador), que el autor documenta como requisito para obtener transcripciones válidas.

## Capacidades

- Reconocimiento automático del habla multilingüe con 18 idiomas declarados en esta ficha y 52 idiomas y dialectos en el modelo original.
- Transcripción en dispositivo sobre Apple Silicon, sin dependencia de servicios en la nube.
- Procesamiento de audio mediante un codificador dedicado acoplado a un decodificador de lenguaje.
- Integración con el motor Voixful (v0.3.0+) y con el proyecto PrivoVoice.
- Ejecución híbrida CPU + Neural Engine optimizada para macOS 27.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones confidenciales: el modelo procesa el audio localmente en un Mac con Apple Silicon, de modo que el contenido no sale del dispositivo, algo crítico en entornos con requisitos de privacidad.
- Subtitulado de vídeo en varios idiomas: al cubrir 18 idiomas declarados, permite generar subtítulos para contenido en inglés, chino, alemán, francés, español, japonés, coreano, árabe y otros sin cambiar de modelo.
- Dictado por voz en aplicaciones de escritorio: la integración con el motor Voixful permite añadir transcripción a herramientas macOS mediante el comando `voixful transcribe`.
- Investigación en privacidad del habla: el proyecto PrivoVoice y la ejecución en dispositivo lo hacen adecuado para estudiar pipelines de ASR que no transmiten audio a terceros.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo Apple: el bajo peso (1,4 GB) permite mantener el modelo residente y transcribir colecciones de clips WAV de forma local.
- Prototipado de asistentes de voz en macOS: sirve como componente ASR en pruebas de concepto que requieren funcionamiento sin conexión y cumplimiento de la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,4 GB de pesos más el estado de ejecución; no se especifica el consumo total.
- Hardware objetivo: Apple Silicon con macOS 27 o superior.
- Reparto de cómputo: codificador de audio en CPU y decodificador en Neural Engine; ejecutar el codificador en Neural Engine o GPU produce transcripciones vacías.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86.
- Opciones de despliegue: motor Voixful 0.3.0 o superior; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| voixful-qwen3-asr-1.7b | 1.700 M | No disponible | 18 declarados (52 en el base) | Apache-2.0 | Apple Core AI, motor Voixful |
| Qwen/Qwen3-ASR-1.7B | 1.700 M | No disponible | 52 idiomas y dialectos | Apache-2.0 | Pesos originales de Alibaba Cloud |
| Alternativas de ASR en dispositivo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base Qwen3-ASR-1.7B, del que esta publicación es una conversión cuantizada para Apple Silicon; no se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- Requiere macOS 27 y Apple Silicon; no es portable a otras plataformas.
- El codificador debe ejecutarse en CPU: en Neural Engine o GPU la salida es una transcripción vacía.
- El decodificador no funciona correctamente a 4 bits, lo que limita la reducción adicional de tamaño.
- No se han publicado métricas de precisión (WER) ni comparativas con el modelo original, por lo que el impacto de la cuantización en la calidad de transcripción es desconocido.
- La ficha declara 18 idiomas frente a los 52 del modelo base; no se aclara si el resto se perdió en la conversión.
- Riesgo de alucinación y de errores en audio con ruido, acentos o dominios especializados no documentado.
- Sesgos lingüísticos y demográficos heredados del modelo base, no evaluados en esta conversión.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Qwen3-ASR-1.7B (© Alibaba Cloud) y deben mantenerse la atribución y los avisos correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-qwen3-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Proyecto PrivoVoice: https://github.com/AustinJiangH/PrivoVoice

# musahyderr/whisper-small-gguf

## Resumen

whisper-small-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-small, desarrollado originalmente por OpenAI. Esta versión concreta la publica el usuario musahyderr para alimentar Quiet Type, una aplicación gratuita de dictado por voz que funciona íntegramente en local. El modelo no ha sido reentrenado: se trata de los pesos originales cuantizados, distribuidos bajo la misma licencia Apache-2.0.

El modelo resuelve la transcripción de audio a texto en más de 90 idiomas, con detección automática de idioma, marcas de tiempo a nivel de segmento y capacidad de traducción al inglés. Con 241.751.392 parámetros (aproximadamente 242 millones) y un tamaño de repositorio de 0,3 GB, está pensado para ejecutarse en hardware de consumo, incluso sin GPU dedicada.

Su relevancia actual radica en la combinación de un modelo ASR consolidado con un formato de pesos optimizado para inferencia local mediante transcribe.cpp. La model card reporta que la cuantización Q8_0 mantiene un WER de 3,33 en LibriSpeech test-clean, idéntico al de precisión f32, lo que demuestra que la compresión no degrada la calidad de transcripción en ese conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), segun el modelo base openai/whisper-small |
| Parametros totales | 241.751.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, segun la arquitectura Whisper) |
| Tipos de cuantizacion | f32, f16, q8_0, q6_k, q5_k_m, q4_k_m |
| Idiomas soportados | 90+ idiomas, incluidos en, zh, de, es, ru, ko, fr, ja, pt, tr, ca, nl, ar, sv, it, id, hi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base openai/whisper-small emplea una arquitectura transformer encoder-decoder diseñada para ASR. El encoder procesa espectrogramas mel del audio de entrada y el decoder genera la transcripción de forma autorregresiva. Esta versión GGUF no introduce cambios arquitectónicos: es una conversión directa de los pesos originales, cuantizados a distintos niveles de precisión, sin reentrenamiento ni ajuste fino adicional.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO en el modelo original. La model card únicamente documenta el proceso de conversión: los pesos de OpenAI se transformaron a GGUF mediante el proyecto handy-computer y se cuantizaron, manteniendo la licencia Apache-2.0. El autor indica que el archivo whisper-small-Q8_0.gguf es el que consume Quiet Type y que su SHA-256 está publicado en la página del fichero para verificación de integridad.

## Capacidades

- Transcripción de voz a texto (ASR) en más de 90 idiomas, con especial foco declarado en hindi y urdu.
- Detección automática de idioma (`lang_detect: true`).
- Traducción de audio a inglés (`translate: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Ejecución totalmente offline una vez descargado el fichero, sin subida de datos.
- No soporta streaming (`streaming: false`): procesa el audio por segmentos completos.
- No se documentan capacidades de tool calling, agentes, visión ni audio en tiempo real.

## Casos de uso

- Dictado por voz en local: es el caso nativo del modelo, integrado en Quiet Type para escribir texto en el ordenador sin conexión y sin enviar audio a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripción de reuniones y notas de voz: la detección automática de idioma y las marcas de tiempo por segmento permiten generar actas con referencias temporales en conversaciones multilingües.
- Subtitulado de vídeo: las marcas de tiempo de segmento facilitan la generación de subtítulos sincronizados, y la función de traducción permite producir pistas en inglés a partir de audio en otros idiomas.
- Aplicaciones de accesibilidad: dictado para personas con movilidad reducida en hardware modesto, gracias a que el modelo cabe en CPU y en GPU de consumo.
- Procesamiento por lotes de archivos de audio: al no soportar streaming, encaja en pipelines que transcriben ficheros completos de forma asíncrona con transcribe.cpp.
- Prototipado de sistemas ASR en investigación: el tamaño reducido (0,3 GB) y la licencia Apache-2.0 permiten experimentar con distintas cuantizaciones y medir su impacto en el WER.
- Transcripción en idiomas de bajos recursos: la cobertura de más de 90 idiomas, incluidos hindi, urdu, tamil, telugu y swahili, permite desplegar ASR en mercados donde otros modelos tienen menos soporte.

## Benchmarks y rendimiento

| Metrica | f32 | f16 | q8_0 | q6_k | q5_k_m | q4_k_m |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean | 3,33 | 3,34 | 3,33 | 3,33 | 3,37 | 3,40 |

| Plataforma | Backend | RTF (real-time factor) |
|---|---|---|
| Apple M4 Max | Metal | 99,2 |
| Apple M4 Max | CPU | 9,8 |
| AMD Ryzen 4750U | Vulkan | 12,1 |
| AMD Ryzen 4750U | CPU | 3,4 |

El WER se mantiene prácticamente constante entre f32 y q4_k_m (de 3,33 a 3,40), lo que indica que la cuantización agresiva apenas degrada la calidad en este conjunto. El RTF mide la velocidad relativa al tiempo real: valores superiores a 1 implican transcripción más rápida que la reproducción del audio. Los datos de la model card no aclaran qué cuantización se usó en cada medición de RTF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 242 millones de parámetros, la inferencia en f16 requiere aproximadamente 0,5 GB de memoria para los pesos, y en q8_0 alrededor de 0,25 GB; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no se especifican modelos concretos. Los benchmarks reportados usan Metal en Apple M4 Max y Vulkan en una APU AMD Ryzen 4750U, lo que sugiere que aceleradores integrados son suficientes.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; se ejecuta también en CPU. No se dispone de lista de GPUs verificadas.
- Opciones de despliegue: transcribe.cpp es la librería declarada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 99,2 con Metal en M4 Max, 9,8 en CPU del M4 Max, 12,1 con Vulkan en Ryzen 4750U y 3,4 en CPU del Ryzen 4750U. En todos los casos la transcripción es más rápida que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-gguf (este) | 242 M | no disponible | 3,33 (q8_0) | Apache-2.0 | GGUF |
| openai/whisper-small | 242 M | no disponible | no disponible en esta ficha | Apache-2.0 | safetensors/PyTorch |
| whisper-base | 74 M | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch |
| whisper-medium | 769 M | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch |

La comparación se limita a la familia Whisper, ya que la información proporcionada no incluye datos de benchmarks de otros sistemas ASR. Los datos de WER de whisper-base y whisper-medium no están disponibles en esta ficha y no se han inventado.

## Limitaciones y advertencias

- No soporta streaming: el campo `streaming: false` indica que el audio debe procesarse por segmentos completos, lo que limita su uso en aplicaciones de transcripción en vivo.
- Ventana de audio limitada: la arquitectura Whisper procesa segmentos de 30 segundos, por lo que audios largos requieren segmentación previa.
- Riesgo de alucinación: como todo modelo ASR generativo, puede producir texto plausible en pasajes de silencio o ruido; no se documentan mitigaciones específicas en esta conversión.
- Sesgos: no se dispone de información sobre sesgos por acento, dialecto o género en la model card.
- Idiomas de bajos recursos: aunque se listan más de 90 idiomas, la calidad en lenguas con pocos datos de entrenamiento suele ser inferior; la model card no aporta WER por idioma.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y reconocer a OpenAI y al proyecto Handy como autores de la conversión.
- Integridad del fichero: el autor recomienda verificar el SHA-256 de whisper-small-Q8_0.gguf antes de usarlo, ya que Quiet Type lo comprueba en tiempo de ejecución.
- Ecosistema: la librería transcribe.cpp es específica y no se documenta compatibilidad con otros runners, lo que puede limitar la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musahyderr/whisper-small-gguf
- Modelo base original: https://huggingface.co/openai/whisper-small
- Conversión GGUF de referencia: https://huggingface.co/handy-computer/whisper-small-gguf
- Aplicación Quiet Type: https://github.com/musahyderr/quiet-type
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
